# Module 04 — Exercises

လေ့ကျင့်ခန်း ၄ ခုလုံးသည် JavaScript (Node v26.10.0) ဖြင့် ဖြေနိုင်သည်။ Python lab (`lab.py`) တွင် သဘောတရားတူ simulation အဖြေများ ရှိပြီး solution.md တွင် တကယ် run ရလဒ်များ ဖော်ပြထားသည်။ မိမိကိုယ်တိုင် အရင်ရေးပြီးမှ solution ကို ကြည့်ရန် အကြံပြုသည်။

## Exercise 1 — event loop output order

`code/src/event-loop-demo.js` ကို run မီ output အစဉ်ကို စာရွက်ပေါ်တွင် ခန့်မှန်းရေးပြီးမှ တကယ် run ရလဒ်ဖြင့် တိုက်စစ်ရမည်။

လိုအပ်ချက် —

1. Sync log၊ `setTimeout(fn, 0)`၊ `Promise.resolve().then`၊ `queueMicrotask` တို့ ရောထားသည့် script ၏ output အစဉ်ကို မှန်ကန်စွာ ခန့်မှန်းရမည်။
2. Task တစ်ခုအတွင်းမှ ထည့်သည့် microtask သည် နောက် task မတိုင်မီ run ကြောင်း ရှင်းပြနိုင်ရမည်။
3. `node:assert/strict` ၏ `deepEqual` ဖြင့် အစဉ်ကို programmatic စစ်ရမည်။

အဆင့်များ —

1. ဖိုင်ကို ဖတ်ပြီး log တစ်ခုချင်းစီ၏ အမျိုးအစား (sync/microtask/task) ခွဲခြားရမည်။
2. စာရွက်ပေါ်တွင် အစဉ်ရေးပြီးမှ `node src/event-loop-demo.js` run ရမည်။
3. ခန့်မှန်းချက်နှင့် တကယ်ရလဒ် ကွဲလျှင် event loop စည်းမျဉ်း (microtask priority) ဖြင့် ပြန်ရှင်းရမည်။

အောင်မြင်မှုကို စစ်သည့် နည်းလမ်း — Output သည် `1 sync start` မှ `8 task B` အထိ အစဉ်တကျ ဖြစ်ပြီး နောက်ဆုံးလိုင်း `EVENT-LOOP-ORDER-OK` ပေါ်လာရမည်။ Assert ကျလျှင် ခန့်မှန်းချက် မှားကြောင်း သိရမည်။

## Exercise 2 — wrap a callback into a Promise

Error-first callback API တစ်ခုကို Promise အဖြစ် wrap လုပ်ပြီး `.then` chain ဖြင့် ဆက်စပ်အလုပ် လုပ်ရမည်။

လိုအပ်ချက် —

1. `readFileFake(name, cb)` ကဲ့သို့ `(err, data)` callback API ကို `new Promise` ဖြင့် wrap ရမည် — `err ? reject(err) : resolve(data)`။
2. Chain သုံးဆင့် — delay ပြီး value ထုတ်၊ နှစ်ဆတိုး၊ label တပ် — ဖြင့် `value=20` ရရမည်။
3. Rejection သည် intermediate `.then` များကို ကျော်ပြီး `.catch` ထံ ရောက်ကြောင်း ပြရမည်။

အဆင့်များ —

1. `code/src/promises-demo.js` ကို ဖတ်ပြီး wrap function ၏ ပုံစံကို နားလည်ရမည်။
2. မိမိကိုယ်တိုင် fake callback API တစ်ခု (ဥပမာ `fetchUserFake(id, cb)`) ရေးပြီး wrap ရမည်။
3. `node src/promises-demo.js` run ၍ ရလဒ်တိုက်ရမည်။

အောင်မြင်မှုကို စစ်သည့် နည်းလမ်း — `WRAP callback -> Promise = contents of notes.txt`၊ `CHAIN value=20`၊ `FETCH-LIKE ok=false -> HTTP 404` တို့ ပေါ်လာပြီး `PROMISES-DEMO-OK` ဖြင့် ဆုံးရမည်။

## Exercise 3 — combinator fan-out batch

Fake task သုံးခု (အောင်နှစ်ခု၊ အမြဲပျက်တစ်ခု) ဖြင့် batch runner တစ်ခု တည်ဆောက်ရမည် — `Promise.all` နှင့် `Promise.allSettled` ၏ ကွာခြားချက်ကို လက်တွေ့ ပြရမည်။

လိုအပ်ချက် —

1. `Promise.all` သည် ပျက်သည့် task တစ်ခုကြောင့် batch တစ်ခုလုံး reject ဖြစ်ကြောင်း ပြရမည်။
2. `Promise.allSettled` သည် `{status, value/reason}` array ပြန်ပြီး fulfilled ၂ ခု၊ rejected ၁ ခု ခွဲခြားရမည်။
3. `Promise.race` ၏ winner နှင့် `Promise.any` ၏ first-success ကို သီးခြား ပြရမည် — any တွင် အားလုံးပျက်လျှင် `AggregateError` ရမည်။

အဆင့်များ —

1. `code/src/tasks.js` မှ `makeTask(name, ms, failTimes)` ကို import ရမည်။
2. `code/src/task-runner.js` ၏ `runBatch` ကို ဖတ်ပြီး မိမိဘာသာ ပြန်ရေးရမည်။
3. `node src/combinators-demo.js` နှင့် `node src/task-runner.js` run ၍ ရလဒ်တိုက်ရမည်။

အောင်မြင်မှုကို စစ်သည့် နည်းလမ်း — `SETTLED: 2 ok, 1 failed` နှင့် `ALL fail-fast -> x: transient failure (attempt 1)` ပေါ်လာရမည်။ Task-runner သည် `TASK-RUNNER-OK` ဖြင့် ဆုံးရမည်။

## Exercise 4 — custom error, cause chain, retry with backoff

Transient failure ရှိသည့် fake task ကို retry with backoff ဖြင့် ပြန်ကြိုးစားစေပြီး error context ကို ထိန်းသိမ်းရမည်။

လိုအပ်ချက် —

1. `class ValidationError extends Error` ကဲ့သို့ custom Error တစ်ခု ရေးပြီး `name`/field သတ်မှတ်ရမည်။
2. Error wrap လုပ်ရာတွင် `new Error(msg, { cause: err })` ဖြင့် မူရင်း error ကို ထိန်းရမည်။
3. `retryWithBackoff(fn, {retries, baseMs})` — `baseMs * 2^(attempt-1)` schedule၊ retries ကုန်လျှင် rethrow။
4. ပထမ ၂ ကြိမ်ပျက်ပြီး တတိယကြိမ်အောင်သည့် task ဖြင့် attempts=3 ရကြောင်း စစ်ရမည်။

အဆင့်များ —

1. `code/src/tasks.js` ၏ `retryWithBackoff` ကို ဖတ်ပြီး loop + try/catch + delay ပုံစံကို နားလည်ရမည်။
2. `onRetry` callback ဖြင့် backoff schedule (10ms, 20ms) ကို log ထုတ်ရမည်။
3. `node src/errors-demo.js` run ၍ ရလဒ်တိုက်ရမည်။

အောင်မြင်မှုကို စစ်သည့် နည်းလမ်း — `RETRY attempt 1 failed -> wait 10ms`၊ `RETRY attempt 2 failed -> wait 20ms`၊ `RETRY success attempts=3`၊ `CAUSE inner: config-read: transient failure (attempt 1)` ပေါ်လာပြီး `ERRORS-DEMO-OK` ဖြင့် ဆုံးရမည်။
