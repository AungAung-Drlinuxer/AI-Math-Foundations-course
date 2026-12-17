#!/usr/bin/env python3
"""Module 01 — Prerequisites lab (standard library only, offline, deterministic).

Exercise 1: JavaScript type coercion rules (simulated with Python)
Exercise 2: package.json dependency resolution logic (semver ranges)
Exercise 3: tsconfig.json option parsing and validation
Exercise 4: Express-style route matching + zod-style input validation

Run: python3 modules/01_prerequisites/lab.py
"""

import json
import re


def exercise_1() -> None:
    """JS ၏ coercion စည်းမျဉ်းများကို Python ဖြင့် simulate လုပ်သည်။"""
    def js_plus(a, b):
        # + operator: တစ်ဖက်ဖက်က string ဖြစ်လျှင် concatenation
        if isinstance(a, str) or isinstance(b, str):
            return str(a) + str(b)
        return a + b

    def js_minus(a, b):
        # - operator: နှစ်ဖက်လုံးကို number အဖြစ် ပြောင်းသည်
        return float(a) - float(b)

    def js_loose_eq(a, b):
        # == : number vs string ဖြစ်လျှင် string ကို number ပြောင်း၍ နှိုင်းယှဉ်
        if isinstance(a, str) and isinstance(b, (int, float)):
            return float(a) == b
        if isinstance(b, str) and isinstance(a, (int, float)):
            return a == float(b)
        if a is None and b is None:
            return True
        return a == b and type(a) is type(b)

    def js_truthy(v):
        # falsy: False, 0, "", None (JS ၏ false/0/""/null/undefined/NaN)
        return bool(v)

    cases_plus = [(("3", 4), "34"), ((3, 4), 7), (("a", "b"), "ab")]
    for (a, b), expected in cases_plus:
        got = js_plus(a, b)
        assert got == expected, f"{a!r} + {b!r} -> {got!r}"
        print(f"  {a!r} + {b!r} = {got!r}")
    assert js_minus("3", 4) == -1.0
    print(f"  '3' - 4 = {js_minus('3', 4)}")
    assert js_loose_eq(1, "1") is True
    assert js_loose_eq(1, "2") is False
    assert js_loose_eq(None, None) is True  # null == undefined
    print("  1 == '1' -> True (loose), strict 1 === '1' -> False (type mismatch)")
    for v, expected in [("", False), ("0", True), (0, False), (1, True), (None, False)]:
        assert js_truthy(v) is expected
    print("  truthiness: '' -> False, '0' -> True, 0 -> False")
    print("[OK] exercise_1 — type coercion rules passed")


def parse_version(v: str) -> tuple[int, int, int]:
    m = re.fullmatch(r"(\d+)\.(\d+)\.(\d+)", v)
    assert m, f"invalid version {v}"
    return (int(m.group(1)), int(m.group(2)), int(m.group(3)))


def satisfies(version: str, spec: str) -> bool:
    """npm semver range ၏ အသုံးများသည့် ပုံစံ ၃ မျိုး — exact, ^, ~။"""
    v = parse_version(version)
    if spec == "*":
        return True
    if spec.startswith("^"):
        base = parse_version(spec[1:])
        if base[0] == 0:  # ^0.x သည် minor အထိသာ ခွင့်ပြုသည်
            return v[0] == 0 and v[1] == base[1] and v >= base
        return v[0] == base[0] and v >= base
    if spec.startswith("~"):
        base = parse_version(spec[1:])
        return v[0] == base[0] and v[1] == base[1] and v >= base
    return v == parse_version(spec)  # exact pin


