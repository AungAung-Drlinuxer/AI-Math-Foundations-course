# Module 09 — Type Inference နှင့် Explicit Annotation

ဤ module တွင် TypeScript ၏ inference — initializer, return expression နှင့်
contextual typing မှ type ကောက်ယူခြင်း — ကို လေ့လာသည်။ ထို့အပြင်
annotation ထည့်သင့်သော နေရာ၊ `as const` ဖြင့် literal type ထိန်းသိမ်းခြင်း နှင့်
`satisfies` ဖြင့် shape စစ်ခြင်းတို့ကို လက်တွေ့ လေ့လာမည်။

## ဤ module ပြီးဆုံးလျှင် လုပ်နိုင်လာမည့် အရာများ

- `const` နှင့် `let` ၏ inference ကွာခြားချက်ကို ရှင်းပြနိုင်မည်။
- Return type inference နှင့် contextual typing ကို ခွဲခြားနိုင်မည်။
- Annotation လိုအပ်သော နေရာ (exported function, parameter, ဗလာ array) ကို
  ရွေးနိုင်မည်။
- `as const` ဖြင့် literal type နှင့် readonly tuple ကို ထိန်းသိမ်းနိုင်မည်။
- `satisfies` ဖြင့် shape ကို စစ်ပြီး literal type ကို ထိန်းနိုင်မည်။

## သင်ခန်းစာ စာရင်း

1. ပြဿနာ — annotation မရှိလျှင် contract ပျောက်၍ annotation ပိုလျှင် noise ဖြစ်သည်
2. `const` သည် ကျဉ်းသော type၊ `let` သည် ချဲ့သော type
3. return type inference နှင့် contextual typing
4. explicit annotation ထည့်သင့်သော နေရာများ
5. `as const` — literal type ကို ထိန်းသိမ်းခြင်း
6. `satisfies` — shape စစ်၍ literal ကို မချဲ့ခြင်း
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
node modules/09_inference_and_annotations/lab.ts
```

lab သည် လေ့ကျင့်ခန်း တစ်ခုစီကို စမ်းသပ်ပြီး အောင်မြင်လျှင် `[PASS]` လိုင်း
ခြောက်လိုင်းနှင့် အဆုံးသတ် လိုင်းတစ်လိုင်း ထုတ်သည်။ မအောင်မြင်လျှင်
`AssertionError` ဖြင့် ရပ်တန့်သည်။

## လိုအပ်ချက်

- Node.js 22.6 အထက် (`node file.ts` ဖြင့် run ရန်)
- `npm install` ဖြင့် root တွင် dependencies ထည့်ထားရမည်
- Typecheck အတွက် repo root မှ `./node_modules/.bin/tsc --noEmit`

## ရှေ့ဆက် လမ်းကြောင်း

- ဤ module ကို မလေ့လာမီ Part 1 — JavaScript Foundations (modules 00–05) ကို ပြီးဆုံးထားသင့်သည်။
- Part 2 (modules 06–20) ပြီးဆုံးလျှင် MCP Full Course: Build AI Apps with TypeScript သို့ ဆက်လက် လေ့လာနိုင်သည်။
