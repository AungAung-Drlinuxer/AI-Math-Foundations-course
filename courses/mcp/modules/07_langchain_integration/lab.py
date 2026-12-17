#!/usr/bin/env python3
"""Module 07 — LangChain MCP Integration offline lab.

Adapter schema conversion, authenticated connection config, tool-call message
dispatch, and the agent loop state machine — standard library only, deterministic.
Run: python3 modules/07_langchain_integration/lab.py
"""
from __future__ import annotations

import base64
import hashlib
import hmac
import json


# ---------- Exercise 1 helpers: MCP tool -> LangChain tool conversion ----------

MCP_TOOLS = [
    {
        "name": "search_books",
        "description": "Search the book catalog by a case-insensitive title substring.",
        "inputSchema": {
            "type": "object",
            "properties": {"query": {"type": "string", "minLength": 1}},
            "required": ["query"],
            "additionalProperties": False,
            "$schema": "http://json-schema.org/draft-07/schema#",
        },
    },
    {
        "name": "list_authors",
        "description": "List the distinct authors in the book catalog.",
        "inputSchema": {
            "type": "object",
            "properties": {},
            "$schema": "http://json-schema.org/draft-07/schema#",
        },
    },
]


def convert_tool(mcp_tool: dict) -> dict:
    """langchain-mcp-adapters ၏ conversion ကို simulate — schema ကို ပြောင်းလဲမှုမရှိဘဲ တိုက်ရိုက်လွှဲသည်။"""
    return {
        "name": mcp_tool["name"],
        "description": mcp_tool["description"],
        "schema": mcp_tool["inputSchema"],
    }


# ---------- Exercise 2 helpers: JWT sign/verify (HS256, stdlib) ----------

def b64url(data: bytes) -> str:
    return base64.urlsafe_b64encode(data).rstrip(b"=").decode()


def b64url_decode(s: str) -> bytes:
    return base64.urlsafe_b64decode(s + "=" * (-len(s) % 4))


def sign_jwt(payload: dict, secret: str) -> str:
    header = {"alg": "HS256", "typ": "JWT"}
    h = b64url(json.dumps(header, separators=(",", ":")).encode())
    p = b64url(json.dumps(payload, separators=(",", ":")).encode())
    sig = hmac.new(secret.encode(), f"{h}.{p}".encode(), hashlib.sha256).digest()
    return f"{h}.{p}.{b64url(sig)}"


def verify_jwt(token: str, secret: str) -> dict:
    h, p, s = token.split(".")
    expected = hmac.new(secret.encode(), f"{h}.{p}".encode(), hashlib.sha256).digest()
    if not hmac.compare_digest(b64url_decode(s), expected):
        raise ValueError("bad signature")
    return json.loads(b64url_decode(p))


def build_client_config(url: str, token: str) -> dict:
    """MultiServerMCPClient({mcpServers: {...}}) config ပုံစံ။"""
    return {"mcpServers": {"bookfinder": {"url": url,
                                          "headers": {"Authorization": f"Bearer {token}"}}}}


# ---------- Exercise 3 helpers: tool-call message dispatch ----------

CATALOG = [
    {"title": "Dune", "author": "Frank Herbert", "year": 1965},
    {"title": "Dune Messiah", "author": "Frank Herbert", "year": 1969},
    {"title": "Neuromancer", "author": "William Gibson", "year": 1984},
    {"title": "Snow Crash", "author": "Neal Stephenson", "year": 1992},
]


def run_tool(name: str, args: dict) -> str:
    if name == "search_books":
        q = args["query"].lower()
        matches = [b for b in CATALOG if q in b["title"].lower()]
        return json.dumps({"count": len(matches), "books": matches})
    if name == "list_authors":
        return json.dumps({"authors": sorted({b["author"] for b in CATALOG})})
    raise ValueError(f"unknown tool {name!r}")


def dispatch_tool_calls(ai_message: dict) -> list[dict]:
    """AI message ၏ tool_calls တစ်ခုချင်းကို ToolMessage အဖြစ် ပြန်ဖြေခြင်း။"""
    messages = []
    for call in ai_message.get("tool_calls", []):
        try:
            content = run_tool(call["name"], call["args"])
        except ValueError as exc:
            content = json.dumps({"error": str(exc)})
        messages.append({
            "type": "tool",
            "tool_call_id": call["id"],
            "name": call["name"],
            "content": content,
        })
    return messages


# ---------- Exercise 4 helpers: agent loop state machine ----------

class FakeToolCallingModel:
    """Scripted turn များ — turn တစ်ခုစီသည် tool_calls list တစ်ခု ဖြစ်သည်။"""

    def __init__(self, tool_calls: list[list[dict]]) -> None:
        self.tool_calls = tool_calls
        self.turn = 0

    def invoke(self, messages: list[dict]) -> dict:
        calls = self.tool_calls[self.turn] if self.turn < len(self.tool_calls) else []
        self.turn += 1
        return {"type": "ai", "content": "scripted", "tool_calls": calls}


def run_agent(human_text: str, model: FakeToolCallingModel, max_turns: int = 8) -> list[dict]:
    messages: list[dict] = [{"type": "human", "content": human_text}]
    state = "model"
    for _ in range(max_turns):
        if state == "model":
            ai = model.invoke(messages)
            messages.append(ai)
            # tool_calls ပါလျှင် tools state သို့၊ မပါလျှင် final answer ဖြစ်၍ ရပ်သည်။
            state = "tools" if ai["tool_calls"] else "done"
        elif state == "tools":
            messages.extend(dispatch_tool_calls(messages[-1]))
            state = "model"
        else:
            break
    assert state == "done", "agent must end with a final answer"
    return messages


