# Module 07 — LangChain MCP Integration: Tool များမှ Agent အထိ

![agent loop](../../images/ch07_agent_loop.svg)

*Figure — LangChain agent ၏ tool-calling loop — model က tool call ဆုံးဖြတ်၊ tools က execute လုပ်၊ ရလဒ်ကို model ထံ ပြန်ပို့ပြီး final answer ဖြင့် ရပ်ပုံ။*

## ဇာတ်လမ်းအစ

Module 06 တွင် စာအုပ်စာရင်းကို MCP tool နှစ်ခုဖြင့် ထုတ်ပေးခဲ့ပြီး ဖြစ်သည်။ ယခု စမ်းသပ်သူတစ်ဦးက
မေးခွန်းတစ်ခု မေးသည် — "Frank Herbert ရေးထားသည့် စာအုပ်များထဲမှ ခေါင်းစဉ်တွင် dune ပါသည့်
စာအုပ်များကို ရှာပေးပါ"။ ဤမေးခွန်းကို ဖြေရန် အဆင့်နှစ်ဆင့် လိုသည် — ပထမ tool ကို ခေါ်ရမည်၊
ရလာသည့် ရလဒ်ကို ဖတ်ပြီး အဖြေစကား ရေးရမည်။ Tool ကို လူက တိုက်ရိုက်ခေါ်လျှင် ရသည်။
သို့သော် မေးခွန်းတိုင်းအတွက် လူက ကြားခံ ခေါ်ပေးနေရလျှင် assistant ဟု ခေါ်ထိုက်မည် မဟုတ်ပါ။

လိုအပ်သည်မှာ **agent** ဖြစ်သည် — model ကိုယ်တိုင်က မည်သည့် tool ကို မည်သည့် argument ဖြင့်
ခေါ်ရမည် ဆုံးဖြတ်ပြီး၊ ရလဒ်ကို ဖတ်ပြီး၊ လိုအပ်လျှင် ထပ်ခေါ်ပြီး၊ နောက်ဆုံးတွင် လူဖတ်နိုင်သော
အဖြေ ထုတ်ပေးသည့် စနစ် ဖြစ်သည်။ LangChain ၏ `createAgent` က ထို loop ကို တည်ဆောက်ပေးသည်။
ကျန်ပြဿနာမှာ MCP tool များသည် LangChain ၏ tool ပုံစံ မဟုတ်ခြင်း ဖြစ်သည် —
`langchain-mcp-adapters` က ထိုကွာဟချက်ကို ဖြည့်ပေးသည်။ ဤ module သည် adapter မှ agent အထိ
လမ်းကြောင်းတစ်ခုလုံး ဖြစ်သည်။

သင်ခန်းစာကို အောက်ပါအစဉ်အတိုင်း ဖတ်ရမည် —

1. **Introduction** — adapter နှင့် agent ၏ အခန်းကဏ္ဍ (ဤအပိုင်း)။
2. **Intuitive Explanation** — ဘာသာပြန်နှင့် လက်ထောက် ဥပမာဖြင့် နားလည်ရမည်။
3. **Visual Explanation** — agent loop ကို diagram ဖြင့် မြင်ရမည်။
4. **Conceptual Foundation** — client config၊ tool schema၊ message အမျိုးအစားများကို လေ့လာရမည်။
5. **Step-by-Step Examples** — discover မှ agent run အထိ အဆင့်ဆင့် လိုက်ရမည်။
6. **AI Connection** — real model နှင့် fake model ၏ နေရာကို ခွဲခြားရမည်။
7. **Implementation** — TypeScript agent demo ကို ကိုယ်တိုင် run ရမည်။
8. **Knowledge Check** — မိမိကိုယ်တိုင် ပြန်ဖြေရမည်။

## သမိုင်းနောက်ခံ

