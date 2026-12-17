# Module 05 — Vocabulary

ဤ module တွင် သုံးထားသည့် technical term များကို English အတိုင်းထားပြီး မြန်မာလို အတိုချုပ် ရှင်းပြထားသည်။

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

ဝေါဟာရများကို `WRITING_RULES.md` ၏ သတ်မှတ်ချက်နှင့်အညီ သုံးထားသည်။
