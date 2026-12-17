# Module 10 — Union နှင့် Literal Type များ

ဤ module သည် "တန်ဖိုးတစ်ခုက အမျိုးအစား တစ်မျိုးတည်း မဟုတ်နိုင်" ဆိုသည့်
အခြေအနေကို type system ထဲတွင် ဖော်ပြပုံကို လေ့လာသည်။ Union type၊
string literal union၊ result union နှင့် `never` ဖြင့် exhaustiveness
စစ်ဆေးခြင်းတို့သည် module 12 နှင့် module 13 ၏ အခြေခံ ဖြစ်သည်။

## ဤ module ပြီးဆုံးလျှင် လုပ်နိုင်လာမည့် အရာများ

- Union type ပေါ်တွင် member အားလုံးတွင် ရှိသော operation ကိုသာ
  ခွင့်ပြုကြောင်း ရှင်းပြနိုင်မည်။
- String literal union ဖြင့် ဖြစ်နိုင်သော တန်ဖိုးများကို ကန့်သတ်ပြီး
  `switch` ဖြင့် ကိုင်တွယ်နိုင်မည်။
- Result union ဖြင့် အောင်မြင်မှုနှင့် အမှား လမ်းကြောင်းကို ခွဲခြားပြီး
  discriminant ဖြင့် ဖတ်နိုင်မည်။
- `never` နှင့် `assertNever` ဖြင့် exhaustiveness ကို compile ချိန်တွင်
  စစ်ဆေးနိုင်မည်။
- `Array<string | number>` ကဲ့သို့သော union array ကို `typeof` ဖြင့် ခွဲ၍
  ကိုင်တွယ်နိုင်မည်။

## သင်ခန်းစာ စာရင်း

1. ပြဿနာ — စာသားတစ်လုံး လွဲနေခြင်းကို runtime အထိ မသိခြင်း
2. Union type ဆိုသည်မှာ "A သို့မဟုတ် B"
3. String literal union — တန်ဖိုးကို စာသားအစုအဖြစ် ကန့်သတ်ခြင်း
4. Result union — အောင်မြင်မှုနှင့် အမှား လမ်းကြောင်းကို ခွဲခြားခြင်း
5. `never` နှင့် exhaustiveness — variant အသစ်ကို မမေ့စေရန်
6. Union array ကို လှည့်ပတ်ခြင်း
7. သတိပြုရန်
8. ကိုယ်တိုင် စစ်ဆေးရန် မေးခွန်း ၅ ခု

## ဖိုင်တစ်ခုစီ၏ အခန်းကဏ္ဍ

| ဖိုင် | အခန်းကဏ္ဍ |
|---|---|
| `README.md` | module ၏ ရည်မှန်းချက်၊ သင်ခန်းစာ စာရင်း၊ run command |
| `explanation.md` | အယူအဆ ရှင်းလင်းချက်၊ ဇယား၊ Mermaid figure နှစ်ခု၊ run နိုင်သော code |
| `exercise.md` | ကိုယ်တိုင် ရေးရမည့် လေ့ကျင့်ခန်း ခြောက်ခု |
| `solution.md` | လေ့ကျင့်ခန်း တစ်ခုစီ၏ အဖြေ နှင့် ရှင်းလင်းချက် |
| `lab.ts` | စမ်းသပ်မှု အလိုအလျောက် run သည့် script |
| `vocabulary.md` | ဤ module မှ ဝေါဟာရများ — မြန်မာ ရှင်းလင်းချက်၊ တွေ့ရသည့်နေရာ |
| `quiz.md` | စစ်ဆေးမေးခွန်း ၆ ခု — အဖြေနှင့် ရှင်းလင်းချက် ပါဝင်သည် |

## Run လုပ်ခြင်း

```bash
node modules/10_unions_and_literals/lab.ts
```

lab သည် လေ့ကျင့်ခန်း တစ်ခုစီကို စမ်းသပ်ပြီး အောင်မြင်လျှင် `[PASS]` လိုင်း
ခြောက်လိုင်းနှင့် အဆုံးသတ် လိုင်းတစ်လိုင်း ထုတ်သည်။ မအောင်မြင်လျှင်
`AssertionError` ဖြင့် ရပ်တန့်သည်။

## လိုအပ်ချက်

- Node.js 22.6 အထက် (`node file.ts` ဖြင့် run ရန်)
- `npm install` ဖြင့် root တွင် dependencies ထည့်ထားရမည်

## ရှေ့ဆက် လမ်းကြောင်း

- ဤ module ကို မလေ့လာမီ Part 1 — JavaScript Foundations (modules 00–05) ကို ပြီးဆုံးထားသင့်သည်။
- Part 2 (modules 06–20) ပြီးဆုံးလျှင် MCP Full Course: Build AI Apps with TypeScript သို့ ဆက်လက် လေ့လာနိုင်သည်။
