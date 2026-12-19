# Project log

Agentic AI CEP, Smart Health and Telemedicine, built on MDAgents.
Repo: https://github.com/khaliquemahnoor7-ui/MDAgents

Last updated: 19 Dec 2026

## Progress

| Date | Work | PR / branch | State |
|---|---|---|---|
| 7 Dec | Project skeleton, encoding fix, domain description | #1 to #3 | Merged |
| 8 Dec | Immutable `MedicalCase` and `DecisionRecord`, tests first | feature/medicalcase, feature/decisionrecord | Merged |
| 10 Dec | UML class diagram; `TeamNode`, recursive `find_route` and `team_depth` | #6, #7 | Merged |
| 13 Dec | Baseline bugs fixed and logged; whitebox tests; Phase 1 concept mapping | #8, #9 | Merged |
| 13 Dec | `LLMClient`, `AgentTeam` ADT, MDL grammar, AST with error recovery, execution engine, concurrent workers and thread-safe `DecisionLog` | #10 | Merged, reviewed |
| 14 Dec | Race condition test, live case stream, demo, thread safety document, concept mapping, `domain.md` in MDL syntax | #12 | Merged, then reverted by mistake, restored from the branch (restore/phase3-work) |
| 15 Dec | Project log updated | #13 | Merged, reviewed |
| 16 Dec | OpenAI-compatible LLM client (Groq), tests first, real-model demo | #16 (feature/real-llm) | Merged |

## Status

**Phase 1**
- [x] UML diagram (including `TeamNode`)
- [x] Contracts (Python docstrings, approved by the instructor in place of Javadoc)
- [x] Immutability and defensive copying
- [x] Blackbox and whitebox tests
- [x] Recursive routing with termination argument
- [x] Bug fix log (`docs/bug_log.md`)

**Phase 2**
- [x] `LLMClient`, `FakeLLMClient` and a real OpenAI-compatible client
- [x] `AgentTeam` ADT
- [x] MDL grammar, `grammar/MDL.g4`
- [x] AST and syntax error recovery

**Phase 3**
- [x] Worker threads (`CaseWorker`, `run_cases`)
- [x] Thread-safe `DecisionLog`
- [x] DSL execution engine
- [x] Live data stream (`case_stream`)
- [x] Race condition demonstration (`tests/test_race.py`)
- [x] Demo (`demo.py`), with a stub model and a real model
- [x] Thread safety document and concept mapping
- [x] All work merged into `main`

213 tests pass.

## Next
1. Final check from a clean clone of `main`.
2. Prepare the demo and the viva.

## Open items
- The workers use only `level`, `agents`, `teams` and `team_size` from the `Plan`; `rounds`, `turns`, `temperature`, `decide`, `shots` and `stop_discussion` are not used yet.
- `AgentTeam` treats `advanced` like `intermediate`; nested teams using `TeamNode` are not built yet.
- The inbox queue is unbounded, so there is no back-pressure.
- Some PRs (such as the restore of #12) were merged without a peer review comment.