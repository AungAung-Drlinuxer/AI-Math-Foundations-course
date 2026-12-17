# Module 14 — Interfaces and Type Aliases

ဤ module တွင် object shape ကို အမည်ပေးသည့် နည်းလမ်း နှစ်ခုဖြစ်သော `interface` နှင့်
`type` alias ကို နှိုင်းယှဉ်လေ့လာမည်။ `extends` ဖြင့် interface များ ဆက်ခံခြင်း၊
`&` ဖြင့် intersection ဖန်တီးခြင်း၊ declaration merging၊ `Record` နှင့် index
signature၊ class က shape ကို `implements` ဖြင့် အာမခံခြင်းတို့ကို လေ့လာမည်။

## ဤ module ပြီးဆုံးလျှင် လုပ်နိုင်လာမည့် အရာများ

- `interface` ဖြင့် object shape ကို ဖော်ပြပြီး `extends` ဖြင့် ဆက်ခံနိုင်မည်။
- `type` alias ဖြင့် union, intersection, function type နှင့် mapped type ကို
  ရေးနိုင်မည်။
- `interface` နှင့် `type` ကို မည်သည့်နေရာတွင် ရွေးချယ်မည်ကို ရှင်းပြနိုင်မည်။
- Declaration merging သည် interface တွင်သာ ဖြစ်ကြောင်း သက်သေပြနိုင်မည်။
- `Record<K, V>` နှင့် index signature ကို သုံးပြီး key မရှိသည့် အခြေအနေကို
  ကိုင်တွယ်နိုင်မည်။
- Class တစ်ခုက interface ကို `implements` ဖြင့် ဖြည့်စွမ်းကြောင်း ကြေငြာနိုင်မည်။

## သင်ခန်းစာ စာရင်း

1. ပြဿနာ — shape ကို ထပ်ရေးခြင်းနှင့် union ကို ဖော်ပြမရခြင်း
2. အယူအဆ — interface ဖြင့် object shape ကို အမည်ပေးခြင်း
3. type alias — union, intersection, function type, mapped type
4. Declaration merging — interface သာ ပေါင်းစည်းသည်
5. Record နှင့် index signature
6. implements — class က shape ကို အာမခံခြင်း
7. သတိပြုရန်
8. ကိုယ်တိုင် စစ်ဆေးရန် မေးခွန်း 3 ခု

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
node modules/14_interfaces_and_type_aliases/lab.ts
```

lab သည် လေ့ကျင့်ခန်း တစ်ခုစီကို စမ်းသပ်ပြီး အောင်မြင်လျှင် `[PASS]` လိုင်း
ခြောက်လိုင်းနှင့် အဆုံးသတ် လိုင်းတစ်လိုင်း ထုတ်သည်။ မအောင်မြင်လျှင်
`AssertionError` ဖြင့် ရပ်တန့်သည်။

## လိုအပ်ချက်

- Node.js 22.6 အထက် (`node file.ts` ဖြင့် run ရန်)
- `npm install` ဖြင့် root တွင် dependencies ထည့်ထားရမည်
- module 08 (basic types) နှင့် module 10 (unions and literal types) ကို
  ပြီးမြောက်ထားရမည်

## လိုအပ်သည့် အခြေခံနှင့် ရှေ့ဆက်ရန်

- Part 1 — JavaScript Foundations modules 00–05 ကို ပြီးမြောက်ထားရမည်။ ထို့အပြင် Part 2 ၏ module 08 (basic types) နှင့် module 10 (unions and literals) ကိုလည်း ပြီးမြောက်ထားရမည်။
- ဤ module ပြီးလျှင် module 15 (generics) ကို ဆက်လက် လေ့လာနိုင်သည်။
- Part 2 (modules 06–20) အားလုံး ပြီးမြောက်လျှင် MCP Full Course ကို ဆက်လက် လေ့လာနိုင်သည်။
