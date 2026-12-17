# Module 05 — Building a Custom MCP Client: ကိုယ်ပိုင် MCP Client တည်ဆောက်ခြင်း

![client ၏ connect → discover → call flow](../../images/ch05_client_flow.svg)

*Figure — client ၏ connect, capability discovery, tool execution flow။*

## ဇာတ်လမ်းအစ

ယခုအထိ server ဘက်ကိုသာ တည်ဆောက်ခဲ့သည်။ Module 03 တွင် server ရေးခဲ့ပြီး module 04 တွင် ထို server ကို JWT ဖြင့် ကာကွယ်ခဲ့သည်။ စမ်းသပ်ရာတွင် SDK ၏ `Client` class ကို အသုံးပြုခဲ့သော်လည်း ထို client အတွင်း၌ ဘာများ ဖြစ်ပျက်နေသည်ကို အသေးစိတ် မကြည့်ရသေးပါ။ Client တစ်ခုသည် server နှင့် မည်သို့ ချိတ်ဆက်သနည်း၊ မည်သည့် capability ရှိသည်ကို မည်သို့ သိသနည်း၊ tool တစ်ခုကို မည်သို့ ခေါ်သနည်း၊ အဖြေကို မည်သို့ ဖတ်သနည်း — ဤမေးခွန်းများသည် ယခု module ၏ အကြောင်းအရာ ဖြစ်သည်။

ဤ module တွင် ကိုယ်ပိုင် MCP client project ကို တည်ဆောက်မည်။ အပိုင်းနှစ်ပိုင်း ပါသည်။ ပထမပိုင်း — calculator-style server ကို မိမိ code ထဲတွင်ပင် ထည့်ပြီး STDIO transport ဖြင့် spawn သည့် client။ ဒုတိယပိုင်း — module 04 ၏ Secure Notes server ကို in-process start ပြီး Bearer token ဖြင့် ချိတ်ဆက်သည့် authenticated HTTP client။ `listTools`, `callTool`, `listResources`, `readResource`, `listPrompts`, `getPrompt` — capability သုံးမျိုးလုံး၏ method ခြောက်ခုကို အပြည့်အစုံ အသုံးပြုမည်။ `isError` handling ကိုလည်း လက်တွေ့ ပြမည်။

သင်ခန်းစာကို အောက်ပါအစဉ်အတိုင်း ဖတ်ရမည် —

1. **ဇာတ်လမ်းအစ** — ရည်ရွယ်ချက်ကို သိရမည် (ဤအပိုင်း)။
2. **သမိုင်းနောက်ခံ** — client/server architecture နှင့် JSON-RPC ၏ ဇာစ်မြစ်။
3. **Intuitive Explanation** — စားသောက်ဆိုင် မှာယူမှု ဥပမာဖြင့် နားလည်ရမည်။
4. **Visual Explanation** — ပုံနှင့် diagram ဖြင့် မြင်ရမည်။
5. **Conceptual Foundation** — lifecycle, capability, request/response ကို တိကျစွာ လေ့လာရမည်။
6. **Step-by-Step Examples** — method ခြောက်ခုကို အဆင့်ဆင့် စမ်းရမည်။
7. **AI Connection** — host app များ၏ client အလုပ်လုပ်ပုံနှင့် ချိတ်ဆက်ရမည်။
8. **Knowledge Check** — မိမိကိုယ်တိုင် ပြန်ဖြေရမည်။

## သမိုင်းနောက်ခံ

**JSON-RPC 2.0 (2010)** — request/response message များကို JSON ဖြင့် ရေးသည့် remote procedure call specification သည် ၂၀၁၀ တွင် ပေါ်ထွက်ခဲ့သည်။ `id` field ဖြင့် request နှင့် response ကို တွဲဖက်ခြင်း၊ `method` နှင့် `params` ဖြင့် ခေါ်ဆိုခြင်း — ဤအခြေခံများသည် MCP ၏ message format ဖြစ်လာသည်။

**Language Server Protocol (2016)** — Microsoft က VS Code အတွက် LSP ကို ထုတ်ဝေခဲ့သည်။ Editor (client) နှင့် language server တို့ JSON-RPC ဖြင့် ဆက်သွယ်ပြီး initialize handshake, capability negotiation, request id matching စသည့် ပုံစံများကို လက်တွေ့ အသုံးပြုခဲ့သည်။ MCP ၏ lifecycle ဒီဇိုင်းသည် LSP မှ သိသိသာသာ လွှမ်းမိုးမှု ရရှိသည်။

