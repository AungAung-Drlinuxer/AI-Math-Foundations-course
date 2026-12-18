#!/usr/bin/env python3
"""Module 01 lab -- python basics: conversion, datatypes, operators.

Every exercise is a plain function so it can be imported and tested.
Run as a script to self-check all six exercises:
    python3 modules/01_python_basics/lab.py

Standard library only. No randomness, no clock, no network, no temp paths.
"""

from __future__ import annotations

import ast
import operator

_KM_TO_MILE = 0.621371
_KG_TO_POUND = 2.20462
_LITRE_TO_GALLON = 0.264172


def exercise_1(celsius: float) -> float:
    """EX_1 -- Celsius to Fahrenheit, rounded to two decimals."""
    if celsius < -273.15:
        raise ValueError("celsius below absolute zero")
    return round(celsius * 9 / 5 + 32, 2)


def exercise_2(value: float, unit: str) -> float:
    """EX_2 -- unit conversion for km, kg and l."""
    factors = {
        "km": _KM_TO_MILE,
        "kg": _KG_TO_POUND,
        "l": _LITRE_TO_GALLON,
    }
    key = unit.lower()
    if key not in factors:
        raise ValueError(f"unsupported unit: {unit!r}")
    return round(value * factors[key], 4)


def exercise_3(a, b) -> str:
    """EX_3 -- datatype name of the sum of two values."""
    return type(a + b).__name__


_BINARY = {
    ast.Add: operator.add,
    ast.Sub: operator.sub,
    ast.Mult: operator.mul,
    ast.Div: operator.truediv,
    ast.FloorDiv: operator.floordiv,
    ast.Mod: operator.mod,
    ast.Pow: operator.pow,
}

_UNARY = {
    ast.UAdd: operator.pos,
    ast.USub: operator.neg,
}


def exercise_4(expression: str):
    """EX_4 -- evaluate an arithmetic expression with ast, never eval()."""
    tree = ast.parse(expression, mode="eval")

    def walk(node):
        if isinstance(node, ast.Expression):
            return walk(node.body)
        if isinstance(node, ast.Constant):
            value = node.value
            if isinstance(value, bool) or not isinstance(value, (int, float)):
                raise ValueError(f"unsupported literal: {value!r}")
            return value
        if isinstance(node, ast.BinOp):
            handler = _BINARY.get(type(node.op))
            if handler is None:
                raise ValueError(f"unsupported operator: {type(node.op).__name__}")
            right = walk(node.right)
            if isinstance(node.op, (ast.Div, ast.FloorDiv, ast.Mod)) and right == 0:
                raise ZeroDivisionError("division by zero")
            return handler(walk(node.left), right)
        if isinstance(node, ast.UnaryOp):
            handler = _UNARY.get(type(node.op))
            if handler is None:
                raise ValueError(f"unsupported unary operator: {type(node.op).__name__}")
            return handler(walk(node.operand))
        raise ValueError(f"unsupported node: {type(node).__name__}")

    return walk(tree)


def exercise_5(text: str) -> tuple:
    """EX_5 -- first character, last character and the reversed text."""
    if not isinstance(text, str):
        raise TypeError("text must be a str")
    if not text:
        raise ValueError("text must not be empty")
    return (text[0], text[-1], text[::-1])


def exercise_6(total_seconds: int) -> str:
    """EX_6 -- seconds to HH:MM:SS with // and %."""
    if total_seconds < 0:
        raise ValueError("total_seconds must not be negative")
    hours, remainder = divmod(total_seconds, 3600)
    minutes, seconds = divmod(remainder, 60)
    return f"{hours:02d}:{minutes:02d}:{seconds:02d}"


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
        except Exception as exc:  # wrong exception type
            raise AssertionError(
                f"EX_{ex_number} {args}: raised {type(exc).__name__}, expected {error.__name__}"
            ) from exc
        raise AssertionError(f"EX_{ex_number} {args}: expected {error.__name__}, nothing raised")
    print(f"[PASS] EX_{ex_number} -- {label}")


_check(1, "celsius_to_fahrenheit",
       [((0,), 32.0), ((100,), 212.0), ((36.6,), 97.88), ((-40,), -40.0)],
       [((-300,), ValueError)])

_check(2, "unit_converter",
       [((10, "km"), 6.2137), ((2.5, "KG"), 5.5115), ((1, "l"), 0.2642)],
       [((1, "mile"), ValueError)])

_check(3, "datatype_of_sum",
       [((3, 4), "int"), ((3, 4.5), "float"), ((1.5, 2j), "complex"),
        ((True, 1), "int")])

_check(4, "expression_evaluator",
       [(("2 + 3 * 4",), 14), ((("(2 + 3) * 4",)), 20), (("2 ** 10",), 1024),
        (("21 // 5",), 4), (("21 % 5",), 1), (("-2 ** 2",), -4), (("7 / 2",), 3.5)],
       [(("1 / 0",), ZeroDivisionError), (("__import__('os')",), ValueError)])

_check(5, "string_extremes",
       [(("Python",), ("P", "n", "nohtyP")), (("a",), ("a", "a", "a"))],
       [((5,), TypeError), (("",), ValueError)])

_check(6, "seconds_to_clock",
       [((0,), "00:00:00"), ((3661,), "01:01:01"), ((90000,), "25:00:00"),
        ((59,), "00:00:59")],
       [((-1,), ValueError)])

print(f"[PASS] All 6/6 exercises passed successfully.")
