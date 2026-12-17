# Module 07 — TypeScript ကို စတင် တပ်ဆင်ခြင်း

ဤ module သည် TypeScript project တစ်ခုကို စတင်တည်ဆောက်ပုံကို လေ့လာသည်။
`typescript` ကို local devDependency အဖြစ် ထည့်သွင်းခြင်း၊ `tsconfig.json` ဖတ်ခြင်း၊
`tsc` ၏ compile loop၊ `sourceMap` ဖြင့် stack trace ချိတ်ဆက်ခြင်း နှင့် monorepo
တွင် `extends` ဖြင့် စည်းမျဉ်း မျှဝေခြင်းတို့ကို လက်တွေ့ လေ့လာမည်။

## ဤ module ပြီးဆုံးလျှင် လုပ်နိုင်လာမည့် အရာများ

- `typescript` ကို global အဖြစ် မထည့်ဘဲ project ၏ `devDependencies` တွင် ထည့်ရခြင်း
  အကြောင်းရင်းကို ရှင်းပြနိုင်မည်။
- `tsconfig.json` ၏ `compilerOptions`, `include`, `exclude`, `extends` တာဝန်များကို
  ခွဲခြားနိုင်မည်။
- `.ts` ဖိုင်မှ `dist/*.js` ထိ compile loop ကို အဆင့်လိုက် ရှင်းပြနိုင်မည်။
- `outDir`, `rootDir`, `noEmit`, `sourceMap` ၏ ရလဒ်ကို တွက်ချက်နိုင်မည်။
- `sourceMap` နှင့် `--enable-source-maps` တွဲဖက်မှုကို ရှင်းပြနိုင်မည်။

## သင်ခန်းစာ စာရင်း

1. ပြဿနာ — စက်တစ်လုံးတွင် မှန်၍ CI တွင် ပျက်သော build
2. compiler ကို local devDependency အဖြစ် ထည့်သွင်းခြင်း
3. tsconfig.json ၏ အစိတ်အပိုင်းများ
4. compile loop — `.ts` မှ `dist/*.js` ထိ
5. sourceMap နှင့် stack trace ကို `.ts` လိုင်းသို့ ပြန်ချိတ်ခြင်း
6. monorepo — `extends` ဖြင့် စည်းမျဉ်း မျှဝေခြင်း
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
node modules/07_setting_up_typescript/lab.ts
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
