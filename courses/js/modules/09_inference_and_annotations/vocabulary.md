# Module 09 — ဝေါဟာရ

| **Term** | မြန်မာ ရှင်းလင်းချက် | တွေ့ရသည့်နေရာ |
|---|---|---|
| **Type inference** | Initializer, return expression, context တို့မှ compiler က type ကို အလိုအလျောက် ကောက်ယူခြင်း။ Annotation မလိုဘဲ type ရသည်။ | 09.1–09.2 — inference အခြေခံ |
| **Widening** | Literal type ကို ကျယ်ပြန့်သော type အဖြစ် ချဲ့ခြင်း။ `let x = "a"` သည် `string` ဖြစ်သွားသည်။ | 09.2 — const နှင့် let |
| **`const` inference** | `const x = "a"` သည် literal type `"a"` ကို ထိန်းသိမ်းသည်။ Binding ကို ပြင်၍ မရသောကြောင့် ဖြစ်သည်။ | 09.2 — const ဇယား |
| **Return type inference** | Function ၏ return expression မှ return type ကို ကောက်ယူခြင်း။ Explicit ရေးစရာ မလိုသော်လည်း boundary တွင် ရေးသင့်သည်။ | 09.3 — return inference |
| **Contextual typing** | Callback parameter ၏ type ကို ပတ်ဝန်းကျင် (ဥပမာ `.sort`, `.map` ၏ signature) မှ ရခြင်း။ Annotation မရေးဘဲ type မှန်သည်။ | 09.3 — contextual typing |
| **Evolving `any`** | Initializer မရှိသော `let x;` တွင် compiler က နောက်မှ assign သည့်တန်ဖိုးအလိုက် type ပြောင်းလဲပေးခြင်း။ Annotation ရေးခြင်းက ပိုကောင်းသည်။ | 09.4 — let x ဇယား |
| **Empty array annotation** | ဗလာ array တွင် element type မရှိသဖြင့် `const out: string[] = []` ဟု ရေးရသည်။ Annotation မပါလျှင် evolving `any[]` ဖြစ်သည်။ | 09.4 — lab exercise_1 |
| **`as const`** | Expression ကို အကျဉ်းဆုံး literal type ဖြင့် ထိန်းသိမ်းခြင်း။ Array သည် readonly tuple ဖြစ်လာပြီး object property များသည် literal ဖြစ်လာသည်။ | 09.5 — ROUTES |
| **Readonly tuple** | `as const` array ၏ type — ဥပမာ `readonly ["debug", "info", "warn"]`။ အရှည်နှင့် element တန်ဖိုး ပုံသေ ဖြစ်သည်။ | 09.5 — LEVELS |
| **`keyof typeof`** | Object type ၏ key များကို union အဖြစ် ထုတ်ယူခြင်း။ `keyof typeof ROUTES` သည် `"home" \| "course" \| "lab"` ဖြစ်သည်။ | lab.ts — RouteKey |
| **`(typeof ARR)[number]`** | Tuple ၏ element အားလုံးကို union အဖြစ် ဆင်းသက်ခြင်း။ `Level` သည် `"debug" \| "info" \| "warn"` ဖြစ်လာသည်။ | lab.ts — Level |
| **`satisfies`** | Expression ၏ shape ကို target type နှင့် စစ်ဆေးပြီး ရလဒ် type ကို မချဲ့ဘဲ ထိန်းသိမ်းခြင်း။ Annotation ကဲ့သို့ type ကို အစားမထိုးပါ။ | 09.6 — MODES |
| **`as const satisfies`** | နှစ်ခု တွဲသုံးခြင်း — `as const` က literal ကို ထိန်းပြီး `satisfies` က shape ကို စစ်သည်။ | 09.6 — Config ဥပမာ |
| **Explicit annotation** | Type ကို ကိုယ်တိုင် ရေးသားခြင်း။ Exported function signature, parameter, ဗလာ array တို့တွင် ထည့်သင့်သည်။ | 09.4 — annotation နေရာများ |