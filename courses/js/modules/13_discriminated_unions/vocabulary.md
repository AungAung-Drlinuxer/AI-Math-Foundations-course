# Module 13 — Vocabulary

| **Term** | မြန်မာ ရှင်းလင်းချက် | တွေ့ရသည့်နေရာ |
|---|---|---|
| **discriminated union** | Variant တိုင်းတွင် တူညီသော အမည်ရှိ literal field တစ်ခုပါသည့် union type။ ထို field ကို စစ်ခြင်းဖြင့် variant တစ်ခုလုံး ခွဲခြားနိုင်သည်။ | explanation.md အပိုဒ် ၂၊ lab.ts |
| **discriminant (tag)** | Variant ခွဲခြားပေးသော literal field — `status`, `type`, `kind`, `ok` ကဲ့သို့။ တန်ဖိုးသည် string သို့မဟုတ် boolean literal ဖြစ်ရမည်။ | explanation.md အပိုဒ် ၂၊ exercise_1 |
| **variant** | Discriminated union အတွင်းရှိ object shape တစ်ခု။ Discriminant တန်ဖိုး တစ်ခုနှင့် တစ်ခုတည်း သက်ဆိုင်သည်။ | explanation.md အပိုဒ် ၂၊ AsyncState |
| **invalid state** | Optional field များဖြင့် ရေးသောအခါ ဖြစ်နိုင်ခြေ မရှိသင့်သော ပေါင်းစပ်မှုများ (ဥပမာ — loading ဖြစ်လျက် data ပါခြင်း)။ Discriminated union က ဖယ်ရှားပေးသည်။ | explanation.md အပိုဒ် ၁ |
| **exhaustiveness check** | Switch ၏ default branch တွင် ကျန်တန်ဖိုးကို `never` parameter သို့ ပေးခြင်းဖြင့် variant အားလုံး ကိုင်တွယ်ပြီးကြောင်း compile-time တွင် သေချာစေခြင်း။ | explanation.md အပိုဒ် ၃၊ assertNever |
| **`assertNever`** | `function assertNever(value: never): never` — မရောက်သင့်သော branch သို့ ရောက်လျှင် throw လုပ်သော helper။ Variant အသစ် ထပ်ထည့်ပါက compile error ဖြင့် သတိပေးသည်။ | explanation.md အပိုဒ် ၃၊ exercise_2 |
| **Result type** | `{ ok: true; data: T } | { ok: false; error: string }` — အောင်မြင်ခြင်းနှင့် မအောင်မြင်ခြင်းကို throw မလုပ်ဘဲ type ဖြင့် ဖော်ပြသော pattern။ | explanation.md အပိုဒ် ၄၊ exercise_5 |
| **reducer** | State နှင့် action ကို လက်ခံပြီး state အသစ် ပြန်သော function။ Action union ၏ discriminant ကို switch ဖြင့် ခွဲကာ ကိုင်တွယ်သည်။ | explanation.md အပိုဒ် ၄၊ exercise_2 |
| **handler dispatch** | Discriminant တန်ဖိုးအလိုက် သက်ဆိုင်ရာ handler သို့ ပို့ဆောင်ခြင်း။ Switch သို့မဟုတ် `Record` ဇယားဖြင့် ရေးနိုင်သည်။ | explanation.md အပိုဒ် ၄၊ exercise_3 |
| **literal type** | `"success"`, `true` ကဲ့သို့ တန်ဖိုး တစ်ခုတည်းသာ လက်ခံသော type။ Discriminant ၏ အခြေခံ ဖြစ်သည်။ | explanation.md အပိုဒ် ၂၊ module 10 |
| **loose object** | Discriminant မရှိဘဲ optional field များသာ ပါသော ပုံစံဟောင်း object။ တိကျသော variant သို့ ပြောင်းလဲ စစ်ဆေးရသည်။ | explanation.md အပိုဒ် ၅၊ exercise_6 |
| **JSON-RPC message** | `method` ပါသော request၊ `result` သို့မဟုတ် `error` ပါသော response၊ `id` မပါသော notification ဟူ၍ variant ခွဲထားသော protocol message။ Discriminated union ၏ လက်တွေ့ ဥပမာ ဖြစ်သည်။ | AI Connection အပိုဒ်၊ MCP SDK |