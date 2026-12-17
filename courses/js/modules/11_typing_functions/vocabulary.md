# Module 11 — Vocabulary

| **Term** | မြန်မာ ရှင်းလင်းချက် | တွေ့ရသည့်နေရာ |
|---|---|---|
| **function signature** | Parameter များ၏ type နှင့် return type ကို ကြေငြာထားသော စာချုပ်။ Function body ကို မဖတ်ဘဲ ခေါ်ဆိုသူအား မည်သည့် input လက်ခံပြီး မည်သည့် output ပြန်မည်ကို အာမခံသည်။ | explanation.md အပိုဒ် ၂၊ lab.ts |
| **parameter type annotation** | Parameter အမည်နောက်တွင် `: type` ဖြင့် ရေးသော ကြေညာချက်။ Body အတွင်း ထို parameter ၏ အသုံးပြုခွင့်ကို သတ်မှတ်ပေးသည်။ | explanation.md အပိုဒ် ၂၊ exercise_1 |
| **return type annotation** | Parameter စာရင်းအပြီးတွင် `: type` ဖြင့် ရေးသော ကြေညာချက်။ Body ၏ ပြန်တန်ဖိုးများနှင့် မကိုက်ညီလျှင် compile error ဖြစ်သည်။ | explanation.md အပိုဒ် ၂၊ exercise_3 |
| **optional parameter (`?`)** | `name?: string` ကဲ့သို့ ပေးလျှင် `string | undefined` ဖြစ်သည်။ Argument မထည့်ဘဲ ခေါ်နိုင်ပြီး body အတွင်း `undefined` ဖြစ်နိုင်ခြေကို ထည့်တွက်ရမည်။ | explanation.md အပိုဒ် ၃၊ exercise_4 |
| **default parameter** | `role: string = "guest"` — argument မပါလျှင် သို့မဟုတ် `undefined` ပေးလျှင် default တန်ဖိုးကို သုံးသည်။ Optional နှင့် မတူဘဲ body အတွင်း `undefined` မဖြစ်တော့ပါ။ | explanation.md အပိုဒ် ၃၊ exercise_1 |
| **rest parameter (`...args`)** | ပိုနေသော argument များကို typed array အဖြစ် စုပေးသည့် parameter။ နောက်ဆုံး parameter ဖြစ်ရမည်။ | explanation.md အပိုဒ် ၃၊ exercise_2 |
| **`void`** | Function သည် အသုံးဝင်သော တန်ဖိုး မပြန်ကြောင်း ဖော်ပြသည့် return type။ Callback ၏ return တန်ဖိုးကို လျစ်လျူရှုခွင့် ပေးသည်။ | explanation.md အပိုဒ် ၄၊ ၇ |
| **`never`** | မည်သည့်တန်ဖိုးနှင့်မျှ မကိုက်ညီသော type။ Throw လုပ်သော သို့မဟုတ် အဆုံးမရှိ loop သော function ၏ return type ဖြစ်သည်။ Exhaustiveness check တွင်လည်း သုံးသည်။ | explanation.md အပိုဒ် ၄၊ module 13 |
| **callback** | အခြား function တစ်ခုထံ parameter အဖြစ် ပေးအပ်သော function။ Function type expression ဖြင့် ၎င်း၏ signature ကို သတ်မှတ်သည်။ | explanation.md အပိုဒ် ၅၊ exercise_5 |
| **function type expression** | `(a: number, b: number) => number` ကဲ့သို့ function ၏ shape ကို type အဖြစ် ရေးခြင်း။ Type alias သို့မဟုတ် inline နှစ်မျိုးလုံး သုံးနိုင်သည်။ | explanation.md အပိုဒ် ၅၊ module 14 |
| **overload signature** | Implementation တစ်ခုတည်းအတွက် input အလိုက် ကွဲပြားသော ခေါ်ဆိုနိုင်မှု ပုံစံများကို ကြေငြာခြင်း။ ခေါ်ဆိုသူသည် overload များကိုသာ မြင်ရသည်။ | explanation.md အပိုဒ် ၆၊ exercise_6 |
| **implementation signature** | Overload အားလုံးနှင့် ကိုက်ညီအောင် ရေးရသော ကိုယ်ထည် signature။ ပြင်ပမှ တိုက်ရိုက် ခေါ်၍ မရပါ။ | explanation.md အပိုဒ် ၆ |
| **higher-order function** | Function ကို parameter အဖြစ် လက်ခံသော သို့မဟုတ် function ပြန်သော function။ `map`, `filter` တို့သည် ဥပမာများ ဖြစ်သည်။ | explanation.md အပိုဒ် ၇ |
| **contextual typing** | Callback ၏ parameter type များကို လက်ခံမည့် function ၏ signature မှ အလိုအလျောက် သိရှိခြင်း။ Callback ရေးရာတွင် annotation ထပ်ရေးစရာ မလိုပါ။ | explanation.md အပိုဒ် ၅၊ ၇ |