**LangChain (၂၀၂၂ အောက်တိုဘာ)** — Harrison Chase သည် LLM application များ တည်ဆောက်ရန်
LangChain framework ကို open-source အဖြစ် စတင်ထုတ်ဝေခဲ့သည်။ ၂၀၂၃ ခုနှစ်တွင် LangChain Inc ကို
တည်ထောင်ပြီး ယင်းနှစ်အတွင်း agent သဘောတရားများ (ReAct pattern ကို framework အဖြစ် ထုပ်ပိုးခြင်း)
ကျယ်ပြန့်စွာ ပျံ့နှံ့ခဲ့သည်။

**ReAct (၂၀၂၂)** — Shunyu Yao နှင့် အဖွဲ့၏ "ReAct: Synergizing Reasoning and Acting in Language
Models" စာတမ်းသည် reasoning (တွေးခြင်း) နှင့် acting (tool ခေါ်ခြင်း) ကို အလှည့်ကျ ပေါင်းစပ်သည့်
agent pattern ကို ဖော်ပြခဲ့သည်။ ယနေ့ tool-calling agent အများစု၏ အခြေခံ အကြံ ဖြစ်သည်။

**MCP (၂၀၂၄ နိုဝင်ဘာ)** — Anthropic သည် Model Context Protocol ကို open-source အဖြစ် ထုတ်ဝေခဲ့သည်။
၂၀၂၅ ခုနှစ်တွင် OpenAI၊ Google DeepMind၊ Microsoft တို့ လက်ခံကျင့်သုံးလာသည်။ Spec version များမှာ
2024-11-05၊ 2025-03-26၊ 2025-06-18 ဖြစ်သည်။ MCP ကြောင့် tool များသည် framework တစ်ခုချင်းစီ၏
ပုံစံမှ လွတ်လာသဖြင့် framework ဘက်တွင် adapter လိုအပ်လာသည် — `langchain-mcp-adapters` သည်
LangChain အတွက် ထို adapter ဖြစ်ပြီး ၂၀၂၅ ခုနှစ်တွင် LangChain အဖွဲ့က ထုတ်ဝေခဲ့သည်
(version အတိအကျ၏ ထုတ်ဝေရက်ကို Technical review notes တွင် မှတ်ထားသည်)။

**LangChain 1.x (၂၀၂၅)** — LangChain ၏ 1.x version များတွင် `createAgent` သည်
`@langchain/langgraph` ပေါ်၌ တည်ဆောက်ထားသည့် agent loop ကို တိုက်ရိုက် ထုတ်ပေးသည်။
ဤ course တွင် `langchain` 1.6.12၊ `langchain-mcp-adapters` 0.6.0၊ `@langchain/core` 1.5.6၊
`@langchain/langgraph` 1.8.1 ကို အတည်ပြုပြီး version များအဖြစ် သုံးသည်။

## အခြေခံသဘောတရား

### Intuitive Explanation — ဘာသာပြန်နှင့် လက်ထောက် ဖြင့် နားလည်ခြင်း

နိုင်ငံခြားသံရုံးတစ်ရုံးကို မြင်ယောင်ပါ။ MCP server သည် နိုင်ငံခြားဌာန ဖြစ်ပြီး
မိမိဘာသာစကား (JSON-RPC protocol) ဖြင့်သာ အလုပ်လုပ်သည်။ LangChain agent သည်
ပြည်တွင်းအဖွဲ့ ဖြစ်ပြီး မိမိပုံစံ (LangChain tool interface) ဖြင့်သာ နားလည်သည်။
နှစ်ဖွဲ့ တိုက်ရိုက်စကားပြောလျှင် နားမလည်နိုင်ပါ။ **Adapter သည် ဘာသာပြန်** ဖြစ်သည် —
နိုင်ငံခြားဌာန၏ စာရင်း (tool list) ကို ပြည်တွင်းပုံစံသို့ ပြန်ဆိုပေးပြီး၊
ပြည်တွင်းအမိန့် (tool.invoke) ကို နိုင်ငံခြားစာ (tools/call) အဖြစ် ပြောင်းပေးသည်။

