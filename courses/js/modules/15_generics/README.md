# Module 15 — Generics Fundamentals

ဤ module တွင် type parameter ဖြင့် input နှင့် output ၏ type ကို ချိတ်ထားသော generic
function များ၊ generic interface များ၊ constraint (`T extends ...`)၊ default type
parameter နှင့် `keyof T` ဖြင့် type-safe property access ကို လေ့လာမည်။

## ဤ module ပြီးဆုံးလျှင် လုပ်နိုင်လာမည့် အရာများ

- Generic function ရေးပြီး type parameter ကို argument မှ infer လုပ်ပုံကို
  ရှင်းပြနိုင်မည်။
- Type argument ကို ကိုယ်တိုင် ပေးရမည့် အခြေအနေ (array ဗလာ) ကို ခွဲခြားနိုင်မည်။
- `ApiResponse<T>`, `Paginated<T>`, `Box<T = string>` ကဲ့သို့သော generic interface
  ရေးနိုင်မည်။
- `T extends { length: number }` constraint ဖြင့် function body ထဲတွင် property ဖတ်နိုင်မည်။
- `K extends keyof T` နှင့် `T[K]` ကို သုံးပြီး type-safe getter ရေးနိုင်မည်။
- Generic သည် runtime တွင် မရှိကြောင်း ရှင်းပြနိုင်မည်။

## သင်ခန်းစာ စာရင်း

1. ပြဿနာ — type အလိုက် function ထပ်ရေးခြင်းနှင့် `any` သို့ ရွှေ့ခြင်း
2. အယူအဆ — type parameter ဖြင့် input/output ဆက်စပ်မှုကို ထိန်းသိမ်းခြင်း
3. Generic interface နှင့် default type parameter
4. Constraint — `T extends { length: number }`
5. Type parameter များစွာ — `pair<A, B>`
6. သတိပြုရန်
7. ကိုယ်တိုင် စစ်ဆေးရန် မေးခွန်း 4 ခု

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
node modules/15_generics/lab.ts
```

lab သည် လေ့ကျင့်ခန်း တစ်ခုစီကို စမ်းသပ်ပြီး အောင်မြင်လျှင် `[PASS]` လိုင်း
ခြောက်လိုင်းနှင့် အဆုံးသတ် လိုင်းတစ်လိုင်း ထုတ်သည်။ မအောင်မြင်လျှင်
`AssertionError` ဖြင့် ရပ်တန့်သည်။

## လိုအပ်ချက်

- Node.js 22.6 အထက် (`node file.ts` ဖြင့် run ရန်)
- `npm install` ဖြင့် root တွင် dependencies ထည့်ထားရမည်
- module 11 (typing functions) နှင့် module 14 (interfaces and type aliases)
  ကို ပြီးမြောက်ထားရမည်

## လိုအပ်သည့် အခြေခံနှင့် ရှေ့ဆက်ရန်

- Part 1 — JavaScript Foundations modules 00–05 ကို ပြီးမြောက်ထားရမည်။ ထို့အပြင် Part 2 ၏ module 11 (typing functions) နှင့် module 14 (interfaces and type aliases) ကိုလည်း ပြီးမြောက်ထားရမည်။
- ဤ module ပြီးလျှင် module 16 (tsconfig) ကို ဆက်လက် လေ့လာနိုင်သည်။
- Part 2 (modules 06–20) အားလုံး ပြီးမြောက်လျှင် MCP Full Course ကို ဆက်လက် လေ့လာနိုင်သည်။
