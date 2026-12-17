#!/usr/bin/env python3
"""Module 03 — Data and Objects lab (stdlib only, offline, deterministic).

Exercise 1: array methods — mutating vs non-mutating, map/filter/reduce
Exercise 2: objects — property access, mutation, keys/values/entries, computed keys
Exercise 3: destructuring, spread, rest — simulated with Python unpacking
Exercise 4: prototype chain lookup with dicts + ES module resolution rules

Run: python3 modules/03_data_and_objects/lab.py
"""

import copy
import json


def exercise_1() -> None:
    """Array methods — the source must survive non-mutating calls."""
    scores = [72, 88, 95, 61, 88]

    # Mutating: push/pop change the list in place (JS push/pop)
    stack = [1, 2]
    stack.append(3)          # push
    popped = stack.pop()     # pop
    assert stack == [1, 2] and popped == 3
    print(f"  push/pop -> {stack}, popped {popped}")

    # Non-mutating: slice/map/filter/reduce return new data
    sliced = scores[1:3]                       # slice(1, 3)
    doubled = [s * 2 for s in scores]          # map
    passed = [s for s in scores if s >= 70]    # filter
    total = sum(passed)                        # reduce((a, s) => a + s, 0)
    assert sliced == [88, 95]
    assert doubled == [144, 176, 190, 122, 176]
    assert passed == [72, 88, 95, 88]
    assert total == 343
    assert scores == [72, 88, 95, 61, 88]  # source unchanged
    print(f"  slice(1,3) -> {sliced}; map(*2) -> {doubled}")
    print(f"  filter(>=70) -> {passed}; reduce(sum) -> {total}")

    # Search and test: find/some/every
    found = next((s for s in scores if s > 90), None)   # find
    any_low = any(s < 65 for s in scores)               # some
    all_pass = all(s >= 60 for s in scores)             # every
    assert found == 95 and any_low is True and all_pass is True
    print(f"  find(>90) -> {found}, some(<65) -> {any_low}, every(>=60) -> {all_pass}")
    print("[OK] exercise_1 — array methods passed")


def exercise_2() -> None:
    """Objects — access, add/update/delete, statics, computed keys."""
    user: dict = {"name": "Aung", "role": "student"}
    assert user["name"] == "Aung"          # dot access
    assert user.get("missing") is None     # missing key -> undefined (None here)

    user["level"] = 2        # add
    user["role"] = "mentor"  # update
    del user["level"]        # delete
    assert user == {"name": "Aung", "role": "mentor"}
    print(f"  after add/update/delete -> {json.dumps(user)}")

    # Object.keys / values / entries — insertion order preserved for string keys
    keys = list(user.keys())
    values = list(user.values())
    entries = [list(pair) for pair in user.items()]
    assert keys == ["name", "role"]
    assert values == ["Aung", "mentor"]
    assert entries == [["name", "Aung"], ["role", "mentor"]]
    print(f"  keys -> {keys}, values -> {values}")
    print(f"  entries -> {json.dumps(entries)}")

    # Computed property names — key comes from a variable
    field = "score"
    record = {field: 95, f"{field}Max": 100}
    assert record == {"score": 95, "scoreMax": 100}
    print(f"  computed keys -> {json.dumps(record)}")

    # Reference semantics — two names, one object
    alias = user
    alias["role"] = "admin"
    assert user["role"] == "admin"  # mutation visible through both names
    print("  reference semantics: alias mutation visible through original")
    print("[OK] exercise_2 — objects and properties passed")


