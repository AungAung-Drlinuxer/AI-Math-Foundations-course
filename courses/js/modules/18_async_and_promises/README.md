# Module 18 — Async နှင့် Promise ကို Type ပေးခြင်း

`async` function နှင့် `Promise` များကို TypeScript ဖြင့် မည်သို့ type ပေးရမည်ကို
လေ့လာမည်။ `Promise<T>` ၏ type parameter၊ `await` ဖြင့် unwrap လုပ်ခြင်း၊
`Promise.all` ၏ tuple type၊ rejection ကို `unknown` အဖြစ် ကိုင်တွယ်ခြင်းနှင့်
result union ဖြင့် typed error path ဖန်တီးခြင်း တို့ ပါဝင်သည်။

## ဤ module ပြီးဆုံးလျှင် လုပ်နိုင်လာမည့် အရာများ

- `async` function ၏ return type ကို အမြဲ `Promise<T>` အဖြစ် ရှင်းပြနိုင်မည်။
- `await` လုပ်ပြီးနောက် ရလာသော တန်ဖိုးသည် `T` ဖြစ်ကြောင်း ပြသနိုင်မည်။
- `Promise.all` ဖြင့် tuple type ကို ထိန်းသိမ်းနိုင်မည်။
- `catch` ထဲတွင် `unknown` ကို `instanceof Error` ဖြင့် narrow လုပ်နိုင်မည်။
- မျှော်လင့်နိုင်သော failure အတွက် result union ပြန်သော async function ရေးနိုင်မည်။

ဤ module ကို မလေ့လာမီ Part 1 — JavaScript Foundations (modules 00–05) ကို
ပြီးစီးထားရမည်။ ဤ module ပြီးလျှင် MCP Full Course
(`~/Documents/MCP-Engineering-course`) တွင် ဆက်လက် လေ့လာနိုင်သည်။

## သင်ခန်းစာ စာရင်း

1. ပြဿနာ — `await` မလုပ်သော Promise သည် အလုပ်မလုပ်သေးပါ
2. `Promise<T>` — type parameter သည် resolve ဖြစ်သော တန်ဖိုး၏ type
3. `await` က `Promise<T>` ကို unwrap လုပ်ခြင်း
4. `Promise.all` နှင့် tuple type
5. Rejection ကို ကိုင်တွယ်ခြင်း — `error` သည် `unknown`
6. Result union ဖြင့် typed error path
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
| `lab.ts` | async function ခြောက်ခုနှင့် စမ်းသပ်မှု အလိုအလျောက် run သည့် script |
| `vocabulary.md` | ဤ module ၏ အဓိက ဝေါဟာရများနှင့် မြန်မာ ရှင်းလင်းချက် |
| `quiz.md` | ကိုယ်တိုင် စစ်ဆေးရန် မေးခွန်း ခြောက်ခုနှင့် အဖြေ ရှင်းလင်းချက် |

## Run လုပ်ခြင်း

```bash
node modules/18_async_and_promises/lab.ts
```

lab ၏ `main()` သည် async function ဖြစ်ပြီး လေ့ကျင့်ခန်း တစ်ခုစီကို `await` ဖြင့်
စမ်းသပ်သည်။ အောင်မြင်လျှင် `[PASS]` လိုင်း ခြောက်လိုင်းနှင့် အဆုံးသတ် လိုင်းတစ်လိုင်း
ထုတ်သည်။ မအောင်မြင်လျှင် `AssertionError` ဖြင့် ရပ်တန့်သည်။

## လိုအပ်ချက်

- Node.js 22.6 အထက် (`node file.ts` ဖြင့် run ရန်)
- Dependencies များ (`typescript` 7.x, `zod` 4.x, `@types/node`) ကို `shared/node_modules` တွင်
  ထည့်သွင်းပြီးဖြစ်ပြီး module folder အတွင်း `node_modules` symlink ဖြင့် ချိတ်ဆက်ထားသည်။
  အသစ်ပြန်ထည့်လိုလျှင် `cd shared && npm install` ဖြင့် ပြုလုပ်နိုင်သည်။
