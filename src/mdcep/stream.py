"""A simulated live stream of medical cases."""
import random
import time

from mdcep.models import MedicalCase

LEVELS = ("basic", "intermediate", "advanced")


def case_stream(count, interval=0.0, seed=None):
    """Return an iterator that yields cases one at a time, as a live feed would.

    Requires: count >= 0 and interval >= 0 (seconds between cases).
    Ensures: the ids are c0, c1, ... in order; the same seed gives the same
        cases; the iterator pauses for interval seconds between cases.
    Raises: ValueError at the call, not at the first step, if count or
        interval is negative.
    """
    if count < 0:
        raise ValueError("count must not be negative")
    if interval < 0:
        raise ValueError("interval must not be negative")
    return _generate(count, interval, random.Random(seed))


def _generate(count, interval, rng):
    for number in range(count):
        if number > 0:
            time.sleep(interval)
        level = rng.choice(LEVELS)
        yield MedicalCase(f"c{number}", f"Question {level}",
                          {"A": "yes", "B": "no"})