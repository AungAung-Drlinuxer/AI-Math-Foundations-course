# Module 03 — Solutions

အောက်ပါ အဖြေများသည် `lab.py` တွင် တကယ် implement လုပ်ထားသော code ဖြစ်ပြီး output များသည် `python3 modules/03_first_mcp_server/lab.py`၊ `npx tsx src/demo_http.ts` နှင့် STDIO pipe test ကို run ၍ ရသည့် တကယ် ရလဒ်များ ဖြစ်သည်။

## Solution 1 — Calculator handler များ

```python
HISTORY: list[dict] = []
NEXT_ID = 1

def record(op: str, a: float, b: float, result: float) -> dict:
    global NEXT_ID
    entry = {"id": NEXT_ID, "op": op, "a": a, "b": b, "result": result}
    NEXT_ID += 1
    HISTORY.append(entry)
    return entry

def handle_add(args: dict) -> dict:
    result = args["a"] + args["b"]
    record("add", args["a"], args["b"], result)
    return {"content": [{"type": "text", "text": str(result)}]}

def handle_divide(args: dict) -> dict:
    if args["b"] == 0:
        return {
            "content": [{"type": "text", "text": "Division by zero is not allowed."}],
            "isError": True,
        }
    result = args["a"] / args["b"]
    record("divide", args["a"], args["b"], result)
    return {"content": [{"type": "text", "text": str(result)}]}
```

(`subtract` နှင့် `multiply` သည် `handle_add` နှင့် ပုံစံတူပြီး operation သာ ကွဲသည် — `lab.py` တွင် အပြည့် ပါသည်။)

Run ရလဒ် —

```
add(12, 30)      = 42
subtract(50, 8)  = 42
multiply(6, 7)   = 42
divide(144, 12)  = 12.0
divide(5, 0)     -> isError: Division by zero is not allowed.
[OK] exercise_1 — calculator handlers compute results and guard divide-by-zero
```

TypeScript အစစ် handler ၏ run ရလဒ် (`npx tsx src/demo_http.ts` မှ) —

```
ADD: [{"type":"text","text":"42"}]
DIVIDE: [{"type":"text","text":"12"}]
DIVIDE-ZERO isError: true [{"type":"text","text":"Division by zero is not allowed."}]
```

## Solution 2 — tools/call dispatch

```python
def dispatch_tools_call(request: dict) -> dict:
    assert request.get("jsonrpc") == "2.0"
    assert request.get("method") == "tools/call"
    params = request["params"]
    name = params["name"]
    args = params.get("arguments", {})
    if name not in TOOLS:
        return {
            "jsonrpc": "2.0",
            "id": request["id"],
            "error": {"code": -32602, "message": f"Unknown tool: {name}"},
        }
    schema, handler = TOOLS[name]
    problems = validate(schema, args)
    if problems:
        return {
            "jsonrpc": "2.0",
            "id": request["id"],
            "result": {
                "content": [{"type": "text", "text": "Input validation error: " + "; ".join(problems)}],
                "isError": True,
            },
        }
    return {"jsonrpc": "2.0", "id": request["id"], "result": handler(args)}
```

Run ရလဒ် —

```
request : {"jsonrpc": "2.0", "id": 7, "method": "tools/call", "params": {"name": "multiply", "arguments": {"a": 6, "b": 7}}}
response: {"jsonrpc": "2.0", "id": 7, "result": {"content": [{"type": "text", "text": "42"}]}}
unknown : {"jsonrpc": "2.0", "id": 8, "error": {"code": -32602, "message": "Unknown tool: power"}}
[OK] exercise_2 — tools/call dispatch routes to handler and rejects unknown tools
```

STDIO server အစစ်ကို pipe ဖြင့်လည်း စစ်ထားသည် — `printf` ဖြင့် initialize၊ initialized notification၊ tools/list၊ tools/call လေးကြောင်း ပို့ပြီး `npx tsx src/stdio.ts` ၏ stdout ကို ဖတ်သည်။ `divide(144, 12)` ၏ တကယ် ပြန်လာသော message —

