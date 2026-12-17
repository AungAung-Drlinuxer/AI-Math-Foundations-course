# Module 10 — ဝေါဟာရ

| **Term** | မြန်မာ ရှင်းလင်းချက် | တွေ့ရသည့်နေရာ |
|---|---|---|
| **Union type** | `A \| B` ပုံစံ — တန်ဖိုးသည် member တစ်ခုခု ဖြစ်နိုင်သည်။ Member အားလုံးတွင် ရှိသော operation ကိုသာ ခွင့်ပြုသည်။ | 10.2 — union အခြေခံ |
| **Narrowing** | `typeof`, `===`, discriminant စစ်ဆေးမှုဖြင့် union ကို member တစ်ခုအဖြစ် ကျဉ်းစေခြင်း။ | 10.2 — Figure 1 |
| **Literal type** | တန်ဖိုးတစ်ခုတည်းကို type အဖြစ် သတ်မှတ်ခြင်း — `"pending"`, `42`, `true`။ | 10.3 — literal union |
| **String literal union** | `"pending" \| "success" \| "error"` ကဲ့သို့ ခွင့်ပြုထားသော စာသားအစု။ စာလုံးပေါင်း လွဲမှုကို compile ချိန်တွင် ဖမ်းသည်။ | 10.3 — Status |
| **Result union** | အောင်မြင်မှုနှင့် အမှား variant နှစ်ခု ပါသော union — `{ ok: true; data: ... } \| { ok: false; error: ... }`။ | 10.4 — LoadResult |
| **Discriminant** | Variant တိုင်းတွင် တန်ဖိုး မတူညီဘဲ ပါဝင်သော literal property (ဥပမာ `ok`)။ ၎င်းကို စစ်ပြီး branch ခွဲသည်။ | 10.4 — result.ok စစ်ဆေးပုံ |
| **Discriminated union** | Discriminant ပါသော object union။ Module 13 တွင် အပြည့်အဝ လေ့လာမည်။ | 10.4 — result union အခြေခံ |
| **Exhaustiveness** | Union ၏ member အားလုံးကို ကိုင်တွယ်ပြီးကြောင်း စစ်ဆေးခြင်း။ `switch` တွင် case အားလုံး ပါဝင်ရမည်။ | 10.5 — never စစ်ဆေးပုံ |
| **`assertNever`** | `never` type လက်ခံသော helper။ Member အသစ် ကျန်နေလျှင် compile error ဖြစ်စေပြီး runtime တွင်လည်း throw လုပ်သည်။ | lab.ts — exercise_5 |
| **Union array** | `Array<string \| number>` — element တစ်ခုချင်းသည် union ဖြစ်သည်။ `typeof` ဖြင့် ခွဲ၍ ကိုင်တွယ်ရသည်။ | 10.6 — exercise_6 |
| **`typeof` guard** | Primitive union ကို ခွဲရန် `typeof value === "string"` စစ်ဆေးမှု။ Branch အတွင်း type ကျဉ်းသွားသည်။ | 10.2 — Figure 1 |
| **`as const` union derivation** | `as const` array မှ `(typeof ARR)[number]` ဖြင့် literal union ဆင်းသက်ခြင်း။ | 10.3 — ROLES ဥပမာ |
| **`enum` ရှောင်ခြင်း** | Union သည် runtime object မဖန်တီးသဖြင့် bundle ပိုသေးပြီး JSON စာသားနှင့် တိုက်ရိုက် ကိုက်ညီသည်။ | 10.8 — မေးခွန်း ၅ အဖြေ |
| **Default branch** | `switch` ၏ နောက်ဆုံး လမ်းကြောင်း။ Exhaustive ဖြစ်လျှင် မလိုအပ်ဘဲ `assertNever` ဖြင့် အကာအကွယ် ယူနိုင်သည်။ | 10.5 — default + never |