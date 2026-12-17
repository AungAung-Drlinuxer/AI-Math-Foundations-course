# Module 01 — ဝေါဟာရ

| **Term** | မြန်မာ ရှင်းလင်းချက် | တွေ့ရသည့်နေရာ |
|---|---|---|
| **ECMAScript (ECMA-262)** | JavaScript ၏ တရားဝင် စံသတ်မှတ်ချက်။ Syntax နှင့် semantics ကို သတ်မှတ်သည်။ JavaScript သည် ထိုစံကို implement လုပ်ထားခြင်း ဖြစ်သည်။ | 01.1 — what-is-javascript |
| **Engine (V8)** | JavaScript code ကို parse, compile, execute လုပ်ပေးသည့် စက်။ Google က Chrome အတွက် တည်ဆောက်ခဲ့ပြီး Node.js ကလည်း သုံးသည်။ | 01.1–01.2 — environments.js |
| **Host environment** | Engine အပြင် API များ ထောက်ပံ့သည့် ပတ်ဝန်းကျင်။ Node တွင် fs/process ရပြီး browser တွင် DOM ရသည်။ | 01.1 — language/engine/host |
| **Multi-paradigm** | Programming ပုံစံ အမျိုးမျိုး (procedural, functional, object-oriented) ကို ဘာသာစကား တစ်ခုတည်းတွင် ပံ့ပိုးခြင်း။ | 01.1 — multi-paradigm.js |
| **REPL** | Read-Eval-Print Loop — expression တစ်ခုချင်း ရိုက်ထည့်ပြီး ချက်ချင်း ရလဒ် ကြည့်နိုင်သည့် interactive ပတ်ဝန်းကျင်။ `node -i` ဖြင့် ဖွင့်သည်။ | 01.2 — running-javascript |
| **Strict mode** | တင်းကျပ်သည့် စည်းမျဉ်းဖြင့် run သည့် mode။ ကြေညာမထားသည့် variable assign လုပ်လျှင် ReferenceError တက်သည်။ ES module သည် အမြဲ strict ဖြစ်သည်။ | 01.2 — strict/sloppy |
| **Block scope** | `{}` block အတွင်းသာ မြင်ရသည့် scope။ let နှင့် const သည် block scope ဖြစ်သည်။ | 01.3 — variables.js |
| **Function scope** | Function တစ်ခုလုံးအတွင်း မြင်ရသည့် scope။ var သည် function scope ဖြစ်ပြီး block အတွင်း ကန့်သတ်၍ မရပါ။ | 01.3 — varScope() |
| **Hoisting** | ကြေညာချက်များကို scope ထိပ်သို့ ရွှေ့ထားသကဲ့သို့ အလုပ်လုပ်ခြင်း။ var သည် undefined ဖြင့် hoist ဖြစ်ပြီး let/const သည် TDZ ထဲ ရှိနေသည်။ | 01.3 — HOIST-VAR |
| **TDZ (Temporal Dead Zone)** | let/const variable ကို hoist ဖြစ်ပြီးနောက် ကြေညာသည့်နေရာ မရောက်မီ ကြားကာလ။ ဤကာလအတွင်း ဖတ်လျှင် ReferenceError တက်သည်။ | 01.3 — TDZ demo |
| **Primitive** | Immutable ဖြစ်ပြီး value အတိုင်း သိမ်းသည့် type — string, number, boolean, null, undefined, symbol, bigint။ | 01.4 — types.js |
| **Reference semantics** | Object assignment သည် object ကို မကူးဘဲ ညွှန်းဆိုမှု (reference) ကိုသာ ကူးခြင်း။ နာမည် ၂ ခုက object တစ်ခုတည်းကို ညွှန်းနိုင်သည်။ | 01.4 — REFERENCE demo |
| **typeof** | Value ၏ type ကို string အဖြစ် ပြန်ပေးသည့် operator။ `typeof null` သည် `"object"` ဖြစ်သည် (သမိုင်းကြောင်း quirk)။ | 01.4 — typeof ဇယား |
| **BigInt** | Number.MAX_SAFE_INTEGER ကျော်သည့် integer များကို တိကျစွာ ကိုင်တွယ်ရန် type။ Literal တွင် `n` suffix ထည့်သည် (`10n`)။ | 01.4 — BIGINT demo |
| **Type coercion** | Operator က value ၏ type ကို အလိုအလျောက် ပြောင်းလဲခြင်း။ `"3" + 4` → `"34"`၊ `"3" - 4` → `-1`။ | 01.5 — operators.js |
| **Falsy / truthy** | Boolean context တွင် false အဖြစ် သတ်မှတ်သည့် value ၈ ခု (false, 0, -0, 0n, "", null, undefined, NaN) နှင့် ကျန်အားလုံး truthy။ | 01.5 — FALSY/TRUTHY |
| **Short-circuiting** | Logical operator က ဒုတိယ operand ကို မလိုဘဲ ရလဒ် ထုတ်ပေးခြင်း။ `&&`, `||`, `??` သည် operand တစ်ခုခုကို ပြန်ပေးသည်။ | 01.5 — AND/OR/NULLISH |
| **Nullish coalescing (??)** | ဘယ်ဘက် operand သည် null/undefined ဖြစ်မှသာ ညာဘက် fallback ကို သုံးသည့် operator။ `0 ?? "x"` → `0`။ | 01.5 — NULLISH vs OR-ZERO |
| **Runtime validation** | Run နေစဉ် value ၏ type ကို စစ်ဆေးခြင်း။ `validateNumber` သည် typeof ဖြင့် စစ်ပြီး မှားလျှင် TypeError throw သည် — zod ၏ အသေးစား နမူနာ။ | 01.5 — validate.js/calculator.js |