လက်ထောက် (agent) ၏ အလုပ်လုပ်ပုံမှာမူ စုံထောက်တစ်ဦးနှင့် တူသည်။ အမှုတစ်ခု (မေးခွန်း) ရလျှင်
စုံထောက်သည် မိမိသိထားသည်ဖြင့် ချက်ချင်း မဖြေဘဲ "ဘယ်မှတ်တမ်းကို စစ်ရမည်" ဟု တွေးသည်
(model turn)။ မှတ်တမ်းစစ်ခိုင်းသည် (tool call)။ အစီရင်ခံစာ ပြန်ရသည် (tool message)။
ဖတ်ပြီး လိုသေးလျှင် ထပ်စစ်သည် (နောက် tool call)။ လုံလောက်ပြီဆိုမှ အဖြေရေးသည်
(final answer)။ ဤ အလှည့်ကျ loop သည် ReAct pattern ဖြစ်ပြီး `createAgent` က
အလိုအလျောက် ထိန်းပေးသည်။ ရပ်မည့် စည်းမျဉ်းမှာ ရိုးသည် — model ၏ အဖြေတွင်
tool call မပါလျှင် ပြီးဆုံးပြီ ဟု သတ်မှတ်သည်။

### Visual Explanation — loop နှင့် message စဉ်ကို ပုံဖြင့်ကြည့်ခြင်း

အထက်ပါ plate တွင် agent loop ၏ အဝိုင်းပုံစံကို မြင်ရသည် — model node မှ tool call ထွက်လျှင်
tools node သို့၊ tools node မှ ရလဒ်ပြန်လျှင် model node သို့။ Tool call မထွက်လျှင်
အဝိုင်းမှ ထွက်ခွာပြီး final answer ဖြစ်သည်။

**Figure 1 — Adapter နှင့် agent ၏ အလွှာများ**

```mermaid
flowchart TD
  A["MultiServerMCPClient<br/>{mcpServers: {bookfinder: {url, headers}}}"] -->|"getTools()"| B["LangChain tools<br/>name / schema / invoke()"]
  B --> C["createAgent({model, tools})"]
  M["FakeToolCallingModel<br/>(scripted turns)"] --> C
  C --> D["agent.invoke({messages: [HumanMessage]})"]
  D --> E["result.messages<br/>human -> ai -> tool -> ai"]
  B -.->|"tool.invoke() -> tools/call"| S["MCP server (:3907/mcp)<br/>JWT Bearer verify"]
```

**ပုံရှင်းလင်းချက် (Figure 1):** Client config မှ tool များ discover လုပ်သည်။ Tool များသည်
LangChain interface (name, schema, invoke) ကို လိုက်နာလာသဖြင့် agent က MCP ဟု မသိဘဲ
သာမန် tool အဖြစ် သုံးနိုင်သည်။ dotted line သည် tool.invoke() ၏ နောက်ကွယ်တွင်
MCP tools/call ဖြစ်ပွားပုံကို ပြသည် — authentication header သည် client config မှ
အလိုအလျောက် ပါသွားသည်။

**Figure 2 — Agent loop ၏ state အကူးအပြောင်း**

```mermaid
flowchart LR
  H["human message"] --> MODEL["model turn"]
  MODEL -->|"tool_calls ပါသည်"| TOOLS["tools turn<br/>ToolMessage ထုတ်သည်"]
  TOOLS -->|"ရလဒ်ပြန်ပို့သည်"| MODEL
  MODEL -->|"tool_calls မပါ"| FINAL["final ai message<br/>loop ရပ်သည်"]
```

