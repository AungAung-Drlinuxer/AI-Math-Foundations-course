# Module 13 — Discriminated Unions

ဤ module တွင် variant တစ်ခုစီကို discriminant field တစ်ခုဖြင့် ခွဲခြားသော
discriminated union (tagged union) ကို လေ့လာမည်။ variant တစ်ခုစီတွင် သက်ဆိုင်သော
field များကိုသာ ထည့်ထားသဖြင့် impossible state များကို ဖန်တီးမရအောင် တားဆီးနိုင်သည်။
`switch` နှင့် `never` ကို တွဲသုံးပြီး exhaustiveness ကို compile-time တွင်
စစ်ဆေးပုံကိုလည်း လေ့လာမည်။

## ဤ module ပြီးဆုံးလျှင် လုပ်နိုင်လာမည့် အရာများ

- discriminant field ကို literal type အဖြစ် သတ်မှတ်ပြီး variant များကို union
  တစ်ခုအဖြစ် ဖော်ပြနိုင်မည်။
- `switch` တွင် discriminant ကို စစ်၍ variant-specific field များကို
  narrowing ဖြင့် ဖတ်နိုင်မည်။
- `never` နှင့် `assertNever` ကို သုံးပြီး exhaustiveness ကို compile-time တွင်
  အာမခံနိုင်မည်။
- result type နှင့် reducer action ကို discriminated union အဖြစ် ရေးနိုင်မည်။
- discriminated union မသင့်တော်သော အခြေအနေကို ခွဲခြားသိမည်။

## သင်ခန်းစာ စာရင်း

1. ပြဿနာ — optional field များက invalid state ကို ခွင့်ပြုသည်
2. အယူအဆ — discriminant field က variant တစ်ခုလုံးကို ခွဲသည်
3. `never` ဖြင့် exhaustiveness ကို compile-time တွင် သေချာစေခြင်း
4. Result type နှင့် handler dispatch
5. Tagged union မသင့်တော်သော အခြေအနေများ
6. သတိပြုရန်
7. ကိုယ်တိုင် စစ်ဆေးရန် မေးခွန်း 3 ခု

## ဖိုင်တစ်ခုစီ၏ အခန်းကဏ္ဍ

| ဖိုင် | အခန်းကဏ္ဍ |
|---|---|
| `README.md` | module ၏ ရည်မှန်းချက်၊ သင်ခန်းစာ စာရင်း၊ run command |
| `explanation.md` | အယူအဆ ရှင်းလင်းချက်၊ နှိုင်းယှဉ်ဇယား၊ Mermaid figure နှစ်ခု၊ run နိုင်သော code |
| `exercise.md` | ကိုယ်တိုင် ရေးရမည့် လေ့ကျင့်ခန်း ခြောက်ခု |
| `solution.md` | လေ့ကျင့်ခန်း တစ်ခုစီ၏ အဖြေ နှင့် ရှင်းလင်းချက် |
| `lab.ts` | စမ်းသပ်မှု အလိုအလျောက် run သည့် script |
| `vocabulary.md` | ဤ module ၏ အသုံးအနှုန်း ဆယ်ခုနှင့် အဓိပ္ပာယ် ဇယား |
| `quiz.md` | နားလည်မှု စစ်ဆေးရန် ရွေးချယ်ဖြေ မေးခွန်း ခြောက်ခု |

## Run လုပ်ခြင်း

```bash
node modules/13_discriminated_unions/lab.ts
```

lab သည် လေ့ကျင့်ခန်း တစ်ခုစီကို စမ်းသပ်ပြီး အောင်မြင်လျှင် `[PASS]` လိုင်း
ခြောက်လိုင်းနှင့် အဆုံးသတ် လိုင်းတစ်လိုင်း ထုတ်သည်။ မအောင်မြင်လျှင်
`AssertionError` ဖြင့် ရပ်တန့်သည်။

## လိုအပ်ချက်

- Node.js 22.6 အထက် (`node file.ts` ဖြင့် run ရန်)
- `npm install` ဖြင့် root တွင် dependencies ထည့်ထားရမည်
- module 10 (unions and literal types) နှင့် module 12 (narrowing and type
  guards) ကို ပြီးမြောက်ထားရမည်

## လိုအပ်သည့် အခြေခံနှင့် ရှေ့ဆက်ရန်

- Part 1 — JavaScript Foundations modules 00–05 ကို ပြီးမြောက်ထားရမည်။ ထို့အပြင် Part 2 ၏ module 10 (unions and literals) နှင့် module 12 (narrowing and guards) ကိုလည်း ပြီးမြောက်ထားရမည်။
- ဤ module ပြီးလျှင် module 14 (interfaces and type aliases) ကို ဆက်လက် လေ့လာနိုင်သည်။
- Part 2 (modules 06–20) အားလုံး ပြီးမြောက်လျှင် MCP Full Course ကို ဆက်လက် လေ့လာနိုင်သည်။
