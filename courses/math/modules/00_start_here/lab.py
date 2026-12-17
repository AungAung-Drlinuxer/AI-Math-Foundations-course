#!/usr/bin/env python3
"""Lab 00 — Start Here: the notation and Python every later module assumes."""
import math


def exercise_1():
    def sigma(n):
        total = 0
        for i in range(1, n + 1):
            total += i
        return total

    for n in (10, 100):
        loop_value = sigma(n)
        formula = n * (n + 1) // 2
        assert loop_value == formula
        print(f"Sigma i (i=1..{n}) = {loop_value}  (formula n(n+1)/2 = {formula})")
    print("[OK] exercise_1 — sigma_sum: loop sum equals n(n+1)/2")


def exercise_2():
    def f(x):
        return 2 * x + 1

    table = [(x, f(x)) for x in range(4)]
    print("function table f(x) = 2x + 1:", table)
    slope = (f(3) - f(1)) / (3 - 1)
    intercept = f(0)
    assert abs(slope - 2.0) < 1e-12 and intercept == 1
    print(f"slope = {slope}, y-intercept = {intercept}")
    print("[OK] exercise_2 — function_and_graph: slope and intercept from a table")


def exercise_3():
    assert math.log2(8) == 3.0
    a, b = 6.0, 7.0
    lhs, rhs = math.log(a * b), math.log(a) + math.log(b)
    assert abs(lhs - rhs) < 1e-12
    x = 5.0
    assert abs(math.exp(math.log(x)) - x) < 1e-12
    print(f"log2(8) = {math.log2(8)}, log(6*7) = {lhs:.6f} = log 6 + log 7")
    print(f"exp(log(5)) = {math.exp(math.log(x)):.6f}")
    print("[OK] exercise_3 — log_and_exp: log turns products into sums")


def exercise_4():
    squares = [x * x for x in range(1, 6)]
    manual = []
    for x in range(1, 6):
        manual.append(x * x)
    assert squares == manual == [1, 4, 9, 16, 25]
    total = 0
    for v in squares:
        total += v
    mean = total / len(squares)
    assert mean == sum(squares) / len(squares) == 11.0
    print(f"squares = {squares}, sum = {total}, mean = {mean}")
    print("[OK] exercise_4 — python_lists: comprehension equals the explicit loop")


def main():
    exercise_1()
    exercise_2()
    exercise_3()
    exercise_4()
    print("[PASS] All 4/4 exercises passed successfully.")


if __name__ == "__main__":
    main()
