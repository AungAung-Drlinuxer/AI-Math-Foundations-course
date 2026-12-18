#!/usr/bin/env python3
"""Module 04 lab — functions, arguments, scope, lambda, map/filter.

Run with ``python3 modules/04_functions/lab.py``. Standard library only,
deterministic, exits 0 only when all six exercises produce the expected values.
"""

from __future__ import annotations

_PASSWORD_RULES = (
    ("length", lambda text: len(text) >= 8),
    ("digit", lambda text: any(char.isdigit() for char in text)),
    ("lower", lambda text: any(char.islower() for char in text)),
    ("upper", lambda text: any(char.isupper() for char in text)),
)


def exercise_1(principal, rate=0.05, years=1):
    """Return the compounded amount, rounded to two decimal places."""
    return round(principal * (1 + rate) ** years, 2)


def exercise_2(*values):
    """Summarise any number of values into count, total and mean."""
    count = len(values)
    total = sum(values)
    mean = round(total / count, 2) if count else 0.0
    return {"count": count, "total": total, "mean": mean}


def exercise_3(**fields):
    """Render keyword arguments as a sorted 'key=value' line."""
    return ", ".join(f"{key}={value}" for key, value in sorted(fields.items()))


def exercise_4(words):
    """Sort words by length, then case-insensitively."""
    return sorted(words, key=lambda word: (len(word), word.lower()))


def exercise_5(values):
    """Square each value and keep the results above nine."""
    squares = map(lambda value: value * value, values)
    return list(filter(lambda square: square > 9, squares))


def exercise_6(password):
    """Check a password against the four rules and report what is missing."""
    missing = [name for name, rule in _PASSWORD_RULES if not rule(password)]
    return {"ok": not missing, "missing": missing}


def _check(label, got, want):
    if got != want:
        raise AssertionError(f"{label}: expected {want!r}, got {got!r}")
    print(f"[PASS] {label}")


def main():
    _check("EX_1 default arguments", exercise_1(1000), 1050.0)
    _check("EX_1 keyword argument", exercise_1(1000, years=2), 1102.5)
    _check("EX_1 positional override", exercise_1(1000, 0.1, 2), 1210.0)
    _check("EX_1 zero years", exercise_1(500, 0.1, 0), 500.0)

    _check("EX_2 varargs summary", exercise_2(4, 8, 6),
           {"count": 3, "total": 18, "mean": 6.0})
    _check("EX_2 no arguments", exercise_2(),
           {"count": 0, "total": 0, "mean": 0.0})
    _check("EX_2 single value", exercise_2(7),
           {"count": 1, "total": 7, "mean": 7.0})
    _check("EX_2 rounding", exercise_2(1, 2), 
           {"count": 2, "total": 3, "mean": 1.5})

    _check("EX_3 kwargs line", exercise_3(name="Aung", role="dev"),
           "name=Aung, role=dev")
    _check("EX_3 sorted keys", exercise_3(z=1, a=2), "a=2, z=1")
    _check("EX_3 no fields", exercise_3(), "")

    words = ["Berry", "fig", "Apple", "kiwi"]
    original = list(words)
    _check("EX_4 length then case", exercise_4(words),
           ["fig", "kiwi", "Apple", "Berry"])
    _check("EX_4 input untouched", words, original)
    _check("EX_4 empty list", exercise_4([]), [])

    _check("EX_5 map plus filter", exercise_5([1, 2, 3, 4, 5]), [16, 25])
    _check("EX_5 nothing above nine", exercise_5([1, 2]), [])
    _check("EX_5 empty values", exercise_5([]), [])

    _check("EX_6 strong password", exercise_6("Str0ngPwd"),
           {"ok": True, "missing": []})
    _check("EX_6 weak password", exercise_6("weak"),
           {"ok": False, "missing": ["length", "digit", "upper"]})
    _check("EX_6 missing lower", exercise_6("ALLDIGITS1"),
           {"ok": False, "missing": ["lower"]})

    print(f"[PASS] All 6/6 exercises passed successfully.")


if __name__ == "__main__":
    main()
