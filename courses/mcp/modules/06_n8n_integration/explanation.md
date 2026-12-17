# Module 06 — n8n MCP Integration: Workflow များမှ Tool များသို့

![n8n bridge](../../images/ch06_n8n_bridge.svg)

*Figure — n8n workflow (webhook + data table) ကို MCP server ဖြင့် ခြုံပြီး ChatGPT ကဲ့သို့ host မှ tool အဖြစ် ခေါ်ယူပုံ။*

## ဇာတ်လမ်းအစ

စာအုပ်ဆိုင်ငယ်တစ်ဆိုင်၏ ပိုင်ရှင်သည် စာရင်းအင်းကို spreadsheet ဖြင့် ထိန်းသည်။ စာအုပ်အသစ်ရောက်တိုင်း
row တစ်ကြောင်း ထည့်ရသည်၊ ရှာလိုတိုင်း filter ချရသည်။ သူသည် automation စမ်းချင်၍ n8n တွင်
workflow နှစ်ခု တည်ဆောက်လိုက်သည် — တစ်ခုက စာအုပ်အသစ် ထည့်ပေးသည်၊ နောက်တစ်ခုက စာရင်းကို ပြန်ထုတ်ပေးသည်။
Workflow များသည် webhook URL ဖြင့် အလုပ်လုပ်သည်။ သို့သော် ပြဿနာတစ်ခု ရှိနေသည် — သူ၏ AI assistant က
ထို workflow များကို မသိပါ။ Assistant ကို "Dune စာအုပ်ကို စာရင်းထဲ ထည့်ပေးပါ" ဟု ပြောလျှင်
assistant သည် မည်သည့် URL ကို ခေါ်ရမည်၊ မည်သည့် payload ပို့ရမည်ကို မသိသဖြင့် အလုပ်မလုပ်နိုင်ပါ။

ဤနေရာတွင် MCP (Model Context Protocol) ဝင်လာသည်။ Webhook URL နှစ်ခုကို tool နှစ်ခုအဖြစ်
ဖော်ပြပေးသည့် MCP server တစ်ခု တည်ဆောက်လိုက်လျှင် assistant သည် tool စာရင်းကို discover လုပ်နိုင်ပြီး
`insert_book` ကို ခေါ်ကာ စာရင်းထဲ row ထည့်နိုင်လာသည်။ Workflow ကို ပြင်စရာမလို — တံတားတစ်စင်းသာ
ထပ်ဆောက်ရသည်။ ဤ module သည် ထိုတံတားကို တည်ဆောက်နည်း ဖြစ်သည်။

သင်ခန်းစာကို အောက်ပါအစဉ်အတိုင်း ဖတ်ရမည် —

1. **Introduction** — n8n နှင့် MCP ပေါင်းစပ်ခြင်း၏ ရည်ရွယ်ချက် (ဤအပိုင်း)။
2. **Intuitive Explanation** — စားသောက်ဆိုင် order slip ဥပမာဖြင့် နားလည်ရမည်။
3. **Visual Explanation** — ပုံနှင့် diagram ဖြင့် တံတား၏ ဖွဲ့စည်းပုံကို မြင်ရမည်။
4. **Conceptual Foundation** — workflow node၊ webhook payload၊ tool schema ကို တိကျစွာ လေ့လာရမည်။
5. **Step-by-Step Examples** — insert/retrieve ကို အဆင့်ဆင့် လိုက်ရမည်။
6. **AI Connection** — ChatGPT connector နှင့် ချိတ်ဆက်ပုံကို ချိတ်ဆက်ရမည်။
7. **Implementation** — TypeScript bridge ကို ကိုယ်တိုင် run ရမည်။
8. **Knowledge Check** — မိမိကိုယ်တိုင် ပြန်ဖြေရမည်။

## သမိုင်းနောက်ခံ

**n8n (၂၀၁၉)** — Jan Oberhauser သည် ဂျာမနီနိုင်ငံ ဘာလင်မြို့တွင် n8n ကို စတင်တည်ထောင်ခဲ့သည်။
အမည်သည် "nodemation" (node + automation) မှ ဆင်းသက်သည်။ Workflow automation ကို
visual node editor ဖြင့် ရေးနိုင်စေရန် ရည်ရွယ်ပြီး fair-code license ဖြင့် source code ကို ဖွင့်ပေးထားသည်။
Zapier ကဲ့သို့ cloud-only ဝန်ဆောင်မှုများနှင့် မတူဘဲ self-host လုပ်နိုင်ခြင်းက developer များကြား
ရေပန်းစားစေခဲ့သည်။ Webhook trigger node သည် n8n ၏ အခြေခံအကျဆုံး trigger ဖြစ်ပြီး
ပြင်ပစနစ်များက HTTP request ဖြင့် workflow ကို စတင်ခေါ်ယူနိုင်သည်။