**MCP (2024–2025)** — Anthropic က ၂၀၂၄ ခုနှစ် နိုဝင်ဘာတွင် open-source အဖြစ် ထုတ်ဝေခဲ့သည်။ Spec version 2024-11-05 တွင် STDIO နှင့် HTTP+SSE transport များ ပါဝင်ခဲ့သည်။ 2025-03-26 version တွင် Streamable HTTP transport ကို မိတ်ဆက်ခဲ့ပြီး OAuth 2.1 အခြေခံ authorization ထည့်သွင်းခဲ့သည်။ 2025-06-18 version တွင် authorization ကို ပိုမိုတိကျစွာ သတ်မှတ်ခဲ့သည်။ ၂၀၂၅ ခုနှစ်တွင် OpenAI၊ Google DeepMind၊ Microsoft တို့ လက်ခံကျင့်သုံးလာသည်။

**TypeScript SDK** — ဤ course တွင် `@modelcontextprotocol/sdk` 1.32.2 ကို အသုံးပြုသည်။ `Client` class သည် initialize handshake, id management, capability tracking ကို အလိုအလျောက် လုပ်ဆောင်ပေးသဖြင့် client ရေးသူသည် method များကိုသာ အာရုံစိုက်နိုင်သည်။

## အခြေခံသဘောတရား

### Intuitive Explanation — စားသောက်ဆိုင် မှာယူမှုဖြင့် နားလည်ခြင်း

စားသောက်ဆိုင်တစ်ဆိုင်သို့ ဝင်လာသော ဧည့်သည်တစ်ဦးကို မြင်ယောင်ကြည့်ပါ။ ပထမဆုံး ဆိုင်က နှုတ်ဆက်ပြီး မီနူးကို ကမ်းပေးသည် — ဤသည်မှာ **initialize handshake** ဖြစ်သည်။ ဆိုင်က "ဟင်းချက်နိုင်သည်၊ အချိုရည် ရနိုင်သည်၊ ဒေစာ မရှိ" ဟု ကြေညာလိုက်ခြင်းသည် **capability negotiation** ဖြစ်သည်။ ဧည့်သည်သည် မီနူးထဲမှ ဟင်းများကို ကြည့်သည် — **listTools**။ ဟင်းတစ်ပွဲ မှာသည် — **callTool**။ မှာစာတစ်ခုစီတွင် နံပါတ်တပ်ထားသဖြင့် ဟင်းပွဲများ ရောထွေးမသွားဘဲ မှာထားသူထံ မှန်မှန် ရောက်သည် — **request id matching**။

ဟင်းချက်၍ မရသော အခြေအနေ (ပစ္စည်း ကုန်သွားခြင်း) တွင် ဆိုင်က "မှာယူမှု လက်ခံသော်လည်း မချက်နိုင်" ဟု ပြန်ပြောသည် — ဤသည်မှာ **isError:true** ဖြစ်သည်။ မှာယူမှု ပုံစံကိုယ်တိုင် မှားခြင်း (မီနူးထဲ မရှိသော ဟင်းမှာခြင်း) မှာမူ အဆင့်တစ်ခု ပိုနိမ့်သော အမှား — **protocol error** ဖြစ်သည်။ ဤအမှားနှစ်မျိုးကို ခွဲခြားတတ်ခြင်းသည် client ရေးသူ၏ အဓိက တာဝန်တစ်ခု ဖြစ်သည်။

### Visual Explanation — ပုံများဖြင့် ကြည့်ခြင်း

အထက်ပါ plate ပုံတွင် client ၏ အဓိက အဆင့်များ — connect, discover, call — ကို transport နှစ်မျိုး (STDIO, HTTP) အလိုက် ပြထားသည်။ Client သည် server ၏ capability ကို အရင်သိပြီးမှသာ သက်ဆိုင်ရာ method ကို ခေါ်သည်။

**Figure 1 — client ၏ lifecycle အဆင့်များ**

```mermaid
flowchart TD
  A["Client ဖန်တီးခြင်း"] --> B["transport ဖြင့် connect"]
  B --> C["initialize request ပို့"]
  C --> D["server capabilities လက်ခံ"]
  D --> E["notifications/initialized ပို့"]
  E --> F["operation phase — listTools, callTool, readResource, getPrompt"]
  F --> G["close — transport ပိတ်"]
```

