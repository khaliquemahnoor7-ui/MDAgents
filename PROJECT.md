# Project log

Agentic AI CEP, Smart Health and Telemedicine, built on MDAgents.
Repo: https://github.com/khaliquemahnoor7-ui/MDAgents

Last updated: 15 Dec 2026

## Progress

## Progress

| Date | Work | PR / branch | State |
|---|---|---|---|
| 7 Dec | Project skeleton, encoding fix, domain description | #1 to #3 | Merged |
| 8 Dec | Immutable `MedicalCase` and `DecisionRecord`, tests first | feature/medicalcase, feature/decisionrecord | Merged |
| 10 Dec | UML class diagram; `TeamNode`, recursive `find_route` and `team_depth` | #6, #7 | Merged |
| 13 Dec | Baseline bugs fixed and logged; whitebox tests; Phase 1 concept mapping | #8, #9 | Merged |
| 13 Dec | `LLMClient`, `AgentTeam` ADT, MDL grammar, AST with error recovery, execution engine, concurrent workers and thread-safe `DecisionLog` | #10 | Merged |
| 14 Dec | Race condition demonstration, live case stream, demo, thread safety documentation | feature/race-demo, feature/stream, feature/demo, docs/thread-safety | Merged |
| 14 Dec | Concept mapping for Phases 2 and 3; `domain.md` updated to MDL | #12 | Merged |

## Status

**Phase 1**
- [x] UML diagram (including `TeamNode`)
- [x] Contracts (Python docstrings, approved by the instructor in place of Javadoc)
- [x] Immutability and defensive copying
- [x] Blackbox and whitebox tests
- [x] Recursive routing with termination argument
- [x] Bug fix log (`docs/bug_log.md`)

**Phase 2**
- [x] `LLMClient` and `FakeLLMClient`
- [x] `AgentTeam` ADT
- [x] MDL grammar, `grammar/MDL.g4`
- [x] AST and syntax error recovery

**Phase 3**
- [x] Worker threads (`CaseWorker`, `run_cases`)
- [x] Thread-safe `DecisionLog`
- [x] DSL execution engine
- [x] Live data stream (`case_stream`)
- [x] Race condition demonstration (`tests/test_race.py`)
- [x] Demo (`demo.py`)
- [x] Thread safety document and concept mapping
- [x] All branches merged into main through reviewed PRs


## Next
1. Final check from a clean clone.

## Open items
- Teammate review comments are still needed on PRs merged without one.
- The workers use only `level`, `agents`, `teams` and `team_size` from the `Plan`; `rounds`, `turns`, `temperature`, `decide`, `shots` and `stop_discussion` are not used yet.
- Nested teams using `TeamNode` are not built yet.
- There is no real `LLMClient` yet, only the fake and a stub in the demo.
- The inbox queue is unbounded, so there is no back-pressure.
