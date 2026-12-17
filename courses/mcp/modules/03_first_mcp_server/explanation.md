# Module 03 — Building Your First MCP Server

![Calculator server anatomy](../../images/ch03_server_anatomy.svg)

*Figure — Calculator MCP server ၏ အတွင်းပိုင်း ဖွဲ့စည်းပုံ — tools လေးခု၊ history resource၊ calc_prompt နှင့် transport နှစ်မျိုး။*

## ဇာတ်လမ်းအစ

Module 02 တွင် MCP ၏ သဘောတရားကို လေ့လာခဲ့ပြီး ဖြစ်သည်။ ယခု လက်တွေ့ တည်ဆောက်မည့် အလှည့် ဖြစ်သည်။ ရည်မှန်းချက်မှာ calculator MCP server တစ်ခု ဖြစ်သည် — `add`၊ `subtract`၊ `multiply`၊ `divide` tool လေးခု၊ တွက်ချက်မှု မှတ်တမ်းကို ဖတ်နိုင်သော `calc://history` resource၊ တွက်ခိုင်းသည့် message template `calc_prompt` တစ်ခု ပါဝင်မည်။ ထို့ပြင် server ကို STDIO နှင့် Streamable HTTP transport နှစ်မျိုးလုံးဖြင့် run နိုင်ရမည် — local desktop host အတွက်ရော remote client အတွက်ပါ တစ်ခုတည်းသော code base ဖြင့် ဖြေရှင်းမည်။

ဤ module သည် course တစ်လျှောက် တည်ဆောက်မည့် project သုံးခု၏ ပထမဆုံး project ဖြစ်သည်။ Calculator သည် ရိုးရှင်းသော်လည်း MCP server တစ်ခု၏ အစိတ်အပိုင်း အားလုံး — tool registration၊ schema validation၊ resource၊ prompt၊ transport၊ session — ကို ပြည့်စုံစွာ လေ့ကျင့်ပေးနိုင်သည်။

သင်ခန်းစာကို အောက်ပါအစဉ်အတိုင်း ဖတ်ရမည် —

1. **Introduction** — တည်ဆောက်မည့် server ၏ ပုံစံကို သိရမည် (ဤအပိုင်း)။
2. **Intuitive Explanation** — နေ့စဉ်ဘဝ ဥပမာဖြင့် အရင် နားလည်ရမည်။
3. **Visual Explanation** — server ၏ အတွင်းပိုင်းကို ပုံဖြင့် မြင်ရမည်။
4. **Conceptual Foundation** — SDK API နှင့် transport pattern များကို တိကျစွာ လေ့လာရမည်။
5. **Step-by-Step Examples** — တည်ဆောက်ပုံကို အဆင့်ဆင့် လိုက်ရမည်။
6. **AI Connection** — Inspector နှင့် Cursor တွင် ချိတ်ဆက်ပုံကို ချိတ်ဆက်ရမည်။
7. **Implementation** — TypeScript code နှင့် တကယ် run ရလဒ်များ။
8. **Knowledge Check** — မိမိကိုယ်တိုင် ပြန်ဖြေရမည်။

## သမိုင်းနောက်ခံ

MCP ၏ သမိုင်းကို module 02 တွင် အပြည့် ဖော်ပြထားပြီး ဖြစ်သည် — Anthropic က ၂၀၂၄ နိုဝင်ဘာတွင် open-source ထုတ်ဝေခဲ့ပြီး spec version `2024-11-05`၊ `2025-03-26`၊ `2025-06-18` ဖြင့် ဆင့်ကဲပြောင်းလဲလာသည်။ ဤ module အတွက် အရေးကြီးသော သမိုင်းအချက်နှစ်ခုမှာ —

**SDK ၏ high-level API** — အစောပိုင်း SDK များတွင် server ရေးရန် low-level `Server` class နှင့် request handler များကို ကိုယ်တိုင် ချိတ်ရသည်။ နောက်ပိုင်းတွင် `McpServer` high-level API ပေါ်လာပြီး `registerTool`၊ `registerResource`၊ `registerPrompt` ဟူသော method သုံးခုဖြင့် server တစ်ခုလုံးကို ကြေညာချက်သက်သက်ဖြင့် ရေးနိုင်လာသည်။ Zod schema မှ JSON Schema သို့ ပြောင်းလဲခြင်း၊ validation၊ dispatch အားလုံးကို SDK က တာဝန်ယူသည်။