**ပုံရှင်းလင်းချက် (Figure 2):** Loop တွင် state နှစ်ခုသာ ရှိသည် — model နှင့် tools။
Model turn တိုင်းက tool_calls ပါ/မပါ စစ်သည်။ ပါလျှင် tools state သို့ ကူးပြီး
call တစ်ခုချင်းစီအတွက် ToolMessage တစ်ခု ထုတ်သည်။ မပါလျှင် final answer ဖြစ်၍ ရပ်သည်။
ဤရိုးရှင်းသော စည်းမျဉ်းက အဆင့်များစွာ ရှိသည့် အလုပ်ကိုပါ ထိန်းနိုင်သည်။

**Figure 3 — တကယ့် demo ၏ message အစဉ်**

```mermaid
sequenceDiagram
  participant U as User
  participant A as Agent (model loop)
  participant T as search_books tool
  participant S as MCP Server (:3907)
  U->>A: HumanMessage "Find books whose title contains dune"
  A->>T: tool_call {name: search_books, args: {query: dune}, id: call_1}
  T->>S: tools/call (Bearer token ပါ)
  S-->>T: {count: 2, books: [Dune, Dune Messiah]}
  T-->>A: ToolMessage (tool_call_id: call_1)
  A-->>U: final ai message (tool_calls မပါ)
```

**ပုံရှင်းလင်းချက် (Figure 3):** Demo တွင် FakeToolCallingModel က ပထမ turn ၌
search_books call ကို script အတိုင်း ထုတ်ပြီး ဒုတိယ turn ၌ call မထုတ်ပါ။ ToolMessage ၏
`tool_call_id` သည် call ၏ `id` နှင့် တွဲဖက်နေခြင်းက အဖြေမှန်ကို မေးခွန်းမှန်နှင့်
ချိတ်ဆက်ပေးသည်။ Message လေးခု (human, ai, tool, ai) သည် loop တစ်ပတ်၏ အထောက်အထား ဖြစ်သည်။

### Conceptual Foundation — client config၊ tool schema၊ message များ

**MultiServerMCPClient** — Server များစွာကို config တစ်ခုတည်းဖြင့် ချိတ်နိုင်သည်။
Config ၏ ပုံစံမှာ —

```json
{
  "mcpServers": {
    "bookfinder": {
      "url": "http://127.0.0.1:3907/mcp",
      "headers": { "Authorization": "Bearer <token>" }
    }
  }
}
```

`url` ပါသော config သည် Streamable HTTP transport ကို သုံးသည်။ `transport: "stdio"` နှင့်
`command`/`args` ပါသော config ဆိုလျှင် local process ကို spawn လုပ်သည်။ `headers` သည်
request တိုင်းတွင် ပါသွားသဖြင့် authentication ကို တစ်နေရာတည်း၌ ထိန်းနိုင်သည်။

**Tool conversion** — `getTools()` သည် server တိုင်း၏ `tools/list` ကို ခေါ်ပြီး
tool တစ်ခုချင်းကို LangChain tool အဖြစ် ထုပ်ပေးသည်။ အရေးကြီးသည့်အချက်မှာ
**MCP ၏ inputSchema (JSON Schema draft-07) သည် ပြုပြင်မှုမရှိဘဲ `tool.schema` ထဲ
တိုက်ရိုက် ရောက်သည်** — adapter သည် schema ကို ပြန်မရေးပါ။ Tool ၏ interface မှာ —

- `tool.name` — ခေါ်မည့်အမည် (server ပေးသည့်အတိုင်း)
- `tool.schema` — argument များ၏ JSON Schema
- `tool.invoke(args)` — MCP `tools/call` ကို ခေါ်ပြီး ရလဒ် text ကို ပြန်ပေးသည်

