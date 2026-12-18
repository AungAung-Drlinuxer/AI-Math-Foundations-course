"""Module 16 lab — multithreading and multiprocessing.

Run:  python3 modules/16_concurrency/lab.py
Only the standard library is used. Wall-clock durations are compared but
never printed, so stdout is identical on every machine and every run.
"""

import multiprocessing as mp
import os
import threading
import time
from concurrent.futures import ThreadPoolExecutor

DELAY = 0.12
WORKERS = 4


def _wait(delay):
    """An I/O-like task: the thread or process only sleeps."""
    time.sleep(delay)
    return 1


def _boom():
    raise ValueError("worker failed")


def _square(number):
    return number * number


def _identify(item):
    return item, os.getpid()


def exercise_1():
    """EX_1 — I/O-bound waits overlap inside threads."""
    delays = [DELAY] * WORKERS

    start = time.perf_counter()
    sequential = sum(_wait(d) for d in delays)
    middle = time.perf_counter()

    with ThreadPoolExecutor(max_workers=WORKERS) as pool:
        parallel = sum(pool.map(_wait, delays))
    end = time.perf_counter()

    assert sequential == parallel == WORKERS
    faster = (end - middle) < (middle - start) * 0.6
    assert faster is True

    print(f"[PASS] EX_1 thread pool overlapped waiting tasks -> faster={faster}")


def exercise_2():
    """EX_2 — a Lock makes the shared counter total exact."""
    state = {"value": 0}
    lock = threading.Lock()
    per_thread = 20000

    def worker():
        for _ in range(per_thread):
            with lock:
                state["value"] += 1

    threads = [threading.Thread(target=worker) for _ in range(WORKERS)]
    for thread in threads:
        thread.start()
    for thread in threads:
        thread.join()

    assert state["value"] == WORKERS * per_thread

    print(f"[PASS] EX_2 locked counter == {WORKERS * per_thread}")


def exercise_3():
    """EX_3 — executor.map keeps input order and propagates worker errors."""
    with ThreadPoolExecutor(max_workers=3) as pool:
        results = list(pool.map(_square, range(10)))
    assert results == [n * n for n in range(10)]

    with ThreadPoolExecutor(max_workers=2) as pool:
        future = pool.submit(_boom)
        raised = False
        try:
            future.result()
        except ValueError:
            raised = True
    assert raised is True

    print(f"[PASS] EX_3 ordered results kept and error propagated -> raised={raised}")


def exercise_4():
    """EX_4 — multiprocessing.Pool sums squares across worker processes."""
    numbers = list(range(1, 101))
    with mp.Pool(processes=2) as pool:
        squares = pool.map(_square, numbers)

    assert len(squares) == len(numbers)
    assert sum(squares) == sum(n * n for n in numbers)

    print(f"[PASS] EX_4 pool sum of squares == {sum(squares)}")


def exercise_5():
    """EX_5 — pool workers are separate processes with their own pid."""
    with mp.Pool(processes=2) as pool:
        pairs = pool.map(_identify, range(6))

    assert [item for item, _ in pairs] == list(range(6))
    assert all(pid != os.getpid() for _, pid in pairs)

    print("[PASS] EX_5 every pool worker ran outside the parent process")


def exercise_6():
    """EX_6 — process-based waits also overlap, without printing durations."""
    delays = [DELAY] * WORKERS

    start = time.perf_counter()
    sequential = sum(_wait(d) for d in delays)
    middle = time.perf_counter()

    with mp.Pool(processes=WORKERS) as pool:
        parallel = sum(pool.map(_wait, delays))
    end = time.perf_counter()

    assert sequential == parallel == WORKERS
    faster = (end - middle) < (middle - start) * 0.75
    assert faster is True

    print(f"[PASS] EX_6 process pool overlapped waiting tasks -> faster={faster}")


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
