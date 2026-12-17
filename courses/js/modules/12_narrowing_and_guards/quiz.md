# Module 12 — Quiz

**မေးခွန်း 1။** `function f(value: string | number)` အတွင်း `if (typeof value === "string")` branch ထဲတွင် `value.toUpperCase()` ခေါ်နိုင်သော်လည်း branch အပြင်ဘက်တွင် ခေါ်၍ မရသည်မှာ အဘယ်ကြောင့် နည်း။
- A. Branch အတွင်း narrowing ဖြစ်၍ `string` ဟု သိရသော်လည်း branch အပြင်တွင် union အတိုင်းသာ ရှိနေသောကြောင့်
- B. `toUpperCase` သည် string တွင်သာ ရှိသောကြောင့် runtime error တက်မည်
- C. `typeof` သည် runtime တွင်သာ အလုပ်လုပ်သောကြောင့်
- D. Union type တွင် method ခေါ်ခွင့် လုံးဝ မရှိသောကြောင့်

**အဖြေ — A။** Type guard ၏ အကျိုးသက်ရောက်မှုသည် ထို guard မှန်ကန်ကြောင်း သေချာသော code path အတွင်းသာ ရှိသည်။ Branch ပြီးလျှင် `value` သည် `string | number` အဖြစ် ပြန်ကျယ်သွားပြီး string method ကို တိုက်ရိုက် ခေါ်၍ မရတော့ပါ။

**မေးခွန်း 2။** `function f(value: string | null)` တွင် `if (value)` ဖြင့် စစ်လျှင် မည်သည့်တန်ဖိုးများ ကျန်ရစ်သနည်း။
- A. `null` သာ ဖယ်ပြီး `""` ကျန်သည်
- B. မည်သည့်တန်ဖိုးကိုမျှ မဖယ်ပါ
- C. `null` နှင့် `undefined` သာ ဖယ်သည်
- D. `null` နှင့် `""` နှစ်ခုလုံး ဖယ်ပြီး non-empty string သာ ကျန်သည်

**အဖြေ — D။** Truthiness narrowing သည် falsy တန်ဖိုးအားလုံးကို ဖယ်သည် — `null`သာမက string ဗလာ `""` ကိုပါ ဖယ်သည်။ String ဗလာကို တန်ဖိုးရှိသော input အဖြစ် ထားလိုလျှင် `value !== null` ကဲ့သို့ explicit comparison သုံးရမည်။

**မေးခွန်း 3။** `shape: { radius: number } | { side: number }` ကို `"radius" in shape` ဖြင့် စစ်သောအခါ true branch အတွင်း `shape` ၏ type သည် အဘယ်နည်း။
- A. `{ radius: number } | { side: number }` အတိုင်း
- B. `object`
- C. `{ radius: number }`
- D. `{ radius: number; side: number }`

**အဖြေ — C။** `in` operator သည် property ရှိမရှိ စစ်ပေးရုံသာမက ထို property ပါသော variant သို့ union ကို narrow လုပ်ပေးသည်။ False branch တွင်မူ `{ side: number }` ဖြစ်သွားသည်။ Discriminant field မရှိသော object union များအတွက် ဤနည်းသည် အဓိက နည်းလမ်း ဖြစ်သည်။

**မေးခွန်း 4။** `function isUser(value: unknown): value is User` တွင် `value is User` ၏ အခန်းကဏ္ဍသည် အဘယ်နည်း။
- A. Function မှ true ပြန်လျှင် ခေါ်ဆိုသူဘက်တွင် `value` ကို `User` အဖြစ် narrow လုပ်ပေးသော type predicate ဖြစ်သည်
- B. Runtime တွင် `User` class ၏ instance ဟုတ်မဟုတ် စစ်ပေးသည်
- C. `unknown` ကို `User` သို့ အလိုအလျောက် cast လုပ်ပေးသည်
- D. Return တန်ဖိုးကို boolean မဟုတ်ဘဲ `User` ဖြစ်စေသည်

**အဖြေ — A။** Type predicate သည် compile-time ကြေညာချက်သာ ဖြစ်ပြီး runtime တွင် မည်သည့်စစ်ဆေးမှုကိုမျှ အလိုအလျောက် မလုပ်ပါ။ Function body အတွင်း စစ်ဆေးမှုကို ကိုယ်တိုင် ရေးရပြီး မှန်ကန်ကြောင်း တာဝန်ယူရသည်။ `instanceof` ကဲ့သို့ class instance စစ်ခြင်းနှင့် မတူပါ — plain object များအတွက် သုံးသည်။

**မေးခွန်း 5။** `catch (error)` တွင် `error` သည် `unknown` ဖြစ်သည်။ `ValidationError` (custom class) နှင့်သာ သက်ဆိုင်သော `field` property ကို ဖတ်လိုလျှင် မည်သည့်နည်းသည် မှန်ကန်သနည်း။
- A. `error.field` ကို တိုက်ရိုက် ဖတ်သည်
- B. `(error as ValidationError).field` ဖြင့် cast လုပ်သည်
- C. `if (error instanceof ValidationError)` ဖြင့် စစ်ပြီးမှ branch အတွင်း `error.field` ကို ဖတ်သည်
- D. `typeof error === "ValidationError"` ဖြင့် စစ်သည်

**အဖြေ — C။** `instanceof` သည် class instance ကို narrow လုပ်ပေးသဖြင့် branch အတွင်း `field` ကို type-safe ဖြင့် ဖတ်နိုင်သည်။ Cast သည် စစ်ဆေးမှု မရှိဘဲ ယူဆခြင်းသာ ဖြစ်၍ အန္တရာယ်ရှိသည်။ `typeof` သည် class အမည်များကို မသိဘဲ `"object"` သာ ပြန်သည်။

**မေးခွန်း 6။** `function f(value: string | number | null)` တွင် `if (value === null) return "empty";` ပြီးနောက် `value` ၏ type သည် အဘယ်နည်း။
- A. `string | number | null` အတိုင်း
- B. `unknown`
- C. `string`
- D. `string | number`

**အဖြေ — D။** Early return guard ပြီးလျှင် null ဖြစ်နိုင်ခြေ ဖယ်ရှားခံရသဖြင့် ကျန် body တွင် `string | number` ဖြစ်သည်။ ဤသည် control-flow narrowing ဖြစ်ပြီး guard clause pattern ၏ အဓိက အကျိုးကျေးဇူး ဖြစ်သည်။ နောက်ထပ် `typeof` guard တစ်ခုဖြင့် string နှင့် number ကို ဆက်ခွဲနိုင်သည်။