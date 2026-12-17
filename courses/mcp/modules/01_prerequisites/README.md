# Module 01 — Prerequisites: JS/TS/Node/Express

ဤ module သည် **MCP Full Course: Build AI Apps with TypeScript** ၏ prerequisite အခန်း ဖြစ်သည်။ MCP server များကို TypeScript ဖြင့် တည်ဆောက်မည် ဖြစ်၍ JavaScript ၏ အခြေခံ သဘောတရား၊ TypeScript ၏ type system၊ Node.js runtime၊ Express.js framework၊ project ဖွဲ့စည်းပုံနှင့် configuration ဖိုင်များကို နားလည်ထားရမည်။ ဤအရာများကို သိပြီးသူသည် အပိုင်းအားလုံးကို အမြန် ပြန်လည် သုံးသပ်နိုင်ပြီး မသိသေးသူသည် အခြေခံမှ စတင် သင်ယူနိုင်သည်။

## ရည်ရွယ်ချက်

- JavaScript ၏ type coercion၊ truthiness၊ equality စည်းမျဉ်းများကို နားလည်ရန်။
- TypeScript ၏ interface, union, generic နှင့် strict mode ကို သုံးတတ်ရန်။
- Node.js ၏ module system (ESM) နှင့် runtime သဘောတရားကို သိရန်။
- Express ဖြင့် HTTP server တစ်ခု တည်ဆောက်ပြီး request/response cycle ကို နားလည်ရန်။
- `package.json` နှင့် `tsconfig.json` ၏ option များကို ဖတ်တတ်ရန်။
- Boilerplate code ၏ အပိုင်းတိုင်းကို ရှင်းပြနိုင်ရန်။

## Prerequisite

Module 00 ပြီးစီးထားရမည် — Node v26.10.0 နှင့် Python 3.12 ထည့်သွင်းထားပြီး shared workspace အဆင်သင့် ဖြစ်ရမည်။ Programming အခြေခံ (variable, function, loop) သိထားရမည်။

## အကြောင်းအရာ စာရင်း (syllabus 01.1–01.7)

1. 01.1 JavaScript Fundamentals — type, coercion, equality
2. 01.2 TypeScript Fundamentals — interface, union, generic, strict
3. 01.3 Node.js Basics — runtime, ESM, process
4. 01.4 Express.js Fundamentals — routing, middleware, JSON body
5. 01.5 Node.js Project Structure — src/, entry point, scripts
6. 01.6 package.json and tsconfig.json — dependency, compiler options
7. 01.7 Understanding Boilerplate Code — demo server ၏ အပိုင်းတိုင်း

## Exercise ၄ ခု၏ ရည်ရွယ်ချက်

1. **Exercise 1** — JavaScript type coercion စည်းမျဉ်းများကို simulate လုပ်ခြင်း။
2. **Exercise 2** — package.json dependency resolution (semver range) logic ရေးခြင်း။
3. **Exercise 3** — tsconfig.json option parsing နှင့် NodeNext import စည်းမျဉ်း စစ်ခြင်း။
4. **Exercise 4** — Express routing နှင့် zod validation ကို simulate လုပ်ခြင်း။

## ဖိုင်စာရင်း

| ဖိုင် | တာဝန် |
|---|---|
| `README.md` | ဤဖိုင် — module မိတ်ဆက် |
| `explanation.md` | 8-part သင်ခန်းစာ |
| `exercise.md` | Exercise ၄ ခု |
| `solution.md` | အဖြေ ၄ ခု — တကယ် run ရလဒ်များ |
| `lab.py` | Offline Python lab (stdlib သာ) |
| `vocabulary.md` | Technical term များ |
| `quiz.md` | MCQ မေးခွန်းများ |
| `code/` | TypeScript project — Express demo (port 3901) |

`code/` ၏ entry point များ — `src/demo.ts` (Express server + in-process client)၊ `src/coercion.ts` (coercion နမူနာ)၊ `src/manifest.ts` (package.json/tsconfig.json ဖတ်ခြင်း)။ `code/node_modules` သည် shared workspace သို့ symlink ဖြစ်ပြီးသား ဖြစ်သည်။

## Lab ကို run ခြင်း

```bash
cd /home/aungaung/Documents/MCP-Engineering-course
python3 modules/01_prerequisites/lab.py
```

ရလဒ်သည် `[OK] exercise_N` လိုင်း ၄ ခုနှင့် `[PASS] All 4/4 exercises passed successfully.` ဖြင့် ဆုံးရမည်။ Network မလိုပါ။

TypeScript code ကို စစ်ရန် —

```bash
export PATH="$HOME/.asdf/shims:$PATH"
cd modules/01_prerequisites/code
npx tsc --noEmit        # error 0 ဖြစ်ရမည်
npx tsx src/demo.ts     # Express demo — port 3901
```

Demo သည် server ကို script တစ်ခုတည်းတွင် start လုပ်ပြီး client run ပြီးလျှင် server ကို close လုပ်သည် — process ကျန်မနေပါ။

ဤ course ၏ သမိုင်းအချက်များနှင့် နည်းပညာဖော်ပြချက်များကို စစ်ဆေးထားသည်။ သို့သော် library version နှင့် API များသည် ပြောင်းလဲနိုင်သဖြင့် run မီ မိမိ version ၏ official documentation ကို စစ်ပါ။