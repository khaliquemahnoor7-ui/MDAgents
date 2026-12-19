# Thread safety and race conditions

This document supports Phase 3 (concurrency). It states which data is shared
between threads, why each piece is safe, and shows evidence from tests.

## 1. Concurrency model

The system uses both models from the course:

- **Message passing:** the simulated stream (`case_stream`) puts cases on a
  `queue.Queue`. Worker threads take cases from it. A `None` message tells a
  worker to stop, and `run_cases` sends one per worker.
- **Shared memory:** every worker adds its decision to one shared
  `DecisionLog`.

Each `CaseWorker` thread takes a case, asks the LLM for a difficulty, runs the
MDL rules through the engine to get a `Plan`, builds its own `AgentTeam`, and
logs the resulting `DecisionRecord`.

## 2. Inventory of shared state

| Object | Shared between | Mutable? | How it is made safe |
|---|---|---|---|
| `inbox` (`queue.Queue`) | stream producer and all workers | yes | `queue.Queue` is thread-safe |
| `DecisionLog._records` | all workers | yes | every access holds `_lock` |
| `FakeLLMClient._prompts` | all workers (if a shared fake is used) | yes | every access holds `_lock` |
| `MedicalCase`, `DecisionRecord`, `Plan` | producer, workers, log | no | frozen dataclasses, defensive copies |
| `rules` | all workers | no | each worker stores `tuple(rules)`; rules are immutable AST nodes |
| `AgentTeam` | none | yes | one is created per case inside `_handle`, never shared |
| `CaseWorker.failures` | one worker, then `run_cases` | yes | written only by its own thread; read only after `join()` |
| `OpenAICompatibleClient._next_slot` | all workers (when the real client is used) | yes | every access holds `_lock` |

Everything else is local to a thread's stack.

## 3. The race we guard against

`DecisionLog.add` must keep the representation invariant: *case_id values are
distinct*. It does this in two steps: check that the id is new, then append.

Those two steps are a check-then-act sequence. Without a lock, two threads can
both pass the check before either appends, and the same case is logged twice.
Python's GIL does not prevent this: it makes single bytecode operations
atomic, but a thread can be switched out between the check and the append.

## 4. The fix and why it is correct

`add` performs the check, the append and both `checkRep` calls inside one
`with self._lock:` block.

- **Mutual exclusion:** only one thread is inside the block at a time, so no
  thread can run between another thread's check and append.
- **Invariant:** each thread enters with the invariant true and leaves with it
  true, so it holds whenever the lock is free.
- **No deadlock:** each object has exactly one lock, and no code holds a lock
  while acquiring another. `CaseWorker._handle` also calls the LLM and builds
  the team *before* calling `log.add`, so no lock is held during a slow call.
- **No leaks of the rep:** `all()` returns a copy made under the lock, and
  records are immutable.

## 5. Evidence

| Evidence | Where | What it shows |
|---|---|---|
| Race reproduced without the lock | `tests/test_race.py::test_without_a_lock_the_same_case_is_logged_twice` | 8 threads logging the same case: more than one succeeds, so the invariant breaks |
| Lock removes the race | `tests/test_race.py::test_with_the_lock_the_case_is_logged_once` | the same scenario on `DecisionLog`: exactly one succeeds |
| 20 threads, one winner | `tests/test_workers.py::test_only_one_thread_can_log_a_case` | 1 logged, 19 rejected |
| Same results at any worker count | `tests/test_workers.py::test_every_case_is_logged_once` | 1 and 4 workers, 0, 1 and 60 cases: every case logged once |
| End to end with a live stream | `demo.py` | 40 streamed cases, 1 and 4 workers: both log 40 decisions, 0 failures, identical level counts. In one run on the author's machine: 5.03 s with 1 worker, 1.36 s with 4 (3.7x) |

## 6. Assumptions and limitations

- The `LLMClient` given to workers must be thread-safe (stated in the
  `CaseWorker` contract). `FakeLLMClient` is, because it uses a lock. The
  throughput demo uses a stateless stub. The real client in
  `openai_client.py` is shared by all workers. It is safe because every field
  except one is set in the constructor and never changed, and each call builds
  its own request. The one field that changes, `_next_slot`, is read and
  updated only while holding `_lock`. The lock is released before the
  sleep and the network call, so a slow call does not block other threads.
  Real API calls can fail or be rate limited; the client retries, and if the
  call still fails the worker records that case in `failures` and carries on.
- Decisions enter the log in the order they finish, which varies between
  runs. Tests therefore compare sorted ids and counts, not positions.
- The inbox queue is unbounded, so there is no back-pressure if the stream is
  faster than the workers.
- Only `level`, `agents`, `teams` and `team_size` of the `Plan` are used when
  building a team; other `Plan` fields are not used yet.