# Module 01 — Solutions

အောက်ပါ code များသည် `modules/01_prerequisites/lab.py` မှ ကောက်နုတ်ထားသော အဖြေများ ဖြစ်သည်။ Output အားလုံးသည် တကယ် run ရလဒ်များ ဖြစ်သည်။

Run command —

```bash
cd /home/aungaung/Documents/MCP-Engineering-course
python3 modules/01_prerequisites/lab.py
```

## Exercise 1 — type coercion rules

```python
def js_plus(a, b):
    # + operator: တစ်ဖက်ဖက်က string ဖြစ်လျှင် concatenation
    if isinstance(a, str) or isinstance(b, str):
        return str(a) + str(b)
    return a + b

def js_minus(a, b):
    # - operator: နှစ်ဖက်လုံးကို number အဖြစ် ပြောင်းသည်
    return float(a) - float(b)

def js_loose_eq(a, b):
    if isinstance(a, str) and isinstance(b, (int, float)):
        return float(a) == b
    if isinstance(b, str) and isinstance(a, (int, float)):
        return a == float(b)
    if a is None and b is None:
        return True
    return a == b and type(a) is type(b)

cases_plus = [(("3", 4), "34"), ((3, 4), 7), (("a", "b"), "ab")]
for (a, b), expected in cases_plus:
    got = js_plus(a, b)
    assert got == expected
    print(f"  {a!r} + {b!r} = {got!r}")
assert js_minus("3", 4) == -1.0
assert js_loose_eq(1, "1") is True
```

တကယ် run ရလဒ် —

```
  '3' + 4 = '34'
  3 + 4 = 7
  'a' + 'b' = 'ab'
  '3' - 4 = -1.0
  1 == '1' -> True (loose), strict 1 === '1' -> False (type mismatch)
  truthiness: '' -> False, '0' -> True, 0 -> False
[OK] exercise_1 — type coercion rules passed
```

## Exercise 2 — dependency resolution

```python
import re

def parse_version(v: str) -> tuple[int, int, int]:
    m = re.fullmatch(r"(\d+)\.(\d+)\.(\d+)", v)
    assert m, f"invalid version {v}"
    return (int(m.group(1)), int(m.group(2)), int(m.group(3)))

def satisfies(version: str, spec: str) -> bool:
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

range_cases = [
    ("5.3.0", "5.3.0", True), ("5.4.1", "5.3.0", False),
    ("5.9.0", "^5.3.0", True), ("6.0.0", "^5.3.0", False),
    ("5.3.9", "~5.3.0", True), ("5.4.0", "~5.3.0", False),
    ("0.6.1", "^0.6.0", True), ("0.7.0", "^0.6.0", False),
]
for ver, spec, expected in range_cases:
    got = satisfies(ver, spec)
    assert got is expected
    print(f"  {ver} satisfies {spec} -> {got}")
```

တကယ် run ရလဒ် —

```
  resolved pins: {"express": "5.3.0", "zod": "3.25.76", "tsx": "4.23.16", "typescript": "5.9.3"}
  5.3.0 satisfies 5.3.0 -> True
  5.4.1 satisfies 5.3.0 -> False
  5.9.0 satisfies ^5.3.0 -> True
  6.0.0 satisfies ^5.3.0 -> False
  5.3.9 satisfies ~5.3.0 -> True
  5.4.0 satisfies ~5.3.0 -> False
  0.6.1 satisfies ^0.6.0 -> True
  0.7.0 satisfies ^0.6.0 -> False
[OK] exercise_2 — dependency resolution passed
```

## Exercise 3 — tsconfig option parsing

```python
import json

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
assert opts["module"] == "NodeNext" and opts["moduleResolution"] == "NodeNext"
assert opts["strict"] is True
assert opts["noEmit"] is True
assert cfg["include"] == ["src/**/*.ts"]

def import_ok(specifier: str) -> bool:
    if specifier.startswith("."):
        return specifier.endswith(".js")
    return True

assert import_ok("./server.js") is True
assert import_ok("./server") is False
assert import_ok("@modelcontextprotocol/sdk/server/mcp.js") is True
assert import_ok("express") is True
```

တကယ် run ရလဒ် —

```
  module=NodeNext strict=True noEmit=True
  NodeNext imports: './server.js' OK, './server' FAIL, 'express' OK
[OK] exercise_3 — tsconfig option parsing passed
```

## Exercise 4 — routing and validation

```python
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
assert match("GET", "/add") is False
ok, payload = validate_add({"a": 3, "b": 4})
assert ok and payload == {"sum": 7}
ok, payload = validate_add({"a": "three", "b": 4})
assert not ok
ok, _ = validate_add({"a": True, "b": 4})
assert not ok  # boolean must not pass as number
```

တကယ် run ရလဒ် —

```
  routing: GET /health -> 200, POST /add -> handler, GET /add -> 404
  POST /add {a:3,b:4} -> 200 {"sum": 7}
  POST /add {a:'three',b:4} -> 400 {"error": "a and b must be numbers"}
  boolean rejected as number (zod strict typing)
[OK] exercise_4 — routing and validation passed
[PASS] All 4/4 exercises passed successfully.
```

## TypeScript demo ၏ run ရလဒ်များ

Type check — error 0 —

```bash
cd modules/01_prerequisites/code
export PATH="$HOME/.asdf/shims:$PATH"
npx tsc --noEmit
```

`npx tsc --noEmit` သည် output မထုတ်ဘဲ exit code 0 ဖြင့် ပြီးသည်။

Express demo (port 3901) —

```bash
npx tsx src/demo.ts
```

တကယ် run ရလဒ် —

```
SERVER: listening on http://127.0.0.1:3901
HEALTH: 200 {"status":"ok","runtime":"node 26.10.0"}
ADD: 200 {"sum":7}
ADD-BAD: 400 {"error":"a and b must be numbers"}
SERVER: closed
EXPRESS-DEMO-OK
```

Coercion နမူနာ —

```bash
npx tsx src/coercion.ts
```

တကယ် run ရလဒ် —

```
COERCE "3" + 4      = 34
COERCE "3" - 4      = -1
COERCE "3" * "4"    = 12
COERCE 1 == "1"     = true
COERCE 1 === "1"    = false
COERCE Boolean("")  = false
COERCE Boolean("0") = true
COERCE null == undefined  = true
COERCE null === undefined = false
COERCION-OK
```

Manifest ဖတ်ခြင်း —

```bash
npx tsx src/manifest.ts
```

တကယ် run ရလဒ် —

```
PKG: mcp-module-01-prerequisites (type=module)
DEP: express@5.3.0
DEP: zod@3.25.76
SCRIPTS: typecheck, demo, coercion, manifest
TSCONFIG: module=NodeNext, strict=true, noEmit=true
INCLUDE: src/**/*.ts
TS-TYPES: ok=true, value=7, first=a
MANIFEST-OK
```