**Streamable HTTP (2025-03-26 spec)** — ယခင် HTTP+SSE transport တွင် endpoint နှစ်ခု (SSE stream တစ်ခု၊ POST တစ်ခု) လိုအပ်ပြီး connection ပြတ်လျှင် ပြန်ချိတ်ရ ခက်ခဲသည်။ Streamable HTTP က endpoint တစ်ခုတည်းနှင့် session ID ဖြင့် ထို ပြဿနာကို ဖြေရှင်းခဲ့သည်။ ဤ module ၏ HTTP အပိုင်းသည် ထို transport ကို သုံးသည်။

**MCP Inspector** — MCP ecosystem ၏ တရားဝင် debugging tool ဖြစ်ပြီး `npx @modelcontextprotocol/inspector` ဖြင့် run နိုင်သည်။ Browser UI ဖြင့် server ၏ tool/resource/prompt များကို တိုက်ရိုက် စမ်းသပ်နိုင်သဖြင့် host တစ်ခုလုံး မတည်ဆောက်မီ server ကို သီးခြား စစ်ဆေးနိုင်သည်။

## အခြေခံသဘောတရား

### Intuitive Explanation — ဝန်ဆောင်မှုကောင်တာတစ်ခု တည်ထောင်ခြင်း

Calculator server တည်ဆောက်ခြင်းကို ဝန်ဆောင်မှုကောင်တာတစ်ခု ဖွင့်ခြင်းဖြင့် မြင်ယောင်ကြည့်ပါ။ ကောင်တာတွင် ဝန်ဆောင်မှုလေးမျိုး ရှိသည် — ပေါင်းခြင်း၊ နုတ်ခြင်း၊ မြှောက်ခြင်း၊ စားခြင်း။ ဝန်ဆောင်မှုတစ်ခုချင်းစီအတွက် လျှောက်လွှာပုံစံ တစ်ခုစီ ရှိသည် — ကိန်းနှစ်လုံး `a` နှင့် `b` ဖြည့်ရမည်၊ နှစ်လုံးလုံး number ဖြစ်ရမည်။ ပုံစံ မပြည့်စုံလျှင် ကောင်တာက လက်မခံဘဲ ပြန်ပေးသည် — ဤသည်မှာ schema validation ဖြစ်သည်။

ကောင်တာ၏ ဘေးတွင် မှတ်တမ်းစာအုပ်တစ်အုပ် ထားသည်။ အောင်မြင်သော တွက်ချက်မှုတိုင်းကို အစဉ်လိုက် ရေးမှတ်ထားသည်။ ဧည့်သည်က စာအုပ်ကို တောင်း၍ ဖတ်နိုင်သည် — ဤသည်မှာ `calc://history` resource ဖြစ်သည်။ ထို့ပြင် "တွက်ခိုင်းစာ" ပုံစံတစ်ခုလည်း ရှိသည် — expression တစ်ခု ဖြည့်လိုက်လျှင် အဆင့်ဆင့် တွက်ခိုင်းသည့် စာသား ထွက်လာသည် — ဤသည်မှာ `calc_prompt` ဖြစ်သည်။

ကောင်တာသို့ လာနိုင်သည့် လမ်းနှစ်လမ်း ရှိသည်။ ပထမလမ်းမှာ အိမ်တွင်းစကားပြောကြားနည်း (STDIO) — ကောင်တာဝန်ထမ်းကို မိမိအိမ်ထဲ ခေါ်ထားပြီး တိုက်ရိုက် စကားပြောခြင်း ဖြစ်သည်။ ဒုတိယလမ်းမှာ တယ်လီဖုန်းလိုင်း (HTTP) — ကောင်တာသည် အဝေးတွင် ရှိပြီး ဖုန်းခေါ်၍ မှာယူခြင်း ဖြစ်သည်။ ဖုန်းခေါ်ဆိုမှုတိုင်းတွင် "မည်သည့် ခေါ်ဆိုမှုအစဉ်မှ ဖြစ်သည်" ဟူသော session ID ကို ပြောရသည်။ ဝန်ဆောင်မှု အမျိုးအစားများမှာ လမ်းနှစ်လမ်းလုံးအတွက် တူညီသည် — လမ်းသာ ပြောင်းသည်။

### Visual Explanation — Server ၏ အတွင်းပိုင်းကို ပုံဖြင့်ကြည့်ခြင်း

