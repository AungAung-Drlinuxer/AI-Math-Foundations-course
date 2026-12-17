# Module 08 — စစ်ဆေးမေးခွန်းများ

**မေးခွန်း 1။** `[string, number]` tuple type နှင့် `string[]` array type ၏ အဓိက ကွာခြားချက်မှာ အဘယ်နည်း။

- A. Tuple သည် အရှည်နှင့် နေရာအလိုက် type ပုံသေ ဖြစ်ပြီး array သည် element အားလုံး type တူညီသည်
- B. Tuple သည် runtime တွင် object ဖြစ်သည်
- C. Array သည် readonly ဖြစ်ပြီး tuple သည် ပြင်နိုင်သည်
- D. နှစ်ခုလုံး အတူတူ ဖြစ်သည်

**အဖြေ — A။** Tuple သည် `[min, max]` ကဲ့သို့ နေရာတိုင်း၏ type ကို ပုံသေ သတ်မှတ်သည်။ Array မှာမူ element အရေအတွက် မကန့်သတ်ဘဲ type တစ်မျိုးတည်း ဖြစ်သည်။ Lab ၏ `exercise_1` သည် `[number, number]` tuple ကို return contract အဖြစ် သုံးသည်။

**မေးခွန်း 2။** `const ro: readonly string[] = ["a"]; ro.push("b");` သည် မည်သို့ ဖြစ်သနည်း။

- A. Runtime တွင်သာ error တက်သည်
- B. အောင်မြင်စွာ push လုပ်နိုင်သည်
- C. Compile error — `readonly` array တွင် mutation method မရှိပါ
- D. `ro` သည် အလိုအလျောက် copy ဖြစ်သွားသည်

**အဖြေ — C။** `readonly` array type တွင် `push`, `splice` ကဲ့သို့ ပြင်လဲစေသော method များကို ဖယ်ထားသဖြင့် compile ချိန်တွင် တားသည်။ ထည့်လိုလျှင် `[...ro, "b"]` ဖြင့် array အသစ် ဖန်တီးရမည် — lab ၏ `exercise_2` သည် ဤပုံစံကို သုံးသည်။

**မေးခွန်း 3။** `void` နှင့် `never` return type ၏ ကွာခြားချက်မှာ အဘယ်နည်း။

- A. နှစ်ခုလုံး တူညီသည်
- B. `void` သည် တန်ဖိုး မပြန်ဘဲ ပြီးဆုံးခြင်း၊ `never` သည် function မည်သည့်အခါမျှ မပြီးဆုံးခြင်း (throw သို့မဟုတ် infinite loop)
- C. `never` သည် `undefined` ပြန်သည်
- D. `void` သည် async function အတွက်သာ ဖြစ်သည်

**အဖြေ — B။** `void` function သည် အလုပ်ပြီးလျှင် ပုံမှန် ပြန်လာသည် — lab ၏ `exercise_6` ကဲ့သို့ callback ဖြင့်သာ အလုပ်လုပ်သည်။ `never` သည် ပုံမှန် return လမ်းကြောင်း မရှိကြောင်း ဖော်ပြသည် — throw လုပ်သော helper များတွင် သုံးသည်။

**မေးခွန်း 4။** `{ title: "Setup", naem: "typo" }` ကို `Lesson` type ရှိသော variable သို့ တိုက်ရိုက် assign လုပ်လျှင် error ထွက်သည်။ Variable တစ်ခုမှတစ်ဆင့် ပေးလျှင်မူ error မထွက်ပါ။ အဘယ်ကြောင့်နည်း။

- A. Excess property checking သည် fresh object literal အတွက်သာ ဖြစ်သောကြောင့်
- B. Variable သည် type ကို ပျောက်စေသောကြောင့်
- C. `naem` သည် string ဖြစ်သောကြောင့်
- D. Compiler bug ဖြစ်သောကြောင့်

**အဖြေ — A။** Object literal ကို တိုက်ရိုက် ပေးသောအခါ type တွင် မပါသော property ကို TS2353 ဖြင့် ဖမ်းသည် — စာလုံးပေါင်း မှားမှုကို ကာကွယ်ရန် ဖြစ်သည်။ Variable မှတစ်ဆင့် ပေးလျှင် structural typing အရ ပိုလျှံ property ကို ခွင့်ပြုသဖြင့် မစစ်ပါ။

**မေးခွန်း 5။** `exercise_3({ id: "p1", name: "Pen", price: Number.NaN })` သည် `false` ပြန်သည်။ အဘယ်ကြောင့်နည်း။

- A. `id` သည် string မဟုတ်သောကြောင့်
- B. `typeof NaN` သည် `"number"` မဟုတ်သောကြောင့်
- C. `Number.isFinite(NaN)` သည် `false` ဖြစ်သောကြောင့်
- D. `name` ဗလာ ဖြစ်သောကြောင့်

**အဖြေ — C။** `typeof NaN` သည် `"number"` ဖြစ်သဖြင့် type စစ်ဆေးမှုကို ဖြတ်ကျော်သွားသည်။ သို့သော် lab သည် `Number.isFinite` ဖြင့် ထပ်စစ်သောကြောင့် NaN နှင့် Infinity ကို ပယ်ချသည်။ ဤသည်မှာ type မှန်ရုံဖြင့် တန်ဖိုး မမှန်နိုင်ကြောင်း ပြသသည်။

**မေးခွန်း 6။** `exercise_5({ items: [{ price: 10, qty: 2 }, { price: 5 }], discount: 10 })` ၏ ရလဒ်မှာ အဘယ်နည်း။

- A. `25`
- B. `22.5`
- C. `27.5`
- D. `20`

**အဖြေ — B။** `qty` မပါသော line တွင် `?? 1` ကြောင့် 1 အဖြစ် ယူသဖြင့် total သည် `10*2 + 5*1 = 25` ဖြစ်သည်။ Discount 10% နုတ်လျှင် `25 * 0.9 = 22.5` ရသည်။ Optional property များကို default ဖြင့် ကိုင်တွယ်ပုံကို စမ်းသပ်ခြင်း ဖြစ်သည်။