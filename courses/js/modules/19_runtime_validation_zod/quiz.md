# Module 19 — စစ်ဆေးမေးခွန်းများ

**မေးခွန်း 1။** `const user = JSON.parse(body) as User` ဟု ရေးခြင်းသည် runtime တွင် မည်သည့် စစ်ဆေးမှု လုပ်သနည်း။

- A. Field အားလုံး၏ type ကို စစ်သည်
- B. မည်သည့် စစ်ဆေးမှုမျှ မလုပ်ပါ — compile ချိန် ကြေညာချက်သာ ဖြစ်သည်
- C. `id` field ကိုသာ စစ်သည်
- D. JSON syntax ကို စစ်ပြီး type ကိုပါ စစ်သည်

**အဖြေ — B။** `as` cast သည် compiler အား type ယုံကြည်ရန် ပြောခြင်းသာ ဖြစ်သည်။ Type erasure ကြောင့် runtime တွင် type မကျန်ပါ — `JSON.parse` သည် syntax ကိုသာ စစ်ပြီး shape ကို မစစ်ပါ။ ထို့ကြောင့် zod ကဲ့သို့ runtime validator လိုအပ်သည်။

**မေးခွန်း 2။** `UserSchema.safeParse({ id: "1", name: "Ada", role: "admin" })` ၏ ပထမ issue မှာ အဘယ်နည်း (`id: z.number().int().positive()`)။

- A. `name` — string ဖြစ်နေသည်
- B. `id` — string `"1"` သည် number မဟုတ်သဖြင့် `invalid_type`
- C. `role` — enum မကိုက်ပါ
- D. အောင်မြင်သည် — zod က coerce လုပ်သည်

**အဖြေ — B။** သာမန် `z.number()` သည် string ကို number အဖြစ် မပြောင်းပါ — `z.coerce.number()` ရေးမှသာ ပြောင်းသည်။ ထို့ကြောင့် `"1"` သည် `invalid_type` issue ဖြစ်ပြီး `issue.path` သည် `["id"]` ဖြစ်သည်။

**မေးခွန်း 3။** `parse` နှင့် `safeParse` ၏ ကွာခြားချက်မှာ အဘယ်နည်း။

- A. `parse` က ပိုမြန်သည်
- B. `parse` သည် မအောင်လျှင် throw လုပ်ပြီး `safeParse` သည် success/error result object ပြန်သည်
- C. `safeParse` သည် type မထုတ်ပေးပါ
- D. နှစ်ခုလုံး အတူတူပင် ဖြစ်သည်

**အဖြေ — B။** API boundary တွင် မအောင်မြင်သော input သည် မျှော်လင့်ထားသော ဖြစ်ရပ် ဖြစ်သဖြင့် throw မလုပ်ဘဲ result branch ခွဲသည့် `safeParse` က သင့်တော်သည်။ Result ၏ `success` field သည် discriminant ဖြစ်ပြီး `data` သို့မဟုတ် `error` ကို narrow လုပ်ပေးသည်။

**မေးခွန်း 4။** `z.object({ profile: z.object({ name: z.string().min(1) }).optional() })` တွင် `{ profile: { name: "" } }` ပေးလျှင် မည်သို့ ဖြစ်သနည်း။

- A. အောင်မြင်သည် — optional ဖြစ်သောကြောင့်
- B. မအောင်ပါ — optional သည် မရှိခြင်းကိုသာ ခွင့်ပြုပြီး ရှိလာလျှင် `min(1)` စည်းမျဉ်း အကျုံးဝင်သည်
- C. `name` ကို အလိုအလျောက် ဖြတ်ထုတ်သည်
- D. `profile` တစ်ခုလုံး optional ဖြစ်သွားသည်

**အဖြေ — B။** Optional ဆိုသည်မှာ field မပါလျှင် လက်ခံခြင်း ဖြစ်သည်။ ပါလာလျှင် အတွင်း schema အတိုင်း စစ်ရမည် — string အလွတ်သည် `min(1)` ကို ချိုးဖောက်သည်။ `{}` ပေးလျှင်မူ profile မရှိသဖြင့် အောင်မြင်ပြီး fallback `"anonymous"` သုံးနိုင်သည်။

**မေးခွန်း 5။** `QuerySchema` တွင် `page: z.coerce.number().int().min(1).default(1)` ရှိလျှင် `safeParse({ page: "2", q: "  ada  " })` ၏ output မှာ အဘယ်နည်း (`q` သည် `z.string().trim().default("")`)။

- A. `{ page: "2", q: "  ada  " }`
- B. `{ page: 2, q: "ada" }`
- C. `{ page: 1, q: "ada" }`
- D. မအောင်ပါ — page သည် string ဖြစ်နေသည်

**အဖြေ — B။** `coerce` က `"2"` ကို number `2` အဖြစ် ပြောင်းပြီး `trim` က whitespace ဖယ်သည်။ Default သည် field မရှိမှသာ အလုပ်လုပ်သဖြင့် page 2 ကျန်နေမည်။ `"0"` ပေးလျှင်မူ `min(1)` ချိုးဖောက်သဖြင့် မအောင်ပါ။

**မေးခွန်း 6။** `z.strictObject` နှင့် သာမန် `z.object` ၏ ကွာခြားချက်မှာ အဘယ်နည်း။

- A. `strictObject` က ပိုမြန်သည်
- B. Schema တွင် မကြေညာထားသော key ပါလာလျှင် `strictObject` က ငြင်းပယ်ပြီး `z.object` က ဖြတ်ထုတ်ရုံသာ ဖြစ်သည်
- C. `z.object` က key အားလုံး မဖြစ်မနေ လိုအပ်သည်
- D. ကွာခြားချက် မရှိပါ

**အဖြေ — B။** `{ sku: "ABC-1", qty: 2, extra: true }` ပေးလျှင် `strictObject` သည် `unrecognized_keys` issue ပြန်သည်။ API boundary တွင် မမျှော်လင့်သော field များ ဝင်လာခြင်းကို သိလိုလျှင် strictObject သုံးခြင်းက ပိုစိတ်ချရသည်။