**MCP (၂၀၂၄ နိုဝင်ဘာ)** — Anthropic သည် Model Context Protocol ကို open-source အဖြစ် ထုတ်ဝေခဲ့သည်။
၂၀၂၅ ခုနှစ်တွင် OpenAI၊ Google DeepMind၊ Microsoft တို့ လက်ခံကျင့်သုံးလာသည်။ Spec version များမှာ
2024-11-05၊ 2025-03-26၊ 2025-06-18 ဖြစ်သည်။ 2025-03-26 version တွင် Streamable HTTP transport
ပါဝင်လာခြင်းသည် remote MCP server များအတွက် အဓိက အထောက်အပံ့ ဖြစ်သည် — ဤ module ၏ bridge server သည်
ထို transport ကို သုံးသည်။

**ChatGPT connector (၂၀၂၅)** — OpenAI သည် ChatGPT တွင် developer mode နှင့် custom connector
(MCP server ချိတ်ဆက်မှု) ကို ၂၀၂၅ ခုနှစ်အတွင်း တဖြည်းဖြည်း ဖွင့်ပေးခဲ့သည်။ ထို့ကြောင့် မိမိရေးထားသည့်
MCP server ကို ChatGPT chat ထဲမှ တိုက်ရိုက် သုံးနိုင်လာသည်။ n8n ဘက်တွင်လည်း workflow များကို
MCP tool အဖြစ် ထုတ်ပေးသည့် MCP Server Trigger node ကို ၂၀၂၅ ခုနှစ်တွင် ထည့်သွင်းခဲ့သည်
(version အတိအကျကို Technical review notes တွင် မှတ်ထားသည်)။ ဤ module တွင်မူ ထို node ကို မမှီခိုဘဲ
ကိုယ်ပိုင် MCP bridge server ရေးနည်းကို သင်သည် — အခြေခံ သဘောတရားကို မြင်သာစေရန် ဖြစ်သည်။

## အခြေခံသဘောတရား

### Intuitive Explanation — စားသောက်ဆိုင် order slip ဖြင့် နားလည်ခြင်း

စားသောက်ဆိုင်တစ်ဆိုင်ကို မြင်ယောင်ပါ။ မီးဖိုချောင် (n8n workflow) သည် ဟင်းချက်တတ်သည်။
သို့သော် ဧည့်သည် (AI assistant) သည် မီးဖိုချောင်ထဲ ဝင်၍ "ဟင်းချက်ပေး" ဟု အော်ပြော၍ မရပါ။
ကြားခံ စည်းမျဉ်း လိုသည် — menu (tool list) နှင့် order slip (structured call) ဖြစ်သည်။

Menu တွင် ဟင်းအမည်နှင့် လိုအပ်သည့် အချက်အလက် ရေးထားသည် — "ကြက်သားဟင်း — အရေအတွက် လိုသည်"။
ဧည့်သည်သည် menu ကို ဖတ်ပြီး order slip တွင် ဟင်းအမည်နှင့် အရေအတွက် ဖြည့်ကာ စားပွဲထိုး (MCP server)
ထံ ပေးသည်။ စားပွဲထိုးက slip ကို မီးဖိုချောင်၏ လက်ခံပြတင်းပေါက် (webhook URL) သို့ ပို့သည်။
မီးဖိုချောင်က ချက်ပြီးလျှင် အဖြေကို လမ်းကြောင်းအတိုင်း ပြန်ပို့သည်။

