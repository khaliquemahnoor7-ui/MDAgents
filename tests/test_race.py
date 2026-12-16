"""Shows why DecisionLog needs its lock.

The same scenario is run on a log with no lock and on the real DecisionLog:
many threads try to log the same case at the same moment.
"""
import threading
import time

from mdcep.models import DecisionRecord
from mdcep.workers import DecisionLog


def make_record(case_id="c1"):
    return DecisionRecord(case_id, "basic", ["moderator"], "A")


class UnsafeDecisionLog:
    """DecisionLog without a lock. Exists only to demonstrate the race."""

    def __init__(self):
        self._records = []

    def add(self, record):
        if any(r.case_id == record.case_id for r in self._records):  # check
            raise ValueError("duplicate")
        time.sleep(0.001)          # lets other threads pass the check too
        self._records.append(record)                                 # act


def log_from_many_threads(log, threads=8):
    """Make several threads add the same case at once.
    Return how many of them succeeded."""
    start = threading.Barrier(threads)
    added = []

    def attempt():
        start.wait()
        try:
            log.add(make_record())
            added.append(1)
        except ValueError:
            pass

    workers = [threading.Thread(target=attempt) for _ in range(threads)]
    for worker in workers:
        worker.start()
    for worker in workers:
        worker.join()
    return len(added)


def test_without_a_lock_the_same_case_is_logged_twice():
    assert log_from_many_threads(UnsafeDecisionLog()) > 1


def test_with_the_lock_the_case_is_logged_once():
    assert log_from_many_threads(DecisionLog()) == 1