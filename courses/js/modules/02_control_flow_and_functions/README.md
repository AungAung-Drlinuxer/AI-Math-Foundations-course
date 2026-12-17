# Module 02 — Control Flow နှင့် Functions

ဤ module သည် **JavaScript Foundations: From Zero to MCP-Ready** (မြန်မာ — JavaScript အခြေခံ — သုညမှ MCP အဆင့်သို့) ၏ ဒုတိယ အခန်း ဖြစ်သည်။ Program တစ်ခု ဆုံးဖြတ်ချက် ချပုံ (conditionals)၊ အလုပ် ထပ်လုပ်ပုံ (loops)၊ အပြုအမူ ထုပ်ပိုးပုံ (functions)၊ variable မြင်နိုင်မှုနှင့် မှတ်ဉာဏ် (scope, closure, hoisting) တို့ကို လေ့လာမည် ဖြစ်သည်။ ဤအခြေခံများသည် MCP client ၏ debounce၊ rate limit၊ tool argument validation တို့၏ တိုက်ရိုက် အခြေခံ ဖြစ်သည်။

## ရည်ရွယ်ချက်

- `===`, `==`, `Object.is` ၏ ကွာခြားချက်များကို ရှင်းပြနိုင်ရန်။
- Reference equality — object နှစ်ခု contents တူသော်လည်း `===` false ဖြစ်ရခြင်းကို နားလည်ရန်။
- `if`/`else`, `switch`, ternary, guard clause တို့ကို နေရာအလိုက် သုံးတတ်ရန်။
- `for`, `while`, `do...while`, `for...of`, `for...in`, `break`, `continue` ကို သုံးတတ်ရန်။
- Function declaration, expression, arrow, rest parameter တို့၏ ကွာခြားချက်ကို သိရန်။
- Lexical scope, closure, hoisting, TDZ ကို ရှင်းပြနိုင်ရန်။
- Console calculator နှင့် closure counter project နှစ်ခုကို run နိုင်ရန်။

## Prerequisite

Module 00 နှင့် Module 01 ပြီးစီးထားရမည် — Node v26.10.0 ထည့်သွင်းထားပြီး variable (`let`/`const`/`var`)၊ data type၊ `typeof`၊ operator အခြေခံများ သိထားရမည်။

## အကြောင်းအရာ စာရင်း (syllabus 02.1–02.5)

1. 02.1 Strict Equality and Comparison — `===`, `Object.is`, reference equality, relational operators
2. 02.2 Conditionals and Control Flow — `if`/`else`, `switch`, ternary, truthy checks, optional chaining
3. 02.3 Loops and Iteration — `for`, `while`, `do...while`, `for...of`, `for...in`, `break`/`continue`
4. 02.4 Functions: Declarations and Expressions — declaration, expression, arrow, rest, return
5. 02.5 Scope, Closures, and Hoisting — lexical scope, closure, once pattern, hoisting, TDZ, scope chain

## Exercise ၄ ခု၏ ရည်ရွယ်ချက်

1. **Exercise 1** — equality စည်းမျဉ်းများ (strict, loose, Object.is, reference) ကို Python ဖြင့် simulate စစ်ခြင်း။
2. **Exercise 2** — console calculator ၏ guard clause နှင့် dispatch logic ကို ရေးခြင်း။
3. **Exercise 3** — closure counter နှင့် once pattern ကို Python closure ဖြင့် တည်ဆောက်ခြင်း။
4. **Exercise 4** — hoisting, TDZ, scope chain နှင့် var loop bug ကို simulate စစ်ခြင်း။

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
| `code/` | JavaScript project — calculator + closure counter |

`code/src/` ၏ ဖိုင်များ — `comparison.js` (equality)၊ `conditionals.js` (branching + guard)၊ `loops.js` (iteration)၊ `functions.js` (function ပုံစံများ)၊ `calculator.js` (project ၁)၊ `closure-counter.js` (project ၂ — counter, once, debounce preview)၊ `scope-hoisting.js` (hoisting/TDZ/loop bug)။ Dependency မလိုပါ — Node built-in (`node:assert`) သာ သုံးသည်။

## Lab ကို run ခြင်း

```bash
cd /home/aungaung/Documents/JavaScript-Foundations-course
python3 modules/02_control_flow_and_functions/lab.py
```

ရလဒ်သည် `[OK] exercise_N` လိုင်း ၄ ခုနှင့် `[PASS] All 4/4 exercises passed successfully.` ဖြင့် ဆုံးရမည်။ Network မလိုပါ။

JavaScript code ကို run ရန် —

```bash
export PATH="$HOME/.asdf/shims:$PATH"
cd modules/02_control_flow_and_functions/code
node src/calculator.js
node src/closure-counter.js
```

ဖိုင်တိုင်းသည် in-process ပြီးဆုံးသည် — server မပါ၊ port မဖွင့်ပါ။ Debounce demo သည် injectable fake clock ဖြင့် run သဖြင့် စောင့်ဆိုင်းချိန် မလိုပါ။

ဤ course ၏ သမိုင်းအချက်များနှင့် နည်းပညာဖော်ပြချက်များကို စစ်ဆေးထားသည်။ သို့သော် library version နှင့် API များသည် ပြောင်းလဲနိုင်သဖြင့် run မီ မိမိ version ၏ official documentation ကို စစ်ပါ။
