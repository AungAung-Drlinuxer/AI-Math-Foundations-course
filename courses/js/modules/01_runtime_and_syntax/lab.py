#!/usr/bin/env python3
"""Module 01 lab — runtime and syntax concepts, simulated offline in Python.

Standard library only, no network, deterministic. Run:
    python3 modules/01_runtime_and_syntax/lab.py
"""
from __future__ import annotations

import math


def js_typeof(value) -> str:
    """Simulate JavaScript's typeof operator (with the famous null quirk)."""
    if value is None:
        return "object"  # typeof null === "object" — historical quirk
    if isinstance(value, bool):
        return "boolean"
    if isinstance(value, (int, float)):
        return "number"
    if isinstance(value, str):
        return "string"
    if isinstance(value, dict):
        return "object"
    if isinstance(value, list):
        return "object"
    if callable(value):
        return "function"
    raise TypeError(f"unsupported value: {value!r}")


def exercise_1() -> None:
    """typeof results for the primitive families and the null quirk."""
    cases = [
        ("text", "string"),
        (42, "number"),
        (True, "boolean"),
        (None, "object"),
        ({}, "object"),
        ([], "object"),
        (len, "function"),
    ]
    for value, expected in cases:
        got = js_typeof(value)
        assert got == expected, f"typeof {value!r}: {got} != {expected}"
        print(f"  typeof {value!r} -> {got}")
    assert js_typeof(None) == "object"
    assert js_typeof(True) == "boolean"  # bool checked before int
    print("[OK] exercise_1 — typeof table passed")


def exercise_2() -> None:
    """Scope simulation: let/const block scope vs var function scope, loop bug."""
    # let: each block gets its own binding.
    def let_blocks():
        outer = 0
        inner_log = []
        outer += 10
        # simulate a block: a fresh binding shadows the outer name
        block_binding = 99
        inner_log.append(block_binding)
        return outer, inner_log

    outer, inner_log = let_blocks()
    assert outer == 10 and inner_log == [99]
    print(f"  let: outer={outer}, block={inner_log[0]} (separate bindings)")

    # var loop bug: all callbacks share ONE binding; after the loop i is 3.
    shared = {"i": 0}
    var_callbacks = []
    while shared["i"] < 3:
        var_callbacks.append(lambda: shared["i"])
        shared["i"] += 1
    var_result = [fn() for fn in var_callbacks]
    assert var_result == [3, 3, 3]
    print(f"  var loop: {var_result} (one shared binding)")

    # let loop: a fresh binding per iteration captures its own value.
    let_callbacks = []
    for j in range(3):
        let_callbacks.append(lambda j=j: j)
    let_result = [fn() for fn in let_callbacks]
    assert let_result == [0, 1, 2]
    print(f"  let loop: {let_result} (fresh binding per iteration)")

    # const protects the binding, not the object contents.
    config = {"retries": 3}
    config["retries"] = 5  # allowed: same object, mutated contents
    assert config["retries"] == 5
    print(f"  const object mutation allowed: retries={config['retries']}")
    print("[OK] exercise_2 — scope simulation passed")


def exercise_3() -> None:
    """Reference semantics: assignment shares objects, primitives are immutable."""
    a = {"count": 1}
    b = a  # assignment copies the reference, not the object
    b["count"] = 2
    assert a["count"] == 2 and b["count"] == 2
    assert a is b
    print(f"  reference: a.count={a['count']}, b.count={b['count']}, a is b -> True")
    c = {"count": 2}
    assert a is not c  # same contents, different identity
    print("  distinct objects with equal contents: a is c -> False")

    # primitives: "changing" a string creates a new value
    original = "immutable"
    upper = original.upper()
    assert original == "immutable" and upper == "IMMUTABLE"
    print(f"  primitive: original={original!r}, upper={upper!r}")

    # structuredClone equivalent in Python stdlib: deep copy breaks sharing
    import copy

    deep = copy.deepcopy(a)
    deep["count"] = 99
    assert a["count"] == 2
    print(f"  deep copy isolated: a.count={a['count']}, deep.count={deep['count']}")
    print("[OK] exercise_3 — reference semantics passed")


def exercise_4() -> None:
    """Coercion table computed by hand: +, -, == vs ===, truthiness."""

    def js_plus(a, b):
        if isinstance(a, str) or isinstance(b, str):
            return js_to_string(a) + js_to_string(b)
        return a + b

    def js_to_string(v):
        if v is None:
            return "null"
        if isinstance(v, bool):
            return "true" if v else "false"
        return str(v)

    def js_minus(a, b):
        return float(a) - float(b)

    def js_loose_eq(a, b):
        if isinstance(a, str) and isinstance(b, (int, float)):
            return float(a) == b
        if isinstance(b, str) and isinstance(a, (int, float)):
            return a == float(b)
        if a is None and b is None:
            return True
        return a == b and type(a) is type(b)

    def js_truthy(v):
        return v not in (False, 0, "", None) and not (isinstance(v, float) and math.isnan(v))

    cases_plus = [(("3", 4), "34"), ((3, 4), 7), (("a", "b"), "ab")]
    for (a, b), expected in cases_plus:
        got = js_plus(a, b)
        assert got == expected
        print(f"  {a!r} + {b!r} = {got!r}")
    assert js_minus("3", 4) == -1.0
    print(f"  '3' - 4 = {js_minus('3', 4)}")
    assert js_loose_eq(1, "1") is True
    assert (1 == "1") is False  # Python == is strict like JS ===
    print("  1 == '1' -> True (loose), 1 === '1' -> False (strict)")
    assert js_truthy("") is False
    assert js_truthy("0") is True
    assert js_truthy(0) is False
    print("  truthiness: '' -> False, '0' -> True, 0 -> False")
    assert js_loose_eq(None, None) is True
    print("[OK] exercise_4 — coercion table passed")


def main() -> None:
    exercise_1()
    exercise_2()
    exercise_3()
    exercise_4()
    print("[PASS] All 4/4 exercises passed successfully.")


if __name__ == "__main__":
    main()
