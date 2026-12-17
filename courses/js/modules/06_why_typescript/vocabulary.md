# Module 06 — ဝေါဟာရ

| **Term** | မြန်မာ ရှင်းလင်းချက် | တွေ့ရသည့်နေရာ |
|---|---|---|
| **Static analysis** | Code ကို run မလုပ်ဘဲ source အဆင့်တွင် စစ်ဆေးခြင်း။ TypeScript ၏ type စစ်ဆေးမှုသည် static analysis ဖြစ်သည်။ | 06.2 — static analysis အလွှာ |
| **Compile-time** | `tsc` က code ကို စစ်ဆေး/ပြောင်းလဲသည့် အချိန်ကာလ။ Type error များကို ဤအဆင့်တွင် ဖမ်းမိသည်။ | 06.1–06.3 — runtime နှင့် နှိုင်းယှဉ်ချက် |
| **Runtime** | Code အမှန်တကယ် run နေသည့် အချိန်ကာလ။ JavaScript engine က တန်ဖိုးများကို ဤအဆင့်တွင်သာ တွေ့သည်။ | 06.1 — TypeError ဥပမာ |
| **Type erasure** | Compile ပြီးလျှင် type annotation များကို ဖယ်ရှားခြင်း။ ထွက်လာသော JavaScript တွင် type မကျန်တော့ပါ။ | 06.2 — erasure demo |
| **`tsc`** | TypeScript compiler။ `.ts` ဖိုင်ကို type စစ်ပြီး JavaScript အဖြစ် ထုတ်ပေးသည်။ `tsc --noEmit` ဖြင့် စစ်သက်သက် လုပ်နိုင်သည်။ | 06.2 — compiler workflow |
| **Type annotation** | Variable, parameter, return တို့၏ type ကို `: type` ပုံစံဖြင့် explicit ရေးသားခြင်း။ | 06.3 — annotation ဥပမာ |
| **Contract** | Function တစ်ခုက လက်ခံမည့် input နှင့် ပြန်မည့် output အပေါ် သတ်မှတ်ချက်။ Type သည် compile ချိန် စာချုပ် ဖြစ်သည်။ | 06.5 — type နှင့် test |
| **`any`** | Type စစ်ဆေးမှုကို ပိတ်လိုက်သော escape hatch။ မည်သည့် operation ကိုမဆို ခွင့်ပြုသဖြင့် အန္တရာယ် ရှိသည်။ | 06.6 — သတိပြုရန် |
| **`unknown`** | မည်သည့်တန်ဖိုးကိုမဆို လက်ခံသော်လည်း အသုံးမပြုမီ စစ်ဆေးရန် တွန်းအားပေးသော type။ ပြင်ပ data အတွက် သင့်တော်သည်။ | 06.6 — any နှင့် နှိုင်းယှဉ်ချက် |
| **Narrowing** | စစ်ဆေးမှု (typeof, Array.isArray, ===) ဖြင့် ကျယ်ပြန့်သော type ကို တိကျသော type အဖြစ် ကျဉ်းစေခြင်း။ | 06.6 — unknown စစ်ဆေးပုံ |
| **Optional property** | Object type တွင် `?` ပါသော property။ မရှိလျှင် `undefined` ဖြစ်နိုင်သဖြင့် ဖတ်မီ စစ်ရမည်။ | lab.ts — exercise_4, exercise_6 |
| **Type stripping** | Node.js က `.ts` ဖိုင်မှ type များကို ဖယ်ပြီး JavaScript အဖြစ် တိုက်ရိုက် run သည့် လုပ်ဆောင်ချက်။ Node 22.6 အထက်တွင် ရနိုင်သည်။ | lab.ts header — run command |
| **Editor feedback** | Type စစ်ဆေးမှုကို editor က နောက်ခံတွင် လုပ်ပေးသဖြင့် autocomplete နှင့် error ကို ရိုက်နေစဉ် မြင်ရခြင်း။ | 06.4 — editor workflow |
| **Test** | Runtime အပြုအမူ (တွက်ချက်မှု၊ edge case) ကို စစ်ဆေးသည့် code။ Type စစ်ဆေးမှုနှင့် တာဝန် မတူပါ။ | 06.5 — type နှင့် test တာဝန် |