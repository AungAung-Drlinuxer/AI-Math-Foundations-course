# Module 15 — Quiz

**မေးခွန်း 1။** `function identity<T>(value: T): T` ကို `identity("text")` ဖြင့် ခေါ်လျှင် return type သည် အဘယ်နည်း။
- A. `string` — argument မှ `T` ကို infer လုပ်သောကြောင့်
- B. `any` — generic ဖြစ်၍ type မသေချာပါ
- C. `unknown`
- D. `T` အတိုင်း — ခေါ်ဆိုသူဘက်တွင် type မပြောင်းလဲပါ

**အဖြေ — A။** Type argument ကိုယ်တိုင် မပေးသော်လည်း compiler သည် argument `"text"` မှ `T = string` ဟု infer လုပ်သည်။ ထို့ကြောင့် ရလဒ်သည် `string` ဖြစ်ပြီး string method များကို တိုက်ရိုက် ခေါ်နိုင်သည်။ ဤသည် `any` နှင့် generic ၏ အဓိက ကွာခြားချက် ဖြစ်သည်။

**မေးခွန်း 2။** `function first<T>(items: T[]): T` ကို `first([])` ဖြင့် ခေါ်လျှင် `T` သည် မည်သို့ ဖြစ်သနည်း။
- A. `string` ဖြစ်သည်
- B. `unknown` ဖြစ်သည် — element မရှိ၍ infer လုပ်စရာ မရှိသောကြောင့်
- C. `any` ဖြစ်သည်
- D. Compile error ဖြစ်သည်

**အဖြေ — B။** Array ဗလာတွင် element type ကို infer လုပ်စရာ အချက်အလက် မရှိသဖြင့် `T` သည် `unknown` ဖြစ်သည်။ တိကျသော type လိုလျှင် `first<string>([])` ကဲ့သို့ type argument ကို ကိုယ်တိုင် ပေးရမည်။ ဤအခြေအနေမျိုးတွင်သာ explicit type argument လိုအပ်သည်။

**မေးခွန်း 3။** `function get<T, K extends keyof T>(target: T, key: K): T[K]` တွင် `get({ id: "p1", price: 1200 }, "price")` ၏ return type သည် အဘယ်နည်း။
- A. `string | number`
- B. `keyof T`
- C. `any`
- D. `number` — `"price"` key ၏ value type ကို `T[K]` က ထုတ်ပေးသောကြောင့်

**အဖြေ — D။** `K extends keyof T` constraint က key မှန်ကန်ကြောင်း စစ်ပြီး `T[K]` indexed access က ထို key ၏ တိကျသော value type ကို ပြန်သည်။ `"id"` ပေးလျှင် `string` ရမည် ဖြစ်ပြီး မရှိသော key ပေးလျှင် compile error တက်သည်။

**မေးခွန်း 4။** `function longer<T extends { length: number }>(a: T, b: T): T` ကို `longer(5, 10)` ဖြင့် ခေါ်လျှင် မည်သို့ ဖြစ်သနည်း။
- A. `10` ပြန်သည်
- B. Runtime error တက်သည်
- C. Compile error — `number` တွင် `length` property မရှိ၍ constraint နှင့် မကိုက်ပါ
- D. `T` သည် `number` ဖြစ်သွားပြီး အလုပ်လုပ်သည်

**အဖြေ — C။** Constraint သည် type parameter လက်ခံနိုင်သော type ကို ကန့်သတ်သည်။ `number` သည် `{ length: number }` shape နှင့် မကိုက်သဖြင့် compile-time တွင် ပယ်သည်။ Constraint ရှိမှသာ body အတွင်း `a.length` ကို ဖတ်ခွင့် ရခြင်း ဖြစ်သည်။

**မေးခွန်း 5။** `interface Box<T = string> { value: T; label: string }` ရှိသည်။ `const b: Box = { value: 42, label: "n" };` သည် မည်သို့ ဖြစ်သနည်း။
- A. Compile error — type argument မပေးလျှင် `Box<string>` ဖြစ်၍ `value` သည် string ဖြစ်ရမည်
- B. အလုပ်လုပ်သည် — `T` သည် `number` ဖြစ်သွားသည်
- C. `value` သည် `any` ဖြစ်သွားသည်
- D. Runtime error တက်သည်

**အဖြေ — A။** Default type parameter သည် type argument မပေးသောအခါသာ အလုပ်လုပ်သည် — `Box` သည် `Box<string>` ဖြစ်သည်။ `value: 42` သည် string မဟုတ်၍ error ဖြစ်သည်။ `Box<number>` ဟု ရေးလျှင်မူ ကိုက်ညီမည် ဖြစ်သည်။

**မေးခွန်း 6။** Generic function အတွင်း `new T()` သို့မဟုတ် `typeof T` ကဲ့သို့ type parameter ကို runtime တန်ဖိုးအဖြစ် သုံး၍ မရသည်မှာ အဘယ်ကြောင့် နည်း။
- A. `T` သည် reserved word ဖြစ်သောကြောင့်
- B. `new` keyword သည် generic နှင့် တွဲ၍ မရသောကြောင့်
- C. Generic သည် interface တွင်သာ သုံးနိုင်သောကြောင့်
- D. Type အားလုံးသည် compile ပြီးလျှင် erase ဖြစ်သွားပြီး runtime တွင် `T` ဟူ၍ မရှိတော့သောကြောင့်

**အဖြေ — D။** TypeScript ၏ type များသည် compile-time သဘောတရားများသာ ဖြစ်ပြီး JavaScript ထုတ်ကုန်တွင် ဖယ်ရှားခံရသည်။ Constructor လိုအပ်လျှင် `new () => T` shape ပါသော parameter ကို တန်ဖိုးအဖြစ် လက်ခံရမည်။ Runtime တွင် type စစ်လိုလျှင် zod ကဲ့သို့သော validation library သုံးရမည်။