**Message အမျိုးအစားများ** — Agent ၏ conversation သည် message list ဖြစ်သည်။
`HumanMessage` (type `human`) သည် user ၏ မေးခွန်း။ AI message (type `ai`) တွင်
`tool_calls` array ပါနိုင်သည် — call တစ်ခုစီ၌ `name`, `args`, `id`, `type: "tool_call"`
ရှိသည်။ `ToolMessage` (type `tool`) သည် call တစ်ခု၏ အဖြေဖြစ်ပြီး `tool_call_id` ဖြင့်
မူလ call နှင့် တွဲသည်။ `tool_calls` မပါသော AI message သည် final answer ဖြစ်သည်။

**FakeToolCallingModel** — Testing အတွက် langchain က export ပေးသည့် scripted model
ဖြစ်သည်။ Constructor တွင် `toolCalls` — turn တစ်ခုချင်းစီ၏ call list — ပေးရသည်။
ပထမ turn တွင် call ထုတ်၊ ဒုတိယ turn တွင် list အလွတ် ပေးလျှင် final answer ဖြစ်သည်။
API key လုံးဝ မလိုဘဲ agent loop အစစ်အမှန်ကို run နိုင်ခြင်းက CI testing အတွက်
အလွန်အသုံးဝင်သည်။

### Step-by-Step Examples — discover မှ agent run အထိ

အောက်ပါ အဆင့်များသည် `code/src/main.ts` ကို တကယ် run ထားသည့် အစဉ် ဖြစ်သည်။

**အဆင့် ၁ — Server start နှင့် token sign။** Authenticated MCP server ကို port 3907
ပေါ်တွင် start လုပ်ပြီး course-local secret ဖြင့် JWT sign သည် —

```text
authenticated MCP server on :3907
```

**အဆင့် ၂ — Tool discovery။** `getTools()` က tool နှစ်ခု ပြန်ပေးသည် —

```text
DISCOVERED TOOLS: search_books,list_authors
SCHEMA search_books: {"type":"object","properties":{"query":{"type":"string","minLength":1}},"required":["query"],"additionalProperties":false,"$schema":"http://json-schema.org/draft-07/schema#"}
SCHEMA list_authors: {"type":"object","properties":{},"$schema":"http://json-schema.org/draft-07/schema#"}
```

Schema ထဲရှိ `$schema` field က draft-07 ဖြစ်ကြောင်း အတည်ပြုသည် — zod schema မှ
JSON Schema သို့ SDK က ပြောင်းပေးထားခြင်း ဖြစ်သည်။

**အဆင့် ၃ — Direct invoke။** Agent မပါဘဲ tool ကို တိုက်ရိုက်ခေါ်ခြင်း —

```text
DIRECT INVOKE: "{\"count\":2,\"books\":[{\"title\":\"Dune\",\"author\":\"Frank Herbert\",\"year\":1965},{\"title\":\"Dune Messiah\",\"author\":\"Frank Herbert\",\"year\":1969}]}"
```

**အဆင့် ၄ — Agent run။** FakeToolCallingModel ဖြင့် loop run သည့်အခါ message လေးခု
အစဉ်လိုက် ထွက်သည် —

```text
AGENT MESSAGE SEQUENCE:
  human: "Find books whose title contains dune"
  ai: "Find books whose title contains dune"
  tool: "{\"count\":2,\"books\":[{\"title\":\"Dune\",\"author\":\"Frank Herbert\",\"year\":1965},{\"title\":\"Dune Messiah\",\"author\":\"Frank Herbert\",\"year\":1969}
  ai: "Find books whose title contains dune-Find books whose title contains dune-{\"count\":2,\"books\":[{\"title\":\"Dune\",\"author\":\"Frank Herbert\",\"year\":196
```

FakeToolCallingModel ၏ content သည် script အတိုင်း ပြန်ထုတ်သည့် စမ်းသပ်စာသား ဖြစ်သဖြင့်
အဓိပ္ပာယ်ရှိသော အဖြေ မဟုတ်ပါ — စစ်ရမည့်အရာမှာ message **အစဉ်နှင့် အမျိုးအစား** ဖြစ်သည်။
Real model တွင်မူ နောက်ဆုံး ai message သည် ရလဒ်ကို ဖတ်ရေးထားသော အဖြေစစ်စစ် ဖြစ်မည်။

