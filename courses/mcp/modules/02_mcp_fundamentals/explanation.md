# Module 02 — MCP Fundamentals: Protocol သဘောတရား

![MCP architecture](../../images/ch02_architecture.svg)

*Figure — MCP ၏ Host၊ Client၊ Server သုံးလွှာ ဖွဲ့စည်းပုံနှင့် JSON-RPC message စီးဆင်းပုံ။*

## ဇာတ်လမ်းအစ

Software engineer တစ်ဦးသည် AI assistant တစ်ခု တည်ဆောက်နေသည်။ Assistant က file များ ဖတ်ရမည်၊ database ကို query လုပ်ရမည်၊ ပြက္ခဒိန်တွင် အစည်းအဝေး အသစ်ထည့်ရမည်။ ပထမဆုံး အကြံမှာ function တစ်ခုချင်းစီကို ကိုယ်တိုင်ရေးပြီး LLM ၏ function calling နှင့် ချိတ်ခြင်း ဖြစ်သည်။ File system အတွက် code တစ်စုံ၊ database အတွက် code တစ်စုံ၊ ပြက္ခဒိန်အတွက် code တစ်စုံ — integration သုံးခု ရေးပြီးသည့်အခါ နောက်ထပ် tool အသစ်တစ်ခု ထည့်တိုင်း ထပ်ရေးရသည်။ ပိုဆိုးသည်မှာ — ထို integration များသည် မိမိ၏ app တစ်ခုတည်းအတွက်သာ အလုပ်လုပ်သည်။ အခြား AI app တစ်ခုက ထို tool များကို သုံးလိုလျှင် အားလုံး ပြန်ရေးရမည်။ Tool ပေါင်း M ခုနှင့် app ပေါင်း N ခု ရှိလျှင် integration ပေါင်း M × N ခု လိုအပ်သည့် ပြဿနာ ဖြစ်သည်။

MCP (Model Context Protocol — AI app များနှင့် ပြင်ပ tool၊ data များကို ချိတ်ဆက်ပေးသည့် စံ protocol) သည် ထို ပြဿနာကို ဖြေရှင်းသည်။ Tool တစ်ခုကို MCP server တစ်ခုအဖြစ် တစ်ကြိမ်တည်း ရေးလိုက်လျှင် MCP ကို နားလည်သည့် မည်သည့် AI app ကမဆို ထို server ကို ချိတ်၍ သုံးနိုင်သည်။ Integration ပေါင်း M × N မှ M + N သို့ လျော့သွားသည်။ ဤ module တွင် MCP ၏ architecture၊ connection lifecycle၊ capability သုံးမျိုး၊ transport နှစ်မျိုးနှင့် function calling နှင့် ကွာခြားချက်တို့ကို အခြေခံမှ စနစ်တကျ လေ့လာမည်။

သင်ခန်းစာကို အောက်ပါအစဉ်အတိုင်း ဖတ်ရမည် —

1. **Introduction** — ပြဿနာနှင့် သင်ယူမည့်အရာကို သိရမည် (ဤအပိုင်း)။
2. **Intuitive Explanation** — နေ့စဉ်ဘဝ ဥပမာဖြင့် အရင် နားလည်ရမည်။
3. **Visual Explanation** — ပုံနှင့် diagram ဖြင့် မြင်ရမည်။
4. **Conceptual Foundation** — protocol ၏ အဓိပ္ပာယ်၊ message ဖွဲ့စည်းပုံကို တိကျစွာ လေ့လာရမည်။
5. **Step-by-Step Examples** — JSON-RPC message များကို အဆင့်ဆင့် လိုက်ရမည်။
6. **AI Connection** — LLM agent များတွင် မည်သို့သုံးသည်ကို ချိတ်ဆက်ရမည်။
7. **Implementation** — TypeScript code ဖြင့် လက်တွေ့ စမ်းရမည်။
8. **Knowledge Check** — မိမိကိုယ်တိုင် ပြန်ဖြေရမည်။

## သမိုင်းနောက်ခံ

**JSON-RPC 2.0 (2010)** — remote procedure call ကို JSON ဖြင့် သယ်ဆောင်သည့် အလွန်ရှင်းလင်းသော specification ကို ၂၀၁၀ တွင် ထုတ်ဝေခဲ့သည်။ `method`၊ `params`၊ `id`၊ `result`၊ `error` ဟူသော field အနည်းငယ်သာ ပါဝင်ပြီး transport ပေါ်တွင် မမှီခိုသဖြင့် stdin/stdout၊ HTTP၊ WebSocket မည်သည့်လမ်းကြောင်းဖြင့်မဆို သယ်ဆောင်နိုင်သည်။ MCP သည် ဤ specification ကို message layer အဖြစ် ရွေးချယ်ခဲ့သည်။

