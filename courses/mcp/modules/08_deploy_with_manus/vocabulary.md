# Module 08 — Vocabulary

ဤ module တွင် သုံးထားသည့် technical term များကို English အတိုင်းထားပြီး မြန်မာလို အတိုချုပ် ရှင်းပြထားသည်။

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

ဝေါဟာရများကို `WRITING_RULES.md` ၏ သတ်မှတ်ချက်နှင့်အညီ သုံးထားသည်။
