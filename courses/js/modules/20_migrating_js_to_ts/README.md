# Module 20 — JavaScript မှ TypeScript သို့ ရွှေ့ခြင်း

ရှိပြီးသား JavaScript codebase ကို တစ်ညတည်း TypeScript သို့ မပြောင်းနိုင်ပါ။
`allowJs` နှင့် `checkJs` ဖြင့် `.js` နှင့် `.ts` ကို အတူယှဉ်ထားပြီး JSDoc type
များဖြင့် အရင် type ပေးခြင်း၊ dependency အစဉ်အတိုင်း ဖိုင်များကို rename လုပ်ခြင်း၊
ambient declaration (`.d.ts`) ဖြင့် ပြင်ပ module များကို type ပေးခြင်းနှင့်
migration အတွင်း `any` ကို စီမံခြင်းတို့ကို လေ့လာမည်။

## ဤ module ပြီးဆုံးလျှင် လုပ်နိုင်လာမည့် အရာများ

- `allowJs` နှင့် `checkJs` ၏ တာဝန်နှင့် migration အဆင့်များကို ရှင်းပြနိုင်မည်။
- JSDoc `@param` / `@returns` ဖြင့် `.js` ဖိုင်ကို စစ်ဆေးစေနိုင်မည်။
- Module များကို dependency အစဉ်အတိုင်း rename လုပ်ရန် အစီအစဉ် ဆွဲနိုင်မည်။
- Ambient declaration (`.d.ts`) ဖြင့် type မရှိသော package ကို ဖုံးအုပ်နိုင်မည်။
- `any` ကို `unknown` နှင့် narrowing ဖြင့် အစားထိုးနိုင်မည်။

ဤ module ကို မလေ့လာမီ Part 1 — JavaScript Foundations (modules 00–05) ကို
ပြီးစီးထားရမည်။ ဤ module ပြီးလျှင် MCP Full Course
(`~/Documents/MCP-Engineering-course`) တွင် ဆက်လက် လေ့လာနိုင်သည်။

## သင်ခန်းစာ စာရင်း

1. ပြဿနာ — ဖိုင်တစ်ရာကို တစ်ညတည်း မပြောင်းနိုင်ခြင်း
2. `allowJs` နှင့် `checkJs` — `.js` နှင့် `.ts` အတူ နေခြင်း
3. JSDoc ဖြင့် အရင် type ပေးခြင်း
4. ဖိုင်တစ်ခုချင်း rename လုပ်ခြင်း — dependency အစဉ်အတိုင်း
5. Ambient declaration နှင့် `@types`
6. `any` ၏ debt ကို စီမံခြင်း
7. သတိပြုရန်
8. ကိုယ်တိုင် စစ်ဆေးရန် မေးခွန်း ၅ ခု
9. AI နှင့် ဆက်စပ်မှု — MCP course နှင့် ချိတ်ဆက်မှု

## ဖိုင်တစ်ခုစီ၏ အခန်းကဏ္ဍ

| ဖိုင် | အခန်းကဏ္ဍ |
|---|---|
| `README.md` | module ၏ ရည်မှန်းချက်၊ သင်ခန်းစာ စာရင်း၊ run command |
| `explanation.md` | အယူအဆ ရှင်းလင်းချက်၊ ဇယား၊ Mermaid figure နှစ်ခု၊ run နိုင်သော code |
| `exercise.md` | ကိုယ်တိုင် ရေးရမည့် လေ့ကျင့်ခန်း ခြောက်ခု |
| `solution.md` | လေ့ကျင့်ခန်း တစ်ခုစီ၏ အဖြေ နှင့် ရှင်းလင်းချက် |
| `lab.ts` | migration ပုံစံ ခြောက်ခုနှင့် စမ်းသပ်မှု အလိုအလျောက် run သည့် script |
| `vocabulary.md` | ဤ module ၏ အဓိက ဝေါဟာရများနှင့် မြန်မာ ရှင်းလင်းချက် |
| `quiz.md` | ကိုယ်တိုင် စစ်ဆေးရန် မေးခွန်း ခြောက်ခုနှင့် အဖြေ ရှင်းလင်းချက် |

## Run လုပ်ခြင်း

```bash
node modules/20_migrating_js_to_ts/lab.ts
```

lab သည် migration အဆင့်တစ်ခုစီကို function တစ်ခုအဖြစ် ပုံစံပြထားသည်။
လေ့ကျင့်ခန်း တစ်ခုစီကို စမ်းသပ်ပြီး အောင်မြင်လျှင် `[PASS]` လိုင်း ခြောက်လိုင်းနှင့်
အဆုံးသတ် လိုင်းတစ်လိုင်း ထုတ်သည်။ မအောင်မြင်လျှင် `AssertionError` ဖြင့်
ရပ်တန့်သည်။

## လိုအပ်ချက်

- Node.js 22.6 အထက် (`node file.ts` ဖြင့် run ရန်)
- Dependencies များ (`typescript` 7.x, `zod` 4.x, `@types/node`) ကို `shared/node_modules` တွင်
  ထည့်သွင်းပြီးဖြစ်ပြီး module folder အတွင်း `node_modules` symlink ဖြင့် ချိတ်ဆက်ထားသည်။
  အသစ်ပြန်ထည့်လိုလျှင် `cd shared && npm install` ဖြင့် ပြုလုပ်နိုင်သည်။
- `.js` + `checkJs` ကို စမ်းသပ်လိုလျှင် `tsc` ကို `--allowJs --checkJs` ဖြင့်
  run ရမည် (ဤ repo ၏ `tsconfig.json` တွင် `allowJs` မပါပါ)
