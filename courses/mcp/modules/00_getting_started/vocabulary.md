# Module 00 — Vocabulary

ဤ module တွင် သုံးထားသည့် technical term များကို English အတိုင်းထားပြီး မြန်မာလို အတိုချုပ် ရှင်းပြထားသည်။ ပထမအကြိမ် တွေ့သည့်နေရာကို ညာဘက်ကော်လံတွင် ဖော်ပြထားသည်။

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

ဝေါဟာရများကို `WRITING_RULES.md` ၏ သတ်မှတ်ချက်နှင့်အညီ သုံးထားသည်။