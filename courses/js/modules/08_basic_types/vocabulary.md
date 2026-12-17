# Module 08 — ဝေါဟာရ

| **Term** | မြန်မာ ရှင်းလင်းချက် | တွေ့ရသည့်နေရာ |
|---|---|---|
| **Primitive type** | `string`, `number`, `boolean`, `null`, `undefined`, `symbol`, `bigint` ကဲ့သို့သော အခြေခံ type များ။ တန်ဖိုးတစ်ခုတည်းကို ကိုယ်စားပြုသည်။ | 08.2 — primitive ဇယား |
| **Annotation** | `: type` ပုံစံဖြင့် type ကို explicit ကြေညာခြင်း။ Variable, parameter, return နေရာများတွင် သုံးသည်။ | 08.1–08.2 — annotation ဥပမာ |
| **`void`** | Function သည် တန်ဖိုး မပြန်ကြောင်း ဖော်ပြသော return type။ Callback များတွင် အသုံးများသည်။ | 08.3 — void နှင့် never |
| **`never`** | မည်သည့်တန်ဖိုးမျှ မရှိသော type။ Throw လုပ်သော သို့မဟုတ် အဆုံးမရှိ loop function ၏ return type ဖြစ်သည်။ | 08.3 — never ဥပမာ |
| **Array type** | `number[]` သို့မဟုတ် `Array<number>` ပုံစံ။ Element အားလုံး type တူညီရမည်။ | 08.4 — array |
| **Tuple** | အရှည်နှင့် နေရာအလိုက် type ပုံသေ သတ်မှတ်ထားသော array — ဥပမာ `[string, number]`။ | 08.4 — tuple ဇယား |
| **`readonly` array** | `readonly string[]` — element များကို ပြင်၍ မရသော array type။ Push/splice ကဲ့သို့ mutation ကို compile ချိန်တွင် တားသည်။ | 08.4 — readonlyLessons |
| **Object type** | `{ name: string; joined?: string }` ကဲ့သို့ property များ၏ type ကို ဖော်ပြသော shape။ | 08.5 — object shape |
| **Optional property** | `?` ပါသော property။ မပါဝင်လျှင် `undefined` ဖြစ်နိုင်သဖြင့် `??` သို့မဟုတ် စစ်ဆေးမှုဖြင့် ကိုင်တွယ်ရသည်။ | lab.ts — exercise_5 qty |
| **Structural typing** | Type compatibility ကို အမည်ဖြင့် မဟုတ်ဘဲ shape ဖြင့် ဆုံးဖြတ်ခြင်း။ Property ကိုက်ညီလျှင် assign လုပ်နိုင်သည်။ | 08.5 — structural typing |
| **Excess property checking** | Object literal ကို တိုက်ရိုက် ပေးသောအခါ type တွင် မပါသော property ကို ဖမ်းခြင်း (TS2353)။ Variable မှတစ်ဆင့် ပေးလျှင် မစစ်ပါ။ | 08.5 — naem typo ဥပမာ |
| **`any`** | စစ်ဆေးမှု အားလုံးကို ပိတ်သော type။ မည်သည့် operation ကိုမဆို ခွင့်ပြုသဖြင့် ရှောင်ရမည်။ | 08.6 — any နှင့် unknown |
| **`unknown`** | အားလုံးကို လက်ခံသော်လည်း narrowing မလုပ်မီ အသုံးပြု၍ မရသော type။ ပြင်ပ input အတွက် သင့်တော်သည်။ | 08.6 — unknown စစ်ဆေးပုံ |
| **Narrowing** | `typeof`, `Array.isArray`, null check တို့ဖြင့် type ကို တိကျစေခြင်း။ `unknown` ကို ဖတ်မီ မဖြစ်မနေ လုပ်ရသည်။ | lab.ts — exercise_3 |
| **Type assertion** | `value as Record<string, unknown>` ကဲ့သို့ compiler ကို type တစ်ခုအဖြစ် ယုံကြည်စေခြင်း။ Runtime စစ်ဆေးမှု မပါဝင်ပါ။ | lab.ts — exercise_3 cast |