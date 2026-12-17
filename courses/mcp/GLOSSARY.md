# Glossary — MCP Full Course: Build AI Apps with TypeScript

Module အားလုံး၏ technical term များကို စုစည်းထားသည်။ Term ကို English အတိုင်းထားပြီး မြန်မာလို ရှင်းပြထားသည်။
Web app ၏ `/glossary/` page သည် ဤဖိုင်မှ ထုတ်ယူ၍ search လုပ်နိုင်သည်။

## Module 00 — Getting Started: course မိတ်ဆက်

| Term | မြန်မာ ရှင်းလင်းချက် | တွေ့ရသည့်နေရာ |
|---|---|---|
| **MCP (Model Context Protocol)** | AI app နှင့် ပြင်ပ tool/data source ကြား ချိတ်ဆက်မှုကို စံသတ်မှတ်ပေးသည့် protocol။ Anthropic က ၂၀၂၄ နိုဝင်ဘာတွင် ထုတ်ဝေသည်။ | Module 00 · ဇာတ်လမ်းအစ |
| **Protocol** | ဆက်သွယ်မှုတွင် လိုက်နာရမည့် စည်းမျဉ်းစနစ် — message ပုံစံ၊ အစဉ်၊ error ဖြေရှင်းနည်း။ | Module 00 · ဇာတ်လမ်းအစ |
| **JSON-RPC 2.0** | JSON ဖြင့် remote procedure call လုပ်သည့် ရင့်ကျက်သော format (၂၀၁၀ spec)။ MCP ၏ message အခြေခံ။ | Module 00 · သမိုင်းနောက်ခံ |
| **Spec version** | Protocol specification ကို ရက်စွဲဖြင့် သတ်မှတ်သည့် version (ဥပမာ 2025-06-18)။ | Module 00 · သမိုင်းနောက်ခံ |
| **Version pin** | Dependency ၏ version ကို တိတိကျကျ သတ်မှတ်ထားခြင်း။ ရလဒ် တူညီမှုကို အာမခံသည်။ | Module 00 · Conceptual Foundation |
| **SDK (Software Development Kit)** | Protocol ကို လွယ်ကူစွာ သုံးနိုင်အောင် ပေးထားသည့် library/tool စုစည်းမှု။ ဤ course တွင် `@modelcontextprotocol/sdk`။ | Module 00 · Conceptual Foundation |
| **Tool (လုပ်ဆောင်ချက်)** | Server က ထုတ်ပေးသည့် ခေါ်ယူနိုင်သော function။ Model က argument ဖြင့် ခေါ်ပြီး ရလဒ် ပြန်ရသည်။ | Module 00 · AI Connection |
| **Tool calling** | LLM က မည်သည့် function ကို မည်သည့် argument ဖြင့် ခေါ်လိုသည်ကို ပြောပြီး host က execute လုပ်ပေးခြင်း။ | Module 00 · AI Connection |
| **Host** | MCP client ကို လက်ခံထားသည့် AI app (ဥပမာ Claude Desktop, Cursor)။ | Module 00 · AI Connection |
| **Agent** | Tool များကို ကိုယ်တိုင် ရွေးချယ်ခေါ်ယူပြီး ပန်းတိုင်တစ်ခုအတွက် အဆင့်ဆင့် လုပ်ဆောင်သည့် AI စနစ်။ | Module 00 · AI Connection |
| **Topological sort** | Dependency ရှိသည့် အရာများကို prerequisite အရင်ပြီးသည့် အစဉ်ဖြင့် စီခြင်း။ Cycle ရှိလျှင် မစီနိုင်ပါ။ | Module 00 · လက်တွေ့ဥပမာ |
| **Symlink** | ဖိုင်/folder တစ်ခုကို နောက်နေရာတစ်ခုမှ ညွှန်းထားသည့် link။ `code/node_modules` က shared workspace ကို ညွှန်းသည်။ | Module 00 · Conceptual Foundation |
| **Deterministic** | Input တူလျှင် output အမြဲတူညီခြင်း။ Lab များ၏ လိုအပ်ချက် ဖြစ်သည်။ | Module 00 · Conceptual Foundation |
| **Standard library** | ဘာသာစကားနှင့်အတူ ပါလာသည့် built-in module များ။ Lab တွင် third-party မသုံးဘဲ ဤအရာကိုသာ သုံးသည်။ | Module 00 · Conceptual Foundation |

