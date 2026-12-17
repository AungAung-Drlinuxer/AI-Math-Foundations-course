# Module 15 — Vocabulary

| **Term** | မြန်မာ ရှင်းလင်းချက် | တွေ့ရသည့်နေရာ |
|---|---|---|
| **generic** | Type parameter ဖြင့် input နှင့် output ၏ type ဆက်နွယ်မှုကို ထိန်းသိမ်းသော function သို့မဟုတ် interface။ Type အလိုက် ထပ်ရေးစရာ မလိုတော့ပါ။ | explanation.md အပိုဒ် ၂၊ exercise_1 |
| **type parameter (`T`)** | Generic ၏ placeholder type။ ခေါ်ဆိုသည့်အခါ argument မှ infer လုပ်သည် သို့မဟုတ် `<string>` ကဲ့သို့ ကိုယ်တိုင် ပေးသည်။ | explanation.md အပိုဒ် ၂၊ lab.ts |
| **type argument** | Generic ကို ခေါ်ရာတွင် `<...>` အတွင်း ပေးသော တိကျသည့် type။ Array ဗလာကဲ့သို့ infer မလုပ်နိုင်သော အခြေအနေတွင် လိုအပ်သည်။ | explanation.md အပိုဒ် ၂၊ exercise_1 |
| **type inference** | Argument ၏ type မှ type parameter ကို compiler က အလိုအလျောက် ဆုံးဖြတ်ခြင်း။ ပုံမှန်အားဖြင့် type argument ကိုယ်တိုင် ပေးစရာ မလိုပါ။ | explanation.md အပိုဒ် ၂၊ exercise_2 |
| **generic interface** | `interface ApiResponse<T> { data: T }` — envelope သည် တူညီပြီး payload type သည် ကွဲပြားနိုင်သော interface။ | explanation.md အပိုဒ် ၃၊ ApiResponse |
| **default type parameter** | `interface Box<T = string>` — type argument မပေးလျှင် default ကို သုံးသည်။ `Box` သည် `Box<string>` ဖြစ်သည်။ | explanation.md အပိုဒ် ၃၊ exercise_6 |
| **constraint (`T extends ...`)** | Type parameter လက်ခံနိုင်သော type ကို ကန့်သတ်ခြင်း။ `T extends { length: number }` ဆိုလျှင် body အတွင်း `length` ကို ဖတ်နိုင်သည်။ | explanation.md အပိုဒ် ၄၊ exercise_5 |
| **`keyof T`** | Type `T` ၏ key အမည်များကို union အဖြစ် ထုတ်ပေးသော operator။ `keyof Product` သည် `"id" | "name" | "price"` ဖြစ်သည်။ | explanation.md အပိုဒ် ၄၊ exercise_4 |
| **indexed access (`T[K]`)** | `T` type ၏ `K` key သက်ဆိုင်ရာ value type ကို ထုတ်ယူခြင်း။ `"price"` အတွက် `number` ရသည်။ | explanation.md အပိုဒ် ၄၊ exercise_4 |
| **multiple type parameters** | `pair<A, B>(first: A, second: B): [A, B]` — type parameter တစ်ခုထက်ပို သုံးခြင်း။ တစ်ခုချင်းစီ သီးခြား infer ဖြစ်သည်။ | explanation.md အပိုဒ် ၅၊ exercise_2 |
| **`z.infer<typeof schema>`** | Zod schema မှ TypeScript type ကို အလိုအလျောက် ထုတ်ယူခြင်း။ Validation schema နှင့် static type ကို တစ်သားတည်း ဖြစ်စေသည်။ | AI Connection အပိုဒ်၊ MCP SDK |
| **type erasure** | Generic အပါအဝင် type အားလုံးသည် compile ပြီးလျှင် ဖယ်ရှားခံရပြီး runtime တွင် မကျန်ခြင်း။ `T` ကို runtime တွင် တိုက်ရိုက် ဖတ်၍ မရပါ။ | explanation.md အပိုဒ် ၆ |