def exercise_2() -> None:
    manifest = {
        "name": "mcp-module-01-prerequisites",
        "type": "module",
        "dependencies": {"express": "5.3.0", "zod": "3.25.76"},
        "devDependencies": {"tsx": "4.23.16", "typescript": "5.9.3"},
    }
    assert manifest["type"] == "module"
    resolved = {}
    for section in ("dependencies", "devDependencies"):
        for name, spec in manifest[section].items():
            assert satisfies(spec.lstrip("^~"), spec), name
            resolved[name] = spec
    print(f"  resolved pins: {json.dumps(resolved)}")
    range_cases = [
        ("5.3.0", "5.3.0", True),    # exact
        ("5.4.1", "5.3.0", False),   # exact pin မကိုက်ပါ
        ("5.9.0", "^5.3.0", True),   # caret: same major, >= base
        ("6.0.0", "^5.3.0", False),  # major break
        ("5.3.9", "~5.3.0", True),   # tilde: same minor
        ("5.4.0", "~5.3.0", False),  # minor break
        ("0.6.1", "^0.6.0", True),   # 0.x caret: minor lock
        ("0.7.0", "^0.6.0", False),
    ]
    for ver, spec, expected in range_cases:
        got = satisfies(ver, spec)
        assert got is expected, f"{ver} vs {spec}"
        print(f"  {ver} satisfies {spec} -> {got}")
    print("[OK] exercise_2 — dependency resolution passed")


def exercise_3() -> None:
    tsconfig_text = """{
      "compilerOptions": {
        "target": "ES2023",
        "module": "NodeNext",
        "moduleResolution": "NodeNext",
        "strict": true,
        "noEmit": true
      },
      "include": ["src/**/*.ts"]
    }"""
    cfg = json.loads(tsconfig_text)
    opts = cfg["compilerOptions"]
    # NodeNext module သုံးလျှင် moduleResolution သည်လည်း NodeNext ဖြစ်ရမည်
    assert opts["module"] == "NodeNext" and opts["moduleResolution"] == "NodeNext"
    assert opts["strict"] is True, "strict mode must be on"
    assert opts["noEmit"] is True, "typecheck-only project emits no JS"
    assert opts["target"] == "ES2023"
    assert cfg["include"] == ["src/**/*.ts"]
    print(f"  module={opts['module']} strict={opts['strict']} noEmit={opts['noEmit']}")
    # NodeNext တွင် relative import ၌ .js suffix လိုအပ်သည် — စည်းမျဉ်း စစ်ခြင်း
    def import_ok(specifier: str) -> bool:
        if specifier.startswith("."):
            return specifier.endswith(".js")
        return True  # package import (e.g. express) သည် suffix မလိုပါ

    assert import_ok("./server.js") is True
    assert import_ok("./server") is False
    assert import_ok("@modelcontextprotocol/sdk/server/mcp.js") is True
    assert import_ok("express") is True
    print("  NodeNext imports: './server.js' OK, './server' FAIL, 'express' OK")
    print("[OK] exercise_3 — tsconfig option parsing passed")


def exercise_4() -> None:
    """Express routing + zod validation ကို stdlib ဖြင့် simulate လုပ်သည်။"""
    routes = {("GET", "/health"), ("POST", "/add")}

    def match(method: str, path: str) -> bool:
        return (method, path) in routes

    def validate_add(body: dict) -> tuple[bool, dict]:
        # zod: z.object({ a: z.number(), b: z.number() })
        if not isinstance(body, dict):
            return False, {"error": "body must be an object"}
        for key in ("a", "b"):
            v = body.get(key)
            if not isinstance(v, (int, float)) or isinstance(v, bool):
                return False, {"error": "a and b must be numbers"}
        return True, {"sum": body["a"] + body["b"]}

    assert match("GET", "/health") is True
    assert match("POST", "/add") is True
    assert match("GET", "/add") is False
    assert match("POST", "/missing") is False
    print("  routing: GET /health -> 200, POST /add -> handler, GET /add -> 404")
    ok, payload = validate_add({"a": 3, "b": 4})
    assert ok and payload == {"sum": 7}
    print(f"  POST /add {{a:3,b:4}} -> 200 {json.dumps(payload)}")
    ok, payload = validate_add({"a": "three", "b": 4})
    assert not ok
    print(f"  POST /add {{a:'three',b:4}} -> 400 {json.dumps(payload)}")
    ok, _ = validate_add({"a": True, "b": 4})
    assert not ok, "boolean must not pass as number"
    print("  boolean rejected as number (zod strict typing)")
    print("[OK] exercise_4 — routing and validation passed")


def main() -> None:
    for fn in (exercise_1, exercise_2, exercise_3, exercise_4):
        fn()
    print("[PASS] All 4/4 exercises passed successfully.")


if __name__ == "__main__":
    main()