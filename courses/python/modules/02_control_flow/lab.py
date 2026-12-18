#!/usr/bin/env python3
"""Module 02 lab -- control flow: branching, loops, accumulators.

Every exercise is a plain function so it can be imported and tested.
Run as a script to self-check all six exercises:
    python3 modules/02_control_flow/lab.py

Standard library only. No randomness, no clock, no network, no temp paths.
"""

from __future__ import annotations


def exercise_1(score: float) -> str:
    """EX_1 -- grade classifier with an ordered if/elif/else chain."""
    if score >= 90:
        return "A"
    if score >= 80:
        return "B"
    if score >= 70:
        return "C"
    if score >= 60:
        return "D"
    return "F"


def exercise_2(limit: int) -> list:
    """EX_2 -- FizzBuzz from 1 to limit, returned as a list of strings."""
    if limit < 0:
        raise ValueError("limit must not be negative")
    result = []
    for number in range(1, limit + 1):
        if number % 15 == 0:
            result.append("FizzBuzz")
        elif number % 3 == 0:
            result.append("Fizz")
        elif number % 5 == 0:
            result.append("Buzz")
        else:
            result.append(str(number))
    return result


def exercise_3(number: int) -> int:
    """EX_3 -- digit sum with a while loop; the sign is ignored."""
    total = 0
    value = abs(number)
    while value > 0:
        total += value % 10
        value //= 10
    return total


def exercise_4(rows: int) -> list:
    """EX_4 -- right triangle of stars built with a nested loop."""
    if rows < 0:
        raise ValueError("rows must not be negative")
    lines = []
    for row in range(1, rows + 1):
        line = ""
        for _ in range(row):
            line += "*"
        lines.append(line)
    return lines


def exercise_5(limit: int) -> list:
    """EX_5 -- primes below limit, using for/else and break."""
    primes = []
    for candidate in range(2, limit):
        for divisor in range(2, candidate):
            if candidate % divisor == 0:
                break
        else:
            primes.append(candidate)
    return primes


def exercise_6(start: int) -> int:
    """EX_6 -- Collatz steps until the value reaches 1."""
    if start < 1:
        raise ValueError("start must be a positive integer")
    value = start
    steps = 0
    while value != 1:
        value = value // 2 if value % 2 == 0 else 3 * value + 1
        steps += 1
    return steps


def _check(ex_number: int, label: str, cases, raises=None) -> None:
    """Run cases silently, print one PASS line, raise on any mismatch."""
    function = globals()[f"exercise_{ex_number}"]
    for args, expected in cases:
        got = function(*args)
        if got != expected or type(got) is not type(expected):
            raise AssertionError(
                f"EX_{ex_number} {args}: got {got!r} ({type(got).__name__}), "
                f"expected {expected!r} ({type(expected).__name__})"
            )
    for args, error in raises or ():
        try:
            function(*args)
        except error:
            continue
        except Exception as exc:
            raise AssertionError(
                f"EX_{ex_number} {args}: raised {type(exc).__name__}, expected {error.__name__}"
            ) from exc
        raise AssertionError(f"EX_{ex_number} {args}: expected {error.__name__}, nothing raised")
    print(f"[PASS] EX_{ex_number} -- {label}")


_check(1, "grade_classifier",
       [((95,), "A"), ((90,), "A"), ((85,), "B"), ((72,), "C"),
        ((65,), "D"), ((40,), "F")])

_check(2, "fizz_buzz",
       [((15,), ["1", "2", "Fizz", "4", "Buzz", "Fizz", "7", "8", "Fizz",
                 "Buzz", "11", "Fizz", "13", "14", "FizzBuzz"]),
        ((0,), [])],
       [((-3,), ValueError)])

_check(3, "digit_sum",
       [((12345,), 15), ((-987,), 24), ((0,), 0), ((7,), 7)])

_check(4, "star_triangle",
       [((3,), ["*", "**", "***"]), ((1,), ["*"]), ((0,), [])],
       [((-1,), ValueError)])

_check(5, "primes_below",
       [((20,), [2, 3, 5, 7, 11, 13, 17, 19]), ((2,), []), ((3,), [2])])

_check(6, "collatz_steps",
       [((10,), 6), ((1,), 0), ((27,), 111)],
       [((0,), ValueError)])

print(f"[PASS] All 6/6 exercises passed successfully.")
