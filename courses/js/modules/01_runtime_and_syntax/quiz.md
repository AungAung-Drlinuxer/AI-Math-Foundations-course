# Module 01 — စစ်ဆေးမေးခွန်းများ

**မေးခွန်း 1။** `"3" + 4` ၏ ရလဒ်မှာ အဘယ်နည်း။

- A. `7`
- B. `"34"`
- C. `NaN`
- D. `TypeError`

**အဖြေ — B။** `+` operator သည် operand တစ်ခုခု string ဖြစ်လျှင် string concatenation လုပ်သည်။ ထို့ကြောင့် `"3" + 4` သည် `"34"` ဖြစ်သည်။ Number ပေါင်းလိုလျှင် `Number("3") + 4` ဖြင့် explicit ပြောင်းရမည် — ရလဒ် 7 ရမည်။ `"3" - 4` မှာမူ `-1` ဖြစ်သည် — `-` သည် string ကို number အဖြစ် ပြောင်းသောကြောင့် ဖြစ်သည်။

**မေးခွန်း 2။** `typeof null` ၏ ရလဒ်မှာ အဘယ်နည်း။

- A. `"null"`
- B. `"undefined"`
- C. `"object"`
- D. `"boolean"`

**အဖြေ — C။** `typeof null` သည် `"object"` ပြန်ပေးသည် — JavaScript ၏ အစောပိုင်း implementation မှ သမိုင်းကြောင်းအရ quirk ဖြစ်ပြီး backward compatibility ကြောင့် ယနေ့အထိ ပြင်၍ မရတော့ပါ။ Null စစ်ရန် `value === null` ကို သုံးရမည်။

**မေးခွန်း 3။** `for (var i = 0; i < 3; i++)` loop ထဲတွင် `() => i` callback များ သိမ်းပြီး loop ပြီးမှ ခေါ်လျှင် မည်သည့်ရလဒ် ရသနည်း။

- A. `[0, 1, 2]`
- B. `[3, 3, 3]`
- C. `[undefined, undefined, undefined]`
- D. `ReferenceError`

**အဖြေ — B။** var သည် function scope ဖြစ်ပြီး binding တစ်ခုတည်းသာ ရှိသည်။ Callback အားလုံး ထို binding ကို မျှသုံးပြီး loop ပြီးချိန်တွင် `i` သည် 3 ဖြစ်နေသဖြင့် အားလုံး 3 ပြန်ပေးသည်။ `let` သုံးလျှင် iteration တိုင်း binding အသစ် ဖန်တီးသဖြင့် `[0, 1, 2]` မှန်ကန်စွာ ရသည်။

**မေးခွန်း 4။** `0 ?? "fallback"` နှင့် `0 || "fallback"` ၏ ရလဒ်များမှာ အဘယ်နည်း။

- A. နှစ်ခုလုံး `"fallback"`
- B. နှစ်ခုလုံး `0`
- C. `??` → `0`၊ `||` → `"fallback"`
- D. `??` → `"fallback"`၊ `||` → `0`

**အဖြေ — C။** `??` (nullish coalescing) သည် ဘယ်ဘက် operand null/undefined ဖြစ်မှသာ fallback သုံးသည် — 0 သည် null/undefined မဟုတ်သဖြင့် `0` ပြန်ပေးသည်။ `||` သည် falsy ဖြစ်လျှင် fallback သုံးသည် — 0 သည် falsy ဖြစ်သဖြင့် `"fallback"` ပြန်ပေးသည်။ Zero ကို တန်ဖိုးရှိအဖြစ် ထားလိုလျှင် `??` သုံးရမည်။

**မေးခွန်း 5။** `const config = { retries: 3 }; config.retries = 5;` သည် အဘယ်ကြောင့် error မတက်သနည်း။

- A. const သည် object အတွက် အလုပ်မလုပ်သောကြောင့်
- B. const သည် binding ကိုသာ ကာကွယ်ပြီး object ၏ content ကို မကာကွယ်သောကြောင့်
- C. retries သည် number ဖြစ်သောကြောင့်
- D. Strict mode မဟုတ်သောကြောင့်

**အဖြေ — B။** const သည် variable ၏ binding (ညွှန်းဆိုမှု) ကို ပြန် assign ခြင်းမှ ကာကွယ်သည်။ Object ၏ property များ ပြင်ခြင်းသည် binding ကို မပြောင်းလဲသဖြင့် ခွင့်ပြုသည်။ `config = {}` ဟု ပြန် assign လုပ်မှသာ TypeError တက်မည်။

**မေးခွန်း 6။** `0.1 + 0.2 === 0.3` ၏ ရလဒ်မှာ အဘယ်နည်း။

- A. `true` — JavaScript က ဒသမကို မှန်ကန်စွာ ပေါင်းသည်
- B. `false` — number အားလုံးသည် IEEE 754 float ဖြစ်သောကြောင့်
- C. `NaN`
- D. `TypeError`

**အဖြေ — B။** JavaScript ၏ number အားလုံးသည် IEEE 754 double-precision float ဖြစ်သည်။ `0.1 + 0.2` သည် `0.30000000000000004` ဖြစ်သဖြင့် `0.3` နှင့် strict equality မတူပါ။ ဤသည် engine bug မဟုတ်ပါ — float သဘောတရား ဖြစ်သည်။ ငွေရေးကြေးရေး တွက်ချက်မှုတွင် integer cent (သို့) decimal library သုံးရမည်။
