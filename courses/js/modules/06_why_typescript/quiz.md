# Module 06 — စစ်ဆေးမေးခွန်းများ

**မေးခွန်း 1။** `tsc` ဖြင့် compile ပြီးသော JavaScript output တွင် type annotation များသည် မည်သို့ ဖြစ်သွားသနည်း။

- A. Runtime စစ်ဆေးမှုအဖြစ် ပြောင်းလဲသွားသည်
- B. Comment အဖြစ် ကျန်ရစ်သည်
- C. လုံးဝ ဖယ်ရှားခံရပြီး type မပါသော JavaScript ဖြစ်သည်
- D. `.d.ts` ဖိုင်ထဲသို့ ရွှေ့သွားသည်

**အဖြေ — C။** Type erasure ကြောင့် compile ပြီးလျှင် annotation များ ပျောက်ပြီး ရိုးရိုး JavaScriptသာ ကျန်သည်။ ထို့ကြောင့် type သည် runtime တွင် အကာအကွယ် မပေးနိုင်ဘဲ compile ချိန်တွင်သာ အလုပ်လုပ်သည်။

**မေးခွန်း 2။** `exercise_1("Bo", 0)` သည် `"Hello, Bo! (0)"` ပြန်သည်။ `0` သည် falsy ဖြစ်သော်လည်း အဘယ်ကြောင့် ချန်လှပ်မခံရသနည်း။

- A. Function က truthiness ဖြင့် စစ်သောကြောင့်
- B. စစ်ဆေးမှုသည် `age === undefined` ဖြစ်ပြီး `0` သည် `undefined` မဟုတ်သောကြောင့်
- C. Optional parameter သည် အမြဲတမ်း ပေါ်လာသောကြောင့်
- D. Template string က falsy တန်ဖိုးကို ကျော်သွားသောကြောင့်

**အဖြေ — B။** Lab သည် `age === undefined` ဖြင့်သာ ခွဲခြားသည်။ `0` သည် တရားဝင် number တန်ဖိုး ဖြစ်သဖြင့် `(0)` ပါဝင်လာသည်။ Truthiness စစ်လျှင် `0` ကို မှားယွင်းစွာ ချန်လှပ်မိမည် ဖြစ်သည်။

**မေးခွန်း 3။** `function f(v: unknown) { return v.name; }` ဟု ရေးလျှင် မည်သည့်အရာ ဖြစ်ပေါ်သနည်း။

- A. Compile error — `unknown` ကို narrowing မလုပ်မီ ဖတ်၍ မရပါ
- B. Run လျှင် `undefined` ပြန်သည်
- C. `any` ကဲ့သို့ error မရှိပါ
- D. Runtime TypeError သာ တက်သည်

**အဖြေ — A။** `unknown` သည် တန်ဖိုးအားလုံးကို လက်ခံသော်လည်း property ဖတ်ခြင်းကို တားမြစ်သည်။ `typeof` သို့မဟုတ် shape စစ်ဆေးမှုဖြင့် narrow လုပ်ပြီးမှသာ ဖတ်ရမည်။ `any` ဖြင့်ရေးလျှင်မူ စစ်ဆေးမှု လုံးဝ ပိတ်သွားမည် ဖြစ်သည်။

**မေးခွန်း 4။** Function တစ်ခု၏ parameter နှင့် return type များ မှန်ကန်သော်လည်း ပေါင်းလဒ် တွက်ချက်မှု မှားနေသည်။ မည်သည့်အရာက ဖမ်းမိမည်နည်း။

- A. `tsc` type စစ်ဆေးမှု
- B. Editor autocomplete
- C. Type annotation ပြန်ရေးခြင်း
- D. Test — runtime အပြုအမူကို စစ်ဆေးသောကြောင့်

**အဖြေ — D။** Type သည် shape (argument type၊ property ရှိခြင်း) ကိုသာ စစ်ပြီး တွက်ချက်မှု မှန်ခြင်းကို မစစ်ပါ။ Runtime အပြုအမူနှင့် edge case များကို test က တာဝန်ယူသည်။ နှစ်ခုလုံး လိုအပ်သည်ဟူသော သဘောတရား ဖြစ်သည်။

**မေးခွန်း 5။** `exercise_6({ profile: {} })` ၏ ရလဒ်မှာ အဘယ်နည်း။

- A. `undefined`
- B. `""`
- C. `"anonymous"`
- D. TypeError တက်သည်

**အဖြေ — C။** `input.profile?.name` သည် `name` မရှိသဖြင့် `undefined` ရသည်။ `??` သည် null/undefined ဖြစ်မှသာ fallback သုံးသဖြင့် `"anonymous"` ပြန်သည်။ Optional chaining ကြောင့် error မတက်ဘဲ ဘေးကင်းစွာ ဖတ်နိုင်သည်။

**မေးခွန်း 6။** Node.js က `.ts` ဖိုင်ကို type stripping ဖြင့် တိုက်ရိုက် run သောအခါ type စစ်ဆေးမှု ပါဝင်သလား။

- A. ပါဝင်သည် — `tsc` ကဲ့သို့ အပြည့်အဝ စစ်သည်
- B. မပါဝင်ပါ — type များကို ဖယ်ရုံသာ ဖြစ်ပြီး စစ်ဆေးရန် `tsc --noEmit` သီးခြား လိုသည်
- C. `--check` flag ထည့်မှသာ run ရသည်
- D. `.js` အဖြစ် အရင် ပြောင်းပြီးမှ run သည်

**အဖြေ — B။** Type stripping သည် syntax အဆင့်တွင် type များကို ဖယ်ရှားရုံသာ ဖြစ်သည်။ Type error ရှိသော code သည်လည်း run နိုင်သဖြင့် စစ်ဆေးမှုအတွက် `tsc --noEmit` ကို သီးခြား run ရမည်။ Lab များသည် ဤနည်းဖြင့် compile မလုပ်ဘဲ တိုက်ရိုက် run နိုင်ခြင်း ဖြစ်သည်။