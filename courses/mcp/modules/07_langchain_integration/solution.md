# Module 07 — Solutions

အဖြေ ၄ ခု။ Code အားလုံးသည် `modules/07_langchain_integration/lab.py` နှင့် `code/src/` ထဲတွင်
ရှိပြီးသား ဖြစ်သည်။ အောက်ပါ output အားလုံးသည် တကယ် run ရလဒ်များ ဖြစ်သည်။

Run command များ —

```bash
cd /home/aungaung/Documents/MCP-Engineering-course
python3 modules/07_langchain_integration/lab.py
cd modules/07_langchain_integration/code
npx tsc --noEmit        # error 0
npx tsx src/main.ts     # LANGCHAIN-AGENT-DEMO-OK
```

## Solution 1 — MCP tool schema conversion

`lab.py` မှ converter —

```python
def convert_tool(mcp_tool: dict) -> dict:
    """langchain-mcp-adapters ၏ conversion ကို simulate — schema ကို ပြောင်းလဲမှုမရှိဘဲ တိုက်ရိုက်လွှဲသည်။"""
    return {
        "name": mcp_tool["name"],
        "description": mcp_tool["description"],
        "schema": mcp_tool["inputSchema"],
    }
```

တကယ် run ရလဒ် (`exercise_1`) —

```text
  converted   : search_books — required=['query']
  converted   : list_authors — required=[]
  passthrough : inputSchema -> tool.schema (JSON Schema draft-07 unchanged)
[OK] exercise_1 — adapter conversion maps MCP tools to LangChain tool schemas
```

အဓိကအချက် — adapter သည် schema ကို ပြန်မရေးပါ။ MCP server ၏ inputSchema (JSON Schema
draft-07) သည် `tool.schema` ထဲ တိုက်ရိုက် ရောက်သည်။ တကယ့် adapter ၏ run ရလဒ်တွင်လည်း
`"$schema": "http://json-schema.org/draft-07/schema#"` ပါကြောင်း အောက်ပါ demo output ၌ မြင်နိုင်သည်။

## Solution 2 — JWT sign/verify နှင့် authenticated config

`lab.py` မှ HS256 sign/verify —

```python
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
```

တကယ် run ရလဒ် (`exercise_2`) —

```text
  jwt payload : {"sub": "langchain-demo", "scope": "read"}
  bad secret  : rejected (bad signature)
  config      : mcpServers.bookfinder.url + Authorization Bearer header
[OK] exercise_2 — authenticated client config carries a verifiable Bearer token
```

TypeScript ဖက်တွင် `jsonwebtoken` 9.0.3 ၏ `jwt.sign` ကို သုံးပြီး server က `jwt.verify` ဖြင့်
စစ်သည်။ Lab ၏ stdlib implementation သည် ထို sign/verify ၏ သင်္ချာအနှစ်သာရ (HMAC-SHA256) ကို
ကိုယ်တိုင် ပြသခြင်း ဖြစ်သည်။

## Solution 3 — Tool-call dispatch

`lab.py` မှ dispatcher —

```python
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
```

တကယ် run ရလဒ် (`exercise_3`) —

```text
  call_1      : search_books(dune) -> count=2
  call_2      : list_authors -> 3 authors
  call_3      : no_such_tool -> error ToolMessage (loop survives)
[OK] exercise_3 — tool-call dispatch pairs every call id with a ToolMessage
```

အဓိကအချက် — call id နှင့် ToolMessage ၏ `tool_call_id` တွဲဖက်မှုသည် conversation ၏
မှန်ကန်ရေး ဖြစ်သည်။ Unknown tool ကို error content ဖြင့် ဖြေခြင်းက loop ကို မပျက်စေဘဲ
model အား ပြင်ဆင်ခွင့် ပေးသည်။

## Solution 4 — Agent loop state machine

`lab.py` မှ loop —

```python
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
```

တကယ် run ရလဒ် (`exercise_4`) —

```text
  sequence 1  : human -> ai -> tool -> ai (single tool call)
  sequence 2  : human -> ai -> tool -> ai -> tool -> ai (two turns)
  stop rule   : ai message without tool_calls ends the loop
[OK] exercise_4 — agent loop alternates model and tools until a final answer
```

တကယ့် LangChain agent ဖြင့် run သည့် TypeScript demo (`code/src/main.ts`) ၏ ရလဒ် —

```text
authenticated MCP server on :3907
DISCOVERED TOOLS: search_books,list_authors
SCHEMA search_books: {"type":"object","properties":{"query":{"type":"string","minLength":1}},"required":["query"],"additionalProperties":false,"$schema":"http://json-schema.org/draft-07/schema#"}
SCHEMA list_authors: {"type":"object","properties":{},"$schema":"http://json-schema.org/draft-07/schema#"}
DIRECT INVOKE: "{\"count\":2,\"books\":[{\"title\":\"Dune\",\"author\":\"Frank Herbert\",\"year\":1965},{\"title\":\"Dune Messiah\",\"author\":\"Frank Herbert\",\"year\":1969}]}"
AGENT MESSAGE SEQUENCE:
  human: "Find books whose title contains dune"
  ai: "Find books whose title contains dune"
  tool: "{\"count\":2,\"books\":[{\"title\":\"Dune\",\"author\":\"Frank Herbert\",\"year\":1965},{\"title\":\"Dune Messiah\",\"author\":\"Frank Herbert\",\"year\":1969}
  ai: "Find books whose title contains dune-Find books whose title contains dune-{\"count\":2,\"books\":[{\"title\":\"Dune\",\"author\":\"Frank Herbert\",\"year\":196
LANGCHAIN-AGENT-DEMO-OK
```

Lab ၏ simulation နှင့် တကယ့် agent ၏ message type အစဉ် (human/ai/tool/ai) ကိုက်ညီသည်။
FakeToolCallingModel ၏ content သည် စမ်းသပ်စာသား ဖြစ်သဖြင့် အဓိပ္ပာယ် မစစ်ပါ — အစဉ်ကိုသာ စစ်သည်။
Real ChatOpenAI pattern (`code/src/realAgent.ts`) ကို tsc ဖြင့် type စစ်ပြီးဖြစ်သော်လည်း
`OPENAI_API_KEY` မရှိသဖြင့် run မလုပ်ပါ။ Lab run ၏ နောက်ဆုံးလိုင်း —

```text
[PASS] All 4/4 exercises passed successfully.
```
