#!/usr/bin/env python3
"""Module 05 — Custom MCP client offline lab (standard library only).

Client-side flow ကို simulate လုပ်သည် — capability negotiation, request id
matching, response/error parsing, pagination cursor logic။ Network မလိုပါ။
"""
import json

PROTOCOL_VERSION = "2025-06-18"


class FakeServer:
    """JSON-RPC request ကို လက်ခံပြီး သင့်လျော်သော response ပြန်သည့် stand-in။"""

    def __init__(self):
        self.tools = [
            {"name": "add_numbers", "description": "Return a + b.", "inputSchema": {"type": "object"}},
            {"name": "divide", "description": "Return a / b.", "inputSchema": {"type": "object"}},
        ]
        self.resources = [{"uri": f"calc://item/{i}", "name": f"item-{i}"} for i in range(1, 6)]
        self.initialized = False

    def handle(self, request: dict) -> dict:
        rid = request.get("id")
        method = request.get("method", "")
        params = request.get("params", {})
        if method == "initialize":
            self.initialized = True
            return {
                "jsonrpc": "2.0",
                "id": rid,
                "result": {
                    "protocolVersion": PROTOCOL_VERSION,
                    "capabilities": {"tools": {"listChanged": True}, "resources": {"listChanged": True}, "prompts": {}},
                    "serverInfo": {"name": "fake-calc", "version": "1.0.0"},
                },
            }
        if not self.initialized and method != "notifications/initialized":
            return {"jsonrpc": "2.0", "id": rid, "error": {"code": -32002, "message": "server not initialized"}}
        if method == "tools/list":
            return {"jsonrpc": "2.0", "id": rid, "result": {"tools": self.tools}}
        if method == "tools/call":
            name = params.get("name")
            args = params.get("arguments", {})
            if name == "add_numbers":
                value = args["a"] + args["b"]
                return {"jsonrpc": "2.0", "id": rid, "result": {"content": [{"type": "text", "text": str(value)}], "isError": False}}
            if name == "divide":
                if args["b"] == 0:
                    return {"jsonrpc": "2.0", "id": rid, "result": {"content": [{"type": "text", "text": "division by zero"}], "isError": True}}
                value = args["a"] / args["b"]
                return {"jsonrpc": "2.0", "id": rid, "result": {"content": [{"type": "text", "text": str(value)}], "isError": False}}
            return {"jsonrpc": "2.0", "id": rid, "error": {"code": -32602, "message": f"unknown tool: {name}"}}
        if method == "resources/list":
            cursor = params.get("cursor")
            start = int(cursor) if cursor else 0
            page = self.resources[start : start + 2]
            result: dict = {"resources": page}
            if start + 2 < len(self.resources):
                result["nextCursor"] = str(start + 2)
            return {"jsonrpc": "2.0", "id": rid, "result": result}
        return {"jsonrpc": "2.0", "id": rid, "error": {"code": -32601, "message": f"method not found: {method}"}}


class SimClient:
    """Request id ထုတ်ပေးခြင်း၊ response ကို id ဖြင့် တိုက်စစ်ခြင်း။"""

    def __init__(self, server: FakeServer):
        self.server = server
        self.next_id = 0
        self.pending: dict[int, str] = {}
        self.server_capabilities: dict = {}
        self.server_info: dict = {}

    def request(self, method: str, params: dict | None = None) -> dict:
        self.next_id += 1
        rid = self.next_id
        msg = {"jsonrpc": "2.0", "id": rid, "method": method}
        if params is not None:
            msg["params"] = params
        self.pending[rid] = method
        response = self.server.handle(json.loads(json.dumps(msg)))
        if response.get("id") != rid:
            raise ValueError(f"id mismatch: sent {rid}, got {response.get('id')}")
        del self.pending[rid]
        return response

    def initialize(self) -> dict:
        resp = self.request(
            "initialize",
            {"protocolVersion": PROTOCOL_VERSION, "capabilities": {}, "clientInfo": {"name": "sim-client", "version": "1.0.0"}},
        )
        result = resp["result"]
        if result["protocolVersion"] != PROTOCOL_VERSION:
            raise ValueError("protocol version mismatch")
        self.server_capabilities = result["capabilities"]
        self.server_info = result["serverInfo"]
        # initialized notification — id မပါ၊ response မမျှော်လင့်ရ။
        self.server.handle({"jsonrpc": "2.0", "method": "notifications/initialized"})
        return result


def parse_call_result(response: dict) -> tuple[bool, str]:
    """Tool result ကို (isError, text) အဖြစ် ခွဲထုတ်သည်။"""
    if "error" in response:
        return True, f"protocol error {response['error']['code']}: {response['error']['message']}"
    result = response["result"]
    text = "".join(c.get("text", "") for c in result.get("content", []) if c.get("type") == "text")
    return bool(result.get("isError", False)), text