## နည်းလမ်း နှိုင်းယှဉ်ချက်

| အချက် | Tool တိုက်ရိုက်ခေါ်ခြင်း | Function calling (provider API) | MCP + LangChain agent (ဤ module) |
|---|---|---|---|
| Tool ရှာဖွေမှု | code ထဲ hard-code | provider API တွင် ကိုယ်တိုင် ကြေညာ | `getTools()` ဖြင့် runtime discover |
| Tool ပြောင်းလဲလျှင် | code ပြင်ရမည် | ကြေညာချက် ပြင်ရမည် | server ဘက်ပြင်လျှင် agent ဘက် အလိုအလျောက် သိသည် |
| Loop ထိန်းချုပ်မှု | လူကိုယ်တိုင် ရေးရမည် | လူကိုယ်တိုင် ရေးရမည် | `createAgent` က အလိုအလျောက် ထိန်းသည် |
| Auth ထိန်းပုံ | request တိုင်း ထည့်ရမည် | provider key သီးသန့် | client config ၏ headers တစ်နေရာတည်း |
| Testing (key မလို) | ရနိုင်သည် | မရ — provider key လိုသည် | ရသည် — FakeToolCallingModel |

## AI နှင့် ဆက်စပ်မှု (AI Connection)

Agent တစ်ခု၏ ဦးနှောက်သည် LLM ဖြစ်သည်။ LLM သည် tool ၏ name/description/schema ကို
context ထဲ ဖတ်ပြီး မိမိဘာသာ call ဆုံးဖြတ်ချက် ချသည်။ ဤ module ၏ demo တွင် ထိုဆုံးဖြတ်ချက်ကို
FakeToolCallingModel ဖြင့် အစားထိုးထားသည် — ဆုံးဖြတ်ချက်သည် script ဖြစ်သော်လည်း
**loop ၏ ကျန်အစိတ်အပိုင်းအားလုံး (tool dispatch, MCP call, message threading) သည်
အစစ်အမှန်** ဖြစ်သည်။ ထို့ကြောင့် ဤ testing နည်းသည် integration bug များကို
key မကုန်ဘဲ ဖမ်းနိုင်သည်။

Real model သို့ ပြောင်းရန် တစ်ကြောင်းသာ လိုသည် — `code/src/realAgent.ts` ၏ pattern —

```typescript
import { ChatOpenAI } from "@langchain/openai";
// FakeToolCallingModel နေရာတွင် —
const model = new ChatOpenAI({ model: "gpt-4o-mini", temperature: 0 });
const agent = createAgent({ model, tools });
```

Run ရန် `OPENAI_API_KEY` env var လိုသည် (`export OPENAI_API_KEY="..."` — key ကို code ထဲ
hard-code မလုပ်ရ)။ ဤ course တွင် key မရှိသဖြင့် realAgent.ts ကို run မလုပ်ပါ —
tsc ဖြင့် type စစ်ပြီး pattern အဖြစ်သာ ဖော်ပြသည်။ Cursor၊ Claude Desktop ကဲ့သို့ host များသည်လည်း
ဤ loop ပင်ဖြစ်သည် — host က model နေရာတွင် ရှိပြီး MCP server များစွာ၏ tool များကို
အလှည့်ကျ ခေါ်ကာ အဖြေထုတ်ပေးသည်။

## လက်တွေ့ဥပမာ

Agent တည်ဆောက်ပုံ၏ အဓိက အစိတ်အပိုင်း (`code/src/main.ts` မှ ကောက်နုတ်ချက်) —

