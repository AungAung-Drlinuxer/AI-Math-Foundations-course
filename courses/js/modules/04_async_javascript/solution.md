# Module 04 — Solutions

အောက်ပါ code များသည် `modules/04_async_javascript/code/src/` မှ ကောက်နုတ်ထားသော အဖြေများ ဖြစ်သည်။ Output အားလုံးသည် Node v26.10.0 ဖြင့် တကယ် run ရလဒ်များ ဖြစ်သည်။

Run command —

```bash
export PATH="$HOME/.asdf/shims:$PATH"
cd modules/04_async_javascript/code
node src/event-loop-demo.js
node src/promises-demo.js
node src/combinators-demo.js
node src/errors-demo.js
node src/task-runner.js
```

## Exercise 1 — event loop output order

`src/event-loop-demo.js` ၏ အဓိက အပိုင်း —

```javascript
const order = [];
const log = (label) => {
  order.push(label);
  console.log(label);
};

log("1 sync start");
setTimeout(() => log("5 task (setTimeout 0)"), 0);
Promise.resolve().then(() => log("3 microtask (Promise.then)"));
queueMicrotask(() => log("4 microtask (queueMicrotask)"));
log("2 sync end");

setTimeout(() => {
  log("6 task A");
  Promise.resolve().then(() => log("7 microtask inside task A"));
}, 0);
setTimeout(() => log("8 task B"), 0);
```

တကယ် run ရလဒ် —

```
1 sync start
2 sync end
3 microtask (Promise.then)
4 microtask (queueMicrotask)
5 task (setTimeout 0)
6 task A
7 microtask inside task A
8 task B
EVENT-LOOP-ORDER-OK
```

ရှင်းလင်းချက် — sync code (1, 2) သည် stack ပေါ်တွင် ချက်ချင်း run သည်။ Stack အလွတ်ဖြစ်မှ microtask (3, 4) ကို အရင် run ပြီး task (5) ဆက်သည်။ Task A (6) အတွင်းမှ microtask (7) သည် task B (8) မတိုင်မီ run သည် — microtask သည် task အသစ်မယူမီ အမြဲ ကုန်အောင် run ခံရသောကြောင့် ဖြစ်သည်။

## Exercise 2 — wrap a callback into a Promise

`src/promises-demo.js` ၏ wrapping နှင့် chaining အပိုင်း —

```javascript
function readFileFake(name, cb) {
  setTimeout(() => cb(null, `contents of ${name}`), 5);
}
const readAsync = (name) =>
  new Promise((resolve, reject) => {
    readFileFake(name, (err, data) => (err ? reject(err) : resolve(data)));
  });
const text = await readAsync("notes.txt");

const chained = await delay(5)
  .then(() => 10)
  .then((n) => n * 2)
  .then((n) => `value=${n}`);
```

တကယ် run ရလဒ် (`node src/promises-demo.js`) —

```
STATE fulfilled value = 42
STATE rejected reason = demo failure
STATE pending stays pending (no resolve callback)
WRAP callback -> Promise = contents of notes.txt
CHAIN value=20
FETCH-LIKE ok=true -> {"sum":7}
FETCH-LIKE ok=false -> HTTP 404
PROMISES-DEMO-OK
```

ရှင်းလင်းချက် — error-first callback `(err, data)` ကို `err ? reject(err) : resolve(data)` ဖြင့် Promise အဖြစ် ပြောင်းသည်။ `.then` chain သည် value ကို တစ်ဆင့်ချင်း ပြောင်းပြီး နောက်ဆုံး Promise ၏ fulfilled value ဖြစ်လာသည်။ Fetch-like response တွင် `ok` မစစ်ဘဲ parse လုပ်လျှင် 404 body ကို အောင်မြင်သယောင် ယူမိနိုင်သဖြင့် `response.ok` စစ်ခြင်းသည် မရှိမဖြစ် ဖြစ်သည်။

## Exercise 3 — combinator fan-out batch

`src/task-runner.js` ၏ batch runner —

```javascript
import { makeTask, retryWithBackoff } from "./tasks.js";

async function runBatch(label, tasks) {
  const t0 = Date.now();
  const results = await Promise.allSettled(tasks.map((t) => t()));
  const ok = results.filter((r) => r.status === "fulfilled");
  const failed = results.filter((r) => r.status === "rejected");
  console.log(`${label}: ${ok.length} ok, ${failed.length} failed (${Date.now() - t0}ms)`);
  return { ok: ok.length, failed: failed.length };
}

const batch = await runBatch("SETTLED", [
  makeTask("fetch-user", 15),
  makeTask("fetch-settings", 25),
  makeTask("fetch-notifications", 20, 99),
]);
```

တကယ် run ရလဒ် (`node src/task-runner.js`) —