**ပုံရှင်းလင်းချက် (Figure 1):** Lifecycle သည် အဆင့်သုံးပိုင်း ရှိသည်။ Initialization အဆင့်တွင် protocol version နှင့် capability များကို နှစ်ဖက် သဘောတူညီအောင် ညှိသည်။ Operation အဆင့်တွင်မှ tool ခေါ်ခြင်း၊ resource ဖတ်ခြင်းများ လုပ်နိုင်သည်။ Shutdown အဆင့်တွင် transport ကို ပိတ်ပြီး အရင်းအမြစ်များ ပြန်လွှတ်သည်။ Initialize မပြုမီ operation method ခေါ်လျှင် server က ငြင်းသည်။

### Conceptual Foundation — capability, message, error

**Capability negotiation.** Initialize request တွင် client က မိမိ၏ capability နှင့် protocol version ကို ပို့သည် —

```json
{
  "jsonrpc": "2.0",
  "id": 1,
  "method": "initialize",
  "params": {
    "protocolVersion": "2025-06-18",
    "capabilities": {},
    "clientInfo": { "name": "custom-client", "version": "1.0.0" }
  }
}
```

Server က မိမိ၏ capability ဖြင့် ပြန်ဖြေသည် — `tools`, `resources`, `prompts` စသည်။ ထို capability ကြေညာချက်ထဲ မပါသော method ကို client က မခေါ်သင့်ပါ။ SDK ၏ `client.getServerCapabilities()` သည် ထိုကြေညာချက်ကို ပြန်ပေးသည်။

**Request id matching.** Request တိုင်းတွင် `id` တစ်ခု ပါသည်။ Server ၏ response သည် ထို `id` အတိုင်း ပြန်လာရမည်။ Transport ပေါ်တွင် response များ အစဉ်လိုက် ရောက်လာမည် မဟုတ်သဖြင့် client သည် pending map (`id` → request) ထားပြီး response ရောက်လာသည့်အခါ `id` ဖြင့် တွဲဖက်သည်။ Notification (ဥပမာ `notifications/initialized`) တွင် `id` မပါ — response မမျှော်လင့်ရပါ။

**Capability method ခြောက်ခု.** Tools အတွက် `listTools` (မည်သည့် tool ရှိသနည်း) နှင့် `callTool` (tool ကို ခေါ်ခြင်း)။ Resources အတွက် `listResources` နှင့် `readResource` (URI ဖြင့် ဖတ်ခြင်း)။ Prompts အတွက် `listPrompts` နှင့် `getPrompt` (argument ဖြင့် message template ထုတ်ယူခြင်း)။

**Error အဆင့်နှစ်ခု.** Tool အတွင်း ဖြစ်ပွားသော အမှား (ဥပမာ သုညဖြင့် စားခြင်း) သည် result ထဲတွင် `isError:true` ဖြင့် ပြန်လာသည် — protocol အဆင့်တွင် အောင်မြင်သော response ဖြစ်သည်။ Protocol အမှား (method မရှိ၊ argument မှား) သည် JSON-RPC `error` object ဖြင့် ပြန်လာသည်။ HTTP transport တွင် 401/403 ကဲ့သို့ transport-level အမှားများလည်း ရှိသေးသည်။

**Figure 2 — STDIO client နှင့် server ၏ message အပြန်အလှန်**

```mermaid
sequenceDiagram
  participant C as Client
  participant P as Server process (spawned)
  C->>P: spawn (stdin/stdout pipes)
  C->>P: initialize (id=1)
  P-->>C: result — capabilities (id=1)
  C->>P: notifications/initialized
  C->>P: tools/list (id=2)
  P-->>C: tools — add_numbers, divide (id=2)
  C->>P: tools/call divide(5,0) (id=3)
  P-->>C: result — isError:true, division by zero (id=3)
  C->>P: close — pipes ပိတ်
```

