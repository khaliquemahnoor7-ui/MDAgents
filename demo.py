"""Demo: a live stream of medical cases processed by concurrent workers.

Run:  python demo.py           (fake model, fast)
      python demo.py --real    (real model; needs LLM_API_KEY)
"""
import sys
import time
from collections import Counter
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent / "src"))

from mdcep.dsl import parse_program          # noqa: E402
from mdcep.llm import LLMClient               # noqa: E402
from mdcep.models import MedicalCase          # noqa: E402
from mdcep.openai_client import OpenAICompatibleClient  # noqa: E402
from mdcep.stream import case_stream          # noqa: E402
from mdcep.workers import run_cases           # noqa: E402

RULES = parse_program(
    (Path(__file__).parent / "policies" / "rules.mdl")
    .read_text(encoding="utf-8")).rules


class SlowStubLLM(LLMClient):
    """Stateless stand-in for a slow model, so it is safe to share.
    Each call takes `delay` seconds, as a real API call would."""

    def __init__(self, delay):
        self._delay = delay

    def ask(self, prompt):
        time.sleep(self._delay)
        if prompt.startswith("Reply with"):
            return prompt.split()[-1]            # the question's difficulty
        return "A"


def run(workers, count=40):
    started = time.perf_counter()
    log, failures = run_cases(
        case_stream(count, interval=0.005, seed=1),   # live feed
        RULES, SlowStubLLM(delay=0.02), workers=workers)
    elapsed = time.perf_counter() - started
    levels = Counter(r.difficulty for r in log.all())
    print(f"{workers} worker(s): {len(log.all())} decisions logged, "
          f"{len(failures)} failed, {elapsed:.2f}s, levels {dict(levels)}")
    return elapsed


QUESTIONS = [
    ("r1", "A 25-year-old has a sore throat and a mild fever for two days. "
           "What is the most likely cause?",
     {"A": "Viral infection", "B": "Appendicitis", "C": "Stroke"}),
    ("r2", "A 60-year-old has sudden crushing chest pain spreading to the "
           "left arm, with sweating. What is the first test?",
     {"A": "Chest X-ray", "B": "Electrocardiogram (ECG)", "C": "Urine test"}),
    ("r3", "A child has a runny nose and a cough without a fever. "
           "What is the best advice?",
     {"A": "Rest and fluids", "B": "Emergency surgery", "C": "Chemotherapy"}),
]


def run_real():
    """Send a few real medical questions to a real (free) model."""
    try:
        llm = OpenAICompatibleClient.from_env(min_interval=2.0)  # ~30 calls/min
    except RuntimeError as problem:
        sys.exit(f"{problem}\nSee README: free API key setup.")
    cases = [MedicalCase(i, q, o) for i, q, o in QUESTIONS]
    log, failures = run_cases(cases, RULES, llm, workers=2)
    for record in sorted(log.all(), key=lambda r: r.case_id):
        print(f"{record.case_id}: level={record.difficulty}, "
              f"agents={len(record.members)}")
        print(f"   answer: {record.answer.strip()[:300]}")
    for case_id, reason in failures:
        print(f"{case_id}: FAILED ({reason})")


if __name__ == "__main__":
    if "--real" in sys.argv:
        run_real()
        sys.exit(0)
    print("Processing 40 streamed cases with the MDL rules:\n")
    one = run(workers=1)
    four = run(workers=4)
    print(f"\nSpeed-up with 4 workers: {one / four:.1f}x")