အထက်ပါ plate ပုံတွင် calculator server ၏ အစိတ်အပိုင်းများကို ပြထားသည်။ အလယ်တွင် `McpServer` instance ရှိပြီး ၎င်း၏ ပတ်လည်တွင် register လုပ်ထားသော tool လေးခု၊ resource တစ်ခု၊ prompt တစ်ခု ရှိသည်။ အောက်ဘက်တွင် transport နှစ်မျိုး — STDIO နှင့် Streamable HTTP — ကို ပြထားပြီး transport သည် message များကို server ထဲသို့ သယ်ဆောင်ပေးသည့် တံခါးပေါက် ဖြစ်သည်။

**Figure 1 — Server အတွင်း request စီးဆင်းပုံ**

```mermaid
flowchart TD
  T["Transport<br/>STDIO or Streamable HTTP"] --> D["McpServer dispatch"]
  D -->|"tools/call add"| V["zod schema validation<br/>a: number, b: number"]
  V -->|"valid"| H["handler: a + b"]
  V -->|"invalid"| E["isError: true result"]
  H --> R["history record"]
  R --> C["content: text result"]
  C --> T
```

**ပုံရှင်းလင်းချက် (Figure 1):** Transport မှ ဝင်လာသော `tools/call` request ကို McpServer က tool အမည်ဖြင့် dispatch လုပ်သည်။ Zod schema validation အောင်မှ handler run သည်။ Handler သည် ရလဒ်ကို history ထဲ မှတ်ပြီး `content` array ဖြင့် ပြန်ပေးသည်။ Validation မအောင်လျှင် handler မ run ဘဲ `isError: true` result ထွက်သည်။ ဤ စီးဆင်းပုံသည် tool လေးခုလုံးအတွက် တူညီသည်။

**Figure 2 — STDIO နှင့် Streamable HTTP ၏ ချိတ်ဆက်ပုံ ကွာခြားချက်**

```mermaid
flowchart LR
  subgraph Local["Local (STDIO)"]
    H1["Host"] -->|"spawn child process"| S1["calculator server<br/>stdin/stdout"]
  end
  subgraph Remote["Remote (Streamable HTTP)"]
    H2["Client"] -->|"POST /mcp<br/>Mcp-Session-Id"| X["Express app :3903"]
    X --> S2["buildServer()<br/>session တစ်ခုလျှင် instance တစ်ခု"]
  end
```

**ပုံရှင်းလင်းချက် (Figure 2):** STDIO တွင် host က server ကို child process အဖြစ် spawn ပြီး stdin/stdout ဖြင့် စကားပြောသည် — process တစ်ခုလုံးသည် session တစ်ခု ဖြစ်သည်။ Streamable HTTP တွင် Express app တစ်ခုက request များကို လက်ခံပြီး session အသစ်တိုင်းအတွက် `buildServer()` factory ဖြင့် server instance အသစ် ဖန်တီးသည်။ Instance တစ်ခုကို transport နှစ်ခုနှင့် ချိတ်၍ မရသောကြောင့် factory pattern သည် မဖြစ်မနေ လိုအပ်သည်။

### Conceptual Foundation — SDK API နှင့် server ဖွဲ့စည်းပုံ

**Server architecture (03.1)** — MCP server တစ်ခုတွင် အလွှာသုံးလွှာ ရှိသည်ဟု မှတ်နိုင်သည် — (၁) capability layer: tool/resource/prompt registration များ၊ (၂) protocol layer: McpServer ၏ JSON-RPC dispatch နှင့် validation၊ (၃) transport layer: STDIO သို့မဟုတ် HTTP။ Capability layer ကို တစ်ကြိမ်ရေးပြီး transport layer ကို လဲလှယ်တပ်ဆင်နိုင်ခြင်းသည် ဤ module ၏ အဓိက သင်ခန်းစာ ဖြစ်သည်။

**TypeScript setup (03.2)** — Project တွင် `package.json` (`"type": "module"`)၊ `tsconfig.json` (module: NodeNext, strict: true) နှင့် `src/` folder လိုအပ်သည်။ Dependency များကို ဤ course ၏ shared workspace မှ symlink ဖြင့် ရယူထားသည်။ Run ရန် `tsx` ကို သုံးပြီး type check ကို `npx tsc --noEmit` ဖြင့် လုပ်သည်။ Version pin — sdk 1.32.2, express 5.3.0, zod 3.25.76, tsx 4.23.16, typescript 5.9.3, Node v26.10.0။