ဤ ဥပမာတွင် အရေးကြီးသည့်အချက် သုံးခု ရှိသည်။ ပထမ — မီးဖိုချောင်သည် menu ရေးစရာ မလိုပါ၊
ချက်နည်းသာ သိရသည် (workflow သည် business logic သာ ထိန်းသည်)။ ဒုတိယ — slip ပုံစံ မှားလျှင်
စားပွဲထိုးက ပြန်ငြင်းသည် (schema validation)။ တတိယ — ဧည့်သည် မည်သူဖြစ်ဖြစ် (ChatGPT၊ Claude၊ Cursor)
menu တစ်ခုတည်းကိုသာ ဖတ်ရသည် (protocol တစ်ခုတည်း)။ MCP bridge ၏ တာဝန်သည် menu ရေးခြင်းနှင့်
slip လက်ခံခြင်း ဖြစ်ပြီး ဟင်းချက်ခြင်း မဟုတ်ပါ။

### Visual Explanation — တံတား၏ ဖွဲ့စည်းပုံကို ပုံဖြင့်ကြည့်ခြင်း

အထက်ပါ plate တွင် အလွှာ သုံးလွှာ မြင်ရသည်။ အောက်ဆုံးအလွှာသည် data table (row များ သိမ်းရာနေရာ)၊
အလယ်အလွှာသည် webhook workflow (insert နှင့် retrieve)၊ အပေါ်ဆုံးအလွှာသည် MCP server ဖြစ်သည်။
Host (ChatGPT သို့မဟုတ် custom client) သည် MCP server နှင့်သာ စကားပြောပြီး workflow များ၏
တည်ရှိပုံကို တိုက်ရိုက် မသိပါ။

**Figure 1 — n8n workflow မှ MCP tool သို့ တံတား**

```mermaid
flowchart LR
  subgraph host["Host (ChatGPT / Client)"]
    H["AI assistant"]
  end
  subgraph bridge["MCP server (:3906/mcp)"]
    T1["tool: insert_book"]
    T2["tool: retrieve_books"]
  end
  subgraph n8n["n8n workflows (local stand-in)"]
    W1["POST /webhook/books-insert"]
    W2["GET /webhook/books-retrieve"]
    D[("Data table: books")]
  end
  H -->|"tools/call insert_book"| T1
  H -->|"tools/call retrieve_books"| T2
  T1 -->|"HTTP POST + JSON"| W1
  T2 -->|"HTTP GET + query"| W2
  W1 --> D
  W2 --> D
```

**ပုံရှင်းလင်းချက် (Figure 1):** Host သည် MCP protocol ဖြင့် tool ကို ခေါ်သည်။ MCP server ၏
tool handler သည် HTTP request အဖြစ် ပြောင်းလဲ၍ webhook ကို ခေါ်သည်။ Webhook workflow က
data table ကို ကိုင်တွယ်သည်။ အလွှာတစ်ခုချင်းစီသည် မိမိတာဝန်တစ်ခုသာ ထမ်းဆောင်သဖြင့်
workflow ပြောင်းလျှင် bridge ကိုသာ ပြင်ရပြီး host ဘက်တွင် ပြင်စရာ မလိုပါ။

**Figure 2 — insert_book ခေါ်ယူမှု၏ message အစဉ်**

```mermaid
sequenceDiagram
  participant C as MCP Client
  participant S as MCP Server
  participant W as Webhook (n8n stand-in)
  participant D as Data Table
  C->>S: tools/call insert_book {title, author, year}
  S->>W: POST /webhook/books-insert (JSON body)
  W->>W: validate payload
  W->>D: insert row (auto id)
  D-->>W: row {id: 1, ...}
  W-->>S: 201 {ok: true, row}
  S-->>C: content [{type: "text", text: JSON}]
```

**ပုံရှင်းလင်းချက် (Figure 2):** Tool call တစ်ခုသည် အလွှာ လေးခုကို ဖြတ်သန်းသည်။ Validation သည်
webhook အလွှာတွင် ဖြစ်ပွားပြီး မှားသော payload ဆိုလျှင် row မထည့်ဘဲ 400 ပြန်သည်။ MCP server က
ထိုအဖြေကို `isError` flag ဖြင့် client ထံ ပြန်ပို့သဖြင့် AI assistant သည် အမှားကို သိပြီး
ပြင်ဆင်၍ ထပ်ကြိုးစားနိုင်သည်။

### Conceptual Foundation — workflow၊ webhook၊ tool schema

**Workflow ၏ ဖွဲ့စည်းပုံ** — n8n workflow တစ်ခုသည် node များကို edge ဖြင့် ဆက်ထားသည့် graph ဖြစ်သည်။
Trigger node က workflow ကို စတင်စေပြီး နောက် node များက အလုပ်ဆင့်များ ဖြစ်သည်။ ဤ module တွင်
workflow နှစ်ခု ရှိသည် —

