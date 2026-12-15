"""Tests for the simulated live case stream."""
import time
from pathlib import Path

import pytest

from mdcep.dsl import parse_program
from mdcep.llm import LLMClient
from mdcep.models import MedicalCase
from mdcep.stream import case_stream
from mdcep.workers import run_cases

RULES = parse_program(
    (Path(__file__).parent.parent / "policies" / "rules.mdl")
    .read_text(encoding="utf-8")).rules


class StubLLM(LLMClient):
    """Stateless, so it is safe to share between threads."""

    def ask(self, prompt):
        if prompt.startswith("Reply with"):
            return prompt.split()[-1]
        return "A"


@pytest.mark.parametrize("count", [0, 1, 25])
def test_stream_yields_count_cases_in_order(count):
    cases = list(case_stream(count))
    assert [c.case_id for c in cases] == [f"c{i}" for i in range(count)]
    assert all(isinstance(c, MedicalCase) for c in cases)


def test_same_seed_gives_same_stream():
    assert list(case_stream(10, seed=7)) == list(case_stream(10, seed=7))


@pytest.mark.parametrize("count, interval", [(-1, 0), (1, -0.1)])
def test_bad_arguments_rejected_when_called(count, interval):
    with pytest.raises(ValueError):
        case_stream(count, interval)          # not only when iterated


def test_stream_is_paced():
    start = time.perf_counter()
    list(case_stream(5, interval=0.02))
    assert time.perf_counter() - start >= 0.08   # 4 pauses of 0.02


def test_workers_process_a_live_stream():
    log, failures = run_cases(case_stream(30, interval=0.001, seed=1),
                              RULES, StubLLM(), workers=4)
    assert failures == []
    assert len(log.all()) == 30