# Module 06 — TypeScript ကို အဘယ်ကြောင့် သုံးရသနည်း

ဤ module သည် course တစ်ခုလုံး၏ အခြေခံ ဖြစ်သည်။ TypeScript ဖြေရှင်းသော
ပြဿနာ၊ compile-time စစ်ဆေးမှုနှင့် runtime ၏ ကွာခြားချက်၊ type erasure၊
type နှင့် test ၏ တာဝန် ကွဲပြားမှုကို လေ့လာမည်။

## ဤ module ပြီးဆုံးလျှင် လုပ်နိုင်လာမည့် အရာများ

- JavaScript ၏ runtime `TypeError` ကို TypeScript က run မလုပ်မီ ဘယ်လို
  ဖမ်းသည်ကို ရှင်းပြနိုင်မည်။
- `.ts` ဖိုင်သည် `tsc` ကို ဖြတ်ပြီး type မပါသော JavaScript ဖြစ်သွားပုံကို
  ရှင်းပြနိုင်မည်။
- type နှင့် test ၏ တာဝန် မတူကြောင်း ဥပမာဖြင့် ပြသနိုင်မည်။
- `any` နှင့် `unknown` ကို ရွေးချယ်ရမည့် အခြေအနေ ခွဲခြားနိုင်မည်။

## သင်ခန်းစာ စာရင်း

1. ပြဿနာ — JavaScript က အမှားကို runtime အထိ စောင့်သည်
2. TypeScript ဆိုသည်မှာ JavaScript ပေါ်က static analysis အလွှာ
3. JavaScript-only နှင့် TypeScript နှိုင်းယှဉ်ချက်
4. Editor နှင့် နေ့စဉ် workflow တွင် ပြောင်းလဲမှု
5. Type နှင့် test — တာဝန် မတူ
6. သတိပြုရန်
7. ကိုယ်တိုင် စစ်ဆေးရန် မေးခွန်း ၅ ခု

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
node modules/06_why_typescript/lab.ts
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
