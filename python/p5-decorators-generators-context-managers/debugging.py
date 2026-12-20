"""Section C — Debugging (20 marks).

Four independent exercises. Identify the cause (2 marks) and fix it
(3 marks) for each exercise. Keep your diagnosis next to the fix.
Run one demonstration at a time.
"""

from contextlib import contextmanager
from functools import wraps


# Exercise 1 — Generator consumed twice (5 marks)
# Contract: return both the count and sum of the input using one pass.
# Bug: the total is zero for nonempty generator input.
# Your diagnosis:
# TODO: repair without materializing the whole input.
def summarize(values):
    count = sum(1 for _ in values)
    total = sum(values)
    return count, total


def demo_summary():
    print(summarize(n for n in range(1, 5)))  # expected: (4, 10)


# Exercise 2 — Decorator loses the result (5 marks)
# Contract: preserve metadata, keyword arguments and the return value.
# Your diagnosis:
# TODO: fix the wrapper.
def announce(func):
    @wraps(func)
    def wrapper(*args):
        print("calling")
        func(*args)
    return wrapper


@announce
def calculate(a, b=2):
    return a * b


def demo_decorator():
    print(calculate(3))      # expected result: 6
    print(calculate(3, b=4)) # expected result: 12


# Exercise 3 — Generator reuses a mutable output (5 marks)
# Contract: each yielded list must be independent.
# Your diagnosis:
# TODO: fix the generator without removing yield.
def build_samples():
    values = []
    for n in range(3):
        values.append(n)
        yield values


def demo_samples():
    snapshots = list(build_samples())
    print(snapshots)  # expected: [[0], [0, 1], [0, 1, 2]]


# Exercise 4 — Cleanup skipped when a block raises (5 marks)
# Contract: release the resource even after failure; do not swallow the error.
# Your diagnosis:
# TODO: repair cleanup.
@contextmanager
def work_scope(events):
    events.append("acquire")
    yield events
    events.append("release")


def demo_scope():
    events = []
    try:
        with work_scope(events):
            raise ValueError("planned failure")
    except ValueError:
        print("error propagated")
    print(events)  # expected: ["acquire", "release"]


if __name__ == "__main__":
    # Uncomment each demonstration individually after fixing it.
    # demo_summary()
    # demo_decorator()
    # demo_samples()
    # demo_scope()
    pass
