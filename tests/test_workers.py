"""Tests for DecisionLog, CaseWorker and run_cases.

Partitions:
  cases   : none | one | many more than the workers
  workers : 0 (invalid) | 1 (boundary) | several
  outcome : logged | duplicate | rejected by the rules
"""
import threading
from pathlib import Path

import pytest

from mdcep.dsl import parse_program
from mdcep.llm import LLMClient
from mdcep.models import DecisionRecord, MedicalCase
from mdcep.workers import DecisionLog, run_cases

RULES = parse_program(
    (Path(__file__).parent.parent / "policies" / "rules.mdl")
    .read_text(encoding="utf-8")).rules


class StubLLM(LLMClient):
    """Stateless, so it is safe to share between threads."""

    def ask(self, prompt):
        if prompt.startswith("Reply with"):
            return prompt.split()[-1]                # the question's last word
        return "A"


def case(number, level="basic"):
    return MedicalCase(f"c{number}", f"Question {level}",
                       {"A": "yes", "B": "no"})


def record(case_id="c1"):
    return DecisionRecord(case_id, "basic", ["moderator"], "A")


@pytest.mark.parametrize("workers", [1, 4])
@pytest.mark.parametrize("count", [0, 1, 60])
def test_every_case_is_logged_once(workers, count):
    log, failures = run_cases([case(i) for i in range(count)], RULES,
                              StubLLM(), workers=workers)
    assert failures == []
    assert sorted(r.case_id for r in log.all()) == sorted(
        f"c{i}" for i in range(count))


@pytest.mark.parametrize("level, members", [
    ("basic", 1), ("intermediate", 6), ("advanced", 10),
])
def test_the_rules_decide_the_team(level, members):
    log, _ = run_cases([case(1, level)], RULES, StubLLM())
    decision = log.all()[0]
    assert (decision.difficulty, len(decision.members)) == (level, members)


def test_rejected_case_does_not_stop_the_others():
    log, failures = run_cases([case(1), case(2)], RULES, StubLLM(),
                              workers=1, model="llama")
    assert log.all() == []
    assert failures == [("c1", "Unsupported model"),
                        ("c2", "Unsupported model")]


def test_duplicate_case_is_reported():
    log, failures = run_cases([case(1), case(1)], RULES, StubLLM())
    assert len(log.all()) == 1
    assert len(failures) == 1


def test_no_workers_rejected():
    with pytest.raises(ValueError):
        run_cases([], RULES, StubLLM(), workers=0)


def test_only_one_thread_can_log_a_case():
    log, rejected = DecisionLog(), []
    start = threading.Barrier(20)

    def add():
        start.wait()                                 # all threads at once
        try:
            log.add(record())
        except ValueError:
            rejected.append(1)

    threads = [threading.Thread(target=add) for _ in range(20)]
    for thread in threads:
        thread.start()
    for thread in threads:
        thread.join()
    assert len(log.all()) == 1
    assert len(rejected) == 19


def test_changing_the_snapshot_does_not_change_the_log():
    log = DecisionLog()
    log.add(record())
    log.all().clear()
    assert len(log.all()) == 1


def test_wrong_type_rejected():
    with pytest.raises(TypeError):
        DecisionLog().add("record")