**Language Server Protocol (2016)** — Microsoft သည် editor များနှင့် programming language tooling ကို ချိတ်ဆက်ရန် LSP ကို ဖော်ထုတ်ခဲ့သည်။ Editor တစ်ခုချင်းစီအတွက် language support တစ်ခုချင်း ရေးမည့်အစား protocol တစ်ခုတည်းဖြင့် ချိတ်ဆက်ခြင်း ဖြစ်သည်။ MCP ၏ အဓိကအကြံသည် ထို အောင်မြင်မှုကို AI integration နယ်ပယ်သို့ ယူဆောင်လာခြင်း ဖြစ်သည်။

**MCP (2024 နိုဝင်ဘာ)** — Anthropic က Model Context Protocol ကို open-source အဖြစ် ထုတ်ဝေခဲ့သည်။ Specification၊ TypeScript နှင့် Python SDK များ၊ reference server များ ပါဝင်သည်။ ပထမ spec version မှာ `2024-11-05` ဖြစ်သည်။

**Spec ဆင့်ကဲပြောင်းလဲမှု** — `2025-03-26` version တွင် HTTP+SSE transport ကို အစားထိုး၍ Streamable HTTP transport ကို မိတ်ဆက်ခဲ့သည်။ `2025-06-18` version တွင် elicitation၊ structured tool output နှင့် OAuth resource server သတ်မှတ်ချက်များ ထပ်မံပါဝင်လာသည်။ ဤ course သည် `2025-06-18` protocol version ကို အခြေခံသည်။

**ကျယ်ပြန့်စွာ လက်ခံလာမှု (2025)** — ၂၀၂၅ ခုနှစ်တွင် OpenAI၊ Google DeepMind နှင့် Microsoft တို့က MCP ကို လက်ခံကျင့်သုံးလာကြသည်။ Cursor၊ Claude Desktop၊ VS Code ကဲ့သို့ host များစွာက MCP client အဖြစ် ပါဝင်လာသဖြင့် server တစ်ခုတည်းကို app များစွာက မျှသုံးနိုင်သည့် ecosystem ဖြစ်လာသည်။

## အခြေခံသဘောတရား

### Intuitive Explanation — USB-C တစ်ပေါက်တည်းဖြင့် ချိတ်ခြင်း

လွန်ခဲ့သည့် ဆယ်စုနှစ်များတွင် ဖုန်းတစ်လုံးစီ၌ အားသွင်းပေါက် မတူညီခဲ့ပါ။ ဖုန်းအသစ်ဝယ်တိုင်း ကြိုးအသစ် လိုက်ဝယ်ရသည်။ USB-C စံ ပေါ်လာသည့်အခါ ပေါက်တစ်မျိုးတည်းဖြင့် ဖုန်း၊ laptop၊ နားကြပ်၊ monitor အားလုံးကို ချိတ်နိုင်လာသည်။ စံ၏ အကျိုးကျေးဇူးမှာ — ထုတ်လုပ်သူတိုင်းက မိမိဘက်မှ စံကို လိုက်နာရုံဖြင့် အခြား စံလိုက်နာသည့် ပစ္စည်းအားလုံးနှင့် အလုပ်လုပ်သွားခြင်း ဖြစ်သည်။

MCP သည် AI integration အတွက် ထို USB-C ပင် ဖြစ်သည်။ Server ဘက်က tool၊ resource၊ prompt များကို စံအတိုင်း ထုတ်ပေးသည်။ Client ဘက်က စံအတိုင်း ရှာဖွေ၊ ခေါ်ယူ၊ ဖတ်ရှုသည်။ နှစ်ဖက်လုံး စံကို လိုက်နာလျှင် မည်သည့် server ကို မည်သည့် app နှင့်မဆို ချိတ်နိုင်သည်။ Calculator server တစ်ခုကို Claude Desktop တွင် ချိတ်၍ သုံးနိုင်သကဲ့သို့ Cursor တွင်လည်း ပြန်ချိတ်၍ သုံးနိုင်သည် — server code တစ်လုံးမျှ ပြင်စရာ မလိုပါ။

နောက်ထပ် ဥပမာတစ်ခု — စားသောက်ဆိုင်၏ menu။ ဧည့်သည်သည် မီးဖိုချောင်ထဲ ဝင်၍ ဟင်းချက်နည်းကို သိစရာ မလိုပါ။ Menu တွင် ဟင်းအမည်၊ ပါဝင်ပစ္စည်း၊ ဈေးနှုန်း ရေးထားသည်ကို ကြည့်၍ မှာယူသည်။ MCP တွင် `tools/list` သည် menu တောင်းခြင်း ဖြစ်ပြီး `tools/call` သည် ဟင်းမှာခြင်း ဖြစ်သည်။ Tool ၏ `inputSchema` သည် မှာယူရာတွင် ဖြည့်ရမည့် ပုံစံလွှာ ဖြစ်သည် — မည်သည့် field လိုသည်၊ မည်သည့် အမျိုးအစား ဖြစ်ရမည်ကို တိကျစွာ သတ်မှတ်ထားသည်။

