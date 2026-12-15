# Project log

Agentic AI CEP, Smart Health and Telemedicine, built on MDAgents.
Repo: https://github.com/khaliquemahnoor7-ui/MDAgents

Last updated: 13 Dec 2026

## Progress

| Date | Work | PR / branch | State |
|---|---|---|---|
| 7 Dec | Project skeleton: src, tests, grammar, docs | #1 | Merged |
| 7 Dec | File encoding fix, pytest and antlr added to requirements | #2 | Merged |
| 7 Dec | Domain description | #3 | Merged |
| 8 Dec | Immutable `MedicalCase` and `DecisionRecord`, tests written first | feature/medicalcase, feature/decisionrecord | Merged |
| 10 Dec | UML class diagram | #6 | Merged |
| 10 Dec | `TeamNode`, recursive `find_route` and `team_depth` | #7 | Merged |
| 13 Dec | Three baseline bugs fixed and logged | #8 | Merged |
| 13 Dec | Whitebox tests, Phase 1 concept mapping, requirements update | #9 | Merged |
| 13 Dec | `TeamNode` added to UML | bugfix/phase1-leftovers | Pushed, not merged |
| 13 Dec | `LLMClient` and `FakeLLMClient`, pytest pin corrected | feature/llm-client | Pushed, not merged |
| 13 Dec | `AgentTeam` ADT with AF, RI, `checkRep()` and rep exposure tests | feature/agent-team | Pushed, not merged |
| 13 Dec | MDL grammar, 12 rules and generated ANTLR parser (reuses SE314 Assignment 2 design) | feature/policy-grammar | Pushed, not merged |
| 13 Dec | AST builder with syntax error recovery | feature/ast | In progress |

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
- [ ] Worker threads
- [ ] Thread-safe `DecisionLog`
- [ ] DSL execution engine
- [ ] Final documentation and demo

## Next
1. Commit and push `feature/ast`.
2. Get reviews and merge in order: phase1-leftovers, llm-client, agent-team, policy-grammar, ast.
3. Phase 3: DSL execution engine, thread-safe `DecisionLog`, worker threads.

## Open items
- Get teammate review comments on PRs merged without one.
- Add `LLMClient`, `AgentTeam`, the grammar and the AST to `docs/concept_mapping.md`.
- Update the policy rule examples in `docs/domain.md` to MDL syntax.
- `AgentTeam` treats `advanced` like `intermediate`; nested teams using `TeamNode` are not built yet.
- There is no real `LLMClient` yet, only the fake; the demo will need one.
- Confirm with the instructor that Python docstrings are accepted in place of Javadoc.
- Confirm with the instructor that the Assignment 2 language can be reused in the CEP.
