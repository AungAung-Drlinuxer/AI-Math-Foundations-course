# Module 09 — စစ်ဆေးမေးခွန်းများ

**မေးခွန်း 1။** `const a = "debug";` နှင့် `let b = "debug";` တို့၏ inferred type များမှာ အဘယ်နည်း။

- A. နှစ်ခုလုံး `string`
- B. နှစ်ခုလုံး `"debug"`
- C. `a` → `"debug"` (literal)၊ `b` → `string` (widened)
- D. `a` → `string`၊ `b` → `"debug"`

**အဖြေ — C။** `const` သည် binding ကို ပြင်၍ မရသဖြင့် literal type `"debug"` ကို ထိန်းသိမ်းသည်။ `let` သည် နောက်မှ တန်ဖိုး ပြောင်းနိုင်သဖြင့် compiler က `string` အဖြစ် ချဲ့လိုက်သည်။ Widening ၏ အခြေခံ စည်းမျဉ်း ဖြစ်သည်။

**မေးခွန်း 2။** `exercise_1` အတွင်း `const out: string[] = [];` ဟု annotation ရေးထားသည်။ အဘယ်ကြောင့် လိုအပ်သနည်း။

- A. ဗလာ array တွင် element type မရှိသဖြင့် annotation မပါလျှင် evolving `any[]` ဖြစ်သွားသောကြောင့်
- B. `const` သည် array ကို ခွင့်မပြုသောကြောင့်
- C. Push လုပ်ရန် annotation မဖြစ်မနေ လိုသောကြောင့်
- D. Return type နှင့် ကိုက်ညီစေရန်သာ ဖြစ်သောကြောင့်

**အဖြေ — A။** Initializer `[]` တွင် element type ကောက်စရာ မရှိပါ။ Annotation မပါလျှင် evolving `any[]` ဖြစ်ပြီး type safety ပျောက်သည်။ `never[]` ဟု ရေးလျှင်လည်း မည်သည့်တန်ဖိုးမျှ ထည့်၍ မရဖြစ်မည်။ ထို့ကြောင့် `string[]` ဟု explicit ရေးခြင်း ဖြစ်သည်။

**မေးခွန်း 3။** `users.sort((a, b) => a.age - b.age)` တွင် `a`, `b` ၏ type ကို မရေးထားသော်လည်း မှန်ကန်သည်။ မည်သည့် mechanism ကြောင့်နည်း။

- A. Type inference from initializer
- B. `any` fallback
- C. Widening
- D. Contextual typing — `.sort` ၏ signature မှ parameter type ရသောကြောင့်

**အဖြေ — D။** Contextual typing သည် callback ၏ ပတ်ဝန်းကျင် signature မှ parameter type ကို ပေးသည်။ ထို့ကြောင့် annotation မရေးဘဲ `a.age` ကို ဘေးကင်းစွာ ဖတ်နိုင်သည်။ Lab ၏ `exercise_2` နှင့် `exercise_6` သည် ဤသဘောတရားကို သုံးသည်။

**မေးခွန်း 4။** `const ROUTES = { home: "/" } as const;` တွင် `ROUTES.home` ၏ type မှာ အဘယ်နည်း။

- A. `string`
- B. `"/"` (literal)
- C. `readonly string`
- D. `any`

**အဖြေ — B။** `as const` သည် object ၏ property တန်ဖိုးများကို literal type ဖြင့် ထိန်းသိမ်းပြီး readonly ဖြစ်စေသည်။ မပါလျှင် `string` အဖြစ် ချဲ့သွားမည်။ Literal ကို ထိန်းထားခြင်းက `keyof typeof` ဖြင့် union ဆင်းသက်ရာတွင် အသုံးဝင်သည်။

**မေးခွန်း 5။** `{ mode: "safe" } satisfies { mode: Mode }` နှင့် `{ mode: "safe" } as { mode: Mode }` တို့၏ ကွာခြားချက်မှာ အဘယ်နည်း။ (`Mode` သည် `"safe" | "fast"`)

- A. ကွာခြားချက် မရှိပါ
- B. `satisfies` သည် shape စစ်ပြီး `"safe"` literal ကို ထိန်းသည်။ `as` သည် type ကို `Mode` အဖြစ် အစားထိုးပြီး literal ပျောက်သည်
- C. `as` က ပိုတင်းကျပ်သည်
- D. `satisfies` သည် runtime စစ်ဆေးမှု ထည့်ပေးသည်

**အဖြေ — B။** `satisfies` သည် assignment ကို target နှင့် စစ်ဆေးရုံသာ ဖြစ်ပြီး ရလဒ် type ကို မပြောင်းပါ — lab တွင် `DEFAULT_MODE.mode` သည် `"safe"` အဖြစ် ကျန်သည်။ Type assertion `as` မှာမူ type ကို အစားထိုးလိုက်သဖြင့် literal အချက်အလက် ဆုံးရှုံးသည်။ နှစ်ခုလုံး runtime စစ်ဆေးမှု မထည့်ပါ။

**မေးခွန်း 6။** `const LEVELS = ["debug", "info", "warn"] as const; type Level = (typeof LEVELS)[number];` တွင် `Level` သည် မည်သည့် type ဖြစ်သနည်း။

- A. `string[]`
- B. `readonly string[]`
- C. `number`
- D. `"debug" | "info" | "warn"`

**အဖြေ — D။** `as const` ကြောင့် `LEVELS` သည် readonly tuple ဖြစ်လာပြီး `[number]` indexing သည် element အားလုံး၏ union ကို ထုတ်ပေးသည်။ ဤနည်းဖြင့် array တစ်ခုတည်းမှ literal union ကို ဆင်းသက်နိုင်ပြီး list ပြောင်းလျှင် type လည်း အလိုအလျောက် ပြောင်းသည်။