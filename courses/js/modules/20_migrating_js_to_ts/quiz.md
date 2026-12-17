# Module 20 — စစ်ဆေးမေးခွန်းများ

**မေးခွန်း 1။** `allowJs: true` မပါဘဲ `checkJs: true` ရေးထားသော project တွင် `.js` ဖိုင်များ မည်သို့ ဖြစ်သနည်း။

- A. Type စစ်ဆေးခံရသည်
- B. Project အတွင်း လုံးဝ မပါဝင်ပါ — `checkJs` သည် `allowJs` ရှိမှသာ အဓိပ္ပာယ်ရှိသည်
- C. Compile ဖြစ်သော်လည်း စစ်ဆေးမှု မခံရပါ
- D. Error တက်ပြီး project ရပ်တန့်သည်

**အဖြေ — B။** `allowJs` က `.js` ဖိုင်ကို project ထဲ ဝင်ခွင့်ပေးသော တံခါး ဖြစ်သည်။ ထိုတံခါး ပိတ်ထားလျှင် `checkJs` နှင့် `strict` မည်မျှ ဖွင့်ဖွင့် `.js` ဖိုင်များ စစ်ဆေးမခံရပါ — lab ၏ stage classification တွင် stage 0 ဖြစ်သည်။

**မေးခွန်း 2။** JSDoc ဖြင့် type ပေးထားသော `.js` ဖိုင်ကို rename မလုပ်မီ မည်သည့် flag တွဲဖက် လိုအပ်သနည်း။

- A. `strict` တစ်ခုတည်း
- B. `allowJs` နှင့် `checkJs` — ဝင်ခွင့်နှင့် စစ်ဆေးမှု နှစ်ခုလုံး
- C. `noEmit`
- D. `declaration`

**အဖြေ — B။** `allowJs` က ဖိုင်ကို project ထဲ ထည့်ပြီး `checkJs` က JSDoc comment များကို type အဖြစ် အသုံးပြုကာ စစ်ဆေးသည်။ ဤအဆင့်တွင် runtime code လုံးဝ မပြောင်းရသေးဘဲ type safety ရလာသည်။

**မေးခွန်း 3။** `ui/app` က `ui/button` ကို import၊ `ui/button` က `shared/format` ကို import လျှင် rename လုပ်ရမည့် အစဉ်မှာ အဘယ်နည်း။

- A. `ui/app` → `ui/button` → `shared/format`
- B. `shared/format` → `ui/button` → `ui/app`
- C. မည်သည့်အစဉ်မဆို ရသည်
- D. အက္ခရာစဉ်အတိုင်း

**အဖြေ — B။** Import ခံရသော ဖိုင်ကို အရင် rename လုပ်ရမည် — leaf dependency မှ အထက်သို့ တက်သည့် အစဉ် ဖြစ်သည်။ ပြောင်းပြန် လုပ်လျှင် မပြောင်းရသေးသော `.js` ကို `.ts` က import နေရပြီး type မရနိုင်ပါ။

**မေးခွန်း 4။** Dependency graph တွင် cycle ရှိလျှင် (a က b ကို import၊ b က a ကို import) topological rename order algorithm ၏ ရလဒ်မှာ အဘယ်နည်း။

- A. အက္ခရာစဉ်အတိုင်း နှစ်ခုလုံး rename လုပ်သည်
- B. မည်သည့်ဖိုင်မှ rename မလုပ်နိုင်ဘဲ စာရင်းအလွတ် ပြန်သည်
- C. ပထမဖိုင်ကိုသာ rename လုပ်သည်
- D. Error throw လုပ်သည်

**အဖြေ — B။** ဖိုင်တစ်ခု rename လုပ်ရန် ၎င်း၏ dependency အားလုံး ပြီးစီးရမည်။ Cycle အတွင်း မည်သည့်ဖိုင်မှ ထိုအခြေအနေ မပြည့်နိုင်သဖြင့် progress မရှိတော့ဘဲ ရပ်တန့်သည်။ လက်တွေ့တွင် cycle ကို အရင် ဖြိုခွဲရမည်။

**မေးခွန်း 5။** Legacy parameter `value: any` ကို `unknown` ပြောင်းပြီးနောက် number ပြန်လိုလျှင် မည်သို့ လုပ်ရမည်နည်း။

- A. `return value` — unknown သည် any နှင့် အတူတူ ဖြစ်သည်
- B. `typeof` ဖြင့် narrow လုပ်ပြီးမှ branch အလိုက် တန်ဖိုး ထုတ်ရမည်
- C. `as number` cast လုပ်လျှင် လုံလောက်သည်
- D. Unknown ကို ဖတ်၍ မရသဖြင့် function ဖျက်ရမည်

**အဖြေ — B။** `unknown` သည် narrowing မလုပ်မီ မည်သည့် operation မျှ ခွင့်မပြုပါ။ `typeof value === "number"` ဆိုလျှင် တိုက်ရိုက်ပြန်၊ string ဆိုလျှင် parse လုပ်ပြီး finite စစ်၊ ကျန်အားလုံး fallback ပြန်သည့် pattern သည် ဘေးကင်းသည်။ Cast သည် စစ်ဆေးမှု မပါသဖြင့် debt ကိုသာ ရွှေ့ပြောင်းသည်။

**မေးခွန်း 6။** Type မရှိသော legacy package တစ်ခုကို import လုပ်ရာတွင် compile error မတက်စေရန် အမြန်ဆုံး နည်းလမ်းမှာ အဘယ်နည်း။

- A. Package ကို ဖျက်လိုက်ခြင်း
- B. `declare module "legacy-lib"` ပါသော `.d.ts` ambient declaration ရေးခြင်း
- C. `skipLibCheck` ဖွင့်ခြင်း
- D. Package ၏ source ကို ကိုယ်တိုင် ပြင်ခြင်း

**အဖြေ — B။** Ambient declaration သည် implementation မထိဘဲ module ၏ type မျက်နှာစာကိုသာ ကြေညာသည်။ `@types` package ရှိလျှင် ၎င်းကို install လုပ်ခြင်းက ပိုကောင်းပြီး၊ မရှိမှသာ ကိုယ်တိုင် `.d.ts` ရေးရမည်။ `skipLibCheck` သည် `.d.ts` အမှားကိုသာ ကျော်ပြီး module မရှိခြင်းကို မဖြေရှင်းပါ။
