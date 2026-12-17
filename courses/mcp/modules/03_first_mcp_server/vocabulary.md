# Module 03 — Vocabulary

ဤ module တွင် သုံးထားသည့် technical term များကို English အတိုင်းထားပြီး မြန်မာလို အတိုချုပ် ရှင်းပြထားသည်။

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

ဝေါဟာရများကို `WRITING_RULES.md` ၏ သတ်မှတ်ချက်နှင့်အညီ သုံးထားသည်။
