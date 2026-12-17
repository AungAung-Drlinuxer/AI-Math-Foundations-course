# Module 08 — အခြေခံ type များနှင့် annotation

ဤ module တွင် TypeScript ၏ အခြေခံ type စကားလုံးများကို လေ့လာသည် — primitive
type များ, `void`/`never`, array, tuple, `readonly`, object type နှင့် `any`
နှင့် `unknown` တို့၏ ကွာခြားချက် ဖြစ်သည်။ ဤ စကားလုံးများသည် ဖိုင် တစ်ခုစီ၏
အခြေခံ ဝေါဟာရ ဖြစ်သဖြင့် နောက်ပိုင်း module များအားလုံးတွင် ထပ်ခါတလဲလဲ
သုံးမည်။

## ဤ module ပြီးဆုံးလျှင် လုပ်နိုင်လာမည့် အရာများ

- primitive type များကို variable နှင့် function signature တွင် annotate လုပ်နိုင်မည်။
- `void` နှင့် `never` ကို function ၏ return အပြုအမူအလိုက် ရွေးနိုင်မည်။
- array, tuple နှင့် `readonly` array ၏ ကွာခြားချက်ကို ရှင်းပြနိုင်မည်။
- object type, optional property နှင့် excess property checking ကို သုံးနိုင်မည်။
- `unknown` ကို မစစ်မီ မဖတ်ရန် လိုအပ်ကြောင်း ရှင်းပြနိုင်မည်။

## သင်ခန်းစာ စာရင်း

1. ပြဿနာ — type မရှိသော variable သည် ဘာကို လက်ခံမည်ကို မသိပါ
2. primitive စကားလုံးများနှင့် `null`, `undefined`
3. `void` နှင့် `never` — return အပြုအမူကို ဖော်ပြခြင်း
4. array, tuple နှင့် `readonly` array
5. object type, optional property နှင့် structural typing
6. `any` နှင့် `unknown` — လွတ်မြောက်ရာ လမ်းနှစ်ခု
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
node modules/08_basic_types/lab.ts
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
