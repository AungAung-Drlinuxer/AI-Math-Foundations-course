# Module 05 — Solution

Exercise ၄ ခုစီ၏ အဖြေ။ Code အားလုံးကို တကယ် run စစ်ပြီး ရလဒ်များကို အောက်တွင် ကူးထည့်ထားသည်။ Run command များ —

```bash
python3 modules/05_custom_client/lab.py
cd modules/05_custom_client/code && npx tsc --noEmit && npx tsx src/demo.ts
```

## Exercise 1 ၏ အဖြေ — Capability negotiation

Lab ၏ `SimClient.initialize` သည် handshake ကို အဆင့်လိုက် လုပ်ဆောင်သည် —

```python
def initialize(self) -> dict:
    resp = self.request(
        "initialize",
        {"protocolVersion": PROTOCOL_VERSION, "capabilities": {},
         "clientInfo": {"name": "sim-client", "version": "1.0.0"}},
    )
    result = resp["result"]
    if result["protocolVersion"] != PROTOCOL_VERSION:
        raise ValueError("protocol version mismatch")
    self.server_capabilities = result["capabilities"]
    self.server_info = result["serverInfo"]
    # initialized notification — id မပါ၊ response မမျှော်လင့်ရ။
    self.server.handle({"jsonrpc": "2.0", "method": "notifications/initialized"})
    return result
```

တကယ် run ရလဒ် —

```
exercise_1:
  negotiated protocolVersion=2025-06-18, server=fake-calc
  server capabilities: tools, resources, prompts
  guarded calls: tools OK, prompts OK, sampling skipped (not advertised)
[OK] exercise_1 — capability negotiation via initialize handshake
```

TypeScript demo တွင် SDK က ထို handshake ကို အလိုအလျောက် လုပ်ပေးသည် — `getServerCapabilities()` ၏ တကယ် run ရလဒ်မှာ `{"prompts":{"listChanged":true},"resources":{"listChanged":true},"tools":{"listChanged":true}}` ဖြစ်သည်။

## Exercise 2 ၏ အဖြေ — Request id matching

```python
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
```

တကယ် run ရလဒ် —

```
exercise_2:
  request ids allocated in order: initialize=1, tools/list=2, tools/call=3
  pending map empty after each response
  mismatched response id rejected
  out-of-order responses matched back by id: OK
[OK] exercise_2 — request id matching and out-of-order responses
```

အဓိကအချက် — id သည် request တစ်ခုချင်းစီ၏ သီးခြား လိပ်စာ ဖြစ်သည်။ Response အစဉ် ပြောင်းလဲသော်လည်း id ဖြင့် တွဲဖက်နိုင်သဖြင့် concurrent request များ ရောထွေးမှု မရှိပါ။

## Exercise 3 ၏ အဖြေ — Response/error parsing

```python
def parse_call_result(response: dict) -> tuple[bool, str]:
    if "error" in response:
        return True, f"protocol error {response['error']['code']}: {response['error']['message']}"
    result = response["result"]
    text = "".join(c.get("text", "") for c in result.get("content", []) if c.get("type") == "text")
    return bool(result.get("isError", False)), text
```

အမှားသုံးမျိုး၏ တကယ် run ရလဒ် —

```
exercise_3:
  success: isError=False, text='42'
  tool failure: isError=True, text='division by zero' (result-level, not protocol error)
  protocol error: protocol error -32602: unknown tool: no_such_tool
  unknown method -> JSON-RPC error -32601
[OK] exercise_3 — success / isError / protocol-error parsing
```

TypeScript demo တွင်လည်း ထိုခွဲခြားမှုကို တွေ့ရသည် — STDIO ၏ `divide(5,0)` သည် exception မတက်ဘဲ result ပြန်လာသည်။ HTTP ၏ read-only token + write tool မှာမူ transport-level exception တက်သည် —

```
[stdio] divide(5,0) isError: true | message: division by zero
[http] read-only add_note rejected: Streamable HTTP error: Error POSTing to endpoint: {"error":"insufficient scope","required":"notes:write"}
```

## Exercise 4 ၏ အဖြေ — Pagination cursor

```python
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
    cursor = result.get("nextCursor")
    if cursor is None:
        break
    if cursor in seen_cursors:
        raise ValueError("cursor loop detected")
    seen_cursors.add(cursor)
    if pages > 10:
        raise ValueError("pagination did not terminate")
```

တကယ် run ရလဒ် —

```
exercise_4:
  page 1: 2 resources, nextCursor=2
  page 2: 2 resources, nextCursor=4
  page 3: 1 resources, nextCursor=None
  collected 5 unique resources across 3 pages: OK
[OK] exercise_4 — pagination cursor loop until exhaustion
[PASS] All 4/4 exercises passed successfully.
```

TypeScript demo (`npx tsx src/demo.ts`) ၏ တကယ် run ရလဒ် အပြည့်အစုံ — method ခြောက်ခုလုံး transport နှစ်မျိုးဖြင့် —

```
== Part 1: STDIO client (calc server spawned by our own code) ==
[stdio] server: calc-stdio | capabilities: {"prompts":{"listChanged":true},"resources":{"listChanged":true},"tools":{"listChanged":true}}
[stdio] tools: add_numbers,divide
[stdio] add_numbers(12,30): 42
[stdio] divide(5,0) isError: true | message: division by zero
[stdio] resources: calc://help
[stdio] readResource: [{"uri":"calc://help","mimeType":"text/plain","text":"tools: add_numbers(a,b), divide(a,b)"}]
[stdio] prompts: explain_result
[stdio] getPrompt: [{"role":"user","content":{"type":"text","text":"Explain the calculation 12 + 30 step by step."}}]
== Part 2: authenticated HTTP client (notes server on :3905) ==
[http] notes server listening on http://127.0.0.1:3905/mcp
[http] server: secure-notes
[http] tools: list_notes,add_note
[http] add_note: {"id":2,"text":"ဒုတိယ မှတ်စု — custom client မှ ရေးသည်။"}
[http] list_notes: [{"id":1,"text":"ပထမ မှတ်စု — authenticated client မှ ဖတ်မည်။"},{"id":2,"text":"ဒုတိယ မှတ်စု — custom client မှ ရေးသည်။"}]
[http] resources: notes://list
[http] readResource bytes: 198
[http] prompts: review_notes
[http] getPrompt role: user
[http] read-only add_note rejected: Streamable HTTP error: Error POSTing to endpoint: {"error":"insufficient scope","required":"notes:write"}
CLIENT-DEMO-OK
```

`npx tsc --noEmit` သည် error 0 ဖြင့် ပြီးဆုံးသည်။ Demo သည် notes server ကို port 3905 တွင် in-process start ပြီး client အားလုံး closeကာ server ပါ ပြန်ပိတ်သည်။
