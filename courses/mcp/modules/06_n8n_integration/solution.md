# Module 06 — Solutions

အဖြေ ၄ ခု။ Code အားလုံးသည် `modules/06_n8n_integration/lab.py` နှင့် `code/src/` ထဲတွင်
ရှိပြီးသား ဖြစ်သည်။ အောက်ပါ output အားလုံးသည် တကယ် run ရလဒ်များ ဖြစ်သည်။

Run command များ —

```bash
cd /home/aungaung/Documents/MCP-Engineering-course
python3 modules/06_n8n_integration/lab.py
cd modules/06_n8n_integration/code
npx tsc --noEmit        # error 0
npx tsx src/main.ts     # N8N-MCP-DEMO-OK
```

## Solution 1 — Workflow မှ MCP tool သို့ mapping

`lab.py` မှ mapping function —

```python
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
```

တကယ် run ရလဒ် (`exercise_1`) —

```text
  mapped      : insert_book — n8n workflow "books-insert" — POST /webhook/books-insert
  mapped      : retrieve_books — n8n workflow "books-retrieve" — GET /webhook/books-retrieve
  no trigger  : rejected (webhook node required)
[OK] exercise_1 — workflow-to-tool mapping names tools and attaches schemas
```

အဓိကအချက် — verb/noun ခွဲခြင်းက အမည်ပေးစည်းမျဉ်းကို ရှင်းလင်းစေသည်။ Insert သည် row
တစ်ခုတည်း ထည့်သဖြင့် singular `insert_book`၊ retrieve သည် row များစွာ ပြန်ပေးသဖြင့်
plural `retrieve_books` ဖြစ်သည်။ Webhook trigger မပါသော workflow သည် tool ဖြစ်မလာနိုင်သဖြင့်
ငြင်းပယ်သည်။

## Solution 2 — Webhook payload validation

`lab.py` မှ validator —

```python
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
```

တကယ် run ရလဒ် (`exercise_2`) —

```text
  rejected    : title must be a non-empty string
  rejected    : year must be an integer between 1 and 2100
  rejected    : year must be an integer between 1 and 2100
  rejected    : author must be a non-empty string
  rejected    : body must be a JSON object
  accepted    : {"title": "Dune", "author": "Frank Herbert", "year": 1965}
[OK] exercise_2 — webhook payload validation accepts valid rows and rejects bad ones
```

Python တွင် `bool` သည် `int` ၏ subclass ဖြစ်သဖြင့် `isinstance(year, bool)` စစ်ချက်
သီးခြား ထည့်ထားသည် — `year: true` ကို integer အဖြစ် မှားယွင်းလက်ခံမိခြင်းမှ ကာကွယ်သည်။

## Solution 3 — Data table CRUD

`lab.py` မှ data table class —

```python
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
```

တကယ် run ရလဒ် (`exercise_3`) —

```text
  inserted    : ids 1, 2, 3 (auto-increment)
  list all    : ["Dune", "Neuromancer", "Dune Messiah"]
  filter      : frank herbert -> Dune, Dune Messiah
  no match    : []
[OK] exercise_3 — data table insert/list/filter/count behave deterministically
```

TypeScript ဖက် (`code/src/dataTable.ts`) တွင်လည်း တူညီသည့် logic ကို `createDataTable()`
factory ဖြင့် ရေးထားသည်။ Filter သည် case-insensitive exact match ဖြစ်ပြီး substring မဟုတ်ပါ။

## Solution 4 — End-to-end tools/call pipeline

`lab.py` မှ bridge function —

```python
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
```

တကယ် run ရလဒ် (`exercise_4`) —

```text
  tools/call  : {"name": "insert_book", "arguments": {"title": "Dune", "author": "Frank Herbert", "year": 1965}}
  insert row  : {"id": 1, "title": "Dune", "author": "Frank Herbert", "year": 1965}
  retrieve    : count=1 (author=Frank Herbert)
  bad payload : isError=true, table count stays 1
[OK] exercise_4 — tools/call pipeline bridges MCP requests to webhook data table
```

တကယ့် protocol ဖြင့် run သည့် TypeScript demo (`code/src/main.ts`) ၏ ရလဒ် —

```text
webhook stand-in + MCP bridge on :3906
WORKFLOW-TO-TOOL MAPPING:
  books-insert -> insert_book (n8n workflow "books-insert" — POST /webhook/books-insert)
  books-retrieve -> retrieve_books (n8n workflow "books-retrieve" — GET /webhook/books-retrieve)
MCP TOOLS: insert_book,retrieve_books
INSERT 1: [{"type":"text","text":"{\"ok\":true,\"row\":{\"id\":1,\"title\":\"Dune\",\"author\":\"Frank Herbert\",\"year\":1965}}"}]
INSERT 2: [{"type":"text","text":"{\"ok\":true,\"row\":{\"id\":2,\"title\":\"Neuromancer\",\"author\":\"William Gibson\",\"year\":1984}}"}]
INSERT BAD isError: true [{"type":"text","text":"MCP error -32602: Input validation error: Invalid arguments for tool insert_book: Number must be greater than or equal to 1 at year"}]
RETRIEVE ALL: [{"type":"text","text":"{\"ok\":true,\"count\":2,\"rows\":[{\"id\":1,\"title\":\"Dune\",\"author\":\"Frank Herbert\",\"year\":1965},{\"id\":2,\"title\":\"Neuromancer\",\"author\":\"William Gibson\",\"year\":1984}]}"}]
RETRIEVE FILTERED: [{"type":"text","text":"{\"ok\":true,\"count\":1,\"rows\":[{\"id\":1,\"title\":\"Dune\",\"author\":\"Frank Herbert\",\"year\":1965}]}"}]
WEBHOOK BAD status: 400 {"ok":false,"error":"year must be an integer between 1 and 2100"}
N8N-MCP-DEMO-OK
```

Lab ၏ simulation နှင့် SDK demo ၏ ရလဒ် ကိုက်ညီသည် — insert သည် auto id ပေးသည်၊
filter သည် count လျော့သည်၊ invalid payload သည် row မဖန်တီးပါ။ ကွာခြားချက်မှာ SDK demo တွင်
MCP layer ၏ zod schema က `-32602` error ဖြင့် စောစော ငြင်းပယ်ခြင်း ဖြစ်သည် — validation နှစ်ထပ်၏
ပထမထပ် ဖြစ်သည်။ Lab run ၏ နောက်ဆုံးလိုင်း —

```text
[PASS] All 4/4 exercises passed successfully.
```
