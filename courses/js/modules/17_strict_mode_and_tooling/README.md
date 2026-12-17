# Module 17 — Strict Mode နှင့် Tooling

ဤ module တွင် `strict: true` က ဖွင့်သော flag များ၊ nullable value ကို မစစ်မီ
မဖတ်ရသော စည်းမျဉ်း၊ `@ts-expect-error` ဖြင့် compile error ကို မှတ်တမ်းတင်ခြင်း၊
ESLint + `typescript-eslint` ၏ အခန်းကဏ္ဍ နှင့် `tsc --noEmit` ကို CI merge gate
အဖြစ် သုံးပုံကို လေ့လာမည်။ လေ့ကျင့်ခန်းများသည် strict-safe helper များ ဖြစ်သည်။

## ဤ module ပြီးဆုံးလျှင် လုပ်နိုင်လာမည့် အရာများ

- `strict` bundle တွင် ပါဝင်သော flag များနှင့် ၎င်းတို့ ဖမ်းသည့် အမှားကို
  ရှင်းပြနိုင်မည်။
- flag တစ်ခုချင်း ဖွင့်ခြင်း နှင့် explicit override ၏ အဓိပ္ပာယ်ကို နားလည်မည်။
- `| null`, `| undefined`, optional property နှင့် `unknown` ကို safe ဖြစ်အောင်
  ကိုင်တွယ်နိုင်မည်။
- `@ts-expect-error` ကို `@ts-ignore` အစား ဘာကြောင့် သုံးသင့်သည်ကို ရှင်းပြနိုင်မည်။
- `tsc --noEmit` နှင့် ESLint ကို CI gate အဖြစ် ထားပုံကို ဖော်ပြနိုင်မည်။

ဤ module ကို မလေ့လာမီ Part 1 — JavaScript Foundations (modules 00–05) ကို
ပြီးစီးထားရမည်။ ဤ module ပြီးလျှင် MCP Full Course
(`~/Documents/MCP-Engineering-course`) တွင် ဆက်လက် လေ့လာနိုင်သည်။

## သင်ခန်းစာ စာရင်း

1. ပြဿနာ — `strict` မရှိသော code သည် nullable အမှားကို runtime အထိ သယ်ဆောင်သည်
2. `strict` family — တစ်ခုတည်းသော switch အောက်ရှိ flag များ
3. တစ်ဆင့်ချင်း ဖွင့်ခြင်း — flag တစ်ခုချင်း နှင့် override
4. strict-safe helper များ — မစစ်မီ မဖတ်ရ
5. `@ts-expect-error` — ဖိနှိပ်မှုကို စစ်ဆေးနိုင်အောင် လုပ်ခြင်း
6. ESLint နှင့် typescript-eslint — `tsc` မဖမ်းသော rules
7. CI gate — `tsc --noEmit` ကို merge gate အဖြစ်
8. သတိပြုရန်
9. ကိုယ်တိုင် စစ်ဆေးရန် မေးခွန်း လေးခု
9. AI နှင့် ဆက်စပ်မှု — MCP course နှင့် ချိတ်ဆက်မှု

## ဖိုင်တစ်ခုစီ၏ အခန်းကဏ္ဍ

| ဖိုင် | အခန်းကဏ္ဍ |
|---|---|
| `README.md` | module ၏ ရည်မှန်းချက်၊ သင်ခန်းစာ စာရင်း၊ run command |
| `explanation.md` | strict flag ဇယား၊ Mermaid figure နှစ်ခု၊ run နိုင်သော code နှင့် error output |
| `exercise.md` | ကိုယ်တိုင် ရေးရမည့် လေ့ကျင့်ခန်း ခြောက်ခု |
| `solution.md` | လေ့ကျင့်ခန်း တစ်ခုစီ၏ အဖြေ နှင့် ရှင်းလင်းချက် |
| `lab.ts` | စမ်းသပ်မှု အလိုအလျောက် run သည့် script |
| `vocabulary.md` | ဤ module ၏ အဓိက ဝေါဟာရများနှင့် မြန်မာ ရှင်းလင်းချက် |
| `quiz.md` | ကိုယ်တိုင် စစ်ဆေးရန် မေးခွန်း ခြောက်ခုနှင့် အဖြေ ရှင်းလင်းချက် |

## Run လုပ်ခြင်း

```bash
node modules/17_strict_mode_and_tooling/lab.ts
```

lab သည် လေ့ကျင့်ခန်း တစ်ခုစီကို စမ်းသပ်ပြီး အောင်မြင်လျှင် `[PASS]` လိုင်း
ခြောက်လိုင်းနှင့် အဆုံးသတ် လိုင်းတစ်လိုင်း ထုတ်သည်။ `lab.ts` ထဲရှိ
`@ts-expect-error` ဖိနှိပ်ချက်ကို repo root မှ အောက်ပါ command ဖြင့်
အတည်ပြုနိုင်သည် —

```bash
./shared/node_modules/.bin/tsc --noEmit --types node --typeRoots ./shared/node_modules/@types modules/17_strict_mode_and_tooling/lab.ts
```

## လိုအပ်ချက်

- Node.js 22.6 အထက် (`node file.ts` ဖြင့် run ရန်)
- Dependencies များ (`typescript` 7.x, `zod` 4.x, `@types/node`) ကို `shared/node_modules` တွင်
  ထည့်သွင်းပြီးဖြစ်ပြီး module folder အတွင်း `node_modules` symlink ဖြင့် ချိတ်ဆက်ထားသည်။
  အသစ်ပြန်ထည့်လိုလျှင် `cd shared && npm install` ဖြင့် ပြုလုပ်နိုင်သည်။
