# Module 02 — Solutions

အောက်ပါ အဖြေများသည် `lab.py` တွင် တကယ် implement လုပ်ထားသော code ဖြစ်ပြီး output များသည် `python3 modules/02_mcp_fundamentals/lab.py` နှင့် `npx tsx src/wire_demo.ts` ကို run ၍ ရသည့် တကယ် ရလဒ်များ ဖြစ်သည်။

## Solution 1 — JSON-RPC 2.0 message များ

```python
import json

def build_request(id_: int, method: str, params: dict) -> str:
    return json.dumps({"jsonrpc": "2.0", "id": id_, "method": method, "params": params})

def build_notification(method: str, params: dict) -> str:
    return json.dumps({"jsonrpc": "2.0", "method": method, "params": params})

def build_result(id_: int, result: dict) -> str:
    return json.dumps({"jsonrpc": "2.0", "id": id_, "result": result})

def build_error(id_: int, code: int, message: str) -> str:
    return json.dumps({"jsonrpc": "2.0", "id": id_, "error": {"code": code, "message": message}})

def parse_message(raw: str) -> dict:
    msg = json.loads(raw)
    assert msg.get("jsonrpc") == "2.0"
    if "method" in msg:
        kind = "request" if "id" in msg else "notification"
    elif "result" in msg:
        kind = "result"
    elif "error" in msg:
        kind = "error"
    else:
        raise ValueError("unrecognized JSON-RPC message")
    return {"kind": kind, "message": msg}
```

Run ရလဒ် (lab output မှ) —

```
request     : {"jsonrpc": "2.0", "id": 1, "method": "initialize", "params": {"protocolVersion": "2025-06-18"}}
notification: {"jsonrpc": "2.0", "method": "notifications/initialized", "params": {}}
result      : {"jsonrpc": "2.0", "id": 1, "result": {"protocolVersion": "2025-06-18", "serverInfo": {"name": "lab", "version": "1.0.0"}}}
error       : {"jsonrpc": "2.0", "id": 2, "error": {"code": -32601, "message": "Method not found"}}
[OK] exercise_1 — JSON-RPC 2.0 request/notification/result/error build and parse
```

Notification တွင် `id` မပါသဖြင့် parse ရလဒ်သည် `notification` ဖြစ်သည်။ Error code `-32601` သည် "Method not found" ၏ စံ code ဖြစ်သည်။

## Solution 2 — Lifecycle state machine

```python
TRANSITIONS = {
    "disconnected": {"initialize": "initializing"},
    "initializing": {"initialized": "ready"},
    "ready": {"tools/list": "ready", "tools/call": "ready", "close": "closed"},
    "closed": {},
}

class Lifecycle:
    def __init__(self) -> None:
        self.state = "disconnected"

    def send(self, event: str) -> str:
        allowed = TRANSITIONS[self.state]
        if event not in allowed:
            raise ValueError(f"invalid event {event!r} in state {self.state!r}")
        self.state = allowed[event]
        return self.state
```

Run ရလဒ် —

```
lifecycle   : disconnected -> initializing -> ready -> closed
early call  : rejected (tools/call before initialize)
[OK] exercise_2 — lifecycle state machine enforces initialize handshake order
```

`disconnected` state တွင် `tools/call` သည် ခွင့်ပြုစာရင်းထဲ မပါသဖြင့် `ValueError` တက်သည်။ `closed` state ၏ transition စာရင်းသည် အလွတ် ဖြစ်သဖြင့် မည်သည့် event ကိုမျှ မလက်ခံပါ။

## Solution 3 — Tool discovery

```python
TOOLS = {
    "add_numbers": {
        "description": "Return a + b.",
        "inputSchema": {
            "type": "object",
            "properties": {"a": {"type": "number"}, "b": {"type": "number"}},
            "required": ["a", "b"],
        },
    }
}

tools_list = [
    {"name": name, "description": spec["description"], "inputSchema": spec["inputSchema"]}
    for name, spec in TOOLS.items()
]
response = build_result(2, {"tools": tools_list})
parsed = parse_message(response)
tools = parsed["message"]["result"]["tools"]
assert [t["name"] for t in tools] == ["add_numbers"]
assert tools[0]["inputSchema"]["required"] == ["a", "b"]
```

Run ရလဒ် —

```
tools/list  : {"jsonrpc": "2.0", "id": 2, "result": {"tools": [{"name": "add_numbers", "description": "Return a + b.", "inputSchema": {"type": "object", "properties": {"a": {"type": "number"}, "b": {"type": "number"}}, "required": ["a", "b"]}}]}}
discovered  : add_numbers (a: number, b: number, both required)
[OK] exercise_3 — tools/list discovery exposes name, description and inputSchema
```

တကယ့် SDK server ၏ discovery result ကို `npx tsx src/wire_demo.ts` ဖြင့်လည်း ကြည့်နိုင်သည် — SDK က `$schema` နှင့် `additionalProperties: false` field များ ထပ်ထည့်ပေးသည်ကို တွေ့ရမည်။

## Solution 4 — Schema validation နှင့် dispatch

```python
def validate_arguments(schema: dict, args: dict) -> list[str]:
    errors: list[str] = []
    props = schema["properties"]
    for key in schema.get("required", []):
        if key not in args:
            errors.append(f"missing required field {key!r}")
    for key, value in args.items():
        if key not in props:
            errors.append(f"unknown field {key!r}")
            continue
        expected = props[key]["type"]
        if expected == "number" and not isinstance(value, (int, float)):
            errors.append(f"field {key!r}: expected number, received {type(value).__name__}")
    return errors

def call_tool(name: str, args: dict) -> dict:
    if name not in TOOLS:
        return {"error": {"code": -32602, "message": f"Unknown tool: {name}"}}
    problems = validate_arguments(TOOLS[name]["inputSchema"], args)
    if problems:
        return {
            "content": [{"type": "text", "text": "Input validation error: " + "; ".join(problems)}],
            "isError": True,
        }
    return {"content": [{"type": "text", "text": str(args["a"] + args["b"])}]}
```

Run ရလဒ် —

```
valid call  : {"content": [{"type": "text", "text": "7"}]}
wrong type  : {"content": [{"type": "text", "text": "Input validation error: field 'b': expected number, received str"}], "isError": true}
missing arg : {"content": [{"type": "text", "text": "Input validation error: missing required field 'b'"}], "isError": true}
unknown tool: {"error": {"code": -32602, "message": "Unknown tool: no_such_tool"}}
[OK] exercise_4 — schema validation accepts valid args and rejects invalid ones
```

TypeScript server အစစ်၏ validation ကိုလည်း wire demo ဖြင့် စစ်ထားသည် — `b: "four"` ပို့လျှင် server က အောက်ပါအတိုင်း ပြန်ဖြေသည် (တကယ် run ရလဒ်) —

```json
{"result":{"content":[{"type":"text","text":"MCP error -32602: Input validation error: Invalid arguments for tool add_numbers: Expected number, received string at b"}],"isError":true},"jsonrpc":"2.0","id":4}
```

Lab ၏ simulate validation နှင့် SDK ၏ အစစ် validation နှစ်ခုလုံးသည် တူညီသော သဘောတရား — handler မ run မီ input ကို schema ဖြင့် တားဆီးခြင်း — ကို လိုက်နာသည်။

## Lab တစ်ခုလုံး run ရလဒ်

```
[PASS] All 4/4 exercises passed successfully.
```
