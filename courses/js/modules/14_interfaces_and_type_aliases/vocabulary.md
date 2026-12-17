# Module 14 — Vocabulary

| **Term** | မြန်မာ ရှင်းလင်းချက် | တွေ့ရသည့်နေရာ |
|---|---|---|
| **interface** | Object ၏ shape ကို အမည်ပေးသော ကြေညာချက်။ Field များ၊ method များနှင့် extends ဆက်နွယ်မှုကို ဖော်ပြနိုင်ပြီး declaration merging ရှိသည်။ | explanation.md အပိုဒ် ၂၊ Product |
| **type alias** | `type Name = ...` ဖြင့် မည်သည့် type expression ကိုမဆို အမည်ပေးခြင်း။ Union, intersection, function type, tuple များ ဖော်ပြနိုင်သည်။ | explanation.md အပိုဒ် ၃၊ ProductWithTimestamps |
| **extends (interface)** | Interface တစ်ခုက အခြား interface များ၏ field များကို ဆက်ခံခြင်း။ `interface A extends B, C` — များစွာ ဆက်ခံနိုင်သည်။ | explanation.md အပိုဒ် ၂၊ AuditedProduct |
| **intersection (`&`)** | Type နှစ်ခု၏ field အားလုံး ပေါင်းစပ်ထားသော type။ `Product & Timestamps` သည် field နှစ်ခုလုံး၏ shape ကို တောင်းဆိုသည်။ | explanation.md အပိုဒ် ၃၊ exercise_2 |
| **declaration merging** | Interface အမည်တူ ကြေညာချက်များကို compiler က အလိုအလျောက် ပေါင်းစည်းခြင်း။ Type alias တွင် ဤလုပ်ဆောင်ချက် မရှိပါ။ | explanation.md အပိုဒ် ၄ |
| **`implements`** | Class တစ်ခုက interface ၏ shape ကို ဖြည့်စွမ်းမည်ဟု အာမခံခြင်း။ Method သို့မဟုတ် field ကျန်လျှင် compile error ဖြစ်သည်။ | explanation.md အပိုဒ် ၆၊ exercise_6 |
| **`Record<K, V>`** | Key အမျိုးအစား `K`၊ တန်ဖိုး အမျိုးအစား `V` ရှိသော object type။ Literal union key ဆိုလျှင် key အားလုံး ဖုံးလွှမ်းကြောင်း compile-time တွင် စစ်သည်။ | explanation.md အပိုဒ် ၅၊ exercise_5 |
| **index signature** | `[key: string]: number` — မည်သည့် string key မဆို လက်ခံသော object shape။ မရှိသော key ဖတ်လျှင် runtime တွင် `undefined` ရနိုင်၍ `in` ဖြင့် စစ်သင့်သည်။ | explanation.md အပိုဒ် ၅၊ exercise_3 |
| **function type alias** | `type Comparator = (a: number, b: number) => number` — function signature ကို အမည်ပေးခြင်း။ Parameter အဖြစ် လက်ခံရာတွင် သုံးသည်။ | explanation.md အပိုဒ် ၃၊ exercise_4 |
| **mapped type** | ရှိပြီးသား type ၏ key များကို လှည့်ပတ်ပြီး type အသစ် တည်ဆောက်ခြင်း။ `Partial<T>`, `Readonly<T>` တို့သည် built-in ဥပမာများ ဖြစ်သည်။ | explanation.md အပိုဒ် ၃ |
| **structural typing** | Type ကိုက်ညီမှုသည် အမည်ပေါ်တွင် မမူတည်ဘဲ shape ပေါ်တွင် မူတည်ခြင်း။ Field များ ကိုက်ညီလျှင် interface အမည် မတူသော်လည်း assign လုပ်နိုင်သည်။ | explanation.md အပိုဒ် ၂၊ ၆ |
| **excess property check** | Object literal ကို type သို့ assign လုပ်ရာတွင် ထို type မရှိသော field ပါလျှင် error ပေးခြင်း။ Variable မှတစ်ဆင့် ပေးလျှင် ဤစစ်ဆေးမှု မရှိပါ။ | explanation.md အပိုဒ် ၇၊ module 13 |