## Module 01 — Prerequisites: JS/TS/Node/Express

| Term | မြန်မာ ရှင်းလင်းချက် | တွေ့ရသည့်နေရာ |
|---|---|---|
| **Type coercion** | Operator အလိုက် တန်ဖိုး၏ type ကို အလိုအလျောက် ပြောင်းခြင်း။ `"3" + 4` သည် `"34"` ဖြစ်သွားသည်။ | Module 01 · Conceptual Foundation |
| **Strict equality (`===`)** | Type ပါ တူညီမှ true ပြန်သည့် နှိုင်းယှဉ်မှု။ `==` (loose) သည် type ပြောင်းပြီး နှိုင်းယှဉ်သည်။ | Module 01 · Conceptual Foundation |
| **Truthiness** | Boolean မဟုတ်သည့် တန်ဖိုးကို condition တွင် true/false အဖြစ် သတ်မှတ်ခြင်း။ `""`, `0`, `null` သည် falsy။ | Module 01 · Conceptual Foundation |
| **Static typing** | Type ကို compile မတိုင်မီ စစ်ဆေးခြင်း။ TypeScript ၏ အဓိက အားသာချက်။ | Module 01 · သမိုင်းနောက်ခံ |
| **Interface** | Object ၏ field များနှင့် type များကို သတ်မှတ်သည့် စာချုပ်။ TypeScript တွင် `interface` ဖြင့် ကြေညာသည်။ | Module 01 · Conceptual Foundation |
| **Union type** | Type နှစ်ခု (သို့) ထိုထက်ပို ဖြစ်နိုင်ကြောင်း ဖော်ပြခြင်း — `number \| string`။ | Module 01 · Conceptual Foundation |
| **Generic** | Type ကို parameter အဖြစ် လက်ခံပြီး မည်သည့် type အတွက်မဆို အလုပ်လုပ်သည့် function/class — `firstItem<T>`။ | Module 01 · Conceptual Foundation |
| **ESM (ECMAScript Modules)** | JavaScript ၏ တရားဝင် module system — `import`/`export`။ `"type": "module"` ဖြင့် ဖွင့်သည်။ | Module 01 · သမိုင်းနောက်ခံ |
| **NodeNext** | TypeScript ၏ module/moduleResolution option — Node.js ၏ ESM စည်းမျဉ်းအတိုင်း ဖြေရှင်းသည်။ Relative import တွင် `.js` suffix လိုသည်။ | Module 01 · Conceptual Foundation |
| **Event loop** | Node.js ၏ I/O အလုပ်များကို တစ်ပြိုင်နက် ကိုင်တွယ်သည့် စက်ဝိုင်း။ စောင့်နေရုံဖြင့် အားလုံး မရပ်ပါ။ | Module 01 · Intuitive Explanation |
| **Middleware** | Request သည် handler မရောက်မီ ဖြတ်ရသည့် function။ `express.json()` သည် body parse middleware ဖြစ်သည်။ | Module 01 · Conceptual Foundation |
| **Routing** | HTTP method + path ကို handler နှင့် ချိတ်ဆက်ခြင်း။ `app.get("/health", handler)`။ | Module 01 · Conceptual Foundation |
| **zod** | Runtime schema validation library။ `z.object({...})` ဖြင့် schema ရေးပြီး `safeParse` ဖြင့် စစ်သည်။ | Module 01 · Conceptual Foundation |
| **Semver** | Version သတ်မှတ်နည်း — major.minor.patch။ Caret (`^`) နှင့် tilde (`~`) range များဖြင့် ခွင့်ပြုချက် အကျယ်အဝန်း သတ်မှတ်သည်။ | Module 01 · Conceptual Foundation |
| **devDependencies** | Development တွင်သာ လိုအပ်သည့် package များ — typescript, tsx, @types/*။ Production တွင် မလိုပါ။ | Module 01 · Conceptual Foundation |
| **Boilerplate** | Project တစ်ခု စတင်တိုင်း ထပ်တလဲလဲ ရေးရသည့် အခြေခံ code — imports, app setup, config။ | Module 01 · Intuitive Explanation |

## Module 02 — MCP Fundamentals

| Term | မြန်မာ ရှင်းလင်းချက် | တွေ့ရသည့်နေရာ |
|---|---|---|
| **MCP (Model Context Protocol)** | AI app များနှင့် ပြင်ပ tool/data များကို စံတစ်ခုတည်းဖြင့် ချိတ်ဆက်ပေးသည့် open protocol။ Anthropic က ၂၀၂၄ နိုဝင်ဘာတွင် ထုတ်ဝေခဲ့သည်။ | Module 02 · ဇာတ်လမ်းအစ |
| **Host** | LLM နှင့် user interaction ကို စီမံသည့် AI app (ဥပမာ Claude Desktop, Cursor)။ Client များစွာကို လက်ခံထားနိုင်သည်။ | Module 02 · Architecture |
| **Client** | Server တစ်ခုနှင့် protocol connection တစ်ခုကို တာဝန်ယူသည့် အစိတ်အပိုင်း။ Host အတွင်းတွင် ရှိသည်။ | Module 02 · Architecture |
| **Server** | Tool, resource, prompt များကို ထုတ်ပေးသည့် process။ LLM ကို တိုက်ရိုက် မခေါ်ပါ။ | Module 02 · Architecture |
| **JSON-RPC 2.0** | `method`, `params`, `id`, `result`, `error` field များဖြင့် request/response သယ်ဆောင်သည့် message specification (2010)။ | Module 02 · Conceptual Foundation |
| **Initialize handshake** | `initialize` request, result, `notifications/initialized` သုံးဆင့်ဖြင့် connection စတင်ခြင်း။ မပြီးမီ operation မခေါ်ရ။ | Module 02 · Connection Lifecycle |
| **Notification** | `id` မပါသော JSON-RPC message။ အဖြေ မမျှော်လင့်ရသည့် တစ်လမ်းသွား သတင်းပို့ချက်။ | Module 02 · Conceptual Foundation |
| **Capability** | Server က initialize result တွင် ကြေညာသည့် ပံ့ပိုးမှု — tools, resources, prompts။ | Module 02 · Capabilities |
| **Tool** | ခေါ်ယူ၍ run နိုင်သော လုပ်ဆောင်ချက်။ `tools/list` ဖြင့် ရှာပြီး `tools/call` ဖြင့် ခေါ်သည်။ | Module 02 · Tool Discovery |
| **Resource** | URI ဖြင့် ဖတ်ရှုနိုင်သော data (ဥပမာ `demo://greeting`)။ Tool ကဲ့သို့ action မလုပ်ဘဲ ဖတ်ရန်သာ ဖြစ်သည်။ | Module 02 · Capabilities |
| **Prompt (MCP)** | Server က ထုတ်ပေးသည့် message template။ Host ၏ UI တွင် user ရွေးချယ်နိုင်သည်။ | Module 02 · Capabilities |
| **Input schema** | Tool ၏ argument များကို သတ်မှတ်သည့် JSON Schema။ Type မှားလျှင် handler မ run မီ တားဆီးသည်။ | Module 02 · Schema Validation |
| **Transport** | Message သယ်ဆောင်သည့် လမ်းကြောင်း — STDIO (local) နှင့် Streamable HTTP (remote)။ | Module 02 · Transports |
| **STDIO** | Stdin/stdout ဖြင့် JSON-RPC သယ်ဆောင်သည့် local transport။ Stdout သည် protocol channel ဖြစ်သည်။ | Module 02 · Transports |
| **Streamable HTTP** | Endpoint တစ်ခုတည်းတွင် POST/GET/DELETE ဖြင့် session-based ဆက်သွယ်သည့် transport။ `Mcp-Session-Id` header သုံးသည်။ | Module 02 · Transports |
| **Tool discovery** | `tools/list` ဖြင့် server ၏ tool စာရင်းနှင့် schema များကို runtime တွင် ရယူခြင်း။ | Module 02 · Tool Discovery |
| **Function calling** | LLM provider feature — ခေါ်လိုသည့် function နှင့် argument ကို JSON ဖြင့် ထုတ်ပေးခြင်း။ Execution မပါဝင်ပါ။ | Module 02 · Function Calling vs MCP |
| **isError** | Tool execution အမှားကို result အတွင်း အမှတ်အသားပြုခြင်း။ Protocol-level error နှင့် ခွဲခြားထားသည်။ | Module 02 · Schema Validation |

## Module 03 — Building Your First MCP Server

| Term | မြန်မာ ရှင်းလင်းချက် | တွေ့ရသည့်နေရာ |
|---|---|---|
| **McpServer** | SDK ၏ high-level server class။ registerTool/registerResource/registerPrompt ဖြင့် capability များ ကြေညာရသည်။ | Module 03 · From Scratch |
| **registerTool** | Tool တစ်ခုကို name, description, inputSchema, handler ဖြင့် မှတ်ပုံတင်ခြင်း။ SDK က validation နှင့် dispatch ကို တာဝန်ယူသည်။ | Module 03 · Registering Tools |
| **registerResource** | URI ဖြင့် ဖတ်နိုင်သော data source ကို မှတ်ပုံတင်ခြင်း။ contents array ဖြင့် ပြန်ပေးရသည်။ | Module 03 · Resources |
| **registerPrompt** | Argument schema ပါသော message template ကို မှတ်ပုံတင်ခြင်း။ messages array ဖြင့် ပြန်ပေးရသည်။ | Module 03 · Prompts |
| **Zod** | TypeScript schema library (3.25.76)။ `z.number()` ကဲ့သို့ schema ရေးပြီး SDK က JSON Schema အဖြစ် ပြောင်းပေးသည်။ | Module 03 · Registering Tools |
| **Input schema (raw shape)** | registerTool ၏ inputSchema တွင် ပေးရသော zod object shape — ဥပမာ `{a: z.number(), b: z.number()}`။ | Module 03 · Registering Tools |
| **Tool handler** | Validated arguments လက်ခံပြီး `{content: [{type: "text", text}]}` ပြန်သည့် async function။ | Module 03 · Registering Tools |
| **Business error** | Schema က မတားနိုင်သော စည်းမျဉ်းချိုးဖောက်မှု (ဥပမာ divide by zero)။ Handler ထဲစစ်ပြီး isError: true ပြန်ရသည်။ | Module 03 · Registering Tools |
| **History resource** | `calc://history` URI ဖြင့် ဖတ်နိုင်သော တွက်ချက်မှု မှတ်တမ်း (application/json)။ အောင်မြင်သော call များသာ ဝင်သည်။ | Module 03 · Resources |
| **calc_prompt** | Expression argument လက်ခံပြီး အဆင့်ဆင့် တွက်ခိုင်းသည့် user message ထုတ်ပေးသော prompt template။ | Module 03 · Prompts |
| **buildServer factory** | Session တစ်ခုလျှင် McpServer instance အသစ် ထုတ်ပေးသော function။ Instance တစ်ခုကို transport နှစ်ခုနှင့် မချိတ်ရ။ | Module 03 · Streamable HTTP |
| **StdioServerTransport** | Stdin/stdout ဖြင့် JSON-RPC သယ်ဆောင်သော transport class။ Stdout တွင် console.log မသုံးရ။ | Module 03 · STDIO |
| **StreamableHTTPServerTransport** | HTTP endpoint တစ်ခုတည်းတွင် session-based ဆက်သွယ်မှု စီမံသော transport class။ sessionIdGenerator လိုအပ်သည်။ | Module 03 · Streamable HTTP |
| **Mcp-Session-Id** | Initialize ပြီးနောက် server က ပေးသော session header။ Request တိုင်းတွင် ပြန်ထည့်ရသည်။ | Module 03 · HTTP Communication |
| **express.json()** | HTTP request body ကို JSON အဖြစ် parse သည့် middleware။ Route များ မတိုင်မီ တပ်ရမည်။ | Module 03 · Express Integration |
| **MCP Inspector** | `npx @modelcontextprotocol/inspector` ဖြင့် run သည့် တရားဝင် debugging UI။ Host မပါဘဲ server ကို စမ်းနိုင်သည်။ | Module 03 · MCP Inspector |
| **.cursor/mcp.json** | Cursor editor ၏ MCP server config ဖိုင်။ mcpServers key အောက်တွင် command/args ရေးသည်။ | Module 03 · Cursor |
| **In-process demo** | Server start, client run, close အားလုံးကို script တစ်ခုတည်းတွင် လုပ်ခြင်း။ Background process ကျန်မနေပါ။ | Module 03 · လက်တွေ့ဥပမာ |

## Module 04 — Authentication & Authorization

| Term | မြန်မာ ရှင်းလင်းချက် | တွေ့ရသည့်နေရာ |
|---|---|---|
| **Authentication** | ခေါ်ဆိုနေသူ မည်သူဟု စစ်ဆေးခြင်း။ Token ၏ signature နှင့် သက်တမ်းကို စစ်သည်။ မအောင်မြင်လျှင် 401။ | Module 04 · အခြေခံသဘောတရား |
| **Authorization** | အတည်ပြုပြီးသူ၏ လုပ်ပိုင်ခွင့်ကို စစ်ဆေးခြင်း။ Token ၏ scope ကို tool ၏ လိုအပ်ချက်နှင့် တိုက်စစ်သည်။ မအောင်မြင်လျှင် 403။ | Module 04 · အခြေခံသဘောတရား |
| **JWT** | JSON Web Token — claim များကို JSON ဖြင့်ရေးပြီး signature ဖြင့်ကာကွယ်သော token format။ RFC 7519 (2015)။ | Module 04 · Conceptual Foundation |
| **HS256** | HMAC-SHA256 ဖြင့် sign သည့် JWT algorithm။ Sign သူနှင့် verify သူ secret တစ်ခုတည်း မျှသုံးသည်။ | Module 04 · Conceptual Foundation |
| **Claim** | JWT payload ထဲရှိ အချက်အလက်တစ်ခု — `sub`, `scope`, `iat`, `exp` စသည်။ | Module 04 · Conceptual Foundation |
| **Bearer token** | ကိုင်ဆောင်လာသူတိုင်းကို ခွင့်ပြုသော token။ `Authorization: Bearer <token>` header ဖြင့် ပို့သည်။ RFC 6750။ | Module 04 · Conceptual Foundation |
| **Scope** | Token တစ်ခု၏ လုပ်ပိုင်ခွင့် အကျယ်အဝန်း။ Space ဖြင့်ခွဲထားသော စာသား — `notes:read notes:write`။ | Module 04 · scope middleware |
| **Signature** | Header နှင့် payload ကို secret ဖြင့် HMAC တွက်ထားခြင်း။ Payload ပြင်လျှင် မကိုက်တော့ပါ။ | Module 04 · Conceptual Foundation |
| **exp** | Expiration claim — token သက်တမ်းကုန်ချိန် (Unix seconds)။ ကျော်လွန်လျှင် verify ငြင်းသည်။ | Module 04 · lab.py |
| **401 Unauthorized** | မည်သူဟု မအတည်ပြုနိုင်သော response code။ Token မပါ၊ ပျက်၊ သက်တမ်းကုန် အခြေအနေများ။ | Module 04 · response codes |
| **403 Forbidden** | အတည်ပြုပြီးသော်လည်း ခွင့်မပြုသော response code။ Scope မလုံလောက်သည့်အခါ။ | Module 04 · response codes |
| **Least privilege** | အနည်းဆုံး လိုအပ်သော ခွင့်ပြုချက်သာ ပေးသည့် မူ။ Read-only agent အတွက် read scope သာ ပေးခြင်း။ | Module 04 · AI Connection |

## Module 05 — Building a Custom MCP Client

| Term | မြန်မာ ရှင်းလင်းချက် | တွေ့ရသည့်နေရာ |
|---|---|---|
| **MCP client** | Server နှင့် ချိတ်ဆက်ပြီး capability များကို ရှာဖွေခေါ်ယူသည့် အစိတ်အပိုင်း။ Host app တစ်ခုထဲတွင် အများအပြား ရှိနိုင်သည်။ | Module 05 · ဇာတ်လမ်းအစ |
| **Host** | Client များကို ထိန်းချုပ်ပြီး LLM နှင့် ချိတ်ဆက်သည့် app — Claude Desktop, Cursor ကဲ့သို့။ | Module 05 · AI Connection |
| **Capability negotiation** | Initialize handshake တွင် နှစ်ဖက်၏ လုပ်ဆောင်နိုင်စွမ်းများကို ကြေညာညှိနှိုင်းခြင်း။ | Module 05 · Conceptual Foundation |
| **Initialize handshake** | Lifecycle ၏ ပထမအဆင့် — protocol version, capabilities, clientInfo/serverInfo လဲလှယ်ခြင်း။ | Module 05 · Conceptual Foundation |
| **Request id** | JSON-RPC request တိုင်း၏ သီးခြားနံပါတ်။ Response ကို ထို id ဖြင့် တွဲဖက်သည်။ | Module 05 · Conceptual Foundation |
| **Notification** | Id မပါသော JSON-RPC message — response မမျှော်လင့်ရ။ ဥပမာ `notifications/initialized`။ | Module 05 · Conceptual Foundation |
| **listTools** | Server ၏ tool စာရင်းနှင့် inputSchema များကို တောင်းယူသည့် method။ | Module 05 · Step-by-Step Examples |
| **callTool** | Tool တစ်ခုကို argument များဖြင့် ခေါ်သည့် method။ Result တွင် `isError` ပါနိုင်သည်။ | Module 05 · Step-by-Step Examples |
| **readResource** | URI ဖြင့် resource တစ်ခု၏ အကြောင်းအရာကို ဖတ်သည့် method။ | Module 05 · Step-by-Step Examples |
| **getPrompt** | Prompt template ကို argument ဖြင့် ဖြည့်ပြီး message များ ထုတ်ယူသည့် method။ | Module 05 · Step-by-Step Examples |
| **isError** | Tool result ထဲရှိ အမှား flag။ Protocol အဆင့်တွင် အောင်မြင်သော်လည်း tool အတွင်း မအောင်မြင်ကြောင်း ပြသည်။ | Module 05 · error handling |
| **nextCursor** | Pagination တွင် နောက်စာမျက်နှာအတွက် ပေးသော cursor။ မပါလျှင် စာရင်း ပြည့်စုံပြီ။ | Module 05 · lab.py exercise 4 |

## Module 06 — n8n MCP Integration

| Term | မြန်မာ ရှင်းလင်းချက် | တွေ့ရသည့်နေရာ |
|---|---|---|
| **n8n** | Node များကို ဆက်၍ automation workflow ရေးနိုင်သည့် open platform။ ၂၀၁၉ တွင် Jan Oberhauser စတင်ခဲ့သည်။ | Module 06 · သမိုင်းနောက်ခံ |
| **Workflow** | Trigger node မှစ၍ node များကို အစဉ်လိုက် လုပ်ဆောင်သည့် automation graph။ | Module 06 · အခြေခံသဘောတရား |
| **Webhook** | ပြင်ပစနစ်က HTTP request ပို့လျှင် workflow ကို စတင်စေသည့် trigger ၏ URL။ | Module 06 · အခြေခံသဘောတရား |
| **Data table** | n8n ထဲတွင် row/column ဖြင့် ဒေတာသိမ်းသည့် ဇယား။ ဤ module တွင် in-memory stand-in ဖြင့် simulate လုပ်သည်။ | Module 06 · Data table CRUD |
| **Trigger node** | Workflow ကို စတင်စေသည့် ပထမ node — webhook, schedule, manual စသည်ဖြင့် ရှိသည်။ | Module 06 · Conceptual Foundation |
| **Tool descriptor** | Tool တစ်ခု၏ name, description, inputSchema သုံးခုပါ ဖော်ပြချက်။ LLM က ဤအချက်ကို ဖတ်၍ ခေါ်ယူမှု ဆုံးဖြတ်သည်။ | Module 06 · Conceptual Foundation |
| **Payload validation** | Webhook body ၏ field အမျိုးအစားနှင့် တန်ဖိုးအပိုင်းအခြားကို စစ်ဆေးခြင်း။ မှားလျှင် row မထည့်ဘဲ ငြင်းပယ်သည်။ | Module 06 · Exercise 2 |
| **MCP bridge** | MCP tool call ကို HTTP webhook call အဖြစ် ပြောင်းလဲပေးသည့် ကြားခံ server။ | Module 06 · လက်တွေ့ဥပမာ |
| **Streamable HTTP** | MCP ၏ HTTP transport — POST/GET/DELETE ဖြင့် session ထိန်း၍ message ဖလှယ်သည်။ Spec 2025-03-26 တွင် ပါလာသည်။ | Module 06 · Conceptual Foundation |
| **Session** | Client နှင့် server အကြား initialize ဖြင့် စတင်သည့် ဆက်သွယ်မှုကာလ။ Session တစ်ခုလျှင် server instance တစ်ခု လိုသည်။ | Module 06 · သတိထားရမည့်အချက်များ |
| **ChatGPT connector** | ChatGPT ၏ Developer mode မှတစ်ဆင့် ပြင်ပ MCP server ကို chat ထဲ ချိတ်ဆက်သည့် နည်းလမ်း။ | Module 06 · AI Connection |
| **isError** | Tool call ရလဒ်တွင် အမှားဖြစ်ကြောင်း ပြသည့် flag။ True ဆိုလျှင် agent က အမှားကို သိ၍ ပြင်ဆင်နိုင်သည်။ | Module 06 · Step-by-Step Examples |

## Module 07 — LangChain MCP Integration

| Term | မြန်မာ ရှင်းလင်းချက် | တွေ့ရသည့်နေရာ |
|---|---|---|
| **LangChain** | LLM application များ တည်ဆောက်ရန် framework။ ၂၀၂၂ တွင် Harrison Chase စတင်ခဲ့သည်။ | Module 07 · သမိုင်းနောက်ခံ |
| **langchain-mcp-adapters** | MCP tool များကို LangChain tool အဖြစ် ပြောင်းပေးသည့် adapter library။ | Module 07 · Conceptual Foundation |
| **MultiServerMCPClient** | Server များစွာကို config တစ်ခုတည်းဖြင့် ချိတ်ဆက်နိုင်သည့် adapter ၏ client class။ | Module 07 · Conceptual Foundation |
| **getTools()** | ချိတ်ထားသော server များ၏ tool များကို discover လုပ်ပြီး LangChain tool list ပြန်ပေးသည့် method။ | Module 07 · Step-by-Step Examples |
| **JSON Schema** | JSON ဒေတာ၏ ဖွဲ့စည်းပုံကို ဖော်ပြသည့် စံ။ MCP inputSchema သည် draft-07 ကို သုံးသည်။ | Module 07 · Conceptual Foundation |
| **createAgent** | Model နှင့် tools များမှ tool-calling agent loop တည်ဆောက်ပေးသည့် LangChain function။ | Module 07 · လက်တွေ့ဥပမာ |
| **ReAct** | Reasoning နှင့် acting (tool ခေါ်ခြင်း) ကို အလှည့်ကျ ပေါင်းစပ်သည့် agent pattern။ ၂၀၂၂ စာတမ်းမှ ဆင်းသက်သည်။ | Module 07 · သမိုင်းနောက်ခံ |
| **FakeToolCallingModel** | Scripted tool call များဖြင့် agent loop ကို API key မလိုဘဲ run နိုင်သည့် စမ်းသပ် model။ | Module 07 · Conceptual Foundation |
| **ToolMessage** | Tool call တစ်ခု၏ အဖြေ message — tool_call_id ဖြင့် မူလ call နှင့် တွဲသည်။ | Module 07 · Step-by-Step Examples |
| **tool_calls** | AI message ထဲရှိ ခေါ်ယူမှု စာရင်း — call တစ်ခုစီတွင် name, args, id, type ပါသည်။ | Module 07 · Conceptual Foundation |
| **Bearer token** | Authorization header တွင် `Bearer <token>` ပုံစံဖြင့် ပို့သည့် access token။ Server က verify လုပ်သည်။ | Module 07 · Exercise 2 |
| **ChatOpenAI** | OpenAI model များကို LangChain interface ဖြင့် ခေါ်သည့် class။ OPENAI_API_KEY env var လိုသည်။ | Module 07 · AI Connection |

## Module 08 — Building and Deploying MCP with Manus

| Term | မြန်မာ ရှင်းလင်းချက် | တွေ့ရသည့်နေရာ |
|---|---|---|
| **Manus** | Butterfly Effect ၏ cloud agent service။ Task များကို sandboxed cloud environment တွင် ကိုယ်တိုင်လုပ်ဆောင်သည်။ Custom MCP server ကို URL ဖြင့် ချိတ်နိုင်သည်။ | Module 08 · သမိုင်းနောက်ခံ |
| **Custom plugin** | Manus တွင် မိမိကိုယ်ပိုင် MCP server ကို connector အဖြစ် ထည့်သွင်းခြင်း။ Server name နှင့် HTTPS URL ပေးရသည်။ | Module 08 · 08.6 |
| **Open Library** | Internet Archive ၏ public စာအုပ် catalog။ `search.json` API သည် API key မလိုဘဲ ခေါ်နိုင်သည်။ | Module 08 · 08.4 |
| **search_books** | Bookfinder server ၏ tool အမည်။ Query နှင့် optional limit ယူပြီး စာအုပ်စာရင်း ပြန်သည်။ | Module 08 · 08.3 |
| **Query normalization** | Query ၏ အပို whitespace များကို ဖယ်ရှားပြီး ပုံစံတကျ ဖြစ်အောင် ချုံ့ခြင်း။ URL မဆောက်မီ လုပ်ရသည်။ | Module 08 · Exercise 1 |
| **Fixture** | Live response မှ ကူးယူထားသော သတ်မှတ်ပြီးသား JSON နမူနာ။ Network မရသည့်အခါ fallback အဖြစ် သုံးသည်။ | Module 08 · 08.4 |
| **Dockerfile** | Container image တည်ဆောက်ပုံကို ဖော်ပြသည့် ဖိုင်။ Base image, dependency install, run command တို့ ပါဝင်သည်။ | Module 08 · 08.5 |
| **HTTPS endpoint** | TLS ဖြင့် လုံခြုံစွာ ချိတ်နိုင်သော server လိပ်စာ။ Manus ကဲ့သို့ cloud host များသည် https URL ကိုသာ လက်ခံသည်။ | Module 08 · 08.5 |
| **mcp.json** | Cursor ၏ MCP server config ဖိုင်။ `.cursor/mcp.json` (project) သို့မဟုတ် `~/.cursor/mcp.json` (global) တွင် ထားသည်။ | Module 08 · 08.7 |
| **mcpServers** | `mcp.json` ၏ top-level key။ Server အမည်တစ်ခုစီအောက်တွင် `url` (remote) သို့မဟုတ် `command`+`args` (local) ရေးသည်။ | Module 08 · Exercise 4 |
| **Streamable HTTP** | MCP ၏ HTTP transport။ POST /mcp ဖြင့် JSON-RPC message ပို့ပြီး `mcp-session-id` header ဖြင့် session ထိန်းသည်။ | Module 08 · 08.5 |
| **buildServer() factory** | Session အသစ်တိုင်းအတွက် McpServer instance အသစ် ထုတ်ပေးသည့် function။ Instance တစ်ခုလျှင် transport တစ်ခုသာ ချိတ်နိုင်သောကြောင့် လိုအပ်သည်။ | Module 08 · 08.2 |

စုစုပေါင်း term 126 ခု (module အလိုက် ထပ်နေသော term များကို သက်ဆိုင်ရာ module တွင် ထားရှိသည်)။