def exercise_3() -> None:
    """Destructuring / spread / rest, simulated with Python unpacking."""
    # Array destructuring with a hole: [first, , third]
    first, _, third = ["a", "b", "c"]
    assert first == "a" and third == "c"
    print(f"  array destructure -> first={first}, third={third}")

    # Object destructuring with default: const { name, role = "guest" } = {...}
    source = {"name": "Aung"}
    name = source["name"]
    role = source.get("role", "guest")
    assert name == "Aung" and role == "guest"
    print(f"  object destructure -> name={name}, role={role} (default)")

    # Rest: [head, ...tail] and { id, ...rest }
    head, *tail = [1, 2, 3, 4]
    obj = {"id": 7, "name": "Aung", "role": "mentor"}
    obj_id = obj["id"]
    rest = {k: v for k, v in obj.items() if k != "id"}
    assert head == 1 and tail == [2, 3, 4]
    assert obj_id == 7 and rest == {"name": "Aung", "role": "mentor"}
    print(f"  rest -> head={head}, tail={tail}, rest={json.dumps(rest)}")

    # Spread merge: { ...base, fontSize: 16, lang: "my" } — later keys win
    base = {"theme": "dark", "fontSize": 14}
    merged = {**base, "fontSize": 16, "lang": "my"}
    assert merged == {"theme": "dark", "fontSize": 16, "lang": "my"}
    assert base["fontSize"] == 14  # base untouched
    print(f"  spread merge -> {json.dumps(merged)}")

    # Shallow vs deep copy — spread shares nested objects
    state = {"count": 1, "items": ["x"]}
    shallow = {**state}
    shallow["items"].append("y")
    assert state["items"] == ["x", "y"]  # nested list shared!
    deep = copy.deepcopy({"count": 1, "items": ["x"]})  # structuredClone analogue
    deep["items"].append("z")
    assert deep["items"] == ["x", "z"]
    print(f"  shallow share -> state.items={state['items']}")
    print(f"  deep clone    -> deep.items={deep['items']} (independent)")
    print("[OK] exercise_3 — destructuring, spread, rest passed")


def exercise_4() -> None:
    """Prototype chain lookup with dicts + ESM import resolution rules."""
    # Prototype chain: instance -> class proto -> parent proto -> None (null)
    object_proto = {"toString": "object toString"}
    shape_proto = {"describe": "shape describe", "__proto__": object_proto}
    rect_proto = {"area": "rect area", "__proto__": shape_proto}
    rect = {"width": 3, "height": 4, "__proto__": rect_proto}

    def proto_lookup(obj, key):
        cur = obj
        while cur is not None:
            if key in cur and key != "__proto__":
                return cur[key]
            cur = cur.get("__proto__")
        return None  # reached null — undefined in JS

    assert proto_lookup(rect, "width") == 3            # own property
    assert proto_lookup(rect, "area") == "rect area"   # one level up
    assert proto_lookup(rect, "describe") == "shape describe"  # two levels up
    assert proto_lookup(rect, "toString") == "object toString"  # root
    assert proto_lookup(rect, "missing") is None
    assert "area" not in {k for k in rect if k != "__proto__"}  # not an own prop
    print("  lookup: width own, area 1 level, describe 2 levels, toString root")
    print("  missing key -> None (undefined), chain ends at null")

    # instanceof analogue — walk the chain looking for the constructor's proto
    def instance_of(obj, proto):
        cur = obj.get("__proto__")
        while cur is not None:
            if cur is proto:
                return True
            cur = cur.get("__proto__")
        return False

    assert instance_of(rect, rect_proto) is True
    assert instance_of(rect, shape_proto) is True
    assert instance_of(rect, object_proto) is True
    assert instance_of(rect, {"unrelated": True}) is False
    print("  instanceof: rect matches rect/shape/object protos, not unrelated")

    # ESM rules: relative imports need the .js extension; module cache by path
    def import_ok(specifier):
        if specifier.startswith("."):
            return specifier.endswith(".js")
        return True  # bare package specifier — resolved via package exports

    assert import_ok("./lib/math-utils.js") is True
    assert import_ok("./lib/math-utils") is False
    assert import_ok("@modelcontextprotocol/sdk/server/mcp.js") is True
    print("  ESM: './lib/math-utils.js' OK, './lib/math-utils' FAIL")

    cache = {}

    def load_module(path):
        if path not in cache:
            cache[path] = {"exports": ["sum", "mean"], "path": path}
        return cache[path]

    m1 = load_module("./lib/math-utils.js")
    m2 = load_module("./lib/math-utils.js")
    assert m1 is m2  # same namespace object — modules are cached singletons
    print("  module cache: second import returns the same namespace object")
    print("[OK] exercise_4 — prototype chain and module rules passed")


def main() -> None:
    for fn in (exercise_1, exercise_2, exercise_3, exercise_4):
        fn()
    print("[PASS] All 4/4 exercises passed successfully.")


if __name__ == "__main__":
    main()