- `books-insert` — Webhook node (POST `/webhook/books-insert`) → Data Table node (Insert row operation)
- `books-retrieve` — Webhook node (GET `/webhook/books-retrieve`) → Data Table node (Get rows operation)

Data table တွင် column လေးခု ရှိသည် — `id` (number, auto-increment)၊ `title` (string)၊
`author` (string)၊ `year` (number)။ Webhook payload ၏ JSON ပုံစံမှာ —

```json
{
  "title": "Dune",
  "author": "Frank Herbert",
  "year": 1965
}
```

**Tool descriptor** — MCP server တွင် tool တစ်ခု register လုပ်ရန် အချက် သုံးခု လိုသည် —
`name` (ခေါ်မည့်အမည်)၊ `description` (LLM ဖတ်မည့် ဖော်ပြချက်)၊ `inputSchema` (argument များ၏
JSON Schema)။ Workflow မှ tool သို့ mapping စည်းမျဉ်းမှာ —

1. Workflow အမည် `books-insert` ကို noun (`books`) နှင့် verb (`insert`) ခွဲသည်။
2. Insert သည် row တစ်ခုတည်း ထည့်သဖြင့် singular `insert_book`၊ retrieve သည် row များစွာ
   ပြန်ပေးသဖြင့် plural `retrieve_books` ဟု အမည်ပေးသည်။
3. Insert tool ၏ schema တွင် `title`, `author`, `year` သုံးခုလုံး required ဖြစ်သည်။
   Retrieve tool တွင် `author` သည် optional filter ဖြစ်သည်။
4. Description တွင် webhook ၏ method နှင့် path ကို ထည့်ရေးသည် — debugging လွယ်စေရန် ဖြစ်သည်။

**Bridge ၏ အလုပ်** — Tool handler သည် argument များကို JSON body (သို့) query parameter အဖြစ်
ပြောင်းပြီး webhook URL ကို `fetch` ဖြင့် ခေါ်သည်။ အဖြေ JSON ကို MCP ၏
`content: [{type: "text", text: ...}]` ပုံစံဖြင့် ထုပ်ပိုးပြန်ပို့သည်။ HTTP status 400 ဖြစ်လျှင်
`isError: true` သတ်မှတ်သည်။ ထို့ကြောင့် validation အမှားသည် protocol အဆင့်အထိ ပေါ်လွင်လာသည်။

**Session စည်းမျဉ်း** — Streamable HTTP transport တွင် session တစ်ခုလျှင် McpServer instance
တစ်ခု ဖန်တီးရမည်။ Instance တစ်ခုကို transport နှစ်ခုနှင့် connect လုပ်လျှင်
`Already connected to a transport` error တက်သည်။ ထို့ကြောင့် `buildServer()` factory ကို
initialize request တိုင်းတွင် ခေါ်ရသည်။

### Step-by-Step Examples — insert မှ retrieve အထိ

အောက်ပါ အဆင့်များသည် `code/src/main.ts` ကို တကယ် run ထားသည့် အစဉ် ဖြစ်သည်။

**အဆင့် ၁ — Mapping စစ်ခြင်း။** Workflow နှစ်ခုကို tool descriptor အဖြစ် ပြောင်းသည့်အခါ —

```text
WORKFLOW-TO-TOOL MAPPING:
  books-insert -> insert_book (n8n workflow "books-insert" — POST /webhook/books-insert)
  books-retrieve -> retrieve_books (n8n workflow "books-retrieve" — GET /webhook/books-retrieve)
```

**အဆင့် ၂ — Tool discovery။** Client က `tools/list` ခေါ်သည့်အခါ tool နှစ်ခု ပြန်ရသည် —

```text
MCP TOOLS: insert_book,retrieve_books
```

**အဆင့် ၃ — Insert။** `insert_book` ကို Dune ဖြင့် ခေါ်သည့်အခါ row id 1 ရသည် —

```text
INSERT 1: [{"type":"text","text":"{\"ok\":true,\"row\":{\"id\":1,\"title\":\"Dune\",\"author\":\"Frank Herbert\",\"year\":1965}}"}]
```

**အဆင့် ၄ — Retrieve နှင့် filter။** Row နှစ်ခု ထည့်ပြီးနောက် အားလုံးပြန်ဖတ်ခြင်းနှင့်
author filter ဖြင့် ဖတ်ခြင်း —

