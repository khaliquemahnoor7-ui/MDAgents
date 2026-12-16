# Project log

Agentic AI CEP, Smart Health and Telemedicine, built on MDAgents.
Repo: https://github.com/khaliquemahnoor7-ui/MDAgents

Last updated: 15 Dec 2026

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
- [x] UML diagram (`TeamNode` update awaiting merge)
- [x] Contracts (Python docstrings in place of Javadoc)
- [x] Immutability and defensive copying
- [x] Blackbox and whitebox tests
- [x] Recursive routing with termination argument
- [x] Bug fix log (`docs/bug_log.md`)

**Phase 2**
- [x] `LLMClient` and `FakeLLMClient` (awaiting merge)
- [x] `AgentTeam` ADT (awaiting merge)
- [x] MDL grammar, `grammar/MDL.g4` (awaiting merge)
- [ ] AST and syntax error recovery (in progress)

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
- Get teammate review comments on PRs merged without one.
- Add `LLMClient`, `AgentTeam`, the grammar and the AST to `docs/concept_mapping.md`.
- Update the policy rule examples in `docs/domain.md` to MDL syntax.
- `AgentTeam` treats `advanced` like `intermediate`; nested teams using `TeamNode` are not built yet.
- There is no real `LLMClient` yet, only the fake; the demo will need one.
- Confirm with the instructor that Python docstrings are accepted in place of Javadoc.
- Confirm with the instructor that the Assignment 2 language can be reused in the CEP.
