# Module 20 — ဝေါဟာရ

| **Term** | မြန်မာ ရှင်းလင်းချက် | တွေ့ရသည့်နေရာ |
|---|---|---|
| **allowJs** | `.js` ဖိုင်များကို TypeScript project အတွင်း လက်ခံခြင်း။ migration အဆင့် ၁ ၏ အဓိက flag ဖြစ်သည်။ | 20.2 — js + ts အတူနေခြင်း |
| **checkJs** | `.js` ဖိုင်များကိုပါ type စစ်ဆေးခြင်း။ JSDoc comment များကို type အဖြစ် အသုံးပြုသည်။ | 20.2 — checkJs |
| **JSDoc** | comment အတွင်း `@param`, `@returns` ရေးပြီး type ပေးသည့် နည်း။ `.js` ဖိုင်ကို rename မလုပ်မီ အရင် အသုံးပြုနိုင်သည်။ | 20.3 — JSDoc typing |
| **@param / @returns** | JSDoc tag များ — parameter ၏ type နှင့် return type ကို ကြေညာသည်။ | 20.3 — JSDoc tags |
| **Migration stage** | allowJs → checkJs → strict ဟူ၍ တစ်ဆင့်ချင်း တင်းကျပ်လာသော အဆင့်များ။ lab ၏ exercise_6 က အဆင့် ခွဲခြားပြသည်။ | 20.6 — stage classification |
| **Dependency order** | import ခံရသော ဖိုင်ကို အရင် rename လုပ်ခြင်း။ leaf မှ အထက်သို့ တက်သည့် အစဉ် ဖြစ်သည်။ | 20.4 — rename order |
| **Topological sort** | dependency graph ကို အစဉ်တကျ စီခြင်း။ cycle ရှိလျှင် မည်သည့် ဖိုင်မှ မစတင်နိုင်ဘဲ ရပ်တန့်သည်။ | 20.4 — exercise_3 |
| **Ambient declaration** | implementation မပါဘဲ type သာ ကြေညာသော `.d.ts` ဖိုင်။ type မရှိသော package ကို ဖုံးအုပ်ရာတွင် သုံးသည်။ | 20.5 — .d.ts |
| **declare module** | module တစ်ခုလုံး၏ type ကို ambient အဖြစ် ကြေညာခြင်း။ `declare module "legacy-lib"` ပုံစံ ဖြစ်သည်။ | 20.5 — module declaration |
| **@types** | DefinitelyTyped မှ ထုတ်ဝေသော type declaration package များ — ဥပမာ `@types/node`။ | 20.5 — @types install |
| **any** | စစ်ဆေးမှု အားလုံး ပိတ်သော type။ migration အတွင်း ယာယီ လက်ခံနိုင်သော်လည်း debt အဖြစ် မှတ်ထားရမည်။ | 20.6 — any debt |
| **unknown** | `any` ၏ ဘေးကင်းသော အစားထိုး။ ဖတ်မရသေးဘဲ narrowing လုပ်ပြီးမှသာ အသုံးပြုနိုင်သည်။ | 20.6 — unknown + narrowing |
| **Typed boundary** | unknown data ဝင်လာရာ နေရာတွင် တစ်ကြိမ်တည်း narrow လုပ်ပြီး အတွင်းပိုင်းသို့ typed value ပို့ခြင်း။ | 20.1 — exercise_1 |
| **Type predicate** | `(tag): tag is string` ပုံစံ — filter callback အတွင်း type narrow ဖြစ်စေသော ကြေညာချက်။ | 20.3 — normalize |
| **Legacy data** | type မပါဘဲ ရောက်လာသော ဟောင်း data — `Record<string, unknown>` အဖြစ် ခံယူပြီး စစ်ထုတ်ရသည်။ | 20.1–20.3 |
