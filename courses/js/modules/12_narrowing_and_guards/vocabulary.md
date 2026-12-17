# Module 12 — Vocabulary

| **Term** | မြန်မာ ရှင်းလင်းချက် | တွေ့ရသည့်နေရာ |
|---|---|---|
| **narrowing** | Union type တစ်ခုကို စစ်ဆေးမှုတစ်ခု၏ branch အတွင်း ပိုကျဉ်းသော type အဖြစ် ပြောင်းလဲ သတ်မှတ်ခြင်း။ Type checker ၏ control-flow analysis က လုပ်ဆောင်သည်။ | explanation.md အပိုဒ် ၂၊ lab.ts |
| **type guard** | Narrowing ဖြစ်ပေါ်စေသော စစ်ဆေးမှု expression။ `typeof`, `in`, `instanceof`, truthiness နှင့် custom predicate များ ပါဝင်သည်။ | explanation.md အပိုဒ် ၃–၇ |
| **`typeof` narrowing** | Primitive တန်ဖိုးများကို `"string"`, `"number"`, `"boolean"` စသည်ဖြင့် ခွဲခြားခြင်း။ `typeof null` သည် `"object"` ဖြစ်သဖြင့် null ကို သီးခြား စစ်ရမည်။ | explanation.md အပိုဒ် ၃၊ exercise_1 |
| **truthiness narrowing** | `if (value)` ဖြင့် falsy တန်ဖိုးများ (`""`, `0`, `false`, `null`, `undefined`, `NaN`) ကို ဖယ်ခြင်း။ တန်ဖိုးရှိသော `0` နှင့် `""` ကိုပါ ဖယ်မိနိုင်၍ သတိထားရမည်။ | explanation.md အပိုဒ် ၄၊ exercise_2 |
| **`in` operator** | `"radius" in shape` — object တစ်ခုတွင် property ရှိမရှိ စစ်ပြီး object union ကို ခွဲခြားခြင်း။ Discriminant မရှိသော union များအတွက် အသုံးဝင်သည်။ | explanation.md အပိုဒ် ၅၊ exercise_3 |
| **`instanceof`** | Class instance ဟုတ်မဟုတ် prototype chain ဖြင့် စစ်ခြင်း။ `Error` နှင့် custom error class များကို ခွဲရာတွင် သုံးသည်။ | explanation.md အပိုဒ် ၆၊ exercise_5 |
| **type predicate (`value is T`)** | Custom function ၏ return type အဖြစ် ရေးသော ကြေညာချက်။ Function မှ true ပြန်လျှင် ခေါ်ဆိုသူဘက်တွင် argument ကို `T` အဖြစ် narrow လုပ်ပေးသည်။ | explanation.md အပိုဒ် ၇၊ exercise_4 |
| **`unknown`** | မည်သည့်တန်ဖိုးမဆို လက်ခံသော်လည်း စစ်ဆေးမှု မပြုမီ မည်သည့် operation မျှ ခွင့်မပြုသော type။ ပြင်ပမှ ဝင်လာသော data အတွက် `any` ထက် ဘေးကင်းသည်။ | explanation.md အပိုဒ် ၇၊ JSON-RPC result |
| **discriminant** | Variant တိုင်းတွင် တူညီသော အမည်ဖြင့် ပါပြီး တန်ဖိုးမှာ literal ဖြစ်သည့် field။ ၎င်းကို စစ်ခြင်းဖြင့် variant တစ်ခုလုံး narrow ဖြစ်သည်။ | explanation.md အပိုဒ် ၂၊ module 13 |
| **control-flow analysis** | Assignment၊ return၊ throw နှင့် branch များအလိုက် variable ၏ type ကို လိုက်လံ တွက်ချက်သော type checker ၏ လုပ်ငန်းစဉ်။ | explanation.md အပိုဒ် ၈၊ exercise_6 |
| **exhaustiveness check** | Union ၏ variant အားလုံး ကိုင်တွယ်ပြီးကြောင်း `never` ဖြင့် သေချာစေခြင်း။ Variant အသစ် ထပ်ထည့်လျှင် compile error ဖြင့် သတိပေးသည်။ | explanation.md အပိုဒ် ၉၊ module 13 |
| **early return guard** | Function အစတွင် မမှန်သော input ကို စစ်ပြီး ချက်ချင်း ပြန်ထွက်ခြင်း။ ကျန် body သည် narrow ဖြစ်ပြီးသား type ဖြင့် ဆက်ရေးနိုင်သည်။ | explanation.md အပိုဒ် ၈၊ lab.ts |