#!/usr/bin/env python3
"""Module 08 — Bookfinder deploy lab (offline, stdlib only, deterministic).

Simulates the Bookfinder MCP server logic without network:
  exercise_1 — query normalization + search URL building
  exercise_2 — Open Library response parsing (fixture JSON string)
  exercise_3 — result formatting
  exercise_4 — deploy config validation (mcp.json schema check)

Run: python3 modules/08_deploy_with_manus/lab.py
"""
from __future__ import annotations

import json
import re

# Real Open Library response captured live on 2026-12-17
# (q=the lord of the rings, limit=3). Offline fixture — no network needed.
FIXTURE_JSON = (
    '{"numFound":1131,"start":0,"numFoundExact":true,"num_found":1131,'
    '"documentation_url":"https://openlibrary.org/dev/docs/api/search",'
    '"q":"the lord of the rings","offset":null,"docs":['
    '{"author_name":["J.R.R. Tolkien"],"first_publish_year":1954,'
    '"key":"/works/OL27448W","title":"The Lord of the Rings"},'
    '{"author_name":["J.R.R. Tolkien"],"first_publish_year":1954,'
    '"key":"/works/OL27513W","title":"The Fellowship of the Ring"},'
    '{"author_name":["J.R.R. Tolkien"],"first_publish_year":1954,'
    '"key":"/works/OL27479W","title":"The Two Towers"}]}'
)

UNRESERVED = set(
    "ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789-_.!~*'()"
)


def normalize_query(raw: str) -> str:
    """Trim and collapse inner whitespace to single spaces."""
    return re.sub(r"\s+", " ", raw.strip())


def clamp_limit(limit: float) -> int:
    """Clamp the requested limit into [1, 20] (integer)."""
    return min(20, max(1, int(limit)))


def encode_query_component(text: str) -> str:
    """Percent-encode like encodeURIComponent (UTF-8 bytes, unreserved kept)."""
    out = []
    for byte in text.encode("utf-8"):
        ch = chr(byte)
        if ch in UNRESERVED:
            out.append(ch)
        else:
            out.append(f"%{byte:02X}")
    return "".join(out)


def build_search_url(query: str, limit: float) -> str:
    q = encode_query_component(normalize_query(query))
    return (
        "https://openlibrary.org/search.json"
        f"?q={q}&limit={clamp_limit(limit)}"
        "&fields=title,author_name,first_publish_year,key"
    )


def parse_search_payload(payload: object, limit: float) -> dict:
    """Parse an Open Library search payload; skip malformed docs, cap at limit."""
    if not isinstance(payload, dict):
        raise ValueError("Open Library response is not an object")
    num_found = payload.get("numFound")
    if not isinstance(num_found, int):
        num_found = 0
    docs = payload.get("docs")
    if not isinstance(docs, list):
        docs = []
    books = []
    cap = clamp_limit(limit)
    for doc in docs:
        if not isinstance(doc, dict):
            continue
        title = doc.get("title")
        if not isinstance(title, str):
            continue
        authors = doc.get("author_name")
        authors = (
            [a for a in authors if isinstance(a, str)]
            if isinstance(authors, list)
            else None
        )
        year = doc.get("first_publish_year")
        year = year if isinstance(year, int) else None
        key = doc.get("key")
        key = key if isinstance(key, str) else None
        books.append(
            {"title": title, "author_name": authors, "first_publish_year": year, "key": key}
        )
        if len(books) >= cap:
            break
    return {"numFound": num_found, "books": books}


def format_books(books: list) -> str:
    if not books:
        return "No books found."
    lines = []
    for i, b in enumerate(books, 1):
        authors = b.get("author_name")
        author = ", ".join(authors) if authors else "Unknown author"
        year = b.get("first_publish_year")
        year_text = str(year) if year is not None else "n.d."
        key = b.get("key") or "no-key"
        lines.append(f"{i}. {b['title']} — {author} ({year_text}) [{key}]")
    return "\n".join(lines)