```typescript
const client = new MultiServerMCPClient({
  mcpServers: {
    bookfinder: {
      url: "http://127.0.0.1:3907/mcp",
      headers: { Authorization: `Bearer ${token}` },
    },
  },
});
const tools = await client.getTools();

const model = new FakeToolCallingModel({
  toolCalls: [
    [
      { name: "search_books", args: { query: "dune" }, id: "call_1", type: "tool_call" },
    ],
    [],
  ],
});
const agent = createAgent({ model, tools });
const result = await agent.invoke({
  messages: [new HumanMessage("Find books whose title contains dune")],
});
for (const m of result.messages) {
  console.log(`  ${m.getType()}:`, JSON.stringify(m.content).slice(0, 160));
}
```

Run command — `cd modules/07_langchain_integration/code && npx tsx src/main.ts`။
တကယ် run ရလဒ် (အပြည့်အစုံ) —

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

Demo သည် server နှင့် agent ကို process တစ်ခုတည်းတွင် run ပြီး client နှင့် server နှစ်ခုလုံးကို
ပြန်ပိတ်သည်။ Port 3907 သာ သုံးသည်။

## သတိထားရမည့်အချက်များ

- **Token မပါလျှင် 401** — Authenticated server သည် `Authorization: Bearer` header မပါသော initialize ကို ငြင်းပယ်သည်။ `getTools()` မအောင်မြင်လျှင် ပထမဆုံး စစ်ရမည့်အရာမှာ headers config ဖြစ်သည်။
- **Secret မကိုက်လျှင် 401** — Client က sign သည့် secret နှင့် server က verify သည့် secret တူရမည်။ Demo တွင် နှစ်ဖက်လုံး `DEMO_SECRET` တစ်ခုတည်းကို import လုပ်သဖြင့် အာမခံသည်။ Production တွင် env var ဖြင့် ထိန်းရမည်။
- **Session တစ်ခုလျှင် instance တစ်ခု** — Server ဘက်တွင် initialize တိုင်း `buildServer()` ခေါ်ရမည်။ Instance reuse လျှင် `Already connected to a transport` error တက်သည်။
- **tool_call_id တွဲဖက်မှု** — ToolMessage ၏ `tool_call_id` သည် မူလ call ၏ `id` နှင့် တူရမည်။ မတူလျှင် model က အဖြေကို မေးခွန်းနှင့် မချိတ်နိုင်တော့ပါ။
- **Loop အဆုံးမရှိခြင်း** — Model က turn တိုင်း tool call ထုတ်နေလျှင် loop မရပ်ပါ။ Production တွင် recursion limit (LangGraph ၏ config) သတ်မှတ်ရမည်။ FakeToolCallingModel တွင်မူ turn ကုန်လျှင် call အလွတ် ပြန်သဖြင့် အလိုအလျောက် ရပ်သည်။
- **FakeToolCallingModel ၏ content** — ၎င်း၏ final content သည် စမ်းသပ်စာသားသာ ဖြစ်သည်။ စစ်ရမည့်အရာမှာ message type အစဉ် (human/ai/tool/ai) ဖြစ်ပြီး စာသားအဓိပ္ပာယ် မဟုတ်ပါ။ Real အဖြေစစ်စစ် လိုလျှင် ChatOpenAI သုံးရမည်။
- **API key ကို code ထဲ မထည့်ရ** — `process.env.OPENAI_API_KEY` pattern ကိုသာ သုံးရမည်။ Key ကို output၊ log၊ git ထဲ မရောက်စေရ။

## မိမိကိုယ်ကို စစ်ဆေးခြင်း — Knowledge Check

**မေးခွန်း ၁။** langchain-mcp-adapters ၏ အဓိက တာဝန်မှာ အဘယ်နည်း။

**အဖြေ။** MCP server ၏ tool များကို discover လုပ်ပြီး LangChain tool interface (name, schema, invoke) အဖြစ် ထုပ်ပေးခြင်း ဖြစ်သည်။ InputSchema သည် JSON Schema အတိုင်း tool.schema ထဲ တိုက်ရိုက် ရောက်သည်။

