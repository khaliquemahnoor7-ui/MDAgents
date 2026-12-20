# MDCEP: Agentic AI for Medical Decision-Making

Software Construction semester project (CEP), NUST SEECS.
Fatima Zunaira and Mahnoor Khalique.

MDCEP routes a medical question to a team of simulated doctors whose size
depends on how hard the question is. It extends the open-source
[MDAgents](https://arxiv.org/abs/2404.15155) project (MIT Media Lab,
NeurIPS 2024). Our domain is Smart Health and Telemedicine. The model's
answers are not medical advice.

## What we added to the original

- An immutable domain model and a recursive routing algorithm
- An `AgentTeam` abstract data type with a documented abstraction function
  and representation invariant
- MDL, a small policy language with an ANTLR grammar, an AST and syntax
  error recovery
- An execution engine that applies MDL rules to a case
- Concurrent case workers that share a lock-protected decision log
- A simulated live stream of cases
- A real LLM client for any OpenAI-compatible API

The original MDAgents code (`main.py`, `utils.py`) is still in the
repository. The original README is in `docs/original_README.md`.

## Setup

Requires Python 3.10 or newer.

```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

## Run the tests

```powershell
python -m pytest -q
```

The tests run offline. They use a fake LLM client and a local fake server,
so no API key is needed.

## Run the demo

```powershell
python demo.py
```

This streams 40 cases through the MDL rules, first with 1 worker and then
with 4. Both runs log the same decisions with zero failures, and 4 workers
are about 3.7 times faster. The demo uses a stub model that sleeps on each
call, so no key is needed.

### Demo with a real model

The real client calls any OpenAI-compatible API. The defaults point to Groq.
Set your key in the terminal. Do not put it in a file in the project.

```powershell
$env:LLM_API_KEY = "your_key_here"
python demo.py --real
```

Optional settings: `LLM_BASE_URL` (default `https://api.groq.com/openai/v1`)
and `LLM_MODEL` (default `openai/gpt-oss-20b`).

## Project layout

| Path | Contents |
|---|---|
| `src/mdcep/models.py`, `team.py` | Immutable records, recursive team routing |
| `src/mdcep/agent_team.py` | `AgentTeam` abstract data type |
| `src/mdcep/llm.py`, `openai_client.py` | `LLMClient`, the fake client, the real client |
| `src/mdcep/dsl.py`, `engine.py` | MDL parser and AST, rule execution engine |
| `src/mdcep/workers.py`, `stream.py` | Concurrent workers, thread-safe `DecisionLog`, case stream |
| `grammar/MDL.g4` | ANTLR grammar for MDL |
| `policies/rules.mdl` | The 12 routing rules |
| `tests/` | Test suite (213 tests) |
| `docs/` | UML, bug log, concept mapping, domain, thread safety |

## Documentation

- `docs/uml.md`: class diagram
- `docs/bug_log.md`: three bugs reproduced, located and fixed
- `docs/concept_mapping.md`: course concepts and where each is used
- `docs/thread_safety.md`: the thread safety argument and race evidence
- `docs/domain.md`: the domain and the MDL rules