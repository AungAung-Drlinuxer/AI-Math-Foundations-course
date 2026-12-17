# Module 16 — tsconfig နှင့် Compiler Options

ဤ module တွင် `tsconfig.json` ကို ဖတ်ပြီး ဘယ်ဖိုင် ပါဝင်မည်၊ ဘယ် path သို့ ထုတ်မည်၊
မည်သည့် option က မည်သည့် အကျိုးသက်ရောက်မှု ရှိသည်ကို တွက်ချက်နိုင်အောင် လေ့လာမည်။
`include`, `exclude`, `files` ၏ glob စည်းမျဉ်း၊ `extends` chain ၏ shallow merge၊
`paths` alias ဖြေရှာခြင်း နှင့် option များ မကိုက်ညီသောအခါ `tsc` က error ထုတ်လာပုံ
တို့ကို run နိုင်သော function များဖြင့် လေ့လာမည်။

## ဤ module ပြီးဆုံးလျှင် လုပ်နိုင်လာမည့် အရာများ

- `include`, `exclude`, `files` ကို အသုံးပြုပြီး program ထဲ ပါဝင်မည့် ဖိုင်ကို
  တွက်ချက်နိုင်မည်။
- `extends` chain ကို ဖြေရှာပြီး `compilerOptions` များ အဘယ်သို့ merge ဖြစ်သည်ကို
  ရှင်းပြနိုင်မည်။
- `paths` alias ကို ဖိုင် path သို့ ဖြေရှာနိုင်မည်။
- `target`, `module`, `moduleResolution`, `declaration`, `noEmit` တို့၏
  အကျိုးသက်ရောက်မှုကို ရှင်းပြနိုင်မည်။
- `tsc --showConfig` ၏ output ကို ဖတ်ပြီး CI နှင့် editor ကွာခြားမှုကို ရှာနိုင်မည်။

ဤ module ကို မလေ့လာမီ Part 1 — JavaScript Foundations (modules 00–05) ကို
ပြီးစီးထားရမည်။ ဤ module ပြီးလျှင် MCP Full Course
(`~/Documents/MCP-Engineering-course`) တွင် ဆက်လက် လေ့လာနိုင်သည်။

## သင်ခန်းစာ စာရင်း

1. ပြဿနာ — `include` မရှိသော project တွင် မလိုအပ်သော ဖိုင် ပါဝင်လာသည်
2. tsconfig ၏ နှစ်အလွှာ — ဖိုင် ရွေးချယ်ခြင်း နှင့် compiler option
3. ဖိုင် ရွေးချယ်ခြင်း — `files`, `include`, `exclude` စည်းမျဉ်းများ
4. `extends` — စည်းမျဉ်းကို မျှဝေခြင်း
5. `target`, `module`, `moduleResolution` — မကိုက်ညီသော သတ်မှတ်ချက်များ
6. `paths` နှင့် `baseUrl` — import specifier ကို ဖိုင် path သို့ ချိတ်ခြင်း
7. application config နှင့် library config
8. သတိပြုရန်
9. ကိုယ်တိုင် စစ်ဆေးရန် မေးခွန်း သုံးခု
9. AI နှင့် ဆက်စပ်မှု — MCP course နှင့် ချိတ်ဆက်မှု

## ဖိုင်တစ်ခုစီ၏ အခန်းကဏ္ဍ

| ဖိုင် | အခန်းကဏ္ဍ |
|---|---|
| `README.md` | module ၏ ရည်မှန်းချက်၊ သင်ခန်းစာ စာရင်း၊ run command |
| `explanation.md` | အယူအဆ ရှင်းလင်းချက်၊ option ဇယား၊ Mermaid figure နှစ်ခု၊ run နိုင်သော code |
| `exercise.md` | ကိုယ်တိုင် ရေးရမည့် လေ့ကျင့်ခန်း ခြောက်ခု |
| `solution.md` | လေ့ကျင့်ခန်း တစ်ခုစီ၏ အဖြေ နှင့် ရှင်းလင်းချက် |
| `lab.ts` | စမ်းသပ်မှု အလိုအလျောက် run သည့် script |
| `vocabulary.md` | ဤ module ၏ အဓိက ဝေါဟာရများနှင့် မြန်မာ ရှင်းလင်းချက် |
| `quiz.md` | ကိုယ်တိုင် စစ်ဆေးရန် မေးခွန်း ခြောက်ခုနှင့် အဖြေ ရှင်းလင်းချက် |

## Run လုပ်ခြင်း

```bash
node modules/16_tsconfig/lab.ts
```

lab သည် လေ့ကျင့်ခန်း တစ်ခုစီကို စမ်းသပ်ပြီး အောင်မြင်လျှင် `[PASS]` လိုင်း
ခြောက်လိုင်းနှင့် အဆုံးသတ် လိုင်းတစ်လိုင်း ထုတ်သည်။ မအောင်မြင်လျှင်
`AssertionError` ဖြင့် ရပ်တန့်သည်။

## လိုအပ်ချက်

- Node.js 22.6 အထက် (`node file.ts` ဖြင့် run ရန်)
- Dependencies များ (`typescript` 7.x, `zod` 4.x, `@types/node`) ကို `shared/node_modules` တွင်
  ထည့်သွင်းပြီးဖြစ်ပြီး module folder အတွင်း `node_modules` symlink ဖြင့် ချိတ်ဆက်ထားသည်။
  အသစ်ပြန်ထည့်လိုလျှင် `cd shared && npm install` ဖြင့် ပြုလုပ်နိုင်သည်။