### Visual Explanation — သုံးလွှာ ဖွဲ့စည်းပုံကို ပုံဖြင့်ကြည့်ခြင်း

အထက်ပါ plate ပုံတွင် အလွှာသုံးလွှာ ပါသည်။ အပေါ်ဆုံးတွင် **Host** (AI app — ဥပမာ Claude Desktop၊ Cursor) ရှိသည်။ Host သည် LLM နှင့် စကားပြောပြီး tool မည်သည်ကို ခေါ်သင့်သည်ကို ဆုံးဖြတ်သည့်နေရာ ဖြစ်သည်။ Host အတွင်းတွင် **Client** တစ်ခု (သို့) တစ်ခုထက်ပို၍ ရှိသည်။ Client တစ်ခုသည် server တစ်ခုနှင့်သာ ချိတ်ဆက်သည် — ချိတ်ဆက်မှု တစ်ခုလျှင် client တစ်ခု ဟူသော စည်းမျဉ်း ဖြစ်သည်။ အောက်ဆုံးတွင် **Server** များ ရှိသည် — file system server၊ database server၊ calculator server စသည်ဖြင့်။ Server တစ်ခုချင်းစီသည် မိမိ၏ tool၊ resource၊ prompt များကိုသာ သိပြီး LLM ကို တိုက်ရိုက် မခေါ်ပါ။

**Figure 1 — Host၊ Client၊ Server ချိတ်ဆက်ပုံ**

```mermaid
flowchart TD
  subgraph Host["Host (AI app)"]
    LLM["LLM"]
    C1["MCP Client 1"]
    C2["MCP Client 2"]
  end
  S1["MCP Server A<br/>calculator (STDIO)"]
  S2["MCP Server B<br/>notes (Streamable HTTP)"]
  LLM --> C1
  LLM --> C2
  C1 -->|"JSON-RPC over STDIO"| S1
  C2 -->|"JSON-RPC over HTTP"| S2
```

**ပုံရှင်းလင်းချက် (Figure 1):** Host တစ်ခုအတွင်း client များစွာ ရှိနိုင်ပြီး client တစ်ခုသည် server တစ်ခုနှင့်သာ ချိတ်သည်။ Server A သည် local process အဖြစ် STDIO ဖြင့် ချိတ်ထားပြီး server B သည် remote တွင် Streamable HTTP ဖြင့် ချိတ်ထားသည်။ Transport မတူသော်လည်း message format မှာ JSON-RPC 2.0 တစ်မျိုးတည်း ဖြစ်သဖြင့် client ၏ ကျန် logic အားလုံး တူညီသည်။ ဤသည်မှာ MCP ၏ အဓိက ဒီဇိုင်းအားသာချက် ဖြစ်သည်။

### Conceptual Foundation — Protocol ၏ အဓိပ္ပာယ်နှင့် message များ

**MCP ဆိုသည်မှာ အဘယ်နည်း (02.1)** — MCP သည် AI app (host) နှင့် ပြင်ပ စွမ်းရည်များ (server) အကြား ဆက်သွယ်ပုံကို သတ်မှတ်သည့် open protocol ဖြစ်သည်။ Message layer တွင် JSON-RPC 2.0 ကို သုံးပြီး capability discovery၊ tool execution၊ resource reading၊ prompt template ဟူသော လုပ်ငန်းများကို စံတစ်ခုတည်းအောက်တွင် ထားရှိသည်။

**အဘယ်ကြောင့် MCP လိုသနည်း (02.2)** — Integration M × N ပြဿနာကို M + N သို့ လျှော့ချခြင်း၊ tool များကို runtime တွင် ရှာဖွေနိုင်ခြင်း (discovery)၊ schema ဖြင့် input ကို စစ်ဆေးနိုင်ခြင်း၊ host တစ်ခုမှ အခြား host သို့ server ကို ပြောင်းချိတ်နိုင်ခြင်း — ဤလေးချက်သည် MCP ၏ အဓိက တန်ဖိုး ဖြစ်သည်။

**Architecture (02.3–02.4)** — Host သည် user ၏ ခွင့်ပြုချက်ကို စီမံပြီး LLM ၏ ဆုံးဖြတ်ချက်များကို ထိန်းချုပ်သည်။ Client သည် protocol connection တစ်ခုကို တာဝန်ယူသည် — initialize handshake၊ request/response စီမံခြင်း၊ notification ဖတ်ခြင်း။ Server သည် capability များကို ထုတ်ပေးသည် — tool (လုပ်ဆောင်ချက်)၊ resource (ဖတ်ရန် data)၊ prompt (ပြန်သုံးနိုင်သော message template)။

