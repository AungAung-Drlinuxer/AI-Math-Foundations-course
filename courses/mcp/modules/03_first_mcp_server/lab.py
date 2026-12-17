#!/usr/bin/env python3
"""Module 03 — First MCP Server offline lab.

Calculator tool handler logic, JSON-RPC tools/call dispatch,
zod-style schema validation, history resource + prompt rendering.
Standard library only, deterministic.
Run: python3 modules/03_first_mcp_server/lab.py
"""
from __future__ import annotations

import json


# ---------- zod-style schema validation (simulate) ----------

def z_number(value: object) -> tuple[bool, str]:
    if isinstance(value, bool) or not isinstance(value, (int, float)):
        return False, f"Expected number, received {type(value).__name__}"
    return True, ""


def z_string(value: object) -> tuple[bool, str]:
    if not isinstance(value, str):
        return False, f"Expected string, received {type(value).__name__}"
    return True, ""


# inputSchema — { a: z.number(), b: z.number() } ၏ simulate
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


# ---------- Calculator handlers ----------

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


def handle_subtract(args: dict) -> dict:
    result = args["a"] - args["b"]
    record("subtract", args["a"], args["b"], result)
    return {"content": [{"type": "text", "text": str(result)}]}


def handle_multiply(args: dict) -> dict:
    result = args["a"] * args["b"]
    record("multiply", args["a"], args["b"], result)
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


TOOLS = {
    "add": (NUMBER_PAIR_SCHEMA, handle_add),
    "subtract": (NUMBER_PAIR_SCHEMA, handle_subtract),
    "multiply": (NUMBER_PAIR_SCHEMA, handle_multiply),
    "divide": (NUMBER_PAIR_SCHEMA, handle_divide),
}


# ---------- JSON-RPC tools/call dispatch ----------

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


def exercise_1() -> None:
    """Calculator handler logic — tool လေးခုနှင့် divide-by-zero guard။"""
    assert handle_add({"a": 12, "b": 30})["content"][0]["text"] == "42"
    assert handle_subtract({"a": 50, "b": 8})["content"][0]["text"] == "42"
    assert handle_multiply({"a": 6, "b": 7})["content"][0]["text"] == "42"
    assert handle_divide({"a": 144, "b": 12})["content"][0]["text"] == "12.0"

    zero = handle_divide({"a": 5, "b": 0})
    assert zero["isError"] is True
    assert zero["content"][0]["text"] == "Division by zero is not allowed."

    print("  add(12, 30)      = 42")
    print("  subtract(50, 8)  = 42")
    print("  multiply(6, 7)   = 42")
    print("  divide(144, 12)  = 12.0")
    print("  divide(5, 0)     -> isError: Division by zero is not allowed.")
    print("[OK] exercise_1 — calculator handlers compute results and guard divide-by-zero")


def exercise_2() -> None:
    """JSON-RPC tools/call dispatch — request မှ handler သို့ လမ်းကြောင်းချခြင်း။"""
    req = {"jsonrpc": "2.0", "id": 7, "method": "tools/call",
           "params": {"name": "multiply", "arguments": {"a": 6, "b": 7}}}
    res = dispatch_tools_call(req)
    assert res["id"] == 7
    assert res["result"]["content"][0]["text"] == "42"

    unknown = dispatch_tools_call(
        {"jsonrpc": "2.0", "id": 8, "method": "tools/call",
         "params": {"name": "power", "arguments": {"a": 2, "b": 3}}}
    )
    assert unknown["error"]["code"] == -32602
    assert "Unknown tool: power" in unknown["error"]["message"]

    print("  request :", json.dumps(req))
    print("  response:", json.dumps(res))
    print("  unknown :", json.dumps(unknown))
    print("[OK] exercise_2 — tools/call dispatch routes to handler and rejects unknown tools")


def exercise_3() -> None:
    """zod-style schema validation — type, required, unknown field စစ်ခြင်း။"""
    assert validate(NUMBER_PAIR_SCHEMA, {"a": 1, "b": 2}) == []

    wrong = validate(NUMBER_PAIR_SCHEMA, {"a": "x", "b": 2})
    assert wrong == ["Expected number, received str at a"]

    missing = validate(NUMBER_PAIR_SCHEMA, {"a": 1})
    assert missing == ["missing required field 'b'"]

    extra = validate(NUMBER_PAIR_SCHEMA, {"a": 1, "b": 2, "c": 3})
    assert extra == ["unknown field 'c'"]

    # bool သည် Python တွင် int ၏ subclass ဖြစ်သော်လည်း zod ၏ number မဟုတ် — ငြင်းရမည်။
    boolean = validate(NUMBER_PAIR_SCHEMA, {"a": True, "b": 2})
    assert boolean == ["Expected number, received bool at a"]

    bad_call = dispatch_tools_call(
        {"jsonrpc": "2.0", "id": 9, "method": "tools/call",
         "params": {"name": "add", "arguments": {"a": "x", "b": 2}}}
    )
    assert bad_call["result"]["isError"] is True

    print("  valid args   : accepted")
    print("  wrong type   :", wrong[0])
    print("  missing field:", missing[0])
    print("  unknown field:", extra[0])
    print("  bool as number:", boolean[0])
    print("[OK] exercise_3 — schema validation checks types, required and unknown fields")


def exercise_4() -> None:
    """History resource + calc_prompt — resource read နှင့် prompt rendering။"""
    # Exercise 1 နှင့် 2 မှ မှတ်တမ်းများ စုစည်းထားပြီး ဖြစ်သည်။
    snapshot = json.loads(json.dumps(HISTORY))
    assert len(snapshot) >= 5
    assert snapshot[0] == {"id": 1, "op": "add", "a": 12, "b": 30, "result": 42}
    assert all(entry["op"] in {"add", "subtract", "multiply", "divide"} for entry in snapshot)
    # divide-by-zero သည် history ထဲ မဝင်ရ။
    assert not any(entry["op"] == "divide" and entry["b"] == 0 for entry in snapshot)

    resource = {
        "contents": [{"uri": "calc://history", "mimeType": "application/json",
                      "text": json.dumps(HISTORY)}]
    }
    assert json.loads(resource["contents"][0]["text"]) == HISTORY

    expression = "(12 + 30) / 6"
    prompt = {
        "messages": [{
            "role": "user",
            "content": {"type": "text",
                        "text": f"Compute the expression {expression} step by step using the calculator tools, then state the final result."},
        }]
    }
    assert expression in prompt["messages"][0]["content"]["text"]
    assert prompt["messages"][0]["role"] == "user"

    print("  history entries:", len(snapshot))
    print("  first entry    :", json.dumps(snapshot[0]))
    print("  resource uri   : calc://history (application/json)")
    print("  prompt text    :", prompt["messages"][0]["content"]["text"])
    print("[OK] exercise_4 — history resource records successful calls and prompt renders")


def main() -> None:
    for fn in (exercise_1, exercise_2, exercise_3, exercise_4):
        fn()
    print("[PASS] All 4/4 exercises passed successfully.")


if __name__ == "__main__":
    main()
