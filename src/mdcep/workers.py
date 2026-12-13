"""Concurrent case processing with a shared, thread-safe decision log."""
import queue
import threading

from mdcep.agent_team import MODERATOR, AgentTeam, parse_difficulty
from mdcep.engine import evaluate
from mdcep.models import DecisionRecord


class DecisionLog:
    """A thread-safe ADT holding one decision per case.

    Abstraction function:
        AF(_records) = the decisions made so far, in the order they arrived.

    Representation invariant:
        _records is a list of DecisionRecord with distinct case_id values.

    Safety from rep exposure:
        _records is private, all() returns a new list and each
        DecisionRecord is immutable.

    Thread safety argument:
        _records is read or written only while holding _lock. add() checks
        for a duplicate and appends under the same lock, so no other thread
        can act between the check and the append.
    """

    def __init__(self):
        self._records = []                           # guarded by _lock
        self._lock = threading.Lock()
        with self._lock:
            assert self._check_rep()

    def _check_rep(self) -> bool:
        """Assert the invariant. The caller must hold _lock."""
        assert all(isinstance(r, DecisionRecord) for r in self._records)
        ids = [r.case_id for r in self._records]
        assert len(set(ids)) == len(ids), "duplicate case_id"
        return True

    def add(self, record: DecisionRecord) -> None:
        """Add one decision.

        Requires: record is a DecisionRecord for a case not yet logged.
        Ensures: the record is the last item of all() at the time it is added.
        Raises: TypeError if record is not a DecisionRecord; ValueError if
            its case_id is already logged.
        """
        if not isinstance(record, DecisionRecord):
            raise TypeError("record must be a DecisionRecord")
        with self._lock:
            assert self._check_rep()
            if any(r.case_id == record.case_id for r in self._records):
                raise ValueError(f"case already logged: {record.case_id}")
            self._records.append(record)
            assert self._check_rep()

    def all(self) -> list:
        """Return a snapshot of the decisions; changing it has no effect."""
        with self._lock:
            assert self._check_rep()
            return list(self._records)


class CaseWorker(threading.Thread):
    """A thread that takes cases from a queue until it receives None.

    Thread safety argument:
        inbox is a queue.Queue and log is a DecisionLog, both thread-safe.
        rules and cases are immutable. Each case gets its own AgentTeam and
        failures belongs to this thread until it is joined. The llm given
        must itself be thread-safe.
    """

    def __init__(self, inbox, rules, llm, log, dataset="medqa",
                 model="gpt-4o-mini"):
        """Create a worker that is not yet started.

        Requires: inbox yields MedicalCase objects, then None; rules come from
            parse_program; llm is a thread-safe LLMClient; log is a DecisionLog.
        """
        super().__init__()
        self._inbox = inbox
        self._rules = tuple(rules)                   # defensive copy
        self._llm = llm
        self._log = log
        self._dataset = dataset
        self._model = model
        self.failures = []                           # (case_id, reason)

    def run(self):
        """Handle cases in turn. A failed case is noted and does not stop
        the worker."""
        while True:
            case = self._inbox.get()
            if case is None:
                return
            try:
                self._handle(case)
            except Exception as problem:             # keep the worker alive
                self.failures.append((case.case_id, str(problem)))

    def _handle(self, case):
        label = parse_difficulty(self._llm.ask(
            "Reply with basic, intermediate or advanced.\n" + case.question))
        plan, _ = evaluate(self._rules, {
            "difficulty": "adaptive", "llm_label": label,
            "dataset": self._dataset, "model": self._model,
            "everyone_silent": False})
        if plan.error:
            raise ValueError(plan.error)
        experts = plan.agents or plan.teams * plan.team_size
        roles = [MODERATOR] + [f"expert {i}" for i in range(1, experts + 1)]
        team = AgentTeam(self._llm, roles)
        self._log.add(team.route(case, level=plan.level))


def run_cases(cases, rules, llm, workers=4, **settings):
    """Process cases concurrently and return (log, failures).

    Requires: workers >= 1; other arguments as for CaseWorker.
    Ensures: every case is either in the log or in failures, and all threads
        have finished.
    Raises: ValueError if workers is less than 1.
    """
    if workers < 1:
        raise ValueError("need at least one worker")
    inbox, log = queue.Queue(), DecisionLog()
    threads = [CaseWorker(inbox, rules, llm, log, **settings)
               for _ in range(workers)]
    for thread in threads:
        thread.start()
    for case in cases:
        inbox.put(case)
    for _ in threads:
        inbox.put(None)                              # one stop signal each
    for thread in threads:
        thread.join()
    failures = [item for thread in threads for item in thread.failures]
    return log, failures