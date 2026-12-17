# Module 12 — Type Narrowing နှင့် Type Guard များ

Union type သည် "ဘာဖြစ်နိုင်သနည်း" ကို ဖော်ပြသည်။ Narrowing သည် branch တစ်ခုထဲတွင်
"ဘာဖြစ်သည်" ကို သက်သေပြသည်။ ဤ module တွင် `typeof`၊ truthiness၊ `in`၊
`instanceof`၊ custom type predicate နှင့် assignment ဖြင့် narrowing လုပ်ပုံကို
လေ့လာသည်။

## ဤ module ပြီးဆုံးလျှင် လုပ်နိုင်လာမည့် အရာများ

- `typeof` ဖြင့် primitive union ကို ခွဲပြီး `typeof null` ၏ ထူးခြားချက်ကို
  ရှင်းပြနိုင်မည်။
- Truthiness သည် `null`/`undefined` အပြင် `""`, `0`, `false` ကိုပါ ဖယ်ကြောင်း
  သိရှိမည်။
- `in` ဖြင့် object union ကို ခွဲခြားနိုင်မည်။
- `instanceof` ဖြင့် custom `Error` subclass ကို ခွဲခြားနိုင်မည်။
- `value is T` type predicate ရေးပြီး `unknown` data ကို လုံခြုံစွာ
  ကိုင်တွယ်နိုင်မည်။
- Assignment နှင့် control-flow narrowing ကို အသုံးပြုနိုင်မည်။

## သင်ခန်းစာ စာရင်း

1. ပြဿနာ — Union ရှိသော်လည်း မည်သည့် member ဖြစ်ကြောင်း မသိခြင်း
2. Narrowing ဆိုသည်မှာ branch တစ်ခုအတွင်း type ကို ကျဉ်းစေခြင်း
3. `typeof` နှင့် primitive narrowing
4. Truthiness — `""`, `0`, `false` ကိုပါ ဖယ်သည်
5. `in` operator — object union ကို ခွဲခြားခြင်း
6. `instanceof` — class instance ကို ခွဲခြားခြင်း
7. Custom type predicate — `value is T`
8. Assignment နှင့် control-flow narrowing
9. သတိပြုရန်
10. ကိုယ်တိုင် စစ်ဆေးရန် မေးခွန်း ၅ ခု

## ဖိုင်တစ်ခုစီ၏ အခန်းကဏ္ဍ

| ဖိုင် | အခန်းကဏ္ဍ |
|---|---|
| `README.md` | module ၏ ရည်မှန်းချက်၊ သင်ခန်းစာ စာရင်း၊ run command |
| `explanation.md` | အယူအဆ ရှင်းလင်းချက်၊ ဇယား၊ Mermaid figure နှစ်ခု၊ run နိုင်သော code |
| `exercise.md` | ကိုယ်တိုင် ရေးရမည့် လေ့ကျင့်ခန်း ခြောက်ခု |
| `solution.md` | လေ့ကျင့်ခန်း တစ်ခုစီ၏ အဖြေ နှင့် ရှင်းလင်းချက် |
| `lab.ts` | စမ်းသပ်မှု အလိုအလျောက် run သည့် script |
| `vocabulary.md` | ဤ module ၏ အသုံးအနှုန်း ဆယ်ခုနှင့် အဓိပ္ပာယ် ဇယား |
| `quiz.md` | နားလည်မှု စစ်ဆေးရန် ရွေးချယ်ဖြေ မေးခွန်း ခြောက်ခု |

## Run လုပ်ခြင်း

```bash
node modules/12_narrowing_and_guards/lab.ts
```

lab သည် လေ့ကျင့်ခန်း တစ်ခုစီကို စမ်းသပ်ပြီး အောင်မြင်လျှင် `[PASS]` လိုင်း
ခြောက်လိုင်းနှင့် အဆုံးသတ် လိုင်းတစ်လိုင်း ထုတ်သည်။ မအောင်မြင်လျှင်
`AssertionError` ဖြင့် ရပ်တန့်သည်။

## လိုအပ်ချက်

- Node.js 22.6 အထက် (`node file.ts` ဖြင့် run ရန်)
- `npm install` ဖြင့် root တွင် dependencies ထည့်ထားရမည်

## လိုအပ်သည့် အခြေခံနှင့် ရှေ့ဆက်ရန်

- Part 1 — JavaScript Foundations modules 00–05 ကို ပြီးမြောက်ထားရမည်။ ထို့အပြင် Part 2 ၏ module 11 (typing functions) ကိုလည်း ပြီးမြောက်ထားရမည်။
- ဤ module ပြီးလျှင် module 13 (discriminated unions) ကို ဆက်လက် လေ့လာနိုင်သည်။
- Part 2 (modules 06–20) အားလုံး ပြီးမြောက်လျှင် MCP Full Course ကို ဆက်လက် လေ့လာနိုင်သည်။