```
== Batch 1: Promise.all — fail-fast policy ==
ALL done: resize, thumb
== Batch 2: Promise.allSettled — wait-for-all policy ==
SETTLED: 2 ok, 1 failed (26ms)
  OK   fetch-user attempts=1
  OK   fetch-settings attempts=1
  FAIL fetch-notifications: transient failure (attempt 1)
== Batch 3: retry with backoff — transient failure ပြင်ဆင်ခြင်း ==
attempt 1 -> backoff 10ms | attempt 2 -> backoff 20ms
RESILIENT done attempts=3
TASK-RUNNER-OK
```

Combinator လေးမျိုး၏ နှိုင်းယှဉ်ရလဒ် (`node src/combinators-demo.js`) —

```
ALL ok -> ["u","v"]
ALL fail-fast -> x: transient failure (attempt 1)
SETTLED fulfilled fast-ok attempts=1
SETTLED rejected  always-fail: transient failure (attempt 1)
SETTLED fulfilled slow-ok attempts=1
RACE winner -> race-fast
ANY first success -> any-ok
ANY all failed -> AggregateError (2 errors)
COMBINATORS-DEMO-OK
```

ရှင်းလင်းချက် — `Promise.all` သည် fail-fast ဖြစ်၍ တစ်ခုပျက်လျှင် batch တစ်ခုလုံး reject ဖြစ်သည်။ `allSettled` သည် wait-for-all ဖြစ်၍ status ဖြင့် ခွဲခြားနိုင်သည်။ Batch ၏ 26ms သည် အကြာဆုံး task (25ms) နှင့် နီးစပ်သည် — parallel ဖြစ်ကြောင်း သက်သေ။ Timing ကိန်းသည် run တိုင်း အနည်းငယ် ကွဲနိုင်သည်။

## Exercise 4 — custom error, cause chain, retry with backoff

`src/tasks.js` ၏ retry function နှင့် `src/errors-demo.js` ၏ cause chain —

```javascript
export async function retryWithBackoff(fn, { retries = 3, baseMs = 10, onRetry } = {}) {
  let attempt = 0;
  for (;;) {
    attempt += 1;
    try {
      return await fn();
    } catch (err) {
      if (attempt > retries) {
        throw err;
      }
      const waitMs = baseMs * 2 ** (attempt - 1);
      if (onRetry) {
        onRetry({ attempt, waitMs, message: err.message });
      }
      await delay(waitMs);
    }
  }
}

async function loadConfig() {
  try {
    await makeTask("config-read", 5, 99)();
  } catch (err) {
    throw new Error("loadConfig failed", { cause: err });
  }
}
```

တကယ် run ရလဒ် (`node src/errors-demo.js`) —

```
UNHANDLED captured: nobody awaited me
CUSTOM ValidationError field=email instanceof Error=true
CAUSE outer: loadConfig failed
CAUSE inner: config-read: transient failure (attempt 1)
RETRY attempt 1 failed -> wait 10ms
RETRY attempt 2 failed -> wait 20ms
RETRY success attempts=3
RETRY exhausted -> doomed: transient failure (attempt 2)
ERRORS-DEMO-OK
```

ရှင်းလင်းချက် — `makeTask("flaky-api", 5, 2)` သည် ပထမ ၂ ကြိမ် ပျက်ပြီး တတိယကြိမ် အောင်မြင်သဖြင့် backoff 10ms, 20ms စောင့်ပြီး attempts=3 ဖြင့် ပြီးသည်။ Retries ကုန်သွားလျှင် error ကို ပြန်ပစ်သည်။ `cause` option သည် မူရင်း error ကို outer error ထဲ ထိန်းသိမ်းပေးသဖြင့် debugging တွင် အကြောင်းရင်း အဆင့်ဆင့် ပြန်ကြည့်နိုင်သည်။ Unhandled rejection ကို listener ဖြင့် ဖမ်းပြခြင်းသည် သင်ခန်းစာအတွက်သာ ဖြစ်သည် — production တွင် rejection တိုင်းကို ဖန်တီးသည့်နေရာတွင် ဖမ်းရမည်။

## Python lab ဖြင့် ပြန်စစ်ခြင်း

```bash
python3 modules/04_async_javascript/lab.py
```

တကယ် run ရလဒ် —

```
  sync start
  sync end
  promise then
  queueMicrotask
  timeout task
  microtask inside task
  second task
[OK] exercise_1 — event loop order passed
  states: pending -> fulfilled value=10; second resolve ignored
  rejected reason='boom'
  chain 5 -> *2 -> label = 'value=10'
  rejection skips .then -> catch = 'caught fail'
[OK] exercise_2 — promise states and chaining passed
  all: one rejection -> rejected (fail-fast)
  allSettled: 3 results kept (2 fulfilled, 1 rejected)
  race: first settled wins -> 'a'
  any: first success 'a'; all-fail -> AggregateError ['x', 'y']
[OK] exercise_3 — promise combinators passed
  flaky task: success on attempt 3, backoff waits = [10, 20] ms
  retries exhausted -> rethrown: always fails
[OK] exercise_4 — retry with backoff passed
[PASS] All 4/4 exercises passed successfully.
```
