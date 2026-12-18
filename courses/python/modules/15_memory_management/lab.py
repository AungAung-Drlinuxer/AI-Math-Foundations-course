"""Module 15 lab — memory management.

Run:  python3 modules/15_memory_management/lab.py
Only the standard library is used; every check is deterministic and the
program prints nothing that varies between builds or runs.
"""

import gc
import sys
import tracemalloc


class Tracked:
    """An object that records its own destruction order."""

    destroyed = []

    def __init__(self, name):
        self.name = name
        self.partner: "Tracked | None" = None

    def __del__(self):
        Tracked.destroyed.append(self.name)


def exercise_1():
    """EX_1 — a new alias raises the reference count, del lowers it again."""
    payload = [10, 20, 30]
    baseline = sys.getrefcount(payload)

    alias = payload
    assert sys.getrefcount(payload) == baseline + 1
    assert sys.getrefcount(alias) == baseline + 1

    del alias
    assert sys.getrefcount(payload) == baseline

    print("[PASS] EX_1 reference count follows alias creation and del")


def exercise_2():
    """EX_2 — the object is destroyed the moment the last reference goes."""
    Tracked.destroyed.clear()

    item = Tracked("solo")
    assert Tracked.destroyed == []

    del item
    assert Tracked.destroyed == ["solo"]

    print("[PASS] EX_2 last reference removed -> destructor ran immediately")


def exercise_3():
    """EX_3 — a two-object cycle survives refcounting and needs gc.collect."""
    gc.collect()
    Tracked.destroyed.clear()

    left = Tracked("cycle-a")
    right = Tracked("cycle-b")
    left.partner = right
    right.partner = left

    del left
    del right
    assert Tracked.destroyed == [], "refcounting alone must not free a cycle"

    collected = gc.collect()
    assert collected >= 2
    assert sorted(Tracked.destroyed) == ["cycle-a", "cycle-b"]

    print("[PASS] EX_3 cycle survived refcounting and was freed by gc.collect")


def exercise_4():
    """EX_4 — gc can be disabled, re-enabled, and reports generational stats."""
    gc.collect()
    assert gc.isenabled() is True

    gc.disable()
    assert gc.isenabled() is False
    gc.enable()
    assert gc.isenabled() is True

    stats = gc.get_stats()
    assert isinstance(stats, list) and len(stats) == 3
    for generation in stats:
        assert {"collections", "collected", "uncollectable"} <= set(generation)

    assert isinstance(gc.garbage, list)

    print("[PASS] EX_4 gc enable/disable and generational stats observed")


def append_unsafe(value, bucket=[]):
    """Mutable default argument — the same list is reused on every call."""
    bucket.append(value)
    return bucket


def append_safe(value, bucket=None):
    """None as default, a fresh list per call."""
    if bucket is None:
        bucket = []
    bucket.append(value)
    return bucket


def exercise_5():
    """EX_5 — a mutable default leaks state between calls; None avoids it."""
    first = append_unsafe(1)
    second = append_unsafe(2)
    assert first is second
    assert second == [1, 2]
    defaults = append_unsafe.__defaults__
    assert defaults is not None and defaults[0] is second

    assert append_safe(1) == [1]
    assert append_safe(2) == [2]

    print("[PASS] EX_5 mutable default accumulated state, None default did not")


def exercise_6():
    """EX_6 — tracemalloc shows allocated memory grow with the data size."""
    tracemalloc.start()
    try:
        small = [i for i in range(100)]
        after_small, _ = tracemalloc.get_traced_memory()
        assert after_small > 0

        del small
        big = [str(i) for i in range(20000)]
        after_big, peak = tracemalloc.get_traced_memory()
        assert after_big > peak // 2
        assert after_big > after_small
        assert len(big) == 20000
    finally:
        tracemalloc.stop()

    print("[PASS] EX_6 tracemalloc tracked growth from small to large allocation")


def main():
    exercise_1()
    exercise_2()
    exercise_3()
    exercise_4()
    exercise_5()
    exercise_6()
    print("[PASS] All 6/6 exercises passed successfully.")


if __name__ == "__main__":
    main()
