# Module 17 — ဝေါဟာရ

| **Term** | မြန်မာ ရှင်းလင်းချက် | တွေ့ရသည့်နေရာ |
|---|---|---|
| **strict** | strict family flag အားလုံးကို တစ်ပြိုင်နက် ဖွင့်သည့် master switch။ flag တစ်ခုချင်း explicit ရေးလျှင် ထိုတန်ဖိုးက အနိုင်ရသည်။ | 17.2 — strict family |
| **strictNullChecks** | `null` နှင့် `undefined` ကို type ထဲ ထည့်သွင်း စစ်ဆေးခြင်း။ မစစ်မီ nullable value ကို ဖတ်လျှင် compile error တက်သည်။ | 17.2 — nullable error |
| **noImplicitAny** | type မရေးထားသော parameter သို့မဟုတ် variable ကို `any` အဖြစ် အလိုအလျောက် မသတ်မှတ်စေခြင်း။ | 17.2 — flag ဇယား |
| **noImplicitThis** | `this` ၏ type ကို မသိရလျှင် error ပေးခြင်း။ class နှင့် callback များတွင် အရေးပါသည်။ | 17.2 — flag ဇယား |
| **strictFunctionTypes** | function parameter များ၏ contravariance ကို တင်းကျပ်စွာ စစ်ခြင်း။ callback type မှားယွင်းမှုကို ဖမ်းသည်။ | 17.2 — flag ဇယား |
| **strictPropertyInitialization** | class property တစ်ခုစီကို constructor အတွင်း သို့မဟုတ် ကြေညာချိန်တွင် တန်ဖိုး သတ်မှတ်စေခြင်း။ | 17.2 — flag ဇယား |
| **useUnknownInCatchVariables** | `catch (error)` ၏ type ကို `any` မဟုတ်ဘဲ `unknown` ဖြစ်စေခြင်း။ narrow လုပ်ပြီးမှ ဖတ်ရမည်။ | 17.5 — unknown error |
| **alwaysStrict** | ထုတ်ပေးသော JavaScript ဖိုင်တိုင်းတွင် `"use strict"` ထည့်ခြင်း။ | 17.2 — flag ဇယား |
| **strictBindCallApply** | `bind`, `call`, `apply` တို့၏ argument များကို function signature နှင့် ကိုက်ညီအောင် စစ်ခြင်း။ | 17.2 — flag ဇယား |
| **strictBuiltinIteratorReturn** | iterator ၏ `return()` method ပြန်တန်ဖိုးကို `undefined` နှင့် တွဲစစ်ခြင်း။ | 17.2 — flag ဇယား |
| **Optional property** | `nickname?: string` ပုံစံ — မရှိလည်း ရသော field။ ဖတ်တိုင်း `undefined` ဖြစ်နိုင်ကြောင်း ထည့်စဉ်းစားရမည်။ | 17.4 — helper များ |
| **Optional chaining (?.)** | object သည် null/undefined ဖြစ်လျှင် ဆက်မဖတ်ဘဲ `undefined` ပြန်သည့် operator။ | 17.4 — `name?.trim()` |
| **Nullish coalescing (??)** | ဘယ်ဘက်သည် null/undefined ဖြစ်မှသာ ညာဘက် fallback ကို သုံးခြင်း။ `""` နှင့် `0` ကို မလွှားပါ။ | 17.4 — `?? ""` |
| **Object.hasOwn** | object ကိုယ်ပိုင် property ဟုတ်မဟုတ် စစ်ခြင်း။ prototype မှ ဆက်ခံသော `toString` ကဲ့သို့ key ကို ငြင်းပယ်သည်။ | 17.4 — dictionary lookup |
| **unknown** | မည်သည့် value မဆို ဖြစ်နိုင်သော type။ narrowing မလုပ်မီ မည်သည့် operation မျှ မလုပ်ရပါ။ | 17.5 — catch variable |
| **Narrowing** | `typeof`, `instanceof`, equality စစ်ဆေးမှုဖြင့် union/unknown type ကို တိကျသော type အဖြစ် ကျဉ်းမြောင်းစေခြင်း။ | 17.4–17.5 |
| **@ts-expect-error** | နောက်လိုင်းတွင် error ရှိမည်ဟု မျှော်လင့်ကြောင်း ကြေညာခြင်း။ error ပျောက်လျှင် TS2578 ထွက်သဖြင့် ဖိနှိပ်ချက်ကို စစ်ဆေးနိုင်သည်။ | 17.6 — suppression |
| **@ts-ignore** | error ကို အခြေအနေ မခွဲဘဲ ဖုံးကွယ်ခြင်း။ error ပျောက်သွားလျှင် သတိမပေးသဖြင့် ရှောင်ရမည်။ | 17.6 — ignore vs expect |
| **ESLint** | code quality နှင့် bug pattern များကို စစ်သည့် linter။ `tsc` မဖမ်းသော floating promise ကဲ့သို့ ပြဿနာကို ဖမ်းသည်။ | 17.7 — tooling |
| **typescript-eslint** | ESLint ကို TypeScript AST ဖြင့် အလုပ်လုပ်စေသည့် plugin/parser စုံ။ type-aware rules များ ပါဝင်သည်။ | 17.7 — tooling |
| **tsc --noEmit** | output မထုတ်ဘဲ type စစ်ဆေးခြင်းသာ လုပ်သည့် command။ CI merge gate ၏ အဓိက အဆင့် ဖြစ်သည်။ | 17.8 — CI gate |
| **CI gate** | pull request တိုင်းတွင် typecheck နှင့် lint အောင်မှ merge ခွင့်ပြုသည့် အလိုအလျောက် စစ်ဆေးမှု အတားအဆီး။ | 17.8 — pipeline |
