# Module 19 — Zod ဖြင့် Runtime Validation

TypeScript ၏ type များသည် compile ချိန်တွင်သာ ရှိသည်။ HTTP request, `JSON.parse`,
environment variable, file content ကဲ့သို့သော ပြင်ပမှ ဝင်လာသော data များကို type က
မစစ်နိုင်ပါ။ ထို နယ်စပ်များတွင် Zod schema ဖြင့် runtime validation လုပ်ပြီး
schema မှ `z.infer` ဖြင့် static type ကို တိုက်ရိုက် ရယူသည့် ပုံစံကို လေ့လာမည်။

## ဤ module ပြီးဆုံးလျှင် လုပ်နိုင်လာမည့် အရာများ

- Type erasure ကြောင့် runtime validation လိုအပ်ရခြင်း အကြောင်းကို ရှင်းပြနိုင်မည်။
- `z.object`, `z.string`, `z.number`, `z.enum`, `z.optional` ဖြင့် schema ရေးနိုင်မည်။
- `z.infer<typeof Schema>` ဖြင့် static type ကို schema မှ ရယူနိုင်မည်။
- `parse` နှင့် `safeParse` ၏ ကွာခြားချက်ကို ရွေးချယ်နိုင်မည်။
- API boundary တွင် တစ်ကြိမ်သာ စစ်ပြီး အတွင်းပိုင်းသို့ typed data ပို့နိုင်မည်။

ဤ module ကို မလေ့လာမီ Part 1 — JavaScript Foundations (modules 00–05) ကို
ပြီးစီးထားရမည်။ ဤ module ပြီးလျှင် MCP Full Course
(`~/Documents/MCP-Engineering-course`) တွင် ဆက်လက် လေ့လာနိုင်သည်။

## သင်ခန်းစာ စာရင်း

1. ပြဿနာ — `as` cast သည် ဘာမှ မစစ်ပါ
2. Zod schema နှင့် `z.infer` — validator နှင့် type တစ်ခုတည်းမှ
3. `parse` နှင့် `safeParse` — throw သို့မဟုတ် result
4. Shape ကို တိကျစေခြင်း — optional, default, coerce, strict, nested
5. API boundary pattern — နယ်စပ်တွင် တစ်ကြိမ်သာ စစ်ခြင်း
6. သတိပြုရန်
7. ကိုယ်တိုင် စစ်ဆေးရန် မေးခွန်း ၄ ခု
8. AI နှင့် ဆက်စပ်မှု — MCP course နှင့် ချိတ်ဆက်မှု

## ဖိုင်တစ်ခုစီ၏ အခန်းကဏ္ဍ

| ဖိုင် | အခန်းကဏ္ဍ |
|---|---|
| `README.md` | module ၏ ရည်မှန်းချက်၊ သင်ခန်းစာ စာရင်း၊ run command |
| `explanation.md` | အယူအဆ ရှင်းလင်းချက်၊ ဇယား၊ Mermaid figure နှစ်ခု၊ run နိုင်သော code |
| `exercise.md` | ကိုယ်တိုင် ရေးရမည့် လေ့ကျင့်ခန်း ခြောက်ခု |
| `solution.md` | လေ့ကျင့်ခန်း တစ်ခုစီ၏ အဖြေ နှင့် ရှင်းလင်းချက် |
| `lab.ts` | schema များ၊ function ခြောက်ခုနှင့် စမ်းသပ်မှု အလိုအလျောက် run သည့် script |
| `vocabulary.md` | ဤ module ၏ အဓိက ဝေါဟာရများနှင့် မြန်မာ ရှင်းလင်းချက် |
| `quiz.md` | ကိုယ်တိုင် စစ်ဆေးရန် မေးခွန်း ခြောက်ခုနှင့် အဖြေ ရှင်းလင်းချက် |

## Run လုပ်ခြင်း

```bash
node modules/19_runtime_validation_zod/lab.ts
```

lab သည် `shared/node_modules` တွင် ထည့်ထားသော `zod` package ကို `import { z } from "zod"` ဖြင့်
သုံးသည်။ လေ့ကျင့်ခန်း တစ်ခုစီကို စမ်းသပ်ပြီး အောင်မြင်လျှင် `[PASS]` လိုင်း
ခြောက်လိုင်းနှင့် အဆုံးသတ် လိုင်းတစ်လိုင်း ထုတ်သည်။ မအောင်မြင်လျှင်
`AssertionError` ဖြင့် ရပ်တန့်သည်။

## လိုအပ်ချက်

- Node.js 22.6 အထက် (`node file.ts` ဖြင့် run ရန်)
- Dependencies များ (`typescript` 7.x, `zod` 4.x, `@types/node`) ကို `shared/node_modules` တွင်
  ထည့်သွင်းပြီးဖြစ်ပြီး module folder အတွင်း `node_modules` symlink ဖြင့် ချိတ်ဆက်ထားသည်။
  အသစ်ပြန်ထည့်လိုလျှင် `cd shared && npm install` ဖြင့် ပြုလုပ်နိုင်သည်။
