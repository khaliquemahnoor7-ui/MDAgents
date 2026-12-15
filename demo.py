"""Demo: a live stream of medical cases processed by concurrent workers.

Run:  python demo.py
"""
import sys
import time
from collections import Counter
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent / "src"))

from mdcep.dsl import parse_program          # noqa: E402
from mdcep.llm import LLMClient               # noqa: E402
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


if __name__ == "__main__":
    print("Processing 40 streamed cases with the MDL rules:\n")
    one = run(workers=1)
    four = run(workers=4)
    print(f"\nSpeed-up with 4 workers: {one / four:.1f}x")