def exercise_1() -> None:
    """MCP inputSchema (JSON Schema) ကို LangChain tool schema အဖြစ် ပြောင်းခြင်း။"""
    converted = [convert_tool(t) for t in MCP_TOOLS]
    assert [t["name"] for t in converted] == ["search_books", "list_authors"]
    # Adapter သည် schema ကို ပြုပြင်မှုမရှိဘဲ တိုက်ရိုက်လွှဲသည်။
    assert converted[0]["schema"] == MCP_TOOLS[0]["inputSchema"]
    assert converted[0]["schema"]["required"] == ["query"]
    assert converted[1]["schema"]["properties"] == {}
    assert converted[1]["schema"]["$schema"] == "http://json-schema.org/draft-07/schema#"
    for t in converted:
        print(f"  converted   : {t['name']} — required={t['schema'].get('required', [])}")
    print("  passthrough : inputSchema -> tool.schema (JSON Schema draft-07 unchanged)")
    print("[OK] exercise_1 — adapter conversion maps MCP tools to LangChain tool schemas")


def exercise_2() -> None:
    """Authenticated connection — JWT sign/verify နှင့် client config တည်ဆောက်ခြင်း။"""
    secret = "course-local-demo-secret"
    token = sign_jwt({"sub": "langchain-demo", "scope": "read"}, secret)
    payload = verify_jwt(token, secret)
    assert payload["sub"] == "langchain-demo" and payload["scope"] == "read"

    # Secret မှားလျှင် verify ကျရှုံးရမည်။
    rejected = False
    try:
        verify_jwt(token, "wrong-secret")
    except ValueError:
        rejected = True
    assert rejected, "wrong secret must fail verification"

    config = build_client_config("http://127.0.0.1:3907/mcp", token)
    server_cfg = config["mcpServers"]["bookfinder"]
    assert server_cfg["url"] == "http://127.0.0.1:3907/mcp"
    assert server_cfg["headers"]["Authorization"] == f"Bearer {token}"

    print("  jwt payload :", json.dumps(payload))
    print("  bad secret  : rejected (bad signature)")
    print("  config      : mcpServers.bookfinder.url + Authorization Bearer header")
    print("[OK] exercise_2 — authenticated client config carries a verifiable Bearer token")


def exercise_3() -> None:
    """Tool-call dispatch — AI message ၏ tool_calls ကို ToolMessage အဖြစ် ဖြေခြင်း။"""
    ai = {
        "type": "ai",
        "content": "",
        "tool_calls": [
            {"name": "search_books", "args": {"query": "dune"}, "id": "call_1", "type": "tool_call"},
            {"name": "list_authors", "args": {}, "id": "call_2", "type": "tool_call"},
        ],
    }
    replies = dispatch_tool_calls(ai)
    assert [m["tool_call_id"] for m in replies] == ["call_1", "call_2"]
    assert all(m["type"] == "tool" for m in replies)
    search_data = json.loads(replies[0]["content"])
    assert search_data["count"] == 2
    assert [b["title"] for b in search_data["books"]] == ["Dune", "Dune Messiah"]
    authors_data = json.loads(replies[1]["content"])
    assert authors_data["authors"] == ["Frank Herbert", "Neal Stephenson", "William Gibson"]

    # Unknown tool — error content ဖြင့် ဖြေပြီး loop မပျက်ရ။
    bad = dispatch_tool_calls({"type": "ai", "tool_calls": [
        {"name": "no_such_tool", "args": {}, "id": "call_3", "type": "tool_call"}]})
    assert "unknown tool" in json.loads(bad[0]["content"])["error"]

    print("  call_1      : search_books(dune) -> count=2")
    print("  call_2      : list_authors -> 3 authors")
    print("  call_3      : no_such_tool -> error ToolMessage (loop survives)")
    print("[OK] exercise_3 — tool-call dispatch pairs every call id with a ToolMessage")


def exercise_4() -> None:
    """Agent loop — human -> ai(tool_calls) -> tool -> ai(final) state machine။"""
    model = FakeToolCallingModel(tool_calls=[
        [{"name": "search_books", "args": {"query": "dune"}, "id": "call_1", "type": "tool_call"}],
        [],
    ])
    messages = run_agent("Find books whose title contains dune", model)
    kinds = [m["type"] for m in messages]
    assert kinds == ["human", "ai", "tool", "ai"], kinds
    assert messages[1]["tool_calls"][0]["id"] == "call_1"
    assert messages[2]["tool_call_id"] == "call_1"
    assert messages[3]["tool_calls"] == []

    # Tool call နှစ်ဆင့် loop — search ပြီး authors ထပ်ခေါ်သည့် ဇာတ်ကွက်။
    two_step = FakeToolCallingModel(tool_calls=[
        [{"name": "search_books", "args": {"query": "snow"}, "id": "call_1", "type": "tool_call"}],
        [{"name": "list_authors", "args": {}, "id": "call_2", "type": "tool_call"}],
        [],
    ])
    msgs2 = run_agent("Two-step lookup", two_step)
    assert [m["type"] for m in msgs2] == ["human", "ai", "tool", "ai", "tool", "ai"]

    print("  sequence 1  : human -> ai -> tool -> ai (single tool call)")
    print("  sequence 2  : human -> ai -> tool -> ai -> tool -> ai (two turns)")
    print("  stop rule   : ai message without tool_calls ends the loop")
    print("[OK] exercise_4 — agent loop alternates model and tools until a final answer")


def main() -> None:
    for fn in (exercise_1, exercise_2, exercise_3, exercise_4):
        fn()
    print("[PASS] All 4/4 exercises passed successfully.")


if __name__ == "__main__":
    main()
