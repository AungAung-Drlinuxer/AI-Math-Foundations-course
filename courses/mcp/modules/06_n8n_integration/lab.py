#!/usr/bin/env python3
"""Module 06 — n8n MCP Integration offline lab.

Workflow-to-tool mapping, webhook payload validation, data table CRUD,
and a full tools/call pipeline simulation — standard library only, deterministic.
Run: python3 modules/06_n8n_integration/lab.py
"""
from __future__ import annotations

import json


# ---------- Exercise 1 helpers: workflow -> MCP tool mapping ----------

INSERT_SCHEMA = {
    "type": "object",
    "properties": {
        "title": {"type": "string"},
        "author": {"type": "string"},
        "year": {"type": "integer"},
    },
    "required": ["title", "author", "year"],
}

RETRIEVE_SCHEMA = {
    "type": "object",
    "properties": {"author": {"type": "string"}},
    "required": [],
}

WORKFLOWS = [
    {
        "name": "books-insert",
        "nodes": [
            {"name": "Webhook", "type": "n8n-nodes-base.webhook",
             "method": "POST", "path": "/webhook/books-insert"},
            {"name": "Insert row", "type": "n8n-nodes-base.dataTable"},
        ],
    },
    {
        "name": "books-retrieve",
        "nodes": [
            {"name": "Webhook", "type": "n8n-nodes-base.webhook",
             "method": "GET", "path": "/webhook/books-retrieve"},
            {"name": "Get rows", "type": "n8n-nodes-base.dataTable"},
        ],
    },
]


def workflow_to_tool(wf: dict) -> dict:
    webhook = next((n for n in wf["nodes"] if n["type"] == "n8n-nodes-base.webhook"), None)
    if webhook is None:
        raise ValueError(f"workflow {wf['name']} has no webhook trigger")
    noun, verb = wf["name"].split("-")
    # insert သည် row တစ်ခုတည်း ထည့်သဖြင့် singular၊ retrieve သည် plural ကို ထိန်းသည်။
    tool_name = f"insert_{noun[:-1]}" if verb == "insert" else f"{verb}_{noun}"
    schema = INSERT_SCHEMA if verb == "insert" else RETRIEVE_SCHEMA
    return {
        "name": tool_name,
        "description": f"n8n workflow \"{wf['name']}\" — {webhook['method']} {webhook['path']}",
        "inputSchema": schema,
    }


# ---------- Exercise 2 helpers: webhook payload validation ----------

def validate_book_payload(body: object) -> tuple[bool, str]:
    if not isinstance(body, dict):
        return False, "body must be a JSON object"
    title = body.get("title")
    if not isinstance(title, str) or title.strip() == "":
        return False, "title must be a non-empty string"
    author = body.get("author")
    if not isinstance(author, str) or author.strip() == "":
        return False, "author must be a non-empty string"
    year = body.get("year")
    if not isinstance(year, int) or isinstance(year, bool) or not (1 <= year <= 2100):
        return False, "year must be an integer between 1 and 2100"
    return True, ""


# ---------- Exercise 3 helpers: in-memory data table ----------

class DataTable:
    def __init__(self) -> None:
        self.rows: list[dict] = []
        self.next_id = 1

    def insert(self, title: str, author: str, year: int) -> dict:
        row = {"id": self.next_id, "title": title, "author": author, "year": year}
        self.next_id += 1
        self.rows.append(row)
        return row

    def list(self, author: str | None = None) -> list[dict]:
        if author is None:
            return list(self.rows)
        needle = author.lower()
        return [r for r in self.rows if r["author"].lower() == needle]

    def count(self) -> int:
        return len(self.rows)


# ---------- Exercise 4 helpers: tools/call pipeline ----------

def handle_webhook(method: str, path: str, table: DataTable,
                   body: dict | None = None, query: dict | None = None) -> tuple[int, dict]:
    if method == "POST" and path == "/webhook/books-insert":
        ok, err = validate_book_payload(body)
        if not ok:
            return 400, {"ok": False, "error": err}
        assert isinstance(body, dict)
        row = table.insert(body["title"], body["author"], body["year"])
        return 201, {"ok": True, "row": row}
    if method == "GET" and path == "/webhook/books-retrieve":
        rows = table.list((query or {}).get("author"))
        return 200, {"ok": True, "count": len(rows), "rows": rows}
    return 404, {"ok": False, "error": "unknown webhook path"}


def call_tool(name: str, arguments: dict, table: DataTable) -> dict:
    """MCP tools/call ကို webhook stand-in သို့ တံတားခင်း၍ ဖြေသည်။"""
    if name == "insert_book":
        status, data = handle_webhook("POST", "/webhook/books-insert", table, body=arguments)
    elif name == "retrieve_books":
        status, data = handle_webhook("GET", "/webhook/books-retrieve", table, query=arguments)
    else:
        return {"content": [{"type": "text", "text": f"Unknown tool: {name}"}], "isError": True}
    result: dict = {"content": [{"type": "text", "text": json.dumps(data)}]}
    if status >= 400:
        result["isError"] = True
    return result