**From scratch (03.3)** — Server ၏ အရိုးရှင်းဆုံး ပုံစံမှာ —

```typescript
import { McpServer } from "@modelcontextprotocol/sdk/server/mcp.js";
import { StdioServerTransport } from "@modelcontextprotocol/sdk/server/stdio.js";

const server = new McpServer({ name: "calculator", version: "1.0.0" });
await server.connect(new StdioServerTransport());
```

`McpServer` constructor တွင် name နှင့် version ပေးရသည် — initialize result ၏ `serverInfo` ထဲ ဝင်သွားမည့် အချက်များ ဖြစ်သည်။ `connect()` က transport နှင့် ချိတ်ပြီး protocol layer ကို စတင်စေသည်။

**Registering tools (03.4)** — `registerTool(name, config, handler)` တွင် config ၌ `title`၊ `description`၊ `inputSchema` ပါသည်။ `inputSchema` သည် zod raw shape ဖြစ်သည် — ဥပမာ `{ a: z.number(), b: z.number() }`။ Handler သည် validated argument များကို object ဖြင့် လက်ခံပြီး `{ content: [{ type: "text", text: "..." }] }` ပြန်ရမည်။ Business error (ဥပမာ divide by zero) ကို `{ content: [...], isError: true }` ဖြင့် ပြန်ရသည် — exception ပစ်ခြင်းထက် ဤပုံစံက client အတွက် ပို၍ ဖတ်လွယ်သည်။

**Resources (03.5)** — `registerResource(name, uri, metadata, callback)` တွင် URI သည် `calc://history` ကဲ့သို့ scheme ပါသော string ဖြစ်သည်။ Metadata ၌ `mimeType` ပါသည်။ Callback သည် `{ contents: [{ uri, mimeType, text }] }` ပြန်ရမည်။ History resource သည် `application/json` ဖြစ်ပြီး တွက်ချက်မှု မှတ်တမ်း array ကို JSON string အဖြစ် ပြန်ပေးသည်။

**Prompts (03.6)** — `registerPrompt(name, config, callback)` တွင် `argsSchema` သည် zod shape ဖြစ်သည်။ Callback သည် `{ messages: [{ role: "user", content: { type: "text", text: "..." } }] }` ပြန်ရမည်။ `calc_prompt` သည် `expression` argument တစ်ခု လက်ခံပြီး အဆင့်ဆင့် တွက်ခိုင်းသည့် message ထုတ်ပေးသည်။

**STDIO (03.9)** — `StdioServerTransport` သည် process ၏ stdin မှ ဖတ်ပြီး stdout သို့ ရေးသည်။ Message တစ်ခုလျှင် တစ်ကြောင်း (newline-delimited JSON) ဖြစ်သည်။ Stdout သည် protocol channel ဖြစ်သဖြင့် server code ထဲ `console.log` လုံးဝ မသုံးရ — log ကို `console.error` ဖြင့်သာ ရေးရမည်။

**Streamable HTTP (03.10)** — `StreamableHTTPServerTransport` ကို `sessionIdGenerator` နှင့် `onsessioninitialized` callback ဖြင့် ဖန်တီးသည်။ Initialize request ဝင်လာသောအခါ server instance အသစ် ဖန်တီးပြီး transport နှင့် ချိတ်ရသည်။ Session ID ကို client ထံ response header ဖြင့် ပေးပြီး နောက် request များတွင် `Mcp-Session-Id` header ဖြင့် ပြန်ပါလာသည်။

**Express integration (03.11)** — Express app တွင် `express.json()` middleware ကို route များ မတိုင်မီ တပ်ရမည် — မဟုတ်လျှင် `req.body` သည် undefined ဖြစ်နေမည်။ `/mcp` route သုံးခု လိုအပ်သည် — POST (request များ)၊ GET (server-to-client stream)၊ DELETE (session ပိတ်ခြင်း)။ Session ရှိပြီးသား request ကို ၎င်း၏ transport ထံ တိုက်ရိုက် လွှဲပြီး session မရှိသော initialize ကိုသာ instance အသစ် ဖန်တီးသည်။

