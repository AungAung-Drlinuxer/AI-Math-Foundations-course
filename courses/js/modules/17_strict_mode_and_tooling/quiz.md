# Module 17 — စစ်ဆေးမေးခွန်းများ

**မေးခွန်း 1။** `strict: true` နှင့် `strictNullChecks: false` ကို တွဲရေးလျှင် မည်သို့ ဖြစ်သနည်း။

- A. flag နှစ်ခု ပဋိပက္ခဖြစ်ပြီး error တက်သည်
- B. `strictNullChecks` မှလွဲ၍ ကျန် strict family flag အားလုံး ဖွင့်သည်
- C. `strict: true` က အနိုင်ရပြီး flag အားလုံး ဖွင့်သည်
- D. flag အားလုံး ပိတ်သွားသည်

**အဖြေ — B။** Explicit flag သည် master switch ကို override လုပ်သည်။ ထို့ကြောင့် `strictNullChecks` တစ်ခုသာ ပိတ်ပြီး ကျန် ရှစ်ခု ဖွင့်နေမည်။ `strict: false` ဖြင့် `noImplicitAny: true` တွဲရေးလျှင်လည်း ထို flag တစ်ခုတည်းသာ ဖွင့်မည် ဖြစ်သည်။

**မေးခွန်း 2။** `exercise_1("   ")` (whitespace သီးသန့် string) ၏ ရလဒ်မှာ အဘယ်နည်း။

- A. `"   "` — မူရင်းအတိုင်း ပြန်သည်
- B. `""` — trim လုပ်ပြီး ပြန်သည်
- C. `"anonymous"`
- D. `null`

**အဖြေ — C။** `name?.trim() ?? ""` က whitespace ကို ဖယ်ပြီး string အလွတ် ဖြစ်လာသည်။ Trimmed value သည် `""` ဖြစ်လျှင် `"anonymous"` ပြန်သည့် guard ကြောင့် ဖြစ်သည်။ `??` သည် null/undefined ကိုသာ ဖမ်းပြီး `""` ကို မဖမ်းသော်လည်း ဤ helper တွင် equality check က ထပ်စစ်ထားသည်။

**မေးခွန်း 3။** Dictionary lookup တွင် `table["toString"]` ကို တိုက်ရိုက် မဖတ်ဘဲ `Object.hasOwn(table, "toString")` ဖြင့် အရင် စစ်ရခြင်း၏ အကြောင်းရင်းမှာ အဘယ်နည်း။

- A. `toString` key သည် reserved word ဖြစ်သောကြောင့်
- B. Prototype မှ ဆက်ခံသော function ကို own property အဖြစ် မှားယွင်း ဖတ်မိခြင်းမှ ကာကွယ်ရန်
- C. `Object.hasOwn` က ပိုမြန်သောကြောင့်
- D. TypeScript compiler က တောင်းဆိုသောကြောင့်

**အဖြေ — B။** `table["toString"]` သည် object ၏ own key မဟုတ်သော်လည်း prototype chain မှ function တစ်ခု ပြန်လာနိုင်သည်။ `Object.hasOwn` သည် own property ဟုတ်မှသာ true ပြန်သဖြင့် lookup miss ကို `null` ဖြင့် ရိုးသားစွာ ပြနိုင်သည်။

**မေးခွန်း 4။** `catch (error)` အတွင်း `error.message` ကို narrowing မလုပ်ဘဲ ဖတ်လျှင် strict mode တွင် မည်သို့ ဖြစ်သနည်း။

- A. အလုပ်လုပ်သည် — catch variable သည် အမြဲ Error ဖြစ်သည်
- B. Compile error တက်သည် — `useUnknownInCatchVariables` ကြောင့် `error` သည် `unknown` ဖြစ်သည်
- C. Runtime တွင်သာ error တက်သည်
- D. `any` အဖြစ် အလိုအလျောက် သတ်မှတ်သည်

**အဖြေ — B။** Throw လုပ်နိုင်သော value သည် Error မဟုတ်ဘဲ string၊ number သို့မဟုတ် object လည်း ဖြစ်နိုင်သည်။ ထို့ကြောင့် `instanceof Error` ဖြင့် narrow လုပ်ပြီးမှ `.message` ဖတ်ရမည်။ Non-Error rejection အတွက် သီးသန့် branch ထားခြင်းသည် ဤ module ၏ helper pattern ဖြစ်သည်။

**မေးခွန်း 5။** `@ts-expect-error` နှင့် `@ts-ignore` ၏ အဓိက ကွာခြားချက်မှာ အဘယ်နည်း။

- A. `@ts-ignore` က ပိုတိကျသည်
- B. နောက်လိုင်း၏ error ပျောက်သွားလျှင် `@ts-expect-error` က TS2578 error ပေးပြီး `@ts-ignore` က ဆက်လက် ဖုံးကွယ်နေသည်
- C. နှစ်ခုလုံး အတူတူပင် ဖြစ်သည်
- D. `@ts-expect-error` သည် runtime error ကိုပါ ဖမ်းသည်

**အဖြေ — B။** `@ts-expect-error` သည် ဖိနှိပ်ချက် ကိုယ်တိုင်ကို စစ်ဆေးခံရသော ကြေညာချက် ဖြစ်သည်။ Type ပြင်ပြီး error ပျောက်သွားလျှင် comment ကို ဖယ်ရန် သတိပေးသဖြင့် ဟောင်းသော suppression မကျန်ရစ်ပါ။

**မေးခွန်း 6။** CI တွင် `tsc --noEmit` ကို merge gate အဖြစ် ထားရခြင်း၏ အဓိက အကျိုးမှာ အဘယ်နည်း။

- A. Build အမြန်စေခြင်း
- B. Type error ပါသော code ကို main branch သို့ မဝင်မီ တားဆီးခြင်း
- C. JavaScript output ကို သေးငယ်စေခြင်း
- D. Test coverage တိုးစေခြင်း

**အဖြေ — B။** `--noEmit` သည် output မထုတ်ဘဲ type စစ်ဆေးမှုသာ လုပ်သဖြင့် မြန်ပြီး gate အဖြစ် သင့်တော်သည်။ ESLint ၏ type-aware rules (floating promise ကဲ့သို့) ကို ဒုတိယ gate အဖြစ် ထည့်လျှင် `tsc` မဖမ်းသော bug pattern များပါ ကာကွယ်နိုင်သည်။
