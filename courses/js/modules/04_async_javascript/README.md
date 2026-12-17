# Module 04 — Async JavaScript — Event Loop၊ Promise နှင့် async/await

ဤ module သည် **JavaScript Foundations: From Zero to MCP-Ready** (မြန်မာ — JavaScript အခြေခံ — သုညမှ MCP အဆင့်သို့) ၏ စတုတ္ထအခန်း ဖြစ်သည်။ JavaScript သည် thread တစ်ခုတည်းဖြင့် run သော်လည်း network request ထောင်ပေါင်းများစွာကို တစ်ပြိုင်နက် ကိုင်တွယ်နိုင်ပုံ၊ Promise နှင့် async/await ဖြင့် asynchronous code ကို ဖတ်လွယ်အောင် ရေးပုံ၊ parallel fan-out နှင့် error handling ပုံစံများကို လေ့လာမည် ဖြစ်သည်။ ဤအခြေခံသည် MCP tool call round-trip များကို နားလည်ရန် မရှိမဖြစ် လိုအပ်သည်။

## ရည်ရွယ်ချက်

- Synchronous နှင့် asynchronous execution ၏ ကွာခြားချက်ကို ရှင်းပြနိုင်ရန်။
- Call stack, task queue, microtask queue နှင့် event loop ၏ အလုပ်လုပ်ပုံကို သိရန်။
- Callback ကို Promise အဖြစ် wrap လုပ်ပြီး `.then` chain ဖြင့် ဆက်စပ် အလုပ်လုပ်ရန်။
- async/await ဖြင့် top-to-bottom ဖတ်ရလွယ်သော async code ရေးရန်။
- `Promise.all` / `allSettled` / `race` / `any` ၏ policy ကွာခြားချက်ကို မှန်ကန်စွာ ရွေးသုံးရန်။
- Unhandled rejection, custom Error, cause chain, retry with backoff တို့ဖြင့် error handling ခိုင်မာစေရန်။

## Prerequisite

Module 01–03 ပြီးစီးထားရမည် — function, closure, scope, object/array, ES module (`import`/`export`) တို့ကို သုံးတတ်ရမည်။ Node v26.10.0 (asdf shim) ထည့်သွင်းထားရမည်။

## အကြောင်းအရာ စာရင်း (syllabus 04.1–04.5)

1. 04.1 Callbacks and the Event Loop — sync vs async, callback, call stack/task queue, main thread ကို မပိတ်ရ
2. 04.2 Promises Fundamentals — state ၃ ခု, callback wrapping, `.then` chaining, fetch pattern
3. 04.3 async/await — async return value, await flow, try/catch, sequential vs parallel
4. 04.4 Promise Combinators — all, allSettled, race, any, production fan-out
5. 04.5 Error Handling in Async Code — unhandled rejection, custom Error, cause, retry with backoff

## Exercise ၄ ခု၏ ရည်ရွယ်ချက်

1. **Exercise 1** — Event loop ၏ output အစဉ်ကို ခန့်မှန်းပြီး တကယ် run ရလဒ်ဖြင့် စစ်ခြင်း။
2. **Exercise 2** — Callback API ကို Promise အဖြစ် wrap လုပ်ပြီး chain ဖြင့် ဆက်စပ်ခြင်း။
3. **Exercise 3** — Combinator လေးမျိုး၏ policy ကို ခွဲခြားပြီး fan-out batch တစ်ခု တည်ဆောက်ခြင်း။
4. **Exercise 4** — Custom Error, cause chain နှင့် exponential backoff retry ရေးခြင်း။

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
| `code/` | JavaScript ESM project — async task runner demo |

`code/src/` ၏ entry point များ — `tasks.js` (fake async task library)၊ `event-loop-demo.js`၊ `promises-demo.js`၊ `async-await-demo.js`၊ `combinators-demo.js`၊ `errors-demo.js`၊ `task-runner.js` (module project — Promise.all/allSettled + retry with backoff)။ Dependency မလိုပါ — Node built-in သာ သုံးသည်။ Server/port မဖွင့်ပါ — demo အားလုံး in-process ပြီးဆုံးသည်။

## Lab ကို run ခြင်း

```bash
cd /home/aungaung/Documents/JavaScript-Foundations-course
python3 modules/04_async_javascript/lab.py
```

ရလဒ်သည် `[OK] exercise_N` လိုင်း ၄ ခုနှင့် `[PASS] All 4/4 exercises passed successfully.` ဖြင့် ဆုံးရမည်။ Network မလိုပါ။

JavaScript code ကို စစ်ရန် —

```bash
export PATH="$HOME/.asdf/shims:$PATH"
cd modules/04_async_javascript/code
node src/event-loop-demo.js
node src/promises-demo.js
node src/async-await-demo.js
node src/combinators-demo.js
node src/errors-demo.js
node src/task-runner.js
```

ဖိုင်တိုင်းသည် နောက်ဆုံးလိုင်းတွင် `*-OK` marker ထုတ်ပြီး exit code 0 ဖြင့် ပြီးရမည်။

ဤ course ၏ သမိုင်းအချက်များနှင့် နည်းပညာဖော်ပြချက်များကို စစ်ဆေးထားသည်။ သို့သော် library version နှင့် API များသည် ပြောင်းလဲနိုင်သဖြင့် run မီ မိမိ version ၏ official documentation ကို စစ်ပါ။