**Connection lifecycle (02.5)** — Connection တိုင်းသည် အဆင့်သုံးဆင့်ဖြင့် စတင်ရမည် —

1. Client က `initialize` request ပို့သည် — မိမိ၏ protocol version၊ capabilities၊ clientInfo ပါသည်။
2. Server က မိမိ၏ protocol version၊ capabilities၊ serverInfo ဖြင့် ပြန်ဖြေသည်။
3. Client က `notifications/initialized` notification ပို့သည် — ထိုအချိန်မှသာ ပုံမှန် request များ စတင်ခွင့်ရှိသည်။

**Figure 2 — Connection lifecycle ၏ initialize handshake**

```mermaid
sequenceDiagram
  participant C as Client
  participant S as Server
  C->>S: initialize (protocolVersion, capabilities, clientInfo)
  S-->>C: result (protocolVersion, capabilities, serverInfo)
  C->>S: notifications/initialized
  C->>S: tools/list
  S-->>C: result (tools[])
  C->>S: tools/call (name, arguments)
  S-->>C: result (content[])
  C->>S: close (transport ပိတ်ခြင်း)
```

**ပုံရှင်းလင်းချက် (Figure 2):** Initialize handshake မပြီးမီ မည်သည့် operation request ကိုမျှ မပို့ရ။ `notifications/initialized` သည် id မပါသော notification ဖြစ်သဖြင့် server က အဖြေ ပြန်စရာ မလိုပါ။ Handshake ပြီးမှ `tools/list` ဖြင့် ရှာဖွေပြီး `tools/call` ဖြင့် ခေါ်ယူသည်။ Session အဆုံးတွင် transport ကို ပိတ်ခြင်းဖြင့် lifecycle ပြီးဆုံးသည်။

**Capabilities (02.6)** — Server သည် initialize result တွင် မိမိ ပံ့ပိုးသည့် capability များကို ကြေညာသည် — `tools` (ခေါ်၍ရသော လုပ်ဆောင်ချက်များ)၊ `resources` (ဖတ်၍ရသော data)၊ `prompts` (template များ)။ Client က ထို capability ရှိမှသာ သက်ဆိုင်ရာ method များကို ခေါ်သင့်သည်။ `listChanged: true` ပါလျှင် စာရင်း ပြောင်းလဲသည့်အခါ server က notification ပို့နိုင်သည်။

**Tool discovery နှင့် execution (02.7)** — `tools/list` သည် tool တစ်ခုချင်းစီ၏ `name`၊ `description`၊ `inputSchema` ကို ပြန်ပေးသည်။ LLM agent သည် ထို စာရင်းကို ကြည့်၍ မည်သည့် tool ကို မည်သည့် argument ဖြင့် ခေါ်မည်ကို ဆုံးဖြတ်သည်။ `tools/call` ၏ result တွင် `content` array ပါသည် — အများအားဖြင့် `{type: "text", text: "..."}` ပုံစံ ဖြစ်သည်။ Tool အတွင်း အမှားဖြစ်လျှင် `isError: true` ဖြင့် ပြန်လာပြီး protocol-level error (ဥပမာ method မရှိခြင်း) နှင့် ခွဲခြားထားသည်။

**Input schema validation (02.8)** — Tool တိုင်း၏ `inputSchema` သည် JSON Schema (draft-07) ဖြစ်သည်။ TypeScript SDK တွင် zod schema ဖြင့် ရေးပြီး SDK က JSON Schema အဖြစ် ပြောင်းပေးသည်။ Argument ၏ type မှားလျှင် (ဥပမာ number နေရာတွင် string) server က `isError: true` ဖြင့် ငြင်းပယ်သည် — handler code ထဲသို့ မှားသော input မရောက်မီ တားဆီးခြင်း ဖြစ်သည်။

**Local vs remote (02.9)** — Local server သည် host ၏ machine ပေါ်တွင် child process အဖြစ် run ပြီး STDIO transport ဖြင့် ချိတ်သည်။ Remote server သည် network ပေါ်တွင် run ပြီး Streamable HTTP transport ဖြင့် ချိတ်သည်။ Local သည် latency နည်းပြီး setup လွယ်ကူသည်။ Remote သည် user များစွာက မျှသုံးနိုင်ပြီး deploy သီးခြား လုပ်နိုင်သည်။

**Streamable HTTP transport (02.10)** — Endpoint တစ်ခုတည်း (ဥပမာ `/mcp`) တွင် POST ဖြင့် request ပို့ပြီး GET ဖြင့် server-to-client stream ဖွင့်နိုင်သည်။ Initialize ပြီးလျှင် server က `Mcp-Session-Id` header ဖြင့် session ID ပေးသည်။ နောက် request တိုင်းတွင် ထို header ကို ပြန်ထည့်ရမည်။ Session တစ်ခုလျှင် server instance တစ်ခု ဖန်တီးရမည် — instance တစ်ခုကို transport နှစ်ခုနှင့် ချိတ်၍ မရပါ။