**မေးခွန်း ၂။** Agent loop ရပ်သည့် စည်းမျဉ်းမှာ အဘယ်နည်း။

**အဖြေ။** Model ၏ AI message တွင် tool_calls မပါလျှင် ထို message သည် final answer ဖြစ်ပြီး loop ရပ်သည်။ Tool_calls ပါနေသမျှ tools state သို့ ကူးပြီး ဆက်လုပ်သည်။

**မေးခွန်း ၃။** FakeToolCallingModel ကို သုံးခြင်းဖြင့် မည်သည့်အရာကို key မလိုဘဲ စစ်နိုင်သနည်း။

**အဖြေ။** Agent loop အစစ်အမှန် — tool dispatch, MCP tools/call ခေါ်ယူမှု, ToolMessage threading, message အစဉ်။ ဆုံးဖြတ်ချက်သာ scripted ဖြစ်ပြီး ကျန် integration အားလုံး တကယ် run သည်။

**မေးခွန်း ၄။** ToolMessage ၏ tool_call_id သည် အဘယ်ကြောင့် အရေးကြီးသနည်း။

**အဖြေ။** Call တစ်ခုချင်းစီ၏ အဖြေကို မူလ call နှင့် တွဲဖက်ပေးသောကြောင့် ဖြစ်သည်။ Turn တစ်ခုတွင် call များစွာ ပါလျှင် အဖြေများ ရောထွေးမှု မဖြစ်စေဘဲ model က မှန်ကန်စွာ ဖတ်နိုင်သည်။

## Technical review notes

- **Run စစ်ခဲ့သည့် version** — Node v26.10.0၊ `langchain` 1.6.12၊ `langchain-mcp-adapters` 0.6.0၊ `@langchain/core` 1.5.6၊ `@langchain/langgraph` 1.8.1၊ `@modelcontextprotocol/sdk` 1.32.2၊ `express` 5.3.0၊ `zod` 3.25.76၊ `jsonwebtoken` 9.0.3။ `npx tsc --noEmit` error 0၊ `npx tsx src/main.ts` run အောင်မြင် (`LANGCHAIN-AGENT-DEMO-OK`)။ Lab — `[PASS] All 4/4`။
- **FakeToolCallingModel pattern** — `shared/probe_agent.ts` ဖြင့် ကြိုတင် အတည်ပြုပြီး (`AGENT-PROBE-OK`)။ `toolCalls: [[{name, args, id, type: "tool_call"}], []]` ပုံစံဖြင့် human/ai/tool/ai စဉ် ထွက်ကြောင်း module demo တွင် ထပ်မံ အတည်ပြုသည်။
- **မ run ခဲ့သည့်အပိုင်း** — `src/realAgent.ts` (ChatOpenAI pattern) ကို tsc ဖြင့် type စစ်ပြီးဖြစ်သော်လည်း `OPENAI_API_KEY` မရှိသဖြင့် run မလုပ်ပါ။ Real model ၏ အဖြေစာသား ပုံစံသည် model version အလိုက် ကွဲနိုင်သည်။
- **မသေချာသည့်အချက်** — langchain-mcp-adapters 0.6.0 ၏ ထုတ်ဝေရက် အတိအကျကို မအတည်ပြုနိုင်ပါ။ FakeToolCallingModel ၏ content ထုတ်ပုံ (စမ်းသပ်စာသား ဆက်စပ်ပုံ) သည် internal implementation ဖြစ်သဖြင့် version အသစ်များတွင် ပြောင်းနိုင်သည် — message type အစဉ်ကိုသာ အာမခံအဖြစ် စစ်သင့်သည်။
- **Port သတ်မှတ်ချက်** — ဤ module သည် 3907 ကိုသာ သုံးသည်။ :3999 ရှိ shared probe server ကို မထိပါ။
