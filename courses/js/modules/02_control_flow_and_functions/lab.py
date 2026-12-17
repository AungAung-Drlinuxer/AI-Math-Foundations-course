#!/usr/bin/env python3
"""Module 02 — Control Flow and Functions lab (stdlib only, offline, deterministic).

Exercise 1: strict vs loose equality, Object.is, reference identity (simulated)
Exercise 2: console calculator — guard clauses and switch-style dispatch
Exercise 3: closures — counter factory and once, with Python closures
Exercise 4: hoisting/TDZ/scope-chain and the var-loop bug (simulated)

Run: python3 modules/02_control_flow_and_functions/lab.py
"""

import math


# JS value model for this lab:
#   None       -> null
#   "UNDEF"    -> undefined (sentinel, so it differs from null)
#   float nan  -> NaN
#   dict/list  -> objects (identity matters)
UNDEF = "UNDEF"


def js_typeof(v):
    if v is UNDEF:
        return "undefined"
    if v is None:
        return "object"  # JS quirk: typeof null === "object"
    if isinstance(v, bool):
        return "boolean"
    if isinstance(v, (int, float)):
        return "number"
    if isinstance(v, str):
        return "string"
    if callable(v):
        return "function"
    return "object"


def js_strict_eq(a, b):
    """=== : no coercion. NaN never equals anything; -0 === 0 is True."""
    if isinstance(a, float) and math.isnan(a):
        return False
    if isinstance(b, float) and math.isnan(b):
        return False
    if js_typeof(a) != js_typeof(b):
        return False
    if js_typeof(a) == "object" or js_typeof(a) == "function":
        return a is b  # reference identity
    if a is UNDEF or b is UNDEF:
        return a is b
    return a == b


def js_object_is(a, b):
    """Object.is : SameValue. NaN equals NaN; -0 differs from 0."""
    a_nan = isinstance(a, float) and math.isnan(a)
    b_nan = isinstance(b, float) and math.isnan(b)
    if a_nan or b_nan:
        return a_nan and b_nan
    if isinstance(a, (int, float)) and isinstance(b, (int, float)) and a == 0 and b == 0:
        return math.copysign(1, a) == math.copysign(1, b)
    return js_strict_eq(a, b)


def js_loose_eq(a, b):
    """== : the subset of coercion rules this course teaches."""
    if (a is None and b is UNDEF) or (a is UNDEF and b is None):
        return True
    if isinstance(a, str) and isinstance(b, (int, float)) and not isinstance(b, bool):
        try:
            return float(a) == b
        except ValueError:
            return False
    if isinstance(b, str) and isinstance(a, (int, float)) and not isinstance(a, bool):
        return js_loose_eq(b, a)
    if isinstance(a, bool):
        return js_loose_eq(int(a), b)
    if isinstance(b, bool):
        return js_loose_eq(a, int(b))
    return js_strict_eq(a, b)


def exercise_1() -> None:
    """Equality rules — strict, loose, Object.is, references."""
    cases_strict = [
        ((1, "1"), False),
        ((0, False), False),
        ((None, UNDEF), False),
        (("", 0), False),
        ((1, 1), True),
        ((float("nan"), float("nan")), False),
        ((0, -0.0), True),
    ]
    for (a, b), expected in cases_strict:
        got = js_strict_eq(a, b)
        assert got is expected, f"strict {a!r} === {b!r} -> {got}"
    print("  strict: 1 === '1' False, 0 === false False, null === undefined False")
    print("  strict: NaN === NaN False, 0 === -0 True")

    assert js_loose_eq(1, "1") is True
    assert js_loose_eq(None, UNDEF) is True  # null == undefined
    assert js_loose_eq(0, False) is True
    print("  loose: 1 == '1' True, null == undefined True, 0 == false True")

    assert js_object_is(float("nan"), float("nan")) is True
    assert js_object_is(0, -0.0) is False
    assert js_object_is(1, "1") is False
    print("  Object.is: NaN/NaN True, 0/-0 False")

    obj_a = {"id": 1}
    obj_b = {"id": 1}
    obj_c = obj_a
    assert js_strict_eq(obj_a, obj_b) is False  # same contents, different identity
    assert js_strict_eq(obj_a, obj_c) is True
    print("  references: {id:1} === {id:1} False, a === c True")
    print("[OK] exercise_1 — equality and comparison rules passed")