```text
RETRIEVE FILTERED: [{"type":"text","text":"{\"ok\":true,\"count\":1,\"rows\":[{\"id\":1,\"title\":\"Dune\",\"author\":\"Frank Herbert\",\"year\":1965}]}"}]
```

**အဆင့် ၅ — Validation အမှား။** `year: -5` ဖြင့် ခေါ်လျှင် MCP layer ၏ zod schema က
ငြင်းပယ်ပြီး webhook layer ကလည်း သီးခြား ငြင်းပယ်သည် —

```text
INSERT BAD isError: true [{"type":"text","text":"MCP error -32602: Input validation error: Invalid arguments for tool insert_book: Number must be greater than or equal to 1 at year"}]
WEBHOOK BAD status: 400 {"ok":false,"error":"year must be an integer between 1 and 2100"}
```

Validation နှစ်ထပ် ရှိခြင်းသည် အကာအကွယ် နှစ်ထပ် ဖြစ်သည် — MCP schema က client ဘက်အမှားကို
စောစောဖမ်းပြီး webhook validation က MCP မဟုတ်သော caller များ၏ အမှားကိုပါ ဖမ်းသည်။

## နည်းလမ်း နှိုင်းယှဉ်ချက်

| အချက် | Webhook တိုက်ရိုက်ခေါ်ခြင်း | n8n MCP Server Trigger node | ကိုယ်ပိုင် MCP bridge (ဤ module) |
|---|---|---|---|
| AI host မှ တွေ့မြင်နိုင်မှု | မတွေ့ — URL ကိုယ်တိုင် သိရမည် | တွေ့ — workflow ကိုယ်တိုင် tool ထုတ်ပေးသည် | တွေ့ — bridge က tool ထုတ်ပေးသည် |
| Schema ထိန်းချုပ်မှု | caller တာဝန် | n8n node ၏ သတ်မှတ်ချက် | zod schema ကို ကိုယ်တိုင်ရေးသည် |
| Workflow ပြောင်းလျှင် | caller code ပြင်ရမည် | trigger config ပြင်ရမည် | bridge handler သာ ပြင်ရမည် |
| Cloud account လိုအပ်မှု | n8n instance လိုသည် | n8n version အသစ် လိုသည် | မလို — local stand-in ဖြင့် စစ်နိုင်သည် |
| သင်ယူမှုတန်ဖိုး | နည်းသည် | မြင့်သည် (ထုတ်ကုန်သုံး) | မြင့်သည် (protocol နားလည်စေသည်) |

## AI နှင့် ဆက်စပ်မှု (AI Connection)

LLM agent တစ်ခု၏ tool calling သည် "menu ဖတ် → slip ဖြည့်" သဘောတရား ဖြစ်သည်။ Agent သည်
tool ၏ `description` နှင့် `inputSchema` ကို prompt context ထဲ ထည့်သွင်းဖတ်ပြီး မည်သည့် tool ကို
မည်သည့် argument ဖြင့် ခေါ်ရမည်ကို ဆုံးဖြတ်သည်။ ထို့ကြောင့် description ရေးသားပုံသည်
agent ၏ အလုပ်မှန်ကန်မှုကို တိုက်ရိုက် သက်ရောက်သည် — "Insert a book row" ဟု ရေးလျှင်
agent သည် စာအုပ်ထည့်ခိုင်းသည့် စကားကြားလျှင် ထို tool ကို ရွေးတတ်သည်။

ChatGPT တွင် ဤ bridge ကို ချိတ်ဆက်ပုံ (06.6 Connecting n8n MCP to ChatGPT) —

1. MCP server ကို public HTTPS URL ဖြင့် ရနိုင်အောင် တင်ရမည် (local port 3906 ကို တိုက်ရိုက် မရပါ — tunnel သို့မဟုတ် deploy လိုသည်)။
2. ChatGPT ၏ Settings → Apps & Connectors → Advanced settings တွင် Developer mode ကို ဖွင့်ရမည်။
3. Connectors အပိုင်းတွင် Create (သို့) Add MCP server ကို နှိပ်ပြီး server URL ကို ထည့်ရမည်။ Authentication လိုအပ်လျှင် OAuth (သို့) Bearer token သတ်မှတ်ရမည်။
4. Chat တစ်ခုဖွင့်ပြီး composer ၏ tools menu (+ ခလုတ်) မှ ထို connector ကို ရွေးဖွင့်ရမည်။
5. "Add Dune by Frank Herbert (1965) to my book list" ကဲ့သို့ စမ်းသပ်မေးခွန်း မေးရမည် — ChatGPT က `insert_book` ကို ခေါ်ပြီး ရလဒ်ကို ပြရမည်။