**Traditional integration နှင့် MCP (02.11)** — ရိုးရာနည်းတွင် app တစ်ခုချင်းစီက API wrapper ကိုယ်တိုင်ရေးပြီး function စာရင်းကို hard-code လုပ်သည်။ MCP တွင် server ကို တစ်ကြိမ်ရေးပြီး မည်သည့် host ကမဆို runtime တွင် discover လုပ်၍ သုံးသည်။

**Function calling နှင့် MCP (02.12)** — Function calling သည် LLM provider ၏ feature ဖြစ်ပြီး model က မည်သည့် function ကို မည်သည့် argument ဖြင့် ခေါ်လိုသည်ကို JSON ဖြင့် ထုတ်ပေးခြင်းသာ ဖြစ်သည်။ Function ကို တကယ် run သည့် code၊ ရှာဖွေပုံ၊ ချိတ်ဆက်ပုံ မပါဝင်ပါ။ MCP သည် ထို ကွက်လပ်ကို ဖြည့်သည် — discovery၊ execution၊ transport၊ session အားလုံးကို သတ်မှတ်ပေးသည်။ နှစ်ခုသည် ပြိုင်ဘက် မဟုတ်ဘဲ အလွှာချင်း ဖြည့်စွက်သည် — LLM က function calling ဖြင့် ဆုံးဖြတ်ပြီး host က MCP ဖြင့် အကောင်အထည်ဖော်သည်။

**JSON-RPC message ဥပမာ** — `tools/call` request တစ်ခု၏ ပုံစံ —

```json
{
  "jsonrpc": "2.0",
  "id": 3,
  "method": "tools/call",
  "params": { "name": "add_numbers", "arguments": { "a": 3, "b": 4 } }
}
```

အဖြေ result တွင် `id` သည် request ၏ `id` နှင့် တူညီရမည် — ထို `id` ဖြင့်သာ client က အဖြေကို မိမိ၏ request နှင့် တွဲဖက်နိုင်သည်။ Notification တွင် `id` မပါသဖြင့် အဖြေ မမျှော်လင့်ရပါ။

### Step-by-Step Examples — Wire ပေါ်မှ message အစစ်များ

အောက်ပါ message များသည် `code/src/wire_demo.ts` ကို run ၍ ရသည့် တကယ် output မှ ကူးထားခြင်း ဖြစ်သည်။ `>>` သည် client မှ server သို့ ပို့သော message၊ `<<` သည် server မှ ပြန်လာသော message ဖြစ်သည်။

**ဥပမာ ၁ — initialize request နှင့် result**

Client က ပို့သည် —

```json
{"jsonrpc":"2.0","id":1,"method":"initialize","params":{"protocolVersion":"2025-06-18","capabilities":{},"clientInfo":{"name":"wire-client","version":"1.0.0"}}}
```

Server က ပြန်ဖြေသည် —

```json
{"result":{"protocolVersion":"2025-06-18","capabilities":{"tools":{"listChanged":true},"resources":{"listChanged":true},"prompts":{"listChanged":true}},"serverInfo":{"name":"fundamentals","version":"1.0.0"}},"jsonrpc":"2.0","id":1}
```

Server ၏ capability သုံးမျိုးလုံး ထုတ်ပေးထားသည်ကို တွေ့ရသည်။ `id: 1` နှစ်ဖက် တူညီသည်။

**ဥပမာ ၂ — initialized notification**

```json
{"jsonrpc":"2.0","method":"notifications/initialized","params":{}}
```

`id` မပါပါ — notification ဖြစ်သဖြင့် server က အဖြေ မပို့ပါ။ ဤ message ပြီးမှသာ operation များ စတင်သည်။

**ဥပမာ ၃ — tools/list ဖြင့် discovery**

Request — `{"jsonrpc":"2.0","id":2,"method":"tools/list","params":{}}`။ Server ၏ အဖြေ (run output အတိုင်း) —

```json
{"result":{"tools":[{"name":"add_numbers","title":"Add two numbers","description":"Return a + b.","inputSchema":{"type":"object","properties":{"a":{"type":"number"},"b":{"type":"number"}},"required":["a","b"],"additionalProperties":false,"$schema":"http://json-schema.org/draft-07/schema#"},"execution":{"taskSupport":"forbidden"}}]},"jsonrpc":"2.0","id":2}
```

`inputSchema` တွင် `a` နှင့် `b` နှစ်ခုလုံး number ဖြစ်ရမည်၊ နှစ်ခုလုံး required ဖြစ်သည်ကို တိကျစွာ တွေ့ရသည်။

**ဥပမာ ၄ — tools/call ဖြင့် execution**

Request — `{"jsonrpc":"2.0","id":3,"method":"tools/call","params":{"name":"add_numbers","arguments":{"a":3,"b":4}}}`။ အဖြေ —