def exercise_1() -> None:
    """Workflow definition နှစ်ခုကို MCP tool descriptor အဖြစ် ပြောင်းခြင်း။"""
    tools = [workflow_to_tool(wf) for wf in WORKFLOWS]
    assert [t["name"] for t in tools] == ["insert_book", "retrieve_books"]
    assert tools[0]["inputSchema"]["required"] == ["title", "author", "year"]
    assert tools[1]["inputSchema"]["required"] == []
    assert "POST /webhook/books-insert" in tools[0]["description"]
    assert "GET /webhook/books-retrieve" in tools[1]["description"]

    # Webhook trigger မပါသော workflow ကို ငြင်းပယ်ရမည်။
    rejected = False
    try:
        workflow_to_tool({"name": "no-trigger", "nodes": [
            {"name": "Insert row", "type": "n8n-nodes-base.dataTable"}]})
    except ValueError:
        rejected = True
    assert rejected, "workflow without webhook trigger must be rejected"

    for t in tools:
        print(f"  mapped      : {t['name']} — {t['description']}")
    print("  no trigger  : rejected (webhook node required)")
    print("[OK] exercise_1 — workflow-to-tool mapping names tools and attaches schemas")


def exercise_2() -> None:
    """Webhook payload validation — မှန်/မှား payload ခွဲခြားခြင်း။"""
    good = {"title": "Dune", "author": "Frank Herbert", "year": 1965}
    ok, err = validate_book_payload(good)
    assert ok and err == ""

    cases = [
        ({"title": "", "author": "A", "year": 2000}, "title must be a non-empty string"),
        ({"title": "T", "author": "A", "year": -5}, "year must be an integer between 1 and 2100"),
        ({"title": "T", "author": "A", "year": "1965"}, "year must be an integer between 1 and 2100"),
        ({"title": "T", "year": 1965}, "author must be a non-empty string"),
        ("not-an-object", "body must be a JSON object"),
    ]
    for body, expected in cases:
        ok, err = validate_book_payload(body)
        assert not ok and err == expected, f"unexpected result for {body!r}: {err!r}"
        print(f"  rejected    : {err}")
    print("  accepted    :", json.dumps(good))
    print("[OK] exercise_2 — webhook payload validation accepts valid rows and rejects bad ones")


def exercise_3() -> None:
    """Data table CRUD — insert, list, filter, count။"""
    table = DataTable()
    r1 = table.insert("Dune", "Frank Herbert", 1965)
    r2 = table.insert("Neuromancer", "William Gibson", 1984)
    r3 = table.insert("Dune Messiah", "Frank Herbert", 1969)
    assert [r1["id"], r2["id"], r3["id"]] == [1, 2, 3]
    assert table.count() == 3

    all_rows = table.list()
    assert [r["title"] for r in all_rows] == ["Dune", "Neuromancer", "Dune Messiah"]

    filtered = table.list("frank herbert")  # case-insensitive filter
    assert [r["title"] for r in filtered] == ["Dune", "Dune Messiah"]

    empty = table.list("Unknown Author")
    assert empty == []

    print("  inserted    : ids 1, 2, 3 (auto-increment)")
    print("  list all    :", json.dumps([r["title"] for r in all_rows]))
    print("  filter      : frank herbert -> Dune, Dune Messiah")
    print("  no match    : []")
    print("[OK] exercise_3 — data table insert/list/filter/count behave deterministically")


def exercise_4() -> None:
    """End-to-end — MCP tools/call JSON-RPC message မှ data table row အထိ။"""
    table = DataTable()
    tools = [workflow_to_tool(wf) for wf in WORKFLOWS]

    # tools/list response တည်ဆောက်ခြင်း။
    list_response = {"jsonrpc": "2.0", "id": 1, "result": {"tools": tools}}
    assert list_response["result"]["tools"][0]["name"] == "insert_book"

    # tools/call request — insert_book။
    request = {
        "jsonrpc": "2.0", "id": 2, "method": "tools/call",
        "params": {"name": "insert_book",
                   "arguments": {"title": "Dune", "author": "Frank Herbert", "year": 1965}},
    }
    params = request["params"]
    insert_result = call_tool(params["name"], params["arguments"], table)
    assert "isError" not in insert_result
    row = json.loads(insert_result["content"][0]["text"])["row"]
    assert row == {"id": 1, "title": "Dune", "author": "Frank Herbert", "year": 1965}

    # tools/call — retrieve_books (author filter ပါ)။
    retrieve_result = call_tool("retrieve_books", {"author": "Frank Herbert"}, table)
    data = json.loads(retrieve_result["content"][0]["text"])
    assert data["count"] == 1 and data["rows"][0]["title"] == "Dune"

    # မှားသော payload — webhook validation က isError ဖြင့် ငြင်းပယ်ရမည်။
    bad_result = call_tool("insert_book", {"title": "X", "author": "Y", "year": -5}, table)
    assert bad_result["isError"] is True
    assert table.count() == 1, "invalid payload must not create a row"

    print("  tools/call  :", json.dumps(request["params"]))
    print("  insert row  :", json.dumps(row))
    print("  retrieve    : count=1 (author=Frank Herbert)")
    print("  bad payload : isError=true, table count stays 1")
    print("[OK] exercise_4 — tools/call pipeline bridges MCP requests to webhook data table")


def main() -> None:
    for fn in (exercise_1, exercise_2, exercise_3, exercise_4):
        fn()
    print("[PASS] All 4/4 exercises passed successfully.")


if __name__ == "__main__":
    main()