def exercise_2() -> None:
    """Console calculator — guard clause first, then dispatch (switch)."""

    def is_number(v):
        return isinstance(v, (int, float)) and not isinstance(v, bool) and math.isfinite(v)

    def calculate(op, a, b):
        if not is_number(a) or not is_number(b):
            return {"ok": False, "error": "operands must be finite numbers"}
        if op == "add":
            return {"ok": True, "value": a + b}
        if op == "subtract":
            return {"ok": True, "value": a - b}
        if op == "multiply":
            return {"ok": True, "value": a * b}
        if op == "divide":
            if b == 0:
                return {"ok": False, "error": "division by zero"}
            return {"ok": True, "value": a / b}
        return {"ok": False, "error": f"unknown operator: {op}"}

    cases = [
        (("add", 7, 5), {"ok": True, "value": 12}),
        (("subtract", 9, 4), {"ok": True, "value": 5}),
        (("multiply", 6, 7), {"ok": True, "value": 42}),
        (("divide", 10, 4), {"ok": True, "value": 2.5}),
        (("divide", 5, 0), {"ok": False, "error": "division by zero"}),
        (("add", "3", 4), {"ok": False, "error": "operands must be finite numbers"}),
        (("power", 2, 8), {"ok": False, "error": "unknown operator: power"}),
    ]
    for args, expected in cases:
        got = calculate(*args)
        assert got == expected, f"{args} -> {got}"
        op, a, b = args
        text = str(got["value"]) if got["ok"] else f"ERROR {got['error']}"
        print(f"  {op}({a!r}, {b!r}) = {text}")
    print("[OK] exercise_2 — calculator dispatch and guards passed")


def exercise_3() -> None:
    """Closures with Python closures — counter factory and once."""

    def create_counter(start=0):
        count = start  # captured by the inner functions (nonlocal = JS let)

        def increment():
            nonlocal count
            count += 1
            return count

        def value():
            return count

        def reset():
            nonlocal count
            count = start
            return count

        return {"increment": increment, "value": value, "reset": reset}

    a = create_counter(10)
    b = create_counter(0)
    assert a["increment"]() == 11
    assert a["increment"]() == 12
    assert b["increment"]() == 1  # independent environment per call
    assert a["value"]() == 12
    assert a["reset"]() == 10
    print("  counter a: 10 -> 11 -> 12, reset -> 10")
    print("  counter b: independent, first increment -> 1")

    def once(fn):
        state = {"called": False, "result": None}

        def wrapped(*args):
            if not state["called"]:
                state["called"] = True
                state["result"] = fn(*args)
            return state["result"]

        return wrapped

    runs = []

    def initialize():
        runs.append(1)
        return "initialized"

    init = once(initialize)
    assert init() == "initialized"
    assert init() == "initialized"
    assert len(runs) == 1  # body ran exactly once
    print("  once: two calls, body ran 1 time")

    def make_adder(x):
        return lambda y: x + y  # lexical scope — remembers x

    add5 = make_adder(5)
    assert add5(3) == 8
    assert add5(10) == 15
    print("  makeAdder(5)(3) -> 8 (closure remembers x)")
    print("[OK] exercise_3 — closures passed")


def exercise_4() -> None:
    """Hoisting/TDZ/scope chain and the var-loop bug, simulated with dicts."""

    # Scope chain: list of dicts, innermost first. Lookup walks outward.
    def lookup(chain, name):
        for scope in chain:
            if name in scope:
                return scope[name]
        raise KeyError(f"{name} is not defined")

    chain = [{"name": "inner"}, {"name": "outer"}, {"name": "global"}]
    assert lookup(chain, "name") == "inner"  # nearest binding wins
    assert lookup(chain[1:], "name") == "outer"
    print("  scope chain: nearest binding wins (inner over outer over global)")

    # Hoisting model: var/function declarations exist from scope entry;
    # let/const exist but are in the TDZ until their declaration executes.
    scope: dict = {"x": UNDEF, "hoisted_fn": "function declaration", "y": "TDZ"}

    def read(name):
        v = scope[name]
        if v == "TDZ":
            raise RuntimeError(f"ReferenceError: Cannot access '{name}' before initialization")
        return v

    assert read("x") is UNDEF  # var hoisted, initialized undefined
    assert read("hoisted_fn") == "function declaration"
    try:
        read("y")
        raise AssertionError("TDZ read must fail")
    except RuntimeError as err:
        assert "ReferenceError" in str(err)
    scope["y"] = 2  # declaration line executes -> TDZ ends
    assert read("y") == 2
    print("  hoisting: var -> undefined, function -> callable, let -> TDZ until line runs")

    # var loop bug: ONE shared binding; callbacks read it after the loop ends.
    shared = {"i": 0}
    var_callbacks = [lambda: shared["i"] for _ in range(3)]
    for i in range(3):
        shared["i"] = i
    shared["i"] = 3  # loop exit value
    var_results = [fn() for fn in var_callbacks]
    assert var_results == [3, 3, 3]

    # let loop: a FRESH binding per iteration — each closure captures its own.
    let_results = [(lambda j=j: j)() for j in range(3)]
    assert let_results == [0, 1, 2]
    print(f"  var loop callbacks -> {var_results} (shared binding)")
    print(f"  let loop callbacks -> {let_results} (fresh binding per turn)")
    print("[OK] exercise_4 — hoisting, TDZ, scope chain, loop bindings passed")


def main() -> None:
    for fn in (exercise_1, exercise_2, exercise_3, exercise_4):
        fn()
    print("[PASS] All 4/4 exercises passed successfully.")


if __name__ == "__main__":
    main()