```json
{"result":{"content":[{"type":"text","text":"7"}]},"jsonrpc":"2.0","id":3}
```

Result ၏ `content` array တွင် text item တစ်ခု ပါသည် — `3 + 4 = 7`။

**ဥပမာ ၅ — Schema validation က မှားသော input ကို တားဆီးပုံ**

`b` နေရာတွင် string `"four"` ပေးလျှင် —

```json
{"result":{"content":[{"type":"text","text":"MCP error -32602: Input validation error: Invalid arguments for tool add_numbers: Expected number, received string at b"}],"isError":true},"jsonrpc":"2.0","id":4}
```

Handler မ run မီ schema validation က တားဆီးလိုက်သည်။ `isError: true` ပါသဖြင့် client က ဤသည်မှာ tool execution အမှား ဖြစ်ကြောင်း သိနိုင်သည်။

## နည်းလမ်း နှိုင်းယှဉ်ချက်

**STDIO vs Streamable HTTP (transport နှစ်မျိုး)**

| အချက် | STDIO | Streamable HTTP |
|---|---|---|
| နေရာ | local machine ပေါ်တွင် child process | network ပေါ်တွင် standalone service |
| လမ်းကြောင်း | stdin/stdout (newline ဖြင့် ပိုင်း) | HTTP POST/GET/DELETE endpoint တစ်ခု |
| Session | process တစ်ခု = session တစ်ခု | `Mcp-Session-Id` header ဖြင့် ခွဲခြား |
| Auth | process spawn ခွင့်ဖြင့် သွယ်ဝိုက် | HTTP header (ဥပမာ Bearer token) |
| သင့်တော်သည့်နေရာ | desktop host၊ personal tool | multi-user service၊ cloud deploy |

**Function calling vs MCP**

| အချက် | Function calling | MCP |
|---|---|---|
| အလွှာ | LLM provider feature | app နှင့် tool အကြား protocol |
| တာဝန် | ခေါ်လိုသည့် function ကို JSON ဖြင့် ထုတ်ပေးခြင်း | discovery၊ execution၊ transport၊ session |
| Tool ရှာဖွေမှု | developer က hard-code | `tools/list` ဖြင့် runtime discovery |
| ပြန်သုံးနိုင်မှု | provider တစ်ခု၏ format အတိုင်း | host တိုင်းအတွက် စံတစ်ခုတည်း |

**ရိုးရာ integration vs MCP** — ရိုးရာနည်းတွင် tool တစ်ခုချင်းအတွက် wrapper ကို app တစ်ခုချင်းစီ ရေးရသည် (M × N)။ MCP တွင် server တစ်ကြိမ်ရေးပြီး host အားလုံးက ချိတ်သုံးသည် (M + N)။

## AI နှင့် ဆက်စပ်မှု (AI Connection)

LLM agent တစ်ခု၏ အလုပ်လုပ်ပုံ loop သည် MCP နှင့် တိုက်ရိုက် ဆက်စပ်သည် —

1. Host က user ၏ မေးခွန်းကို LLM ထံ ပို့သည်။ ထိုအခါ ချိတ်ထားသော server များမှ `tools/list` ဖြင့် ရသည့် tool စာရင်းနှင့် schema များကိုပါ ထည့်ပေးသည်။
2. LLM က tool ခေါ်ရန် လိုအပ်သည်ဟု ဆုံးဖြတ်လျှင် function calling format ဖြင့် tool အမည်နှင့် argument များကို ထုတ်ပေးသည်။
3. Host က ထို ဆုံးဖြတ်ချက်ကို MCP client ထံ လွှဲသည် — client က `tools/call` request အဖြစ် server ထံ ပို့သည်။
4. Server က schema validation လုပ်ပြီး handler run ကာ `content` ပြန်ပေးသည်။
5. Host က ရလဒ်ကို LLM ထံ ပြန်ထည့်ပေးပြီး နောက်တစ်ဆင့် ဆုံးဖြတ်စေသည် — အဖြေ ပြည့်စုံသည်အထိ loop ဆက်လည်သည်။

Cursor နှင့် Claude Desktop ကဲ့သို့ host များသည် ဤ loop ကို built-in လုပ်ထားသည်။ Developer အနေဖြင့် server တစ်ခု ရေးရုံဖြင့် ထို host များ၏ LLM များက မိမိ tool ကို အလိုအလျောက် သုံးလာသည်။ Module 03 တွင် calculator server ကို ရေးပြီး Cursor နှင့် ချိတ်မည်။ Module 07 တွင် LangChain agent က `langchain-mcp-adapters` ဖြင့် MCP tool များကို တိုက်ရိုက် သုံးပုံကို လေ့လာမည်။

