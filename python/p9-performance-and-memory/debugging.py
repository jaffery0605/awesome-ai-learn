"""Section C — Debugging (20 marks). Diagnosis 2 + repair 3 each.
Run one demonstration after fixing it; preserve the intended semantics.
"""
from functools import lru_cache
import tracemalloc


# Exercise 1 — Faster index, wrong duplicate behaviour.
# Contract: retain the first record for each code.
# Diagnosis:
# TODO: fix index construction.
def make_index(rows):
    return dict(rows)


def demo_index():
    print(make_index([("A", 1), ("B", 2), ("A", 3)]))  # A must be 1.


# Exercise 2 — Cache returns stale data after version changes.
# Contract: each lookup depends on version as well as query.
# Diagnosis:
# TODO: include the version in the key and bound the cache size.
current_version = "v1"


@lru_cache(maxsize=None)
def answer(query):
    return f"{current_version}:{query}"


def demo_stale_cache():
    global current_version
    current_version = "v1"
    print(answer("vpn"))
    current_version = "v2"
    print(answer("vpn"))  # Must use v2.


# Exercise 3 — Memory tracing left enabled after error.
# Contract: independent trace must end even if the calculation raises.
# Diagnosis:
# TODO: protect tracing cleanup and do not disrupt an existing trace.
def measure(callback):
    tracemalloc.start()
    callback()
    _, peak = tracemalloc.get_traced_memory()
    tracemalloc.stop()
    return peak


def demo_cleanup():
    def fail():
        raise ValueError("planned")

    try:
        measure(fail)
    except ValueError:
        print("failure propagated")
    print("tracing:", tracemalloc.is_tracing())  # Must be False in a fresh process.


# Exercise 4 — Unnecessary collection of an iterator.
# Contract: compute the sum of squares in one pass without a full list.
# Diagnosis:
# TODO: remove unnecessary materialization while retaining correctness.
def total_squares(values):
    squares = [n * n for n in values]
    return sum(squares)


def demo_stream():
    print(total_squares(iter(range(5))))  # Expected 30.


if __name__ == "__main__":
    # demo_index()
    # demo_stale_cache()
    # demo_cleanup()
    # demo_stream()
    pass
