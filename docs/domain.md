# Domain: Smart Health and Telemedicine

## System
An agentic AI system built on MDAgents (MIT Media Lab, NeurIPS 2024) that
answers medical questions by adapting how many AI agents it uses to the
difficulty of each case.

## Domain fit
Emergency triage routing: easy cases go to one agent, harder cases go to a
team of experts, the hardest go to multidisciplinary teams.


## Input (telemetry)
Medical cases: a question, answer options, and an optional image path.
Cases arrive as a simulated live stream (`case_stream` in `src/mdcep/stream.py`),
one at a time, as a real feed would deliver them.

## Policy rules (DSL)
Users write rules in MDL (`grammar/MDL.g4`). The rules in use are in
`policies/rules.mdl`. A rule has a name, a condition after `when`, and one or
more actions after `then`. Rules run top to bottom, and a later rule can read
what an earlier rule set. For example:

    rule adaptive_advanced:
      when difficulty == "adaptive" and llm_label == "advanced"
      then set_level "advanced";

    rule advanced_setup:
      when level == "advanced"
      then set teams 3, set team_size 3, set shots 0, set temperature 0.0,
           decide "team_reports";

    rule unsupported_model:
      when model not in ["gpt-3.5", "gpt-4", "gpt-4o", "gpt-4o-mini", "gemini-pro"]
      then reject "Unsupported model";

The engine (`src/mdcep/engine.py`) applies the rules to one run setting and
returns an immutable `Plan`. If no rule chooses a level, the plan carries an
error instead.

## Invariants
- A case always has a non-empty question and at least two options.
- A team always has at least one member and exactly one moderator.
- Every decision is logged and never changed after it is created.

## Concurrency
The stream puts cases on a shared queue. Several `CaseWorker` threads take
cases from it. For each case a worker asks the LLM for a difficulty label,
evaluates the policy rules to get a `Plan`, builds its own agent team, and
adds the decision to a shared, lock-protected `DecisionLog`. The argument for
why this is safe, and the evidence, are in `docs/thread_safety.md`.

## Course concept mapping
See docs/concept_mapping.md.