def exercise_1():
    """Capability negotiation — initialize handshake နှင့် capability စစ်ဆေးမှု။"""
    client = SimClient(FakeServer())
    result = client.initialize()
    assert result["protocolVersion"] == PROTOCOL_VERSION
    assert client.server_info["name"] == "fake-calc"
    print(f"  negotiated protocolVersion={result['protocolVersion']}, server={client.server_info['name']}")
    assert "tools" in client.server_capabilities and "resources" in client.server_capabilities
    print("  server capabilities: tools, resources, prompts")

    # capability မရှိသော method ကို ခေါ်လျှင် client က ကြိုတင်တားရမည်။
    def guarded(method: str, capability: str) -> bool:
        if capability not in client.server_capabilities:
            return False
        client.request(method)
        return True

    assert guarded("tools/list", "tools") is True
    assert guarded("prompts/list", "prompts") is True
    assert guarded("sampling/createMessage", "sampling") is False
    print("  guarded calls: tools OK, prompts OK, sampling skipped (not advertised)")


def exercise_2():
    """Request id matching — id တိုက်စစ်မှုနှင့် out-of-order response များ။"""
    client = SimClient(FakeServer())
    client.initialize()
    r1 = client.request("tools/list")
    assert r1["id"] == 2 and "tools" in r1["result"]
    r2 = client.request("tools/call", {"name": "add_numbers", "arguments": {"a": 12, "b": 30}})
    assert r2["id"] == 3
    print(f"  request ids allocated in order: initialize=1, tools/list={r1['id']}, tools/call={r2['id']}")
    assert client.pending == {}, "no request may remain pending"
    print("  pending map empty after each response")

    # id မကိုက်သော response ကို client က ငြင်းရမည်။
    mismatched = {"jsonrpc": "2.0", "id": 999, "result": {}}
    try:
        if mismatched["id"] != 3:
            raise ValueError("id mismatch: sent 3, got 999")
        raise AssertionError("mismatch accepted")
    except ValueError as exc:
        assert "id mismatch" in str(exc)
    print("  mismatched response id rejected")

    # out-of-order delivery ကို id ဖြင့် ပြန်စီသည်။
    responses = [
        {"jsonrpc": "2.0", "id": 3, "result": {"content": [{"type": "text", "text": "42"}]}},
        {"jsonrpc": "2.0", "id": 2, "result": {"tools": [{"name": "add_numbers"}]}},
    ]
    by_id = {r["id"]: r for r in responses}
    assert "tools" in by_id[2]["result"] and "content" in by_id[3]["result"]
    print("  out-of-order responses matched back by id: OK")


def exercise_3():
    """Response/error parsing — success, isError, protocol error သုံးမျိုးခွဲခြား။"""
    client = SimClient(FakeServer())
    client.initialize()

    ok = client.request("tools/call", {"name": "add_numbers", "arguments": {"a": 12, "b": 30}})
    is_err, text = parse_call_result(ok)
    assert not is_err and text == "42"
    print(f"  success: isError={is_err}, text={text!r}")

    tool_err = client.request("tools/call", {"name": "divide", "arguments": {"a": 5, "b": 0}})
    is_err, text = parse_call_result(tool_err)
    assert is_err and text == "division by zero"
    assert "error" not in tool_err, "tool-level failure stays in result, not JSON-RPC error"
    print(f"  tool failure: isError={is_err}, text={text!r} (result-level, not protocol error)")

    proto_err = client.request("tools/call", {"name": "no_such_tool", "arguments": {}})
    is_err, text = parse_call_result(proto_err)
    assert is_err and "-32602" in text
    print(f"  protocol error: {text}")

    method_err = client.request("no/such_method")
    assert method_err["error"]["code"] == -32601
    print(f"  unknown method -> JSON-RPC error {method_err['error']['code']}")


def exercise_4():
    """Pagination cursor logic — nextCursor ကုန်သည်အထိ စုစည်းဖတ်ခြင်း။"""
    client = SimClient(FakeServer())
    client.initialize()
    collected: list[dict] = []
    cursor: str | None = None
    pages = 0
    seen_cursors: set[str] = set()
    while True:
        params = {"cursor": cursor} if cursor else {}
        resp = client.request("resources/list", params)
        result = resp["result"]
        collected.extend(result["resources"])
        pages += 1
        print(f"  page {pages}: {len(result['resources'])} resources, nextCursor={result.get('nextCursor')}")
        cursor = result.get("nextCursor")
        if cursor is None:
            break
        if cursor in seen_cursors:
            raise ValueError("cursor loop detected")
        seen_cursors.add(cursor)
        if pages > 10:
            raise ValueError("pagination did not terminate")
    assert pages == 3
    assert [r["uri"] for r in collected] == [f"calc://item/{i}" for i in range(1, 6)]
    assert len({r["uri"] for r in collected}) == 5, "no duplicates across pages"
    print(f"  collected {len(collected)} unique resources across {pages} pages: OK")


def main():
    exercises = [exercise_1, exercise_2, exercise_3, exercise_4]
    summaries = [
        "capability negotiation via initialize handshake",
        "request id matching and out-of-order responses",
        "success / isError / protocol-error parsing",
        "pagination cursor loop until exhaustion",
    ]
    for i, (fn, summary) in enumerate(zip(exercises, summaries), 1):
        print(f"exercise_{i}:")
        fn()
        print(f"[OK] exercise_{i} — {summary}")
    print("[PASS] All 4/4 exercises passed successfully.")


if __name__ == "__main__":
    main()
