# Module 02 — Vocabulary

ဤ module တွင် သုံးထားသည့် technical term များကို English အတိုင်းထားပြီး မြန်မာလို အတိုချုပ် ရှင်းပြထားသည်။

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

ဝေါဟာရများကို `WRITING_RULES.md` ၏ သတ်မှတ်ချက်နှင့်အညီ သုံးထားသည်။