def validate_mcp_config(config: object, require_https_remote: bool = True) -> list:
    """Schema check for a Cursor-style mcp.json deploy config.

    Rules:
      - top level is an object with a non-empty "mcpServers" object
      - each entry is an object with exactly one of "url" / "command"
      - remote url must be https (http allowed only for 127.0.0.1/localhost demo)
      - command is a non-empty string; args (if present) is a list of strings
      - env / headers (if present) are objects of string -> string
    Returns a list of error strings (empty list = valid).
    """
    errors = []
    if not isinstance(config, dict):
        return ["config must be a JSON object"]
    servers = config.get("mcpServers")
    if not isinstance(servers, dict) or not servers:
        return ["mcpServers must be a non-empty object"]
    for name, entry in servers.items():
        if not isinstance(entry, dict):
            errors.append(f"{name}: entry must be an object")
            continue
        has_url = "url" in entry
        has_cmd = "command" in entry
        if has_url == has_cmd:
            errors.append(f"{name}: exactly one of url / command is required")
            continue
        if has_url:
            url = entry["url"]
            if not isinstance(url, str) or not url:
                errors.append(f"{name}: url must be a non-empty string")
            elif require_https_remote and url.startswith("http://"):
                host = url[len("http://"):].split("/")[0].split(":")[0]
                if host not in ("127.0.0.1", "localhost"):
                    errors.append(f"{name}: remote url must use https")
            elif not url.startswith(("https://", "http://")):
                errors.append(f"{name}: url must start with https:// or http://")
        if has_cmd:
            cmd = entry["command"]
            if not isinstance(cmd, str) or not cmd.strip():
                errors.append(f"{name}: command must be a non-empty string")
            if "args" in entry:
                args = entry["args"]
                if not isinstance(args, list) or not all(isinstance(a, str) for a in args):
                    errors.append(f"{name}: args must be a list of strings")
        for field in ("env", "headers"):
            if field in entry:
                val = entry[field]
                if not isinstance(val, dict) or not all(
                    isinstance(k, str) and isinstance(v, str) for k, v in val.items()
                ):
                    errors.append(f"{name}: {field} must be an object of string values")
    return errors


def exercise_1() -> None:
    assert normalize_query("  the   lord of  the rings ") == "the lord of the rings"
    assert normalize_query("harry\tpotter\n") == "harry potter"
    assert clamp_limit(0) == 1
    assert clamp_limit(100) == 20
    assert clamp_limit(3.7) == 3
    url = build_search_url("  the   lord of  the rings ", 3)
    expected = (
        "https://openlibrary.org/search.json?q=the%20lord%20of%20the%20rings"
        "&limit=3&fields=title,author_name,first_publish_year,key"
    )
    assert url == expected, url
    assert build_search_url("harry potter", 2).startswith(
        "https://openlibrary.org/search.json?q=harry%20potter&limit=2"
    )
    print("  normalize_query('  the   lord of  the rings ') -> 'the lord of the rings'")
    print("  clamp_limit(0)=1, clamp_limit(100)=20, clamp_limit(3.7)=3")
    print(f"  build_search_url -> {url}")
    print("[OK] exercise_1 — query normalization and search URL building")


