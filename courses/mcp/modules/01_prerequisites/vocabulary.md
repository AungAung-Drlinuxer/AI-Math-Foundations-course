# Module 01 — Vocabulary

ဤ module တွင် သုံးထားသည့် technical term များကို English အတိုင်းထားပြီး မြန်မာလို အတိုချုပ် ရှင်းပြထားသည်။ ပထမအကြိမ် တွေ့ရသည့်နေရာကို ညာဘက်ကော်လံတွင် ဖော်ပြထားသည်။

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

ဝေါဟာရများကို `WRITING_RULES.md` ၏ သတ်မှတ်ချက်နှင့်အညီ သုံးထားသည်။