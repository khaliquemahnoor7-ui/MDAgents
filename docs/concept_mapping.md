# Concept mapping

## Phase 1

| Concept | Where | Reasoning |
|---|---|---|
| UML | docs/uml.md | Shows entities and dependencies before building them. |
| Contracts | models.py, team.py | Docstrings state Requires, Ensures and Raises (Python's form of Javadoc). |
| Partition and boundary testing | tests/test_models.py, test_records.py, test_team.py | Inputs are split into classes, with edges such as 1 and 2 options. |
| Whitebox testing | tests/test_whitebox.py | Covers every branch of models.py and team.py. |
| Immutability and defensive copying | MedicalCase, DecisionRecord, TeamNode | Frozen dataclasses, with collections copied to tuples. |
| Recursion | find_route, team_depth | Each call moves to a child of smaller height, so it terminates. |
| Runtime assertions and bug fixing | docs/bug_log.md | Three baseline bugs reproduced, located and fixed. |

## Phase 2

| Concept | Where | Reasoning |
|---|---|---|
| ADT with AF and RI | AgentTeam (agent_team.py), DecisionLog (workers.py) | Each class documents an abstraction function and a representation invariant, and keeps its data private. |
| checkRep | AgentTeam, DecisionLog._check_rep | The invariant is asserted at the start and end of every public method. |
| Rep exposure prevention | tests/test_agent_team.py, tests/test_workers.py | Getters return copies. Tests show that changing a returned value does not change the object. |
| Interface to hide the model | llm.py (LLMClient, FakeLLMClient), openai_client.py | Callers depend on one method, ask(). Tests use the fake, and the demo can use a real model, with no change to the workers. |
| ANTLR grammar | grammar/MDL.g4, src/mdcep/gen | The grammar defines the policy language. The parser is generated from it. |
| AST and syntax error handling | dsl.py, tests/test_dsl.py, tests/test_grammar.py | parse_program builds typed nodes (Rule, And, Or, Not, Compare, and so on). Syntax errors are reported without crashing the program. |

## Phase 3

| Concept | Where | Reasoning |
|---|---|---|
| Message passing | queue.Queue in run_cases, stream.py | The stream puts cases on a queue and workers take them. A None message stops each worker. |
| Shared memory | DecisionLog | All workers write to one log. Every access holds one lock. |
| Thread safety argument | docs/thread_safety.md, class docstrings | Lists the shared state and explains why each part is safe. |
| Race condition proof | tests/test_race.py | Without the lock, several threads log the same case. With the lock, exactly one does. |
| Concurrent workers | workers.py (CaseWorker, run_cases) | Several threads process cases at once. A failed case is recorded and does not stop the worker. |
| Live stream | stream.py (case_stream) | A generator yields cases over time, as a live feed would. |
| DSL execution engine (code as data) | engine.py (evaluate, Plan) | Rules parsed into an AST are evaluated against a run setting and produce an immutable Plan. _holds recurses over the AST. |
| Integration and demo | demo.py | Streams 40 cases through 1 and then 4 workers and shows identical results. |
| Team Git flow | GitHub pull requests | Feature branches, small commits and reviewed pull requests. |