```json
{"result":{"content":[{"type":"text","text":"12"}]},"jsonrpc":"2.0","id":3}
```

## Solution 3 — Zod-style schema validation

```python
def z_number(value: object) -> tuple[bool, str]:
    if isinstance(value, bool) or not isinstance(value, (int, float)):
        return False, f"Expected number, received {type(value).__name__}"
    return True, ""

NUMBER_PAIR_SCHEMA = {"a": z_number, "b": z_number}

def validate(schema: dict, args: dict) -> list[str]:
    errors: list[str] = []
    for key, checker in schema.items():
        if key not in args:
            errors.append(f"missing required field {key!r}")
            continue
        ok, message = checker(args[key])
        if not ok:
            errors.append(f"{message} at {key}")
    for key in args:
        if key not in schema:
            errors.append(f"unknown field {key!r}")
    return errors
```

Run ရလဒ် —

```
valid args   : accepted
wrong type   : Expected number, received str at a
missing field: missing required field 'b'
unknown field: unknown field 'c'
bool as number: Expected number, received bool at a
[OK] exercise_3 — schema validation checks types, required and unknown fields
```

`isinstance(value, bool)` ကို အရင်စစ်ရခြင်း၏ အကြောင်းရင်း — Python တွင် `bool` သည် `int` ၏ subclass ဖြစ်သဖြင့် `isinstance(True, int)` သည် `True` ပြန်သည်။ Zod ၏ `z.number()` သည် boolean ကို လက်မခံသဖြင့် simulate တွင်လည်း ငြင်းရသည်။ TypeScript server အစစ်တွင် `a: "x"` ပို့လျှင် `INVALID-ARGS isError: true` ပြန်လာသည်ကို HTTP demo ဖြင့် စစ်ထားသည်။

## Solution 4 — History resource နှင့် calc_prompt

```python
resource = {
    "contents": [{"uri": "calc://history", "mimeType": "application/json",
                  "text": json.dumps(HISTORY)}]
}
assert json.loads(resource["contents"][0]["text"]) == HISTORY
assert not any(entry["op"] == "divide" and entry["b"] == 0 for entry in HISTORY)

expression = "(12 + 30) / 6"
prompt = {
    "messages": [{
        "role": "user",
        "content": {"type": "text",
                    "text": f"Compute the expression {expression} step by step using the calculator tools, then state the final result."},
    }]
}
assert expression in prompt["messages"][0]["content"]["text"]
```

Run ရလဒ် —

```
history entries: 5
first entry    : {"id": 1, "op": "add", "a": 12, "b": 30, "result": 42}
resource uri   : calc://history (application/json)
prompt text    : Compute the expression (12 + 30) / 6 step by step using the calculator tools, then state the final result.
[OK] exercise_4 — history resource records successful calls and prompt renders
```

TypeScript server အစစ်၏ HTTP demo မှ history resource နှင့် prompt ရလဒ် (entry လေးခု — အောင်မြင်သော call များသာ) —

```
HISTORY: [{"id":1,"op":"add","a":12,"b":30,"result":42},{"id":2,"op":"subtract","a":50,"b":8,"result":42},{"id":3,"op":"multiply","a":6,"b":7,"result":42},{"id":4,"op":"divide","a":144,"b":12,"result":12}]
PROMPTS: calc_prompt
PROMPT MSG: [{"role":"user","content":{"type":"text","text":"Compute the expression (12 + 30) / 6 step by step using the calculator tools, then state the final result."}}]
```

## Lab တစ်ခုလုံး run ရလဒ်

```
[PASS] All 4/4 exercises passed successfully.
```

HTTP demo တစ်ခုလုံး၏ နောက်ဆုံးလိုင်းသည် `HTTP-DEMO-OK` ဖြစ်ပြီး process သည် port 3903 ကို ပြန်လွှတ်ကာ exit ဖြစ်သည်။
