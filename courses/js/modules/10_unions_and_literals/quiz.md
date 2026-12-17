# Module 10 — စစ်ဆေးမေးခွန်းများ

**မေးခွန်း 1။** `value: string | number` ပေါ်တွင် narrowing မလုပ်ဘဲ `value.toFixed(2)` ခေါ်လျှင် မည်သို့ ဖြစ်သနည်း။

- A. Compile error — `toFixed` သည် member အားလုံးတွင် မရှိပါ
- B. Run လျှင် string branch တွင် undefined ပြန်သည်
- C. အောင်မြင်သည် — union သည် operation အားလုံးကို ခွင့်ပြုသည်
- D. `any` အဖြစ် ပြောင်းသွားသည်

**အဖြေ — A။** Union ပေါ်တွင် member အားလုံး၌ ရှိသော operation ကိုသာ ခွင့်ပြုသည်။ `toFixed` သည် number တွင်သာ ရှိသဖြင့် `typeof value === "number"` ဖြင့် narrow လုပ်ပြီးမှ ခေါ်ရမည်။ Lab ၏ `exercise_1` သည် ဤပုံစံအတိုင်း ခွဲထားသည်။

**မေးခွန်း 2။** `type Status = "pending" | "success" | "error";` တွင် `"Pending"` (P အကြီး) ပေးလျှင် မည်သို့ ဖြစ်သနည်း။

- A. Run နိုင်သည် — case-insensitive ဖြစ်သည်
- B. Compile error — literal union သည် တန်ဖိုး အတိအကျကိုသာ လက်ခံသည်
- C. `"pending"` အဖြစ် အလိုအလျောက် ပြောင်းသည်
- D. Runtime တွင်သာ error တက်သည်

**အဖြေ — B။** String literal union သည် စာသား အတိအကျကို ကန့်သတ်သည်။ စာလုံးပေါင်း လွဲမှုကို run မလုပ်မီ compile ချိန်တွင် ဖမ်းမိခြင်းသည် plain string ထက်သာသော အဓိက အားသာချက် ဖြစ်သည်။

**မေးခွန်း 3။** `exercise_3(null)` ၏ ရလဒ်မှာ အဘယ်နည်း။

- A. `{ ok: true, data: [] }`
- B. `null`
- C. `{ ok: false, error: "no rows" }`
- D. Throw လုပ်သည်

**အဖြေ — C။** Rows မရှိလျှင် error variant ပြန်သည် — `{ ok: false, error: "no rows" }`။ ဤ result union ကြောင့် caller သည် အောင်မြင်မှုနှင့် အမှားကို type အဆင့်တွင် ခွဲခြား သိနိုင်သည်။ `exercise_3([])` မှာမူ array ရှိသဖြင့် ok variant ဖြစ်သည်။

**မေးခွန်း 4။** `LoadResult` union တွင် `result.ok` ကို စစ်ပြီးမှ `result.data` ကို ဖတ်ရသည်။ `ok` ကဲ့သို့သော property ကို မည်သို့ ခေါ်သနည်း။

- A. Discriminant — variant တိုင်းတွင် တန်ဖိုး မတူညီသော literal property ဖြစ်သောကြောင့်
- B. Optional property
- C. Index signature
- D. Type guard function

**အဖြေ — A။** Discriminant သည် variant ခွဲခြားရန် သတ်မှတ်ထားသော literal field ဖြစ်သည်။ `ok: true` နှင့် `ok: false` တို့သည် branch တစ်ခုစီကို ညွှန်ပြသဖြင့် စစ်ဆေးပြီးလျှင် ထို variant ၏ field ကိုသာ ဘေးကင်းစွာ ဖတ်နိုင်သည်။ ဤပုံစံသည် module 13 ၏ discriminated union အခြေခံ ဖြစ်သည်။

**မေးခွန်း 5။** `exercise_5` ၏ switch တွင် `default: return assertNever(level);` ထည့်ထားသည်။ Union တွင် `"trace"` member အသစ် ထပ်ထည့်ပြီး case မရေးလျှင် မည်သို့ ဖြစ်သနည်း။

- A. Runtime တွင်သာ သိရသည်
- B. Default branch က အလိုအလျောက် ကိုင်တွယ်ပေးသည်
- C. Compile error — `level` သည် `"trace"` ကျန်နေသဖြင့် `never` parameter ကို ပေး၍ မရပါ
- D. Union သည် အလိုအလျောက် ပြန်ကျဉ်းသွားသည်

**အဖြေ — C။** Case အားလုံး ဖုံးအုပ်ပြီးလျှင် default branch တွင် type သည် `never` ဖြစ်သည်။ Member အသစ် ကျန်နေလျှင် `never` မဟုတ်တော့သဖြင့် `assertNever` ခေါ်မှုသည် compile error ဖြစ်လာသည် — exhaustiveness စစ်ဆေးမှု၏ ရည်ရွယ်ချက် ဖြစ်သည်။

**မေးခွန်း 6။** `exercise_6(["a", 1, "b", 2, 3])` ၏ ရလဒ်မှာ အဘယ်နည်း။

- A. `"strings=3 numbers=2"`
- B. `"strings=5 numbers=0"`
- C. Error — array တွင် type ရော၍ မရပါ
- D. `"strings=2 numbers=3"`

**အဖြေ — D။** `Array<string | number>` တွင် element တစ်ခုချင်းကို `typeof` ဖြင့် ခွဲရသည်။ String နှစ်ခု (`"a"`, `"b"`) နှင့် number သုံးခု (`1`, `2`, `3`) ဖြစ်သဖြင့် `"strings=2 numbers=3"` ထွက်သည်။ Union array သည် element အားလုံး type တူရမည်ဟူသော array စည်းမျဉ်းကို ချိုးဖောက်ခြင်း မဟုတ်ဘဲ element type ကိုယ်၌ union ဖြစ်ခြင်း ဖြစ်သည်။