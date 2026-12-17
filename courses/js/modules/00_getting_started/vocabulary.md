# Module 00 — ဝေါဟာရ

| **Term** | မြန်မာ ရှင်းလင်းချက် | တွေ့ရသည့်နေရာ |
|---|---|---|
| **JavaScript** | Browser နှင့် server နှစ်ခုလုံးတွင် run နိုင်သည့် dynamic programming ဘာသာစကား။ Brendan Eich က ၁၉၉၅ ခုနှစ်တွင် Netscape ၌ ရေးသားခဲ့သည်။ | course အားလုံး၊ module 01 |
| **ECMAScript** | JavaScript ၏ တရားဝင် စံသတ်မှတ်ချက် (ECMA-262)။ ဘာသာစကား၏ syntax နှင့် သဘောတရားများကို သတ်မှတ်သည်။ | module 01 — what-is-javascript |
| **Runtime** | Code ကို တကယ် run ပေးသည့် ပတ်ဝန်းကျင်။ Engine (ဥပမာ V8) နှင့် host API (ဥပမာ Node ၏ fs) ပေါင်းစပ်ထားခြင်း ဖြစ်သည်။ | module 00 — environment check |
| **Node.js** | V8 engine ကို browser ပြင်ပတွင် run နိုင်အောင် တည်ဆောက်ထားသည့် JavaScript runtime။ Ryan Dahl က ၂၀၀၉ ခုနှစ်တွင် ထုတ်ဝေခဲ့သည်။ | module 00 — tools၊ code run နည်း |
| **TypeScript** | JavaScript ပေါ်တွင် static type layer တင်ထားသည့် superset။ Compile ပြီးလျှင် ရိုးရိုး JavaScript ဖြစ်သွားသည်။ | module 00 — MCP ချိတ်ဆက်ပုံ |
| **MCP (Model Context Protocol)** | AI model နှင့် ပြင်ပ tool/data များကို ချိတ်ဆက်သည့် open standard။ Anthropic က ၂၀၂၄ ခုနှစ် နိုဝင်ဘာလတွင် ထုတ်ဝေခဲ့သည်။ | module 00 — AI Connection |
| **ES module** | `import`/`export` ဖြင့် code ကို ဖိုင်ခွဲ စီမံသည့် စံနည်း။ Package.json တွင် `"type": "module"` လိုအပ်သည်။ | module 00 — setup၊ module 03 |
| **package.json** | Node project ၏ metadata ဖိုင်။ နာမည်၊ version၊ module type၊ dependency များကို သတ်မှတ်သည်။ | module 00 — Exercise 4 |
| **Dependency** | Project က မှီခိုသည့် ပြင်ပ package။ ဤ course တွင် dependency လုံးဝ မသုံးပါ — Node built-in သာ သုံးသည်။ | module 00 — setup |
| **Prerequisite** | သင်ခန်းစာ တစ်ခုကို မသင်မီ ပြီးမြောက်ထားရမည့် အခြားသင်ခန်းစာ။ Module အစဉ်ကို သတ်မှတ်သည်။ | module 00 — Exercise 2 |
| **REPL** | Read-Eval-Print Loop — expression တစ်ခုချင်း ရိုက်ထည့် run နိုင်သည့် interactive ပတ်ဝန်းကျင်။ `node -i` ဖြင့် ဖွင့်သည်။ | module 00 — run နည်း နှိုင်းယှဉ်ချက် |
| **Built-in API** | Runtime တွင် အသင့်ပါလာသည့် function/object။ ဥပမာ Node ၏ `fetch`, `structuredClone`, `setTimeout`။ ထည့်သွင်းစရာ မလိုပါ။ | module 00 — Exercise 3 |
| **Topological order** | Dependency ရှိသည့် အရာများကို မှီခိုမှု အစဉ်အတိုင်း စီသည့် နည်း။ Prerequisite အရင် ပြီးမှ နောက်တစ်ခု ဆက်ခြင်း ဖြစ်သည်။ | module 00 — Exercise 2 |
