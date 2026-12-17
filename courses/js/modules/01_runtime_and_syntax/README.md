# Module 01 — Runtime နှင့် Syntax အခြေခံ

ဤ module သည် **JavaScript Foundations: From Zero to MCP-Ready** (မြန်မာ — JavaScript အခြေခံ — သုညမှ MCP အဆင့်သို့) ၏ ပထမဆုံး နည်းပညာ module ဖြစ်သည်။ JavaScript ဆိုသည်မှာ အဘယ်နည်း၊ မည်သို့ run သနည်း၊ variable များကို မည်သို့ ကြေညာသနည်း၊ data type များနှင့် typeof၊ operator များနှင့် type coercion — ဤအခြေခံ ၅ ခုသည် နောက် module အားလုံး၏ အုတ်မြစ် ဖြစ်သည်။

## ရည်ရွယ်ချက်

- JavaScript ကို language spec, engine, host environment ဟူ၍ အလွှာ ၃ ခု ခွဲမြင်တတ်ရန်။
- JavaScript run နည်း ၄ မျိုးကို သိပြီး Node script ဖြင့် code run တတ်ရန်။
- let/const/var ၏ scope နှင့် reassignment ကွာခြားချက်ကို နားလည်ရန်။
- Primitive နှင့် object ၏ memory သဘောတရား၊ typeof ၏ ရလဒ်များကို သိရန်။
- Operator များ၏ implicit coercion ကို နားလည်ပြီး explicit conversion ကို အသုံးပြုတတ်ရန်။

## Prerequisite

Module 00 ပြီးမြောက်ရမည် — Node v26.10.0 နှင့် Python 3.12 environment အဆင်သင့် ဖြစ်ရမည် (`node modules/00_getting_started/check_environment.js` → `ENV-OK`)။ Programming အခြေခံ (variable, function) သိထားရမည်။

## အကြောင်းအရာ စာရင်း (01.1–01.5)

1. 01.1 What Is JavaScript — language + engine + ecosystem၊ ECMAScript vs JavaScript၊ multi-paradigm
2. 01.2 Running JavaScript — browser console, Node REPL, script file, `node -e`၊ strict/sloppy mode
3. 01.3 Variables: let, const, var — block scope, function scope, hoisting preview, TDZ
4. 01.4 Data Types and typeof — primitive/object, reference semantics, null quirk, number gotchas
5. 01.5 Operators and Type Coercion — `+` trap, `==` vs `===`, truthy/falsy, short-circuit, chapter checkpoint

## Exercise ၄ ခု၏ ရည်ရွယ်ချက်

1. **Exercise 1** — JavaScript ၏ အလွှာ ၃ ခု (language/engine/host) ကို ခွဲခြားဖော်ပြပြီး multi-paradigm ဥပမာ run ခြင်း။
2. **Exercise 2** — let/const/var scope ကွာခြားချက်နှင့် var loop bug ကို ပြသခြင်း။
3. **Exercise 3** — typeof ဇယားနှင့် reference semantics ကို စစ်ဆေးခြင်း။
4. **Exercise 4** — Coercion ဇယားတွက်ပြီး validation ဖြင့် calculator checkpoint ပြီးမြောက်ခြင်း။

## ဖိုင်စာရင်း

| ဖိုင် | တာဝန် |
|---|---|
| `README.md` | ဤဖိုင် — module မိတ်ဆက် |
| `explanation.md` | 8-part သင်ခန်းစာ |
| `exercise.md` | Exercise ၄ ခု |
| `solution.md` | အဖြေ ၄ ခု — တကယ် run ရလဒ်များ |
| `lab.py` | Offline Python lab (stdlib သာ) |
| `vocabulary.md` | Technical term များ |
| `quiz.md` | MCQ မေးခွန်း ၆ ခု |
| `code/package.json` | ESM project (`"type": "module"`, dependency မလို) |
| `code/src/*.js` | JavaScript demo ၈ ဖိုင် |

Code ဖိုင်များ — `hello.js`, `environments.js`, `multi-paradigm.js`, `variables.js`, `types.js`, `operators.js`, `validate.js`, `calculator.js`။

## Lab ကို run ခြင်း

```bash
cd /home/aungaung/Documents/JavaScript-Foundations-course
python3 modules/01_runtime_and_syntax/lab.py
```

ရလဒ်သည် `[OK] exercise_N` လိုင်း ၄ ခုနှင့် `[PASS] All 4/4 exercises passed successfully.` ဖြင့် ဆုံးရမည်။ Network မလိုပါ။

Code demo များ run ရန် —

```bash
export PATH="$HOME/.asdf/shims:$PATH"
cd modules/01_runtime_and_syntax/code
node src/hello.js
node src/variables.js
node src/types.js
node src/operators.js
node src/calculator.js
```

ဤ course ၏ သမိုင်းအချက်များနှင့် နည်းပညာဖော်ပြချက်များကို စစ်ဆေးထားသည်။ သို့သော် library version နှင့် API များသည် ပြောင်းလဲနိုင်သဖြင့် run မီ မိမိ version ၏ official documentation ကို စစ်ပါ။
