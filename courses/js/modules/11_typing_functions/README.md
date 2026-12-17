# Module 11 — Function နှင့် Parameter များကို Type ပေးခြင်း

Function သည် type စာချုပ် အရေးကြီးဆုံး နေရာ ဖြစ်သည်။ ဤ module တွင် parameter
annotation၊ return type၊ optional၊ default၊ rest parameter၊ `void` နှင့် `never`၊
callback ၏ function type နှင့် overload တို့ကို လေ့လာသည်။

## ဤ module ပြီးဆုံးလျှင် လုပ်နိုင်လာမည့် အရာများ

- Function parameter တိုင်းတွင် type annotation ရေးရခြင်း အကြောင်းကို
  ရှင်းပြနိုင်မည်။
- Optional၊ default နှင့် rest parameter တို့၏ body type ကွာခြားချက်ကို
  ခွဲခြားနိုင်မည်။
- `void` နှင့် `never` return type ၏ အသုံးပြုပုံ ကွာခြားချက်ကို
  ရှင်းပြနိုင်မည်။
- `(value: number) => string` ကဲ့သို့သော function type expression ဖြင့်
  callback ကို လက်ခံနိုင်မည်။
- Input shape အလိုက် return type ကွဲပြားရန် overload ကို ရေးနိုင်မည်။

## သင်ခန်းစာ စာရင်း

1. ပြဿနာ — parameter type ကို body မှ ခန့်မှန်း၍ မရခြင်း
2. Function signature — parameter နှင့် return type ၏ စာချုပ်
3. Optional, default, rest — သုံးမျိုး မတူညီခြင်း
4. `void` နှင့် `never` — ဘယ်အချိန် ပြန်မည်၊ ဘယ်အချိန် မပြန်နိုင်
5. Callback နှင့် function type expression
6. Overload — input အလိုက် return type ကို ပြောင်းခြင်း
7. Higher-order function နှင့် `void` callback
8. သတိပြုရန်
9. ကိုယ်တိုင် စစ်ဆေးရန် မေးခွန်း ၅ ခု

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
node modules/11_typing_functions/lab.ts
```

lab သည် လေ့ကျင့်ခန်း တစ်ခုစီကို စမ်းသပ်ပြီး အောင်မြင်လျှင် `[PASS]` လိုင်း
ခြောက်လိုင်းနှင့် အဆုံးသတ် လိုင်းတစ်လိုင်း ထုတ်သည်။ မအောင်မြင်လျှင်
`AssertionError` ဖြင့် ရပ်တန့်သည်။

## လိုအပ်ချက်

- Node.js 22.6 အထက် (`node file.ts` ဖြင့် run ရန်)
- `npm install` ဖြင့် root တွင် dependencies ထည့်ထားရမည်

## လိုအပ်သည့် အခြေခံနှင့် ရှေ့ဆက်ရန်

- Part 1 — JavaScript Foundations modules 00–05 ကို ပြီးမြောက်ထားရမည်။ အထူးသဖြင့် module 05 (functions) သည် ဤ module ၏ တိုက်ရိုက် အခြေခံ ဖြစ်သည်။
- ဤ module ပြီးလျှင် module 12 (narrowing and guards) ကို ဆက်လက် လေ့လာနိုင်သည်။
- Part 2 (modules 06–20) အားလုံး ပြီးမြောက်လျှင် MCP Full Course ကို ဆက်လက် လေ့လာနိုင်သည်။