def exercise_2() -> None:
    parsed = parse_search_payload(json.loads(FIXTURE_JSON), 3)
    assert parsed["numFound"] == 1131
    assert len(parsed["books"]) == 3
    first = parsed["books"][0]
    assert first["title"] == "The Lord of the Rings"
    assert first["author_name"] == ["J.R.R. Tolkien"]
    assert first["first_publish_year"] == 1954
    assert first["key"] == "/works/OL27448W"
    capped = parse_search_payload(json.loads(FIXTURE_JSON), 2)
    assert len(capped["books"]) == 2
    messy = {
        "numFound": 4,
        "docs": [
            {"title": "Valid Book", "author_name": ["A", 5], "key": "/works/OL1W"},
            {"author_name": ["No Title"]},
            "not-an-object",
            {"title": "Second", "first_publish_year": "1999"},
        ],
    }
    clean = parse_search_payload(messy, 10)
    assert len(clean["books"]) == 2
    assert clean["books"][0]["author_name"] == ["A"]
    assert clean["books"][1]["first_publish_year"] is None
    try:
        parse_search_payload("not an object", 3)
        raise AssertionError("expected ValueError")
    except ValueError:
        pass
    print(f"  fixture numFound = {parsed['numFound']}, docs kept = {len(parsed['books'])}")
    print(f"  first book = {first['title']} / {first['key']} / {first['first_publish_year']}")
    print("  limit=2 caps docs to 2; malformed docs skipped; non-object payload rejected")
    print("[OK] exercise_2 — Open Library response parsing from fixture JSON")


def exercise_3() -> None:
    parsed = parse_search_payload(json.loads(FIXTURE_JSON), 3)
    text = format_books(parsed["books"])
    expected = (
        "1. The Lord of the Rings — J.R.R. Tolkien (1954) [/works/OL27448W]\n"
        "2. The Fellowship of the Ring — J.R.R. Tolkien (1954) [/works/OL27513W]\n"
        "3. The Two Towers — J.R.R. Tolkien (1954) [/works/OL27479W]"
    )
    assert text == expected, text
    assert format_books([]) == "No books found."
    sparse = [{"title": "Untitled Draft", "author_name": None, "first_publish_year": None, "key": None}]
    assert format_books(sparse) == "1. Untitled Draft — Unknown author (n.d.) [no-key]"
    print(text)
    print("  empty list -> 'No books found.'")
    print("  missing author/year/key -> 'Unknown author (n.d.) [no-key]'")
    print("[OK] exercise_3 — result formatting with fallbacks")


def exercise_4() -> None:
    remote = {
        "mcpServers": {
            "bookfinder": {"url": "https://bookfinder.example.com/mcp"}
        }
    }
    local_stdio = {
        "mcpServers": {
            "bookfinder": {
                "command": "node",
                "args": ["--import", "tsx", "src/stdio_server.ts"],
            }
        }
    }
    local_http = {
        "mcpServers": {"bookfinder": {"url": "http://127.0.0.1:3908/mcp"}}
    }
    assert validate_mcp_config(remote) == []
    assert validate_mcp_config(local_stdio) == []
    assert validate_mcp_config(local_http) == []
    bad_cases = [
        ({}, ["mcpServers must be a non-empty object"]),
        ({"mcpServers": {}}, ["mcpServers must be a non-empty object"]),
        (
            {"mcpServers": {"bookfinder": {"url": "http://bookfinder.example.com/mcp"}}},
            ["bookfinder: remote url must use https"],
        ),
        (
            {"mcpServers": {"bookfinder": {"url": "https://x.example/mcp", "command": "node"}}},
            ["bookfinder: exactly one of url / command is required"],
        ),
        (
            {"mcpServers": {"bookfinder": {"command": "node", "args": "src/stdio_server.ts"}}},
            ["bookfinder: args must be a list of strings"],
        ),
        (
            {"mcpServers": {"bookfinder": {"url": "https://x.example/mcp", "env": {"K": 1}}}},
            ["bookfinder: env must be an object of string values"],
        ),
    ]
    for config, expected_errors in bad_cases:
        got = validate_mcp_config(config)
        assert got == expected_errors, (config, got)
    print("  valid: remote https url / local command+args / localhost http demo")
    for config, expected_errors in bad_cases:
        print(f"  rejected: {expected_errors[0]}")
    print("[OK] exercise_4 — mcp.json deploy config schema validation")


def main() -> None:
    print("Module 08 lab — Bookfinder deploy (offline simulation)")
    exercise_1()
    exercise_2()
    exercise_3()
    exercise_4()
    print("[PASS] All 4/4 exercises passed successfully.")


if __name__ == "__main__":
    main()