**ပုံရှင်းလင်းချက် (Figure 2):** STDIO transport တွင် client က server process ကို ကိုယ်တိုင် spawn လုပ်သည်။ Server ၏ stdout သည် protocol channel ဖြစ်သဖြင့် server က log ကို stderr သို့သာ ရေးရသည်။ Request တိုင်းတွင် id တိုးပေးပြီး response ကို id ဖြင့် တွဲဖက်သည်။ Divide tool ၏ သုညဖြင့်စားမှုသည် protocol error မဟုတ်ဘဲ result-level `isError:true` ဖြင့် ပြန်လာသည်ကို သတိပြုပါ။

### Step-by-Step Examples — method ခြောက်ခု စမ်းသပ်ခြင်း

အောက်ပါ ရလဒ်အားလုံးသည် `code/src/demo.ts` ၏ တကယ် run ရလဒ်များ ဖြစ်သည်။

**အဆင့် ၁ — connect နှင့် capability ကြည့်ခြင်း။** STDIO client သည် calculator server ကို spawn ပြီး ချိတ်ဆက်သည် —

```
[stdio] server: calc-stdio | capabilities: {"prompts":{"listChanged":true},"resources":{"listChanged":true},"tools":{"listChanged":true}}
```

**အဆင့် ၂ — listTools နှင့် callTool။** Tool စာရင်းကြည့်ပြီး `add_numbers` ခေါ်သည် —

```
[stdio] tools: add_numbers,divide
[stdio] add_numbers(12,30): 42
```

**အဆင့် ၃ — isError handling။** `divide(5,0)` ခေါ်လျှင် exception မတက်ဘဲ result ထဲတွင် အမှား ပြန်လာသည် —

```
[stdio] divide(5,0) isError: true | message: division by zero
```

**အဆင့် ၄ — listResources နှင့် readResource။** Resource စာရင်းကြည့်ပြီး URI ဖြင့် ဖတ်သည် —

```
[stdio] resources: calc://help
[stdio] readResource: [{"uri":"calc://help","mimeType":"text/plain","text":"tools: add_numbers(a,b), divide(a,b)"}]
```

**အဆင့် ၅ — listPrompts နှင့် getPrompt။** Prompt template ကို argument ဖြင့် ထုတ်ယူသည် —

```
[stdio] prompts: explain_result
[stdio] getPrompt: [{"role":"user","content":{"type":"text","text":"Explain the calculation 12 + 30 step by step."}}]
```

**အဆင့် ၆ — authenticated HTTP client။** Module 04 ၏ notes server ကို port 3905 တွင် in-process start ပြီး Bearer token ဖြင့် ချိတ်ဆက်ကာ method ခြောက်ခုလုံး ထပ်စမ်းသည် —

```
[http] tools: list_notes,add_note
[http] add_note: {"id":2,"text":"ဒုတိယ မှတ်စု — custom client မှ ရေးသည်။"}
[http] resources: notes://list
[http] prompts: review_notes
[http] read-only add_note rejected: Streamable HTTP error: Error POSTing to endpoint: {"error":"insufficient scope","required":"notes:write"}
```

Read-only token ဖြင့် write tool ခေါ်သည့်အခါ HTTP 403 သည် client ဘက်တွင် exception အဖြစ် ပေါ်လာသည် — ဤသည်မှာ transport-level အမှား ဖြစ်ပြီး result-level `isError` နှင့် မတူပါ။

## နည်းလမ်း နှိုင်းယှဉ်ချက်

Transport နှစ်မျိုး၏ client ဘက် ကွာခြားချက် —

| အချက် | STDIO client | Streamable HTTP client |
|---|---|---|
| Server စတင်ပုံ | client က process spawn လုပ်သည် | server ကြိုတင် run နေရမည် (သို့) in-process start |
| Channel | stdin/stdout pipes | HTTP POST/GET/DELETE |
| Authentication | process boundary ကိုယ်တိုင်က လုံခြုံမှု | Bearer token header လိုသည် |
| Session | process တစ်ခုလုံး | `mcp-session-id` header ဖြင့် ခွဲသည် |
| သင့်လျော်သည့်နေရာ | local tool၊ desktop host | remote server၊ multi-client |

Error အမျိုးအစား ခွဲခြားချက် —

| အမျိုးအစား | ပြန်လာပုံ | ဥပမာ | Client ၏ တုံ့ပြန်ပုံ |
|---|---|---|---|
| Tool-level error | result ၏ `isError:true` | divide(5,0) | result ကို ဖတ်ပြီး အမှားစာသား ပြသည် |
| Protocol error | JSON-RPC `error` object | unknown tool (-32602) | exception catch လုပ်သည် |
| Transport error | HTTP status (401/403) | scope မလုံလောက် | exception catch ပြီး token ပြင်သည် |