**HTTP communication (03.12)** — Client ဘက်တွင် `StreamableHTTPClientTransport` ကို URL ဖြင့် ဖန်တီးပြီး `client.connect()` ခေါ်လျှင် initialize handshake၊ session header စီမံခြင်း အားလုံးကို SDK က လုပ်ပေးသည်။ Server ဘက်မှ transport ၏ `handleRequest(req, res, req.body)` က HTTP request ကို JSON-RPC message အဖြစ် ပြောင်းလဲ စီမံပေးသည်။

### Step-by-Step Examples — Server ကို အဆင့်ဆင့် တည်ဆောက်ခြင်း

**အဆင့် ၁ — Factory ဖြင့် server တည်ဆောက်ခြင်း (03.3)** — `src/server.ts` တွင် `buildServer()` function ရေးသည်။ Session တစ်ခုလျှင် instance တစ်ခု လိုအပ်သဖြင့် module level တွင် instance တစ်ခုတည်း မထားဘဲ factory အဖြစ် ထုတ်ထားခြင်း ဖြစ်သည်။ History array ကို module level တွင် ထားသဖြင့် process တစ်ခုအတွင်း session အားလုံး မှတ်တမ်း မျှကြည့်နိုင်သည်။

**အဆင့် ၂ — Tool လေးခု register လုပ်ခြင်း (03.4)** — Tool တစ်ခုချင်းစီသည် `{ a: z.number(), b: z.number() }` schema သုံးသည်။ Divide တွင် `b === 0` စစ်ပြီး `isError: true` ပြန်သည်။ အောင်မြင်သော call တိုင်းသည် `record()` ဖြင့် history ထဲ ဝင်သည်။

**အဆင့် ၃ — Resource နှင့် prompt register လုပ်ခြင်း (03.5–03.6)** — `calc://history` resource သည် history array ကို `JSON.stringify` ဖြင့် ပြန်ပေးသည်။ `calc_prompt` သည် expression ကို message text ထဲ ထည့်ပေးသည်။

**အဆင့် ၄ — STDIO entry point (03.9)** — `src/stdio.ts` သည် `buildServer()` ကို ခေါ်ပြီး `StdioServerTransport` နှင့် ချိတ်သည်။ Run command — `npx tsx src/stdio.ts`။ Server သည် stdin မှ message စောင့်နေမည် ဖြစ်ပြီး log တစ်ကြောင်း stderr သို့ ထွက်သည် —

```
calculator server ready on stdio
```

**အဆင့် ၅ — HTTP demo run ခြင်း (03.10–03.12)** — `src/demo_http.ts` သည် Express app ကို port 3903 တွင် in-process start လုပ်ပြီး SDK client ဖြင့် tool လေးခုလုံး ခေါ်ကာ history ဖတ်ပြီး prompt ရယူသည်။ အဆုံးတွင် client နှင့် server နှစ်ခုလုံး ပိတ်သည်။ တကယ် run ရလဒ် (အပြည့်အစုံကို လက်တွေ့ဥပမာ အပိုင်းတွင် ဖော်ပြထားသည်) —

```
TOOLS: add,subtract,multiply,divide
ADD: [{"type":"text","text":"42"}]
SUBTRACT: [{"type":"text","text":"42"}]
MULTIPLY: [{"type":"text","text":"42"}]
DIVIDE: [{"type":"text","text":"12"}]
DIVIDE-ZERO isError: true [{"type":"text","text":"Division by zero is not allowed."}]
INVALID-ARGS isError: true
HTTP-DEMO-OK
```

Tool လေးခု၏ ရလဒ် သုံးခုသည် 42 ဖြစ်နေသည်ကို သတိပြုပါ — `12 + 30`၊ `50 − 8`၊ `6 × 7` သုံးခုလုံး 42 ရအောင် input များကို ရွေးထားခြင်း ဖြစ်သည်။

## နည်းလမ်း နှိုင်းယှဉ်ချက်

| အချက် | STDIO entry (`src/stdio.ts`) | Streamable HTTP entry (`src/http.ts`) |
|---|---|---|
| Run ပုံ | host က child process အဖြစ် spawn | standalone service အဖြစ် `npx tsx src/http.ts` |
| Port | မလိုပါ | 3903 (ဤ course ၏ သတ်မှတ် port) |
| Session | process တစ်ခု = session တစ်ခု | `Mcp-Session-Id` header ဖြင့် session များစွာ |
| Server instance | တစ်ခုတည်း | session တိုင်း `buildServer()` အသစ် |
| Log | `console.error` သာ (stdout ပိတ်ထားရ) | stderr သို့ ရေးသော်လည်း stdout ကန့်သတ်ချက် မရှိ |
| သင့်တော်သည့် host | Cursor, Claude Desktop, Inspector (STDIO mode) | Inspector (HTTP mode), remote client, module 05 |

