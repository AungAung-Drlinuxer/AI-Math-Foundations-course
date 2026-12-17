# Module 06 — Vocabulary

ဤ module တွင် သုံးထားသည့် technical term များကို English အတိုင်းထားပြီး မြန်မာလို အတိုချုပ် ရှင်းပြထားသည်။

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

ဝေါဟာရများကို `WRITING_RULES.md` ၏ သတ်မှတ်ချက်နှင့်အညီ သုံးထားသည်။