## AI နှင့် ဆက်စပ်မှု (AI Connection)

Claude Desktop၊ Cursor ကဲ့သို့ host app တိုင်းသည် အတွင်းပိုင်းတွင် MCP client တစ်ခု (သို့) အများအပြား ပါဝင်သည်။ Host က server များနှင့် ချိတ်ဆက်ပြီး `listTools` ဖြင့် tool စာရင်း ရယူကာ LLM ၏ tool schema အဖြစ် ပြောင်းလဲပေးသည်။ LLM က tool call တစ်ခု ဆုံးဖြတ်လျှင် host ၏ client က `callTool` ဖြင့် server ထံ ပို့ပြီး ရလဒ်ကို LLM ထံ ပြန်ထည့်ပေးသည်။ ဤ loop သည် module 07 တွင် LangChain agent ဖြင့် အသေးစိတ် လေ့လာမည့် agent loop ၏ အခြေခံ ဖြစ်သည်။

ကိုယ်ပိုင် client ရေးတတ်ခြင်းသည် host app ကိုယ်တိုင် တည်ဆောက်လိုသူအတွက် မရှိမဖြစ် လိုအပ်သည်။ Chat UI တစ်ခု၊ CLI tool တစ်ခု၊ automation script တစ်ခု — မည်သည့် app မဆို MCP client ထည့်လိုက်လျှင် server ecosystem တစ်ခုလုံး၏ tool များကို အသုံးပြုနိုင်လာသည်။ Authenticated client ရေးတတ်ခြင်းက remote server များနှင့် ချိတ်ဆက်နိုင်စေပြီး module 08 ၏ deploy လုပ်ထားသော server များအတွက် လမ်းဖွင့်ပေးသည်။

## လက်တွေ့ဥပမာ

အောက်ပါ snippet သည် authenticated HTTP client ချိတ်ဆက်ပုံ ဖြစ်သည် (`code/src/demo.ts` မှ) —

```typescript
const token = signToken("custom-client", "notes:read notes:write");
const httpClient = new Client({ name: "custom-http-client", version: "1.0.0" });
const httpTransport = new StreamableHTTPClientTransport(new URL(server.url), {
  requestInit: { headers: { Authorization: `Bearer ${token}` } },
});
await httpClient.connect(httpTransport);
const httpTools = await httpClient.listTools();
console.log("[http] tools:", httpTools.tools.map((t) => t.name).join(","));
```

Demo တစ်ခုလုံး run သည့် command —

```bash
cd modules/05_custom_client/code && npx tsx src/demo.ts
```

တကယ် run ရလဒ် (အပြည့်အစုံ) —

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

## သတိထားရမည့်အချက်များ

- **isError ကို exception နှင့် မရောရ။** Tool-level အမှားသည် result ထဲတွင် ပြန်လာသဖြင့် `try/catch` တည်းဖြင့် မမိပါ။ `result.isError` ကို စစ်ရမည်။ Catch သာရေးပြီး isError မစစ်လျှင် အမှားကို အောင်မြင်မှုဟု မှတ်ယူမိတတ်သည်။
- **STDIO server တွင် console.log မသုံးရ။** Stdout သည် protocol channel ဖြစ်သည်။ Log တစ်ကြောင်း ရောသွားလျှင် JSON parse ပျက်ပြီး client ချိတ်ဆက်မှု ပျက်သည်။ `console.error` (stderr) သာ သုံးရမည်။
- **Capability မကြေညာသော method မခေါ်ရ။** Server က prompts capability မကြေညာလျှင် `listPrompts` ခေါ်ခြင်းသည် အမှား ဖြစ်နိုင်သည်။ `getServerCapabilities()` ဖြင့် အရင်စစ်ပါ။
- **Pagination cursor ကို ကုန်အောင် လိုက်ရမည်။** `nextCursor` ပါလာလျှင် နောက်စာမျက်နှာ ထပ်တောင်းရမည်။ Cursor မပါမှ ပြီးဆုံးသည်။ Cursor တစ်ခုတည်း ပြန်ပေါ်လာလျှင် loop ဖြစ်နေသဖြင့် ရပ်ရမည်။
- **Session တစ်ခုလျှင် server instance တစ်ခု။** HTTP server ဘက်တွင် session အသစ်တိုင်း `buildServer()` factory ဖြင့် instance အသစ် ဖန်တီးရမည်။ Instance တစ်ခုကို transport နှစ်ခုနှင့် connect လုပ်၍ မရပါ။
- **Client close မမေ့ရ။** STDIO client close လုပ်လျှင် spawned process ပိတ်သည်။ HTTP client close လုပ်လျှင် session ဖျက်သိမ်းသည်။ Close မလုပ်လျှင် process နှင့် connection များ ကျန်ရစ်တတ်သည်။
- **Token ကို requestInit တွင်သာ ထည့်ရမည်။** URL ထဲ token မထည့်ရ — log နှင့် history များထဲ ပေါက်ကြားနိုင်သည်။