Claude Desktop၊ Cursor ကဲ့သို့ host များတွင်လည်း config ဖိုင်၌ server URL ထည့်ရုံဖြင့်
tool နှစ်ခုလုံး အလိုအလျောက် ပေါ်လာသည်။ Server တစ်ခု၊ host မျိုးစုံ — ဤသည်မှာ MCP ၏
အဓိက အကျိုးကျေးဇူး ဖြစ်သည်။

## လက်တွေ့ဥပမာ

Bridge ၏ အဓိက အစိတ်အပိုင်း — tool registration (`code/src/server.ts` မှ ကောက်နုတ်ချက်) —

```typescript
server.registerTool(
  "insert_book",
  {
    description:
      "Insert a book row via the n8n books-insert workflow (POST /webhook/books-insert).",
    inputSchema: {
      title: z.string().min(1),
      author: z.string().min(1),
      year: z.number().int().min(1).max(2100),
    },
  },
  async ({ title, author, year }) => {
    const res = await fetch(`${WEBHOOK_BASE}/webhook/books-insert`, {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ title, author, year }),
    });
    const data = await res.json();
    return {
      content: [{ type: "text", text: JSON.stringify(data) }],
      isError: !res.ok,
    };
  },
);
```

Run command — `cd modules/06_n8n_integration/code && npx tsx src/main.ts`။
တကယ် run ရလဒ် (အပြည့်အစုံ) —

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

Demo သည် webhook stand-in နှင့် MCP server ကို process တစ်ခုတည်းတွင် start လုပ်ပြီး
client ဖြင့် insert/retrieve/filter/validation runကာ server ကို ပြန်ပိတ်သည်။ Port 3906 သာ သုံးသည်။

## သတိထားရမည့်အချက်များ

- **Session reuse အမှား** — Server instance တစ်ခုကို transport နှစ်ခုနှင့် connect လုပ်လျှင် `Already connected to a transport` error တက်သည်။ Initialize request တိုင်းတွင် `buildServer()` factory ဖြင့် instance အသစ် ဖန်တီးရမည်။
- **express.json() အစဉ်** — Body parser middleware ကို route များမတိုင်မီ တင်ရမည်။ နောက်ကျလျှင် `req.body` သည် undefined ဖြစ်ပြီး initialize detection ပျက်သည်။
- **Webhook URL နှစ်မျိုး** — n8n တွင် test URL (`/webhook-test/...`) သည် editor ဖွင့်ထားစဉ်သာ အလုပ်လုပ်သည်။ Production URL (`/webhook/...`) သည် workflow activate လုပ်မှ အလုပ်လုပ်သည်။ Bridge က မှားသော URL ကို ညွှန်းလျှင် 404 ရမည်။
- **Validation နှစ်ထပ် လိုအပ်ပုံ** — MCP zod schema သည် MCP caller ကိုသာ ကာကွယ်သည်။ Webhook ကို တိုက်ရိုက်ခေါ်သူများအတွက် workflow ဘက် validation သီးခြား ရှိရမည်။
- **Public HTTPS လိုအပ်ချက်** — ChatGPT connector သည် public HTTPS server ကိုသာ လက်ခံသည်။ Local HTTP port ကို tunnel (သို့) deploy မလုပ်ဘဲ ချိတ်၍ မရပါ။
- **In-memory data ၏ ကန့်သတ်ချက်** — Stand-in ၏ row များသည် process ပိတ်လျှင် ပျောက်သည်။ n8n data table စစ်စစ်တွင်မူ data သည် instance ထဲ တည်မြဲသည်။ Production bridge တွင် persistence ကို workflow ဘက်၌ ထိန်းရမည်။

## မိမိကိုယ်ကို စစ်ဆေးခြင်း — Knowledge Check

**မေးခွန်း ၁။** n8n workflow တစ်ခုကို AI assistant မှ ခေါ်နိုင်ရန် MCP bridge ၏ အဓိက တာဝန်မှာ အဘယ်နည်း။