Resource နှင့် prompt သည်လည်း agent workflow တွင် အရေးပါသည်။ Resource သည် agent က ဖတ်ရှုနိုင်သည့် context (ဥပမာ မှတ်တမ်း၊ config) ဖြစ်ပြီး prompt သည် host ၏ UI တွင် user ရွေးချယ်နိုင်သော template ဖြစ်သည်။ Tool သည် "လုပ်ဆောင်ချက်"၊ resource သည် "ဖတ်စရာ"၊ prompt သည် "မေးခွန်းပုံစံ" ဟု မှတ်ထားနိုင်သည်။

## လက်တွေ့ဥပမာ — TypeScript ဖြင့် lifecycle တစ်ခုလုံး run ခြင်း

အောက်ပါ code သည် `code/src/demo.ts` ဖြစ်သည် — SDK client က server ကို child process အဖြစ် spawn ပြီး initialize၊ discovery၊ call၊ read၊ prompt၊ close အားလုံးကို script တစ်ခုတည်းတွင် လုပ်ဆောင်သည်။

```typescript
import { Client } from "@modelcontextprotocol/sdk/client/index.js";
import { StdioClientTransport } from "@modelcontextprotocol/sdk/client/stdio.js";

const client = new Client({ name: "fundamentals-client", version: "1.0.0" });
const transport = new StdioClientTransport({
  command: process.execPath,
  args: ["--import", "tsx", "src/server.ts"],
  cwd: import.meta.dirname + "/..",
});

await client.connect(transport);
console.log("SERVER:", JSON.stringify(client.getServerVersion()));
console.log("CAPABILITIES:", JSON.stringify(client.getServerCapabilities()));

const tools = await client.listTools();
console.log("TOOLS:", tools.tools.map((t) => t.name).join(","));

const res = await client.callTool({ name: "add_numbers", arguments: { a: 3, b: 4 } });
console.log("CALL:", JSON.stringify(res.content));

await client.close();
console.log("DEMO-OK");
```

Run command — `cd modules/02_mcp_fundamentals/code && npx tsx src/demo.ts`။ တကယ် run ရလဒ် —

```
fundamentals server ready on stdio
SERVER: {"name":"fundamentals","version":"1.0.0"}
CAPABILITIES: {"prompts":{"listChanged":true},"resources":{"listChanged":true},"tools":{"listChanged":true}}
TOOLS: add_numbers
CALL: [{"type":"text","text":"7"}]
RESOURCES: demo://greeting
READ: [{"uri":"demo://greeting","mimeType":"text/plain","text":"hello from MCP"}]
PROMPTS: summarize
PROMPT MSG: [{"role":"user","content":{"type":"text","text":"Summarize: MCP"}}]
DEMO-OK
```

(အထက်ပါ output သည် repo ရှိ demo အပြည့်၏ run ရလဒ် ဖြစ်သည် — snippet တွင် resource/prompt အပိုင်းကို ချုံ့ထားသော်လည်း run သည် file အပြည့်ဖြင့် ဖြစ်သည်။) Wire-level message များကို ကိုယ်တိုင် ကြည့်လိုလျှင် `npx tsx src/wire_demo.ts` ကို run ပါ — initialize၊ tools/list၊ tools/call ၏ JSON-RPC message အစစ်များကို ပို့/လက်ခံ အစဉ်လိုက် ပြသမည်။

## သတိထားရမည့်အချက်များ

- **Initialize handshake ကို မကျော်ရ** — `initialize` နှင့် `notifications/initialized` မပြီးမီ operation request ပို့လျှင် server က ငြင်းပယ်သည်။ SDK ၏ `connect()` က ဤအပိုင်းကို အလိုအလျောက် လုပ်ပေးသည်။
- **STDIO server တွင် stdout ကို ညစ်ညမ်းမစေရ** — stdout သည် protocol channel ဖြစ်သည်။ `console.log` တစ်ကြောင်း ထွက်သွားလျှင် client ၏ JSON parse ပျက်ပြီး connection တစ်ခုလုံး ပျက်စီးနိုင်သည်။ Log ကို `console.error` (stderr) ဖြင့်သာ ရေးရမည်။
- **Server instance တစ်ခုလျှင် transport တစ်ခု** — `McpServer` instance တစ်ခုကို transport နှစ်ခုနှင့် connect လုပ်လျှင် `Already connected to a transport` error တက်သည်။ HTTP session တိုင်းအတွက် `buildServer()` factory ဖြင့် instance အသစ် ဖန်တီးရမည်။
- **Session ID ကို မမေ့ရ** — Streamable HTTP တွင် initialize ပြီးနောက် request တိုင်း၌ `Mcp-Session-Id` header ထည့်ရမည်။ မပါလျှင် server က 400 ဖြင့် ငြင်းပယ်သည်။
- **Tool error နှင့် protocol error ကို ခွဲခြားရမည်** — handler အတွင်း အမှားသည် `isError: true` ဖြင့် result ထဲ ပြန်လာသည်။ Method မရှိခြင်းကဲ့သို့ protocol အမှားသည် JSON-RPC `error` object (ဥပမာ code `-32601`) ဖြင့် ပြန်လာသည်။
- **Schema ကို လျစ်လျူမရှုရ** — `inputSchema` မှန်ကန်စွာ သတ်မှတ်ထားမှသာ LLM က argument မှန်မှန် ဖြည့်နိုင်ပြီး server က မှားသော input ကို handler မရောက်မီ တားနိုင်သည်။
- **Capability မကြေညာဘဲ မခေါ်ရ** — server က `resources` capability မကြေညာလျှင် `resources/list` ခေါ်ခြင်းသည် error ဖြစ်မည်။ Initialize result ကို အရင်ဖတ်ပါ။