## မိမိကိုယ်ကို စစ်ဆေးခြင်း — Knowledge Check

**မေးခွန်း ၁။** Initialize handshake ၏ ရည်ရွယ်ချက်မှာ အဘယ်နည်း။

**အဖြေ ၁။** Protocol version နှင့် capability များကို နှစ်ဖက် သဘောတူညီအောင် ညှိခြင်း ဖြစ်သည်။ ထို့နောက်မှ operation method များ ခေါ်နိုင်သည်။

**မေးခွန်း ၂။** Response များ အစဉ်လိုက် မရောက်လျှင် client က မည်သို့ တွဲဖက်သနည်း။

**အဖြေ ၂။** Request တိုင်း၏ `id` ကို pending map တွင် သိမ်းထားပြီး response ၏ `id` ဖြင့် တွဲဖက်သည်။ Notification တွင် id မပါသဖြင့် response မမျှော်လင့်ရပါ။

**မေးခွန်း ၃။** `divide(5,0)` ၏ အမှားသည် မည်သည့် အဆင့်တွင် ပြန်လာသနည်း၊ exception တက်သလား။

**အဖြေ ၃။** Result-level `isError:true` ဖြင့် ပြန်လာသည်။ Protocol အဆင့်တွင် အောင်မြင်သော response ဖြစ်သဖြင့် exception မတက်ပါ။ `result.isError` ကို ကိုယ်တိုင် စစ်ရမည်။

**မေးခွန်း ၄။** `listResources` ၏ response တွင် `nextCursor` ပါလာလျှင် ဘာလုပ်ရမည်နည်း။

**အဖြေ ၄။** ထို cursor ဖြင့် `listResources` ကို ထပ်ခေါ်ရမည်။ `nextCursor` မပါသော response ရောက်မှ စာရင်း ပြည့်စုံသည်။

## Technical review notes

- Run စစ်ခဲ့သည့် version များ (2026-12-17) — Node v26.10.0, `@modelcontextprotocol/sdk` 1.32.2, `express` 5.3.0, `jsonwebtoken` 9.0.3, `zod` 3.25.76, `tsx` 4.23.16, `typescript` 5.9.3။
- Demo port — 3905။ Notes server ကို demo script တစ်ခုတည်းတွင် in-process start/close လုပ်သည်။ STDIO server (`src/calc-server.ts`) ကို client က `process.execPath` + `--import tsx` ဖြင့် spawn လုပ်သည်။
- `npx tsc --noEmit` — error 0။ `npx tsx src/demo.ts` — `CLIENT-DEMO-OK` ဖြင့် အဆုံးသတ်။
- Method ခြောက်ခုလုံး (listTools/callTool/listResources/readResource/listPrompts/getPrompt) ကို transport နှစ်မျိုးလုံးတွင် တကယ် run စစ်ပြီး ဖြစ်သည်။
- Lab သည် protocol flow ကို stdlib ဖြင့် simulate လုပ်ခြင်းသာ ဖြစ်ပြီး SDK ၏ internal implementation နှင့် တစ်ထပ်တည်း မဟုတ်ပါ — သဘောတရား (negotiation, id matching, error levels, cursor) ကို သင်ကြားရန် ဖြစ်သည်။
- Notes server ၏ secret သည် env var pattern (`process.env.NOTES_SECRET ?? "course-demo-secret"`) ဖြစ်ပြီး course-local ဥပမာတန်ဖိုးသာ ဖြစ်သည်။
