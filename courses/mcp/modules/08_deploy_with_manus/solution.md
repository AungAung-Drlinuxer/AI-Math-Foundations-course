# Module 08 — Solutions

အဖြေ ၄ ခုလုံးသည် `lab.py` တွင် implement လုပ်ထားသည်။ အောက်ပါ code များသည် `lab.py` မှ တိုက်ရိုက် ကူးထားခြင်း ဖြစ်ပြီး run ရလဒ်များသည် ဤစက်တွင် တကယ် run ခဲ့သော output များ ဖြစ်သည်။

Run command —

```bash
cd /home/aungaung/Documents/MCP-Engineering-course
python3 modules/08_deploy_with_manus/lab.py
```

## Solution 1 — Query normalization နှင့် search URL

```python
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
```

တကယ် run ရလဒ် (`exercise_1()`) —

```text
  normalize_query('  the   lord of  the rings ') -> 'the lord of the rings'
  clamp_limit(0)=1, clamp_limit(100)=20, clamp_limit(3.7)=3
  build_search_url -> https://openlibrary.org/search.json?q=the%20lord%20of%20the%20rings&limit=3&fields=title,author_name,first_publish_year,key
[OK] exercise_1 — query normalization and search URL building
```

TypeScript ဘက်ရှိ အလားတူ logic သည် `code/src/bookfinder.ts` ၏ `normalizeQuery` / `clampLimit` / `buildSearchUrl` ဖြစ်သည် — `encodeURIComponent` ကို သုံးသည်။

## Solution 2 — Response parsing (fixture JSON)

```python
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
```

Fixture သည် 2026-12-17 တွင် live ခေါ်ခဲ့သော response ဖြစ်သည် (`q=the lord of the rings`, limit 3, `numFound` 1131)။ တကယ် run ရလဒ် (`exercise_2()`) —

```text
  fixture numFound = 1131, docs kept = 3
  first book = The Lord of the Rings / /works/OL27448W / 1954
  limit=2 caps docs to 2; malformed docs skipped; non-object payload rejected
[OK] exercise_2 — Open Library response parsing from fixture JSON
```

## Solution 3 — Result formatting

```python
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
```

တကယ် run ရလဒ် (`exercise_3()`) —

```text
1. The Lord of the Rings — J.R.R. Tolkien (1954) [/works/OL27448W]
2. The Fellowship of the Ring — J.R.R. Tolkien (1954) [/works/OL27513W]
3. The Two Towers — J.R.R. Tolkien (1954) [/works/OL27479W]
  empty list -> 'No books found.'
  missing author/year/key -> 'Unknown author (n.d.) [no-key]'
[OK] exercise_3 — result formatting with fallbacks
```

## Solution 4 — mcp.json schema validation

```python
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
```

တကယ် run ရလဒ် (`exercise_4()`) —

```text
  valid: remote https url / local command+args / localhost http demo
  rejected: mcpServers must be a non-empty object
  rejected: mcpServers must be a non-empty object
  rejected: bookfinder: remote url must use https
  rejected: bookfinder: exactly one of url / command is required
  rejected: bookfinder: args must be a list of strings
  rejected: bookfinder: env must be an object of string values
[OK] exercise_4 — mcp.json deploy config schema validation
```

## Lab တစ်ခုလုံး၏ run ရလဒ်

```text
Module 08 lab — Bookfinder deploy (offline simulation)
  normalize_query('  the   lord of  the rings ') -> 'the lord of the rings'
  clamp_limit(0)=1, clamp_limit(100)=20, clamp_limit(3.7)=3
  build_search_url -> https://openlibrary.org/search.json?q=the%20lord%20of%20the%20rings&limit=3&fields=title,author_name,first_publish_year,key
[OK] exercise_1 — query normalization and search URL building
  fixture numFound = 1131, docs kept = 3
  first book = The Lord of the Rings / /works/OL27448W / 1954
  limit=2 caps docs to 2; malformed docs skipped; non-object payload rejected
[OK] exercise_2 — Open Library response parsing from fixture JSON
1. The Lord of the Rings — J.R.R. Tolkien (1954) [/works/OL27448W]
2. The Fellowship of the Ring — J.R.R. Tolkien (1954) [/works/OL27513W]
3. The Two Towers — J.R.R. Tolkien (1954) [/works/OL27479W]
  empty list -> 'No books found.'
  missing author/year/key -> 'Unknown author (n.d.) [no-key]'
[OK] exercise_3 — result formatting with fallbacks
  valid: remote https url / local command+args / localhost http demo
  rejected: mcpServers must be a non-empty object
  rejected: mcpServers must be a non-empty object
  rejected: bookfinder: remote url must use https
  rejected: bookfinder: exactly one of url / command is required
  rejected: bookfinder: args must be a list of strings
  rejected: bookfinder: env must be an object of string values
[OK] exercise_4 — mcp.json deploy config schema validation
[PASS] All 4/4 exercises passed successfully.
```

## TypeScript demo ၏ တကယ် run ရလဒ် (live Open Library API)

```bash
cd modules/08_deploy_with_manus/code
npx tsc --noEmit        # error 0
npx tsx src/demo.ts
npx tsx src/stdio_demo.ts
```

HTTP demo (port 3908, in-process start → client run → close) —

```text
[demo] bookfinder HTTP listening on 127.0.0.1:3908
[demo] connected, session: ec5041c5-4d28-41bd-a688-d78100e12c61
[demo] TOOLS: search_books
[demo] RESULT:
Found 1131 books (source: live). Top 3:
1. The Lord of the Rings — J.R.R. Tolkien (1954) [/works/OL27448W]
2. The Fellowship of the Ring — J.R.R. Tolkien (1954) [/works/OL27513W]
3. The Two Towers — J.R.R. Tolkien (1954) [/works/OL27479W]
[demo] RESULT 2:
Found 4105 books (source: live). Top 2:
1. Harry Potter and the Philosopher's Stone — J. K. Rowling (1997) [/works/OL82563W]
2. Harry Potter and the Chamber of Secrets — J. K. Rowling (1998) [/works/OL82537W]
[demo] BOOKFINDER-DEMO-OK
```

STDIO demo —

```text
bookfinder stdio server ready
[stdio] TOOLS: search_books
[stdio] RESULT:
Found 1131 books (source: live). Top 2:
1. The Lord of the Rings — J.R.R. Tolkien (1954) [/works/OL27448W]
2. The Fellowship of the Ring — J.R.R. Tolkien (1954) [/works/OL27513W]
[stdio] BOOKFINDER-STDIO-OK
```

Docker container run (build အောင်မြင်ပြီးနောက် port 3908 သို့ host မှ ချိတ်ခြင်း) —

```text
[container] connected to http://127.0.0.1:3908/mcp
[container] TOOLS: search_books
[container] RESULT:
Found 1131 books (source: live). Top 2:
1. The Lord of the Rings — J.R.R. Tolkien (1954) [/works/OL27448W]
2. The Fellowship of the Ring — J.R.R. Tolkien (1954) [/works/OL27513W]
[container] BOOKFINDER-CONTAINER-OK
```

မှတ်ချက် — session ID သည် run တိုင်း ပြောင်းလဲသော UUID ဖြစ်သည်။ Manus နှင့် Cursor UI အဆင့်များကို account/editor မရှိသောကြောင့် ကိုယ်တိုင် မစစ်နိုင်ခဲ့ပါ — explanation ၏ Technical review notes တွင် အသေးစိတ် မှတ်ထားသည်။
