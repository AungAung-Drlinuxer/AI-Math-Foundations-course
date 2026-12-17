# Module 07 — Exercises

Exercise ၄ ခုသည် `lab.py` ၏ `exercise_1()` … `exercise_4()` နှင့် တစ်ခုချင်း ကိုက်ညီသည်။
Lab သည် standard library သာ သုံးပြီး network မလိုပါ။ TypeScript ဖက်တွင် `code/src/main.ts` က
တကယ့် MCP server + LangChain agent ဖြင့် အလုပ်လုပ်သည်။

## Exercise 1 — MCP tool schema ကို LangChain tool အဖြစ် ပြောင်းခြင်း

**လိုအပ်ချက်** — MCP tool descriptor (`name`, `description`, `inputSchema`) ကို
LangChain tool (`name`, `description`, `schema`) အဖြစ် ပြောင်းသည့် converter ရေးရမည်။

**အဆင့်များ** —

1. Tool ၏ `name` နှင့် `description` ကို ပြောင်းလဲမှုမရှိဘဲ ကူးပါ။
2. `inputSchema` (JSON Schema draft-07) ကို `schema` field အဖြစ် တိုက်ရိုက် လွှဲပါ — adapter သည် schema ကို ပြန်မရေးပါ။
3. Tool နှစ်ခု (`search_books`, `list_authors`) ကို convert လုပ်ပါ။
4. `search_books` ၏ required သည် `["query"]`၊ `list_authors` ၏ properties သည် အလွတ် ဖြစ်ကြောင်း စစ်ပါ။

**အောင်မြင်မှုကို စစ်သည့် နည်းလမ်း** — Converted schema သည် မူရင်း inputSchema နှင့် deep equality ဖြင့် တူရမည်။ `$schema` field တွင် draft-07 URI ပါရမည်။ Lab ၏ `[OK] exercise_1` လိုင်း။ TypeScript demo ၏ `SCHEMA search_books` လိုင်းက တကယ့် adapter ဖြင့် အတည်ပြုသည်။

## Exercise 2 — Authenticated connection config

**လိုအပ်ချက်** — HS256 JWT ကို standard library (`hmac`, `hashlib`, `base64`) ဖြင့် sign/verify ရေးပြီး
`MultiServerMCPClient` ၏ config ပုံစံ တည်ဆောက်ရမည်။

**အဆင့်များ** —

1. `b64url` encode/decode helper ရေးပါ (padding ဖြုတ်၊ ပြန်ဖြည့်)။
2. Header `{"alg": "HS256", "typ": "JWT"}` နှင့် payload ကို sign ပြီး `h.p.s` token ဖွဲ့ပါ။
3. Verify တွင် signature ကို `hmac.compare_digest` ဖြင့် နှိုင်းပါ — မကိုက်လျှင် error ပေးပါ။
4. Payload `{"sub": "langchain-demo", "scope": "read"}` ဖြင့် sign ပြီး verify ပြန်လုပ်ပါ။
5. Config တည်ဆောက်ပါ — `mcpServers.bookfinder` အောက်တွင် `url` နှင့် `headers.Authorization` (`Bearer <token>`) ထည့်ပါ။

**အောင်မြင်မှုကို စစ်သည့် နည်းလမ်း** — Verify လျှင် payload မူရင်းအတိုင်း ပြန်ရရမည်။ Secret မှားလျှင် reject ဖြစ်ရမည်။ Config ၏ Authorization header သည် `Bearer ` prefix ပါရမည်။ Lab ၏ `[OK] exercise_2` လိုင်း။

## Exercise 3 — Tool-call message dispatch

**လိုအပ်ချက်** — AI message ၏ `tool_calls` array ကို ဖတ်ပြီး call တစ်ခုချင်းစီအတွက်
ToolMessage ပြန်ထုတ်သည့် dispatcher ရေးရမည်။

**အဆင့်များ** —

1. AI message ၏ `tool_calls` မှ call တစ်ခုချင်း ထုတ်ပါ (`name`, `args`, `id`)။
2. `search_books` ဆိုလျှင် catalog ကို case-insensitive substring ဖြင့် ရှာပါ။ `list_authors` ဆိုလျှင် distinct author များကို sort လုပ်ပြီး ပြန်ပါ။
3. Call တိုင်းအတွက် `{"type": "tool", "tool_call_id": <id>, "name": <name>, "content": <JSON>}` ထုတ်ပါ။
4. Unknown tool ဆိုလျှင် error content ဖြင့် ဖြေပါ — loop မပျက်ရ။

**အောင်မြင်မှုကို စစ်သည့် နည်းလမ်း** — Call နှစ်ခု (`call_1`, `call_2`) ၏ ToolMessage နှစ်ခုသည် id အစဉ်အတိုင်း တွဲရမည်။ `search_books(dune)` သည် count 2 ရရမည်။ Unknown tool သည် error ToolMessage ရရမည်။ Lab ၏ `[OK] exercise_3` လိုင်း။

## Exercise 4 — Agent loop state machine

**လိုအပ်ချက်** — Model turn နှင့် tools turn အလှည့်ကျသွားပြီး tool_calls မပါသော
AI message ဖြင့် ရပ်သည့် agent loop ရေးရမည်။ FakeToolCallingModel ကို stdlib ဖြင့် simulate ရမည်။

**အဆင့်များ** —

1. Scripted model class ရေးပါ — turn တစ်ခုချင်းစီ၏ tool_calls list ကို constructor တွင် ယူပါ။ Turn ကုန်လျှင် list အလွတ် ပြန်ပါ။
2. Messages list ကို `HumanMessage` ဖြင့် စပါ။ State ကို `model` ဟု ထားပါ။
3. Model state — model.invoke ခေါ်ပြီး AI message ထည့်ပါ။ tool_calls ပါလျှင် `tools`၊ မပါလျှင် `done` သို့ ကူးပါ။
4. Tools state — Exercise 3 ၏ dispatcher ဖြင့် ToolMessage များ ထည့်ပြီး `model` သို့ ပြန်ကူးပါ။
5. `done` ရောက်လျှင် ရပ်ပါ။ Max turns ကျော်လျှင် assert ဖြင့် ဖမ်းပါ။

**အောင်မြင်မှုကို စစ်သည့် နည်းလမ်း** — Turn တစ်ခု script ဆိုလျှင် message type အစဉ် `human, ai, tool, ai` ဖြစ်ရမည်။ Turn နှစ်ခု script ဆိုလျှင် `human, ai, tool, ai, tool, ai` ဖြစ်ရမည်။ ToolMessage ၏ id သည် call id နှင့် တွဲရမည်။ Lab ၏ `[OK] exercise_4` လိုင်း။ TypeScript demo ၏ `AGENT MESSAGE SEQUENCE` (human/ai/tool/ai) နှင့် `LANGCHAIN-AGENT-DEMO-OK` က တကယ့် agent ဖြင့် အတည်ပြုသည်။