## AI နှင့် ဆက်စပ်မှု (AI Connection)

Calculator server သည် AI host များနှင့် ချိတ်ဆက်ရာတွင် အောက်ပါအတိုင်း အလုပ်လုပ်သည် —

**MCP Inspector (03.7)** — Server ကို host မပါဘဲ စမ်းသပ်နိုင်သည့် တရားဝင် tool ဖြစ်သည်။ Terminal တွင် —

```bash
npx @modelcontextprotocol/inspector
```

Browser UI ပွင့်လာသောအခါ —

1. Transport Type တွင် `STDIO` ရွေးပါ။
2. Command တွင် `npx` ထည့်ပြီး Arguments တွင် `tsx src/stdio.ts` ထည့်ပါ (working directory ကို `modules/03_first_mcp_server/code` သို့ ချိန်ပါ)။
3. Connect နှိပ်ပါ — initialize handshake ပြီးလျှင် Tools tab တွင် `add`, `subtract`, `multiply`, `divide` ပေါ်လာမည်။
4. Tool တစ်ခုကို ရွေးပြီး `a`, `b` ဖြည့်ကာ Run Tool နှိပ်လျှင် ရလဒ်ကို ချက်ချင်း မြင်ရမည်။ Resources tab တွင် `calc://history` ကို ဖတ်နိုင်ပြီး Prompts tab တွင် `calc_prompt` ကို စမ်းနိုင်သည်။

HTTP mode အတွက် — အရင်ဆုံး `npx tsx src/http.ts` ဖြင့် server ကို run ထားပါ။ ထို့နောက် Inspector တွင် Transport Type ကို `Streamable HTTP` ပြောင်းပြီး URL တွင် `http://127.0.0.1:3903/mcp` ထည့်ကာ Connect နှိပ်ပါ။

**Cursor (03.8)** — Cursor editor တွင် MCP server ချိတ်ရန် project root ၌ `.cursor/mcp.json` ဖိုင် ဖန်တီးပါ (သို့မဟုတ် Settings → MCP တွင် Add Server)။ STDIO config ဥပမာ —

```json
{
  "mcpServers": {
    "calculator": {
      "command": "npx",
      "args": ["tsx", "/home/aungaung/Documents/MCP-Engineering-course/modules/03_first_mcp_server/code/src/stdio.ts"]
    }
  }
}
```

Cursor ကို restart လုပ်ပြီးနောက် Settings → MCP တွင် calculator server စိမ်းရောင် အမှတ်အသားဖြင့် ပေါ်လာမည်။ Agent mode တွင် "12 နှင့် 30 ကို ပေါင်းပါ" ဟု မေးလျှင် Cursor ၏ LLM က `add` tool ကို ခေါ်ရန် ဆုံးဖြတ်ပြီး user ခွင့်ပြုချက် တောင်းကာ server ထံ `tools/call` ပို့မည်။ ရလဒ် 42 ကို စကားပြောထဲ ပြန်ထည့်ပေးမည်။ ဤသည်မှာ module 02 တွင် လေ့လာခဲ့သော function calling + MCP ပေါင်းစပ်မှု၏ လက်တွေ့ ဖြစ်သည်။

Claude Desktop တွင်လည်း ထိုနည်းတူ `claude_desktop_config.json` ၏ `mcpServers` key အောက်တွင် ထို config ကို ထည့်နိုင်သည်။ Server code တစ်လုံးမျှ မပြင်ရပါ — ဤသည်မှာ MCP ၏ "တစ်ကြိမ်ရေး၊ နေရာတိုင်းသုံး" ကတိ ဖြစ်သည်။

## လက်တွေ့ဥပမာ — In-process HTTP demo အပြည့်

အောက်ပါ code သည် `src/demo_http.ts` ၏ အဓိက အပိုင်း ဖြစ်သည် — server ကို script တစ်ခုတည်းထဲတွင် start လုပ်ပြီး client run ပြီးလျှင် အားလုံး ပိတ်သည်။ Background process ကျန်မနေပါ။