## မိမိကိုယ်ကို စစ်ဆေးခြင်း — Knowledge Check

**မေးခွန်း ၁။** MCP တွင် host၊ client၊ server သုံးခု၏ တာဝန်ကို တစ်ကြောင်းစီ ဖော်ပြပါ။
**အဖြေ။** Host သည် LLM နှင့် user interaction ကို စီမံသည်။ Client သည် server တစ်ခုနှင့် protocol connection တစ်ခုကို တာဝန်ယူသည်။ Server သည် tool၊ resource၊ prompt များကို ထုတ်ပေးသည်။

**မေးခွန်း ၂။** Initialize handshake ၏ အဆင့်သုံးဆင့်ကို အစဉ်လိုက် ပြောပါ။
**အဖြေ။** Client က `initialize` request ပို့သည်၊ server က capabilities နှင့် serverInfo ဖြင့် ပြန်ဖြေသည်၊ client က `notifications/initialized` notification ပို့ပြီးမှ operation များ စတင်သည်။

**မေးခွန်း ၃။** Function calling နှင့် MCP သည် အဘယ်ကြောင့် ပြိုင်ဘက် မဟုတ်သနည်း။
**အဖြေ။** Function calling သည် LLM က မည်သည့် tool ကို ခေါ်လိုသည်ကို ဆုံးဖြတ်ထုတ်ပေးသည့် အလွှာ ဖြစ်သည်။ MCP သည် ထို tool ကို ရှာဖွေ၊ ချိတ်ဆက်၊ run စေသည့် အလွှာ ဖြစ်သည်။ နှစ်ခုသည် အလွှာချင်း ဖြည့်စွက်သည်။

**မေးခွန်း ၄။** STDIO server တစ်ခုတွင် `console.log` သုံးလျှင် ဘာဖြစ်မည်နည်း။
**အဖြေ။** Stdout သည် JSON-RPC protocol channel ဖြစ်သဖြင့် log စာကြောင်းက JSON parse ကို ဖျက်ဆီးပြီး connection ပျက်စီးနိုင်သည်။ Log ကို stderr (`console.error`) သို့သာ ရေးရမည်။

## Technical review notes

- Version pin — `@modelcontextprotocol/sdk` 1.32.2၊ `zod` 3.25.76၊ `tsx` 4.23.16၊ `typescript` 5.9.3၊ Node v26.10.0 တို့ဖြင့် run စစ်ထားသည်။
- `code/src/demo.ts` နှင့် `code/src/wire_demo.ts` ကို `npx tsx` ဖြင့် run ပြီး output များကို ကူးထည့်ထားသည်။ `npx tsc --noEmit` error 0။
- Wire demo ၏ `tools/list` result တွင် SDK 1.32.2 က `execution: {"taskSupport":"forbidden"}` field ထည့်ပေးသည်ကို တွေ့ရသည် — spec ၏ task support ကြေညာချက် ဖြစ်ပြီး ဤ module တွင် အသုံးမပြုပါ။
- Validation error ၏ ပုံစံသည် SDK ၏ tool-call error wrapping (`MCP error -32602` prefix ပါသော `isError` result) ဖြစ်သည်ကို run ဖြင့် အတည်ပြုထားသည်။
- သမိုင်းအချက်များ — Anthropic ၏ ၂၀၂၄ နိုဝင်ဘာ open-source ထုတ်ဝေမှု၊ spec version `2024-11-05` / `2025-03-26` / `2025-06-18`၊ ၂၀၂၅ တွင် OpenAI/Google DeepMind/Microsoft လက်ခံမှုတို့ကို WRITING_RULES ၏ အတည်ပြုချက်အတိုင်း ဖော်ပြထားသည်။ LSP ကို ၂၀၁၆ တွင် Microsoft ဖော်ထုတ်ခဲ့သည်ဟု ဖော်ပြထားသည်။
- Streamable HTTP ၏ session management အသေးစိတ်ကို module 03 ၏ probe-verified pattern ဖြင့် လက်တွေ့ ပြသမည်။ ဤ module တွင် သဘောတရားအဆင့်သာ ဖော်ပြထားသည်။
