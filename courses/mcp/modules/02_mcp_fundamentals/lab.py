#!/usr/bin/env python3
"""Module 02 — MCP Fundamentals offline lab.

JSON-RPC 2.0 message build/parse, MCP connection lifecycle state machine,
tool discovery, input schema validation — standard library only, deterministic.
Run: python3 modules/02_mcp_fundamentals/lab.py
"""
from __future__ import annotations

import json


# ---------- JSON-RPC 2.0 helpers ----------

def build_request(id_: int, method: str, params: dict) -> str:
    return json.dumps({"jsonrpc": "2.0", "id": id_, "method": method, "params": params})


def build_notification(method: str, params: dict) -> str:
    # Notification တွင် id မပါ — အဖြေ မမျှော်လင့်ရ။
    return json.dumps({"jsonrpc": "2.0", "method": method, "params": params})


def build_result(id_: int, result: dict) -> str:
    return json.dumps({"jsonrpc": "2.0", "id": id_, "result": result})


def build_error(id_: int, code: int, message: str) -> str:
    return json.dumps({"jsonrpc": "2.0", "id": id_, "error": {"code": code, "message": message}})


def parse_message(raw: str) -> dict:
    msg = json.loads(raw)
    assert msg.get("jsonrpc") == "2.0", "jsonrpc version must be 2.0"
    if "method" in msg:
        kind = "request" if "id" in msg else "notification"
    elif "result" in msg:
        kind = "result"
    elif "error" in msg:
        kind = "error"
    else:
        raise ValueError("unrecognized JSON-RPC message")
    return {"kind": kind, "message": msg}


# ---------- Lifecycle state machine ----------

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


# ---------- Tool registry + schema validation ----------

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
        if expected == "string" and not isinstance(value, str):
            errors.append(f"field {key!r}: expected string, received {type(value).__name__}")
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
    if name == "add_numbers":
        return {"content": [{"type": "text", "text": str(args["a"] + args["b"])}]}
    raise AssertionError("unreachable")


def exercise_1() -> None:
    """JSON-RPC 2.0 message build/parse — request, notification, result, error."""
    req = build_request(1, "initialize", {"protocolVersion": "2025-06-18"})
    parsed = parse_message(req)
    assert parsed["kind"] == "request"
    assert parsed["message"]["id"] == 1
    assert parsed["message"]["method"] == "initialize"

    note = build_notification("notifications/initialized", {})
    assert parse_message(note)["kind"] == "notification"
    assert "id" not in json.loads(note)

    res = build_result(1, {"protocolVersion": "2025-06-18", "serverInfo": {"name": "lab", "version": "1.0.0"}})
    assert parse_message(res)["kind"] == "result"

    err = build_error(2, -32601, "Method not found")
    perr = parse_message(err)
    assert perr["kind"] == "error"
    assert perr["message"]["error"]["code"] == -32601

    print("  request     :", req)
    print("  notification:", note)
    print("  result      :", res)
    print("  error       :", err)
    print("[OK] exercise_1 — JSON-RPC 2.0 request/notification/result/error build and parse")


def exercise_2() -> None:
    """Connection lifecycle state machine — initialize handshake မှ close အထိ။"""
    lc = Lifecycle()
    assert lc.state == "disconnected"
    assert lc.send("initialize") == "initializing"
    assert lc.send("initialized") == "ready"
    assert lc.send("tools/list") == "ready"
    assert lc.send("tools/call") == "ready"
    assert lc.send("close") == "closed"

    # initialize မလုပ်ဘဲ tools/call ပို့လျှင် ငြင်းပယ်ရမည်။
    early = Lifecycle()
    rejected = False
    try:
        early.send("tools/call")
    except ValueError:
        rejected = True
    assert rejected, "tools/call before initialize must be rejected"

    # closed ပြီးလျှင် ပြန်ဖွင့်၍ မရ။
    reopened = False
    try:
        lc.send("initialize")
    except ValueError:
        reopened = True
    assert reopened, "closed session must not accept initialize"

    print("  lifecycle   : disconnected -> initializing -> ready -> closed")
    print("  early call  : rejected (tools/call before initialize)")
    print("[OK] exercise_2 — lifecycle state machine enforces initialize handshake order")


def exercise_3() -> None:
    """Tool discovery — tools/list result တည်ဆောက်ပြီး inputSchema ကို ဖတ်ခြင်း။"""
    tools_list = [
        {"name": name, "description": spec["description"], "inputSchema": spec["inputSchema"]}
        for name, spec in TOOLS.items()
    ]
    response = build_result(2, {"tools": tools_list})
    parsed = parse_message(response)
    assert parsed["kind"] == "result"
    tools = parsed["message"]["result"]["tools"]
    assert [t["name"] for t in tools] == ["add_numbers"]
    schema = tools[0]["inputSchema"]
    assert schema["type"] == "object"
    assert schema["required"] == ["a", "b"]
    assert schema["properties"]["a"]["type"] == "number"
    print("  tools/list  :", response)
    print("  discovered  : add_numbers (a: number, b: number, both required)")
    print("[OK] exercise_3 — tools/list discovery exposes name, description and inputSchema")


def exercise_4() -> None:
    """Input schema validation — မှန်သော call နှင့် မှားသော call နှစ်မျိုး။"""
    good = call_tool("add_numbers", {"a": 3, "b": 4})
    assert good["content"][0]["text"] == "7"
    assert "isError" not in good

    bad_type = call_tool("add_numbers", {"a": 3, "b": "four"})
    assert bad_type["isError"] is True
    assert "expected number" in bad_type["content"][0]["text"]

    missing = call_tool("add_numbers", {"a": 3})
    assert missing["isError"] is True
    assert "missing required field 'b'" in missing["content"][0]["text"]

    unknown = call_tool("no_such_tool", {})
    assert unknown["error"]["code"] == -32602

    print("  valid call  :", json.dumps(good))
    print("  wrong type  :", json.dumps(bad_type))
    print("  missing arg :", json.dumps(missing))
    print("  unknown tool:", json.dumps(unknown))
    print("[OK] exercise_4 — schema validation accepts valid args and rejects invalid ones")


def main() -> None:
    for fn in (exercise_1, exercise_2, exercise_3, exercise_4):
        fn()
    print("[PASS] All 4/4 exercises passed successfully.")


if __name__ == "__main__":
    main()