```typescript
import { Client } from "@modelcontextprotocol/sdk/client/index.js";
import { StreamableHTTPClientTransport } from "@modelcontextprotocol/sdk/client/streamableHttp.js";
import { createCalculatorApp } from "./http_app.js";

const app = createCalculatorApp();
const httpServer = app.listen(3903);
await new Promise<void>((resolve) => httpServer.once("listening", () => resolve()));

const client = new Client({ name: "calculator-client", version: "1.0.0" });
const transport = new StreamableHTTPClientTransport(new URL("http://127.0.0.1:3903/mcp"));

try {
  await client.connect(transport);
  const add = await client.callTool({ name: "add", arguments: { a: 12, b: 30 } });
  console.log("ADD:", JSON.stringify(add.content));
  const bad = await client.callTool({ name: "divide", arguments: { a: 5, b: 0 } });
  console.log("DIVIDE-ZERO isError:", bad.isError, JSON.stringify(bad.content));
} finally {
  await client.close();
  await new Promise<void>((resolve, reject) =>
    httpServer.close((err) => (err ? reject(err) : resolve())),
  );
}
console.log("HTTP-DEMO-OK");
```

Run command — `cd modules/03_first_mcp_server/code && npx tsx src/demo_http.ts`။ တကယ် run ရလဒ် (file အပြည့်၏ output) —

```
calculator http server listening on :3903
TOOLS: add,subtract,multiply,divide
ADD: [{"type":"text","text":"42"}]
SUBTRACT: [{"type":"text","text":"42"}]
MULTIPLY: [{"type":"text","text":"42"}]
DIVIDE: [{"type":"text","text":"12"}]
DIVIDE-ZERO isError: true [{"type":"text","text":"Division by zero is not allowed."}]
INVALID-ARGS isError: true
HISTORY: [{"id":1,"op":"add","a":12,"b":30,"result":42},{"id":2,"op":"subtract","a":50,"b":8,"result":42},{"id":3,"op":"multiply","a":6,"b":7,"result":42},{"id":4,"op":"divide","a":144,"b":12,"result":12}]
PROMPTS: calc_prompt
PROMPT MSG: [{"role":"user","content":{"type":"text","text":"Compute the expression (12 + 30) / 6 step by step using the calculator tools, then state the final result."}}]
HTTP-DEMO-OK
```

History တွင် entry လေးခုသာ ပါသည်ကို သတိပြုပါ — divide-by-zero နှင့် invalid argument call နှစ်ခုသည် မှတ်တမ်းထဲ မဝင်ပါ။ အောင်မြင်သော တွက်ချက်မှုများကိုသာ မှတ်ခြင်း ဖြစ်သည်။

## သတိထားရမည့်အချက်များ

- **Server instance တစ်ခုလျှင် transport တစ်ခု** — Instance တစ်ခုကို transport နှစ်ခုနှင့် ချိတ်လျှင် `Already connected to a transport` error တက်သည်။ HTTP session တိုင်း `buildServer()` ခေါ်ရမည်။
- **`express.json()` ကို route မတိုင်မီ တပ်ရမည်** — Middleware နောက်ရောက်လျှင် `req.body` undefined ဖြစ်ပြီး initialize detection ပျက်ကာ session မစတင်နိုင်ပါ။
- **STDIO တွင် `console.log` မသုံးရ** — Stdout သည် protocol channel ဖြစ်သည်။ Log တစ်ကြောင်းကြောင့် connection တစ်ခုလုံး ပျက်နိုင်သည်။ `console.error` သာ သုံးပါ။
- **Session ID header ကို မမေ့ရ** — Initialize ပြီးနောက် request တိုင်းတွင် `Mcp-Session-Id` ပါရမည်။ SDK client က အလိုအလျောက် ထည့်ပေးသော်လည်း raw HTTP ဖြင့် စမ်းလျှင် ကိုယ်တိုင် ထည့်ရမည်။
- **Divide by zero ကို schema က မတားနိုင်** — `b: z.number()` သည် သုညကို လက်ခံသည်။ Business rule ဖြစ်သဖြင့် handler ထဲတွင် စစ်ပြီး `isError: true` ပြန်ရသည်။ Schema validation နှင့် business validation ကို ခွဲခြားနားလည်ရမည်။
- **Port ကို သတ်မှတ်ချက်အတိုင်း သုံးပါ** — ဤ course တွင် module 03 ၏ HTTP port သည် 3903 ဖြစ်သည်။ အခြား module များ၏ port များနှင့် မရောရပါ။
- **Demo အဆုံးတွင် ပိတ်ရမည်** — In-process demo သည် `finally` block တွင် client နှင့် http server နှစ်ခုလုံး ပိတ်ရမည်။ မပိတ်လျှင် port ပိတ်မနေဘဲ နောက် run များ `EADDRINUSE` ဖြစ်မည်။

