# Module 11 — Quiz

**မေးခွန်း 1။** `function greet(name: string, role: string = "guest")` ကို `greet("Ada", undefined)` ဖြင့် ခေါ်လျှင် မည်သည့်ရလဒ် ရသနည်း။
- A. `"Hello, Ada (guest)"` — `undefined` သည် default တန်ဖိုးကို ဖြစ်ပေါ်စေသောကြောင့်
- B. Compile error — `undefined` သည် `string` မဟုတ်သောကြောင့်
- C. `"Hello, Ada (undefined)"` — `undefined` ကို တိုက်ရိုက် သုံးသောကြောင့်
- D. Runtime error ဖြစ်သောကြောင့်

**အဖြေ — A။** Default parameter သည် argument မပါလျှင်သာမက `undefined` တိုက်ရိုက် ပေးလျှင်လည်း အလုပ်လုပ်သည်။ ထို့ကြောင့် `role` သည် `"guest"` ဖြစ်ပြီး compile error မရှိပါ။ `null` ပေးလျှင်မူ default မဖြစ်ဘဲ type error တက်မည် ဖြစ်သည်။

**မေးခွန်း 2။** `function total(base: number, ...extras: number[]): number` တွင် `total(10)` ခေါ်လျှင် `extras` ၏ တန်ဖိုးသည် အဘယ်နည်း။
- A. `undefined`
- B. `null`
- C. `[]` — array ဗလာ
- D. Compile error — argument နှစ်ခု လိုအပ်သောကြောင့်

**အဖြေ — C။** Rest parameter သည် argument မရှိလျှင် array ဗလာ `[]` ဖြစ်သည်။ `undefined` မဟုတ်သဖြင့် `.reduce` ကဲ့သို့သော array method များကို guard မလိုဘဲ တိုက်ရိုက် ခေါ်နိုင်သည်။

**မေးခွန်း 3။** `function f(): void { return 42; }` နှင့် `const g: () => void = () => 42;` တို့၏ compile ရလဒ် မည်သို့ ကွဲပြားသနည်း။
- A. နှစ်ခုလုံး error ဖြစ်သည်
- B. နှစ်ခုလုံး error မရှိပါ
- C. `f` သည် error ဖြစ်ပြီး `g` သည် error မရှိပါ
- D. `f` သည် error မရှိပြီး `g` သည် error ဖြစ်သည်

**အဖြေ — C။** Return type ကို `void` ဟု ကိုယ်တိုင် ကြေငြာထားသော function declaration တွင် တန်ဖိုး ပြန်လျှင် error ဖြစ်သည်။ သို့သော် `() => void` type နေရာသို့ တန်ဖိုးပြန်သော function ကို assign လုပ်ခြင်းကိုမူ ခွင့်ပြုသည် — callback ၏ ရလဒ်ကို လျစ်လျူရှုနိုင်ရန် ဖြစ်သည်။ `forEach` ကဲ့သို့သော higher-order function များတွင် ဤစည်းကမ်းက အရေးပါသည်။

**မေးခွန်း 4။** `function fail(message: string): never { throw new Error(message); }` ၏ return type အဖြစ် `never` သည် အဘယ်ကြောင့် မှန်ကန်သနည်း။
- A. Function သည် `undefined` ပြန်သောကြောင့်
- B. Error object ပြန်သော function တိုင်း `never` ဖြစ်ရမည် ဖြစ်သောကြောင့်
- C. `never` သည် `void` ၏ အမည်ဟောင်း ဖြစ်သောကြောင့်
- D. Function သည် ပုံမှန် ပြန်ထွက်ပေါက် မရှိဘဲ အမြဲ throw လုပ်သောကြောင့်

**အဖြေ — D။** `never` သည် မည်သည့်တန်ဖိုးနှင့်မျှ မကိုက်ညီသော type ဖြစ်ပြီး function တစ်ခု ပုံမှန် return မလုပ်နိုင်ကြောင်း ဖော်ပြသည်။ Throw လုပ်ခြင်းနှင့် အဆုံးမရှိ loop နှစ်မျိုးလုံး ဤအဓိပ္ပာယ်နှင့် ကိုက်ညီသည်။ Error ကို ဖမ်းပြီး ပြန်ထွက်လျှင်မူ `never` မဟုတ်တော့ပါ။

**မေးခွန်း 5။** Overload ရေးရာတွင် ခေါ်ဆိုသူဘက်မှ မြင်ရသော signature များသည် မည်သည့်အရာများ ဖြစ်သနည်း။
- A. Implementation signature တစ်ခုတည်း
- B. Overload signature များသာ — implementation signature ကို တိုက်ရိုက် ခေါ်၍ မရပါ
- C. Overload နှင့် implementation အားလုံး
- D. ပထမ overload တစ်ခုတည်း

**အဖြေ — B။** Implementation signature သည် overload အားလုံးနှင့် ကိုက်ညီအောင် ရေးရသော အတွင်းပိုင်း စာချုပ်သာ ဖြစ်သည်။ ပြင်ပ ခေါ်ဆိုမှုများသည် ကြေငြာထားသော overload များနှင့်သာ တိုက်စစ်ခံရပြီး implementation ၏ ကျယ်ပြန့်သော type ကို မမြင်ရပါ။

**မေးခွန်း 6။** `items.map((item) => item.price)` တွင် `item` ၏ type ကို annotation မရေးဘဲ မည်သို့ သိရှိသနည်း။
- A. Contextual typing — `map` ၏ signature မှ `items` ၏ element type ကို callback parameter သို့ စီးဆင်းပေးသောကြောင့်
- B. `any` ဖြစ်သောကြောင့် မည်သည့် property ကိုမဆို ဖတ်နိုင်သည်
- C. Runtime တွင် `typeof` စစ်ပြီး ဆုံးဖြတ်သောကြောင့်
- D. TypeScript က property အမည်မှ ခန့်မှန်းသောကြောင့်

**အဖြေ — A။** Callback ကို လက်ခံမည့် function ၏ parameter type မှ callback ၏ parameter type ကို အလိုအလျောက် သတ်မှတ်ပေးခြင်းသည် contextual typing ဖြစ်သည်။ `items` သည် typed array ဖြစ်လျှင် `item` သည် ထို element type ဖြစ်ပြီး `price` မရှိလျှင် compile error တက်မည် ဖြစ်သည်။