**အဖြေ။** Workflow ၏ webhook URL ကို name/description/inputSchema ပါသော tool အဖြစ် register လုပ်ပေးခြင်း ဖြစ်သည်။ Business logic သည် workflow ထဲတွင်သာ ရှိနေပြီး bridge က discoverability နှင့် structured calling ကို ထပ်ပေါင်းပေးသည်။

**မေးခွန်း ၂။** Insert tool ၏ inputSchema တွင် `year` ကို `z.number().int().min(1).max(2100)` ဟု သတ်မှတ်ထားခြင်းက မည်သည့်အမှားကို ဖမ်းသနည်း။

**အဖြေ။** String ဖြင့် ပို့သော နှစ်၊ ဒသမကိန်း၊ အနုတ်ကိန်းနှင့် အလွန်ကြီးသောကိန်းများကို MCP layer တွင်ပင် ငြင်းပယ်သည်။ Webhook validation က ဒုတိယအလွှာအဖြစ် ထပ်ဖမ်းသည်။

**မေးခွန်း ၃။** HTTP session တစ်ခုစီအတွက် server instance အသစ် ဖန်တီးရခြင်း၏ အကြောင်းရင်းမှာ အဘယ်နည်း။

**အဖြေ။** McpServer instance တစ်ခုသည် transport တစ်ခုနှင့်သာ connect နိုင်သောကြောင့် ဖြစ်သည်။ Instance တစ်ခုတည်းကို session များစွာက မျှသုံးလျှင် `Already connected to a transport` error တက်သည်။

**မေးခွန်း ၄။** Retrieve tool တွင် `author` argument ကို optional ထားခြင်းက မည်သည့် အသုံးချပုံကို ဖွင့်ပေးသနည်း။

**အဖြေ။** Argument မပါလျှင် row အားလုံး ပြန်ပေးပြီး ပါလျှင် ထို author ၏ row များကိုသာ filter လုပ်ပေးသည်။ Agent သည် "စာရင်းအပြည့်ကြည့်မည်" နှင့် "စာရေးဆရာတစ်ဦး၏ စာအုပ်များကြည့်မည်" နှစ်မျိုးလုံးကို tool တစ်ခုတည်းဖြင့် လုပ်နိုင်သည်။

## Technical review notes

- **Run စစ်ခဲ့သည့် version** — Node v26.10.0၊ `@modelcontextprotocol/sdk` 1.32.2၊ `express` 5.3.0၊ `zod` 3.25.76၊ `tsx` 4.23.16၊ `typescript` 5.9.3။ `npx tsc --noEmit` error 0၊ `npx tsx src/main.ts` run အောင်မြင် (`N8N-MCP-DEMO-OK`)။ Lab — `python3 modules/06_n8n_integration/lab.py` → `[PASS] All 4/4`။
- **Local stand-in** — n8n cloud account မရှိသဖြင့် webhook workflow များကို local Express server (port 3906) ဖြင့် simulate လုပ်ထားသည်။ Data table သည် in-memory ဖြစ်သည်။ Protocol အပြုအမူ (tool discovery, call, validation, session) သည် SDK စစ်စစ်ဖြင့် run ထားသဖြင့် ခိုင်မာသည်။
- **မစစ်နိုင်သည့်အပိုင်း** — n8n UI အဆင့်များ (data table ဖန်တီးခြင်း၊ Webhook node config၊ workflow activate) နှင့် ChatGPT connector အဆင့်များ (Developer mode ဖွင့်ခြင်း၊ connector create) ကို တိကျစွာ ရေးထားသော်လည်း account မရှိ၍ မစစ်နိုင်ပါ။ UI သည် version အလိုက် ပြောင်းလဲနိုင်သဖြင့် run မီ official documentation ကို စစ်ရမည်။
- **မသေချာသည့်အချက်** — n8n ၏ MCP Server Trigger node ပါဝင်လာသည့် version အတိအကျနှင့် data table feature ၏ GA version ကို မအတည်ပြုနိုင်ပါ။ ChatGPT connector ၏ menu အမည်များသည်လည်း version အလိုက် ကွဲနိုင်သည်။
- **Port သတ်မှတ်ချက်** — ဤ module သည် 3906 ကိုသာ သုံးသည်။ :3999 ရှိ shared probe server ကို မထိပါ။