## မိမိကိုယ်ကို စစ်ဆေးခြင်း — Knowledge Check

**မေးခွန်း ၁။** HTTP server တွင် session တိုင်းအတွက် server instance အသစ် အဘယ်ကြောင့် ဖန်တီးရသနည်း။
**အဖြေ။** McpServer instance တစ်ခုသည် transport တစ်ခုနှင့်သာ ချိတ်နိုင်သည်။ Session တစ်ခုလျှင် transport တစ်ခု ရှိသဖြင့် instance တစ်ခုလည်း သီးခြား လိုအပ်သည်။ Factory pattern ဖြင့် ဖြေရှင်းသည်။

**မေးခွန်း ၂။** Divide tool တွင် `b = 0` ကို schema က အဘယ်ကြောင့် မတားဆီးနိုင်သနည်း။
**အဖြေ။** သုညသည် number အမျိုးအစား ဖြစ်သဖြင့် zod schema က လက်ခံသည်။ Divide by zero သည် business rule ဖြစ်သဖြင့် handler ထဲတွင် စစ်ပြီး `isError: true` ဖြင့် ပြန်ရသည်။

**မေးခွန်း ၃။** `express.json()` middleware ကို route များနောက်တွင် တပ်လျှင် ဘာဖြစ်မည်နည်း။
**အဖြေ။** Route handler ရောက်သောအခါ `req.body` သည် undefined ဖြစ်နေမည်။ Initialize request ကို မသိနိုင်သဖြင့် session မစတင်နိုင်ဘဲ request များ ကျရှုံးမည်။

**မေးခွန်း ၄။** Calculator server ကို Cursor နှင့် ချိတ်ရန် မည်သည့်ဖိုင်တွင် မည်သို့ ရေးရမည်နည်း။
**အဖြေ။** Project root ၏ `.cursor/mcp.json` တွင် `mcpServers` key အောက်၌ calculator entry ထည့်သည် — `command: "npx"`, `args: ["tsx", "<stdio.ts ၏ absolute path>"]`။ Cursor restart ပြီးလျှင် Settings → MCP တွင် ပေါ်လာမည်။

## Technical review notes

- Version pin — sdk 1.32.2, express 5.3.0, zod 3.25.76, tsx 4.23.16, typescript 5.9.3, Node v26.10.0 ဖြင့် run စစ်ထားသည်။ `npx tsc --noEmit` error 0။
- `src/demo_http.ts` ကို run ပြီး output အပြည့်ကို ကူးထည့်ထားသည် — port 3903 သာ သုံးသည်။ Demo အဆုံးတွင် client/server ပိတ်ကြောင်း process exit ဖြင့် အတည်ပြုထားသည်။
- `src/stdio.ts` သည် standalone run နိုင်ပြီး stderr သို့ ready log ထုတ်သည်။ STDIO server ကို demo script အတွင်း spawn စစ်ရန် module 02 ၏ wire pattern ကို ကိုးကားနိုင်သည်။
- **MCP Inspector နှင့် Cursor အပိုင်းသည် UI အဆင့်များ ဖြစ်သည်** — config JSON နှင့် အဆင့်များကို တိကျစွာ ရေးထားသော်လည်း browser UI နှင့် Cursor editor ကို ဤ environment တွင် ကိုယ်တိုင် မစစ်ဆေးနိုင်ခဲ့ပါ။ Protocol အလွှာ (initialize/tools/resources/prompts) ကိုမူ SDK client ဖြင့် run စစ်ပြီး ဖြစ်သည်။ Inspector ၏ UI အသေးစိတ်သည် version အလိုက် အနည်းငယ် ကွဲနိုင်သည်။
- History သည် in-memory array ဖြစ်ပြီး process restart လျှင် ပျောက်သည် — persistence ကို ဤ module တွင် ရည်ရွယ်ထားခြင်း မရှိပါ။
- `.cursor/mcp.json` ဥပမာတွင် absolute path ကို ဤ repo ၏ တည်နေရာအတိုင်း ရေးထားသည် — အခြား machine တွင် မိမိ path ဖြင့် အစားထိုးရမည်။
