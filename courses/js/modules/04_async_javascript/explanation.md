# Module 04 — Async JavaScript — Event Loop၊ Promise နှင့် async/await

![Async JavaScript — Event Loop](../../images/ch04_event_loop.svg)

*Figure — Call stack၊ microtask queue၊ task queue နှင့် event loop — stack အလွတ်ဖြစ်လျှင် microtask အားလုံးကို အရင် run ပြီးမှ task တစ်ခု ဆက်သည်။*

## ဇာတ်လမ်းအစ

Dashboard တစ်ခုသည် user profile၊ settings နှင့် notifications ကို API သုံးခုမှ တစ်ပြိုင်နက် ဆွဲယူရသည်။ Developer အသစ်တစ်ဦးက `await` ကို တစ်ခုပြီးတစ်ခု ရေးလိုက်သည် — request သုံးခုသည် တန်းစီ စောင့်ရသဖြင့် စာမျက်နှာသည် သုံးဆ ပိုနှေးသွားသည်။ ထို့နောက် တစ်ခုသော API ပျက်သွားသောအခါ `Promise.all` သည် batch တစ်ခုလုံးကို reject လုပ်ပြီး ကျန်ရလဒ် နှစ်ခုပါ ဆုံးရှုံးသွားသည်။ Team lead က ပြင်ပေးသည့်နည်းမှာ `Promise.allSettled` ဖြင့် fan-out လုပ်ပြီး ပျက်သည့် request ကို retry with backoff ဖြင့် ပြန်ကြိုးစားခြင်း ဖြစ်သည်။ ဤပြဿနာ သုံးခုလုံး — အစဉ်လိုက် စောင့်ခြင်း၊ fail-fast ၏ ဆုံးရှုံးမှု၊ transient failure — သည် async JavaScript ၏ နေ့စဉ်သင်ခန်းစာများ ဖြစ်သည်။

JavaScript သည် user code ကို main thread တစ်ခုတည်းတွင် run သည်။ သို့သော် timer၊ network၊ file I/O ကဲ့သို့ ကြာမြင့်သည့်အလုပ်များကို host environment (browser သို့မဟုတ် Node.js) ထံ လွှဲအပ်ပြီး ရလဒ်ပြန်ရောက်မှ callback ကို ပြန်ခေါ်သည်။ ဤ model ကို နားလည်မှသာ blocking bug၊ output အစဉ်လွဲမှု၊ callback hell တို့ကို ရှောင်နိုင်မည် ဖြစ်သည်။ MCP client တစ်ခုသည်လည်း tool call တိုင်းကို ဤ async round-trip ပုံစံအတိုင်း ခေါ်ယူရမည် ဖြစ်သည်။

သင်ခန်းစာကို အောက်ပါအစဉ်အတိုင်း ဖတ်ရမည် —

1. **Introduction** — async ပြဿနာ၏ ဇာတ်ကြောင်းကို သိရမည် (ဤအပိုင်း)။
2. **Intuitive Explanation** — နေ့စဉ်ဘဝ ဥပမာဖြင့် event loop ကို နားလည်ရမည်။
3. **Visual Explanation** — plate နှင့် Mermaid diagram များဖြင့် မြင်ရမည်။
4. **Conceptual Foundation** — callback, Promise, async/await, combinator, error handling ကို တိကျစွာ လေ့လာရမည်။
5. **Step-by-Step Examples** — event loop အစဉ်မှ retry backoff အထိ အဆင့်ဆင့် လိုက်ရမည်။
6. **AI Connection** — MCP tool call round-trip နှင့် ချိတ်ဆက်ရမည်။
7. **Implementation** — async task runner project ကို ကိုယ်တိုင် run ရမည်။
8. **Knowledge Check** — မိမိကိုယ်တိုင် ပြန်ဖြေရမည်။

## သမိုင်းနောက်ခံ

**JavaScript — Brendan Eich, 1995**။ Brendan Eich သည် Netscape တွင် ၁၉၉၅ ခုနှစ်က ရက် ၁၀ အတွင်း JavaScript ၏ ပထမ prototype ကို ရေးသားခဲ့သည်။ Browser ၏ UI thread ကို မပိတ်စေရန် event-driven model ကို အစကတည်းက ထည့်သွင်းခဲ့သည် — click, timer ကဲ့သို့ event များသည် queue ထဲ ဝင်ပြီး stack အလွတ်ဖြစ်မှ run သည်။ ၁၉၉၇ ခုနှစ်တွင် **ECMA-262** စံအဖြစ် တရားဝင် သတ်မှတ်ခံခဲ့ရသည်။

**Node.js — Ryan Dahl, 2009**။ Ryan Dahl သည် ၂၀၀၉ ခုနှစ်တွင် Node.js ကို တင်ပြခဲ့သည် — V8 engine ပေါ်တွင် event loop နှင့် non-blocking I/O ကို ပေါင်းစပ်ပြီး server-side JavaScript ကို လက်တွေ့ကျစေခဲ့သည်။ Thread-per-request model အစား single-thread event loop ဖြင့် connection ထောင်ပေါင်းများစွာကို ကိုင်တွယ်နိုင်ခြင်းသည် Node ၏ အဓိက ဆွဲဆောင်မှု ဖြစ်သည်။

**Promise — ES2015 (ES6)**။ Callback hell (nested callback များ ထပ်နေခြင်း) ကို ဖြေရှင်းရန် community library များ (ဥပမာ Promises/A+ pattern) မှတစ်ဆင့် Promise သည် ECMAScript 2015 (ES6) တွင် တရားဝင် built-in ဖြစ်လာသည်။ ES6 သည် `let`/`const`၊ `class`၊ module တို့ကိုလည်း တစ်ပြိုင်နက် မိတ်ဆက်ခဲ့သည်။ **async/await** ကို ECMAScript 2017 (ES8) တွင် ထည့်သွင်းခဲ့ပြီး Promise အပေါ်တွင် syntax layer တစ်ခုသာ တင်ပေးခြင်း ဖြစ်သည်။ `Promise.allSettled` နှင့် `Promise.any` ကို ES2020 တွင် ထပ်မံ ဖြည့်စွက်ခဲ့သည်။

## အခြေခံသဘောတရား

### Intuitive Explanation — စားသောက်ဆိုင်မှ order နှင့် ခေါ်စာ

Synchronous code သည် ကောင်တာတွင် မတ်တတ်ရပ် စောင့်နေသော ဧည့်သည်နှင့် တူသည် — ဟင်းချက်နေစဉ် ကောင်တာသည် အခြားဧည့်သည်ကို လက်မခံနိုင်တော့ပါ။ Asynchronous code သည် ခေါ်စာ (pager) ပေးလိုက်ခြင်း ဖြစ်သည် — ဧည့်သည်သည် ထိုင်ခုံသို့ ပြန်သွားပြီး ကောင်တာသည် နောက် order ကို ဆက်ခံသည်။ ဟင်းကျက်မှ ခေါ်စာ မြည်သကဲ့သို့ I/O ပြီးမှ callback run သည်။ ဤနေရာတွင် ခေါ်စာသည် **callback** ဖြစ်ပြီး ကောင်တာသည် **call stack** ဖြစ်သည်။ ခေါ်စာ မြည်သည့်အချိန်ကို စီစဉ်ပေးသူသည် **event loop** ဖြစ်သည်။

Promise သည် ခေါ်စာထက် တစ်ဆင့်သာသည် — "ဟင်း ရမည် သို့မဟုတ် မရပါ (ပျက်သွားသည်)" ဟူသော ကတိစာချုပ် ဖြစ်သည်။ စာချုပ်တွင် အခြေအနေ သုံးခု ရှိသည် — စောင့်ဆဲ (**pending**)၊ အောင်မြင် (**fulfilled**)၊ ပျက်ပြယ် (**rejected**)။ တစ်ခါ ဆုံးဖြတ်ပြီးလျှင် ပြန်မပြောင်းရ။ `await` သည် ထိုစာချုပ်ကို ကိုင်ထားပြီး ရလဒ်ထွက်မှ ဆက်လုပ်ခြင်း ဖြစ်သည် — သို့သော် ကောင်တာ (thread) ကို ပိတ်မထားပါ။ `Promise.allSettled` သည် order များစွာကို တစ်ပြိုင်နက် မှာပြီး တစ်ခုပျက်သော်လည်း ကျန်ဟင်းများကို ဆက်ခံယူခြင်း ဖြစ်သည်။

### Visual Explanation — stack၊ queue နှင့် fan-out လမ်းကြောင်း

အထက်ပါ plate တွင် call stack (ဘယ်)၊ microtask queue (အလယ်)၊ task queue (ညာ) ကို ပြထားသည်။ Event loop သည် stack အလွတ်ဖြစ်လျှင် microtask အားလုံးကို အရင် ကုန်အောင် run ပြီးမှ task queue မှ တစ်ခု ဆက်ယူသည်။ Promise ၏ `.then` callback နှင့် `await` ၏ ဆက်လက်အလုပ်သည် microtask ဖြစ်ပြီး `setTimeout` နှင့် I/O callback သည် task ဖြစ်သည် — ထို့ကြောင့် microtask သည် timer ထက် အမြဲ ဦးသည်။

**Figure 1 — Event loop ၏ ဆုံးဖြတ်ချက် စက်ဝိုင်း**

```mermaid
flowchart TD
  A["Call stack — sync code run"] --> B{"stack အလွတ်ဖြစ်ပြီလား?"}
  B -->|"မဖြစ်သေး"| A
  B -->|"ဖြစ်ပြီ"| C["Microtask queue — အားလုံး ကုန်အောင် run"]
  C --> D{"microtask ထပ်ထည့်ခံရသလား?"}
  D -->|"ဟုတ်"| C
  D -->|"မဟုတ်"| E["Task queue — တစ်ခုသာ ယူ run"]
  E --> A
```

**ပုံရှင်းလင်းချက် (Figure 1):** Stack ပေါ်တွင် sync code ရှိနေသမျှ မည်သည့် callback မျှ မ run ရပါ။ Stack အလွတ်ဖြစ်မှ microtask queue ကို အရင် ကုန်အောင် run သည် — microtask အတွင်းမှ microtask ထပ်ထည့်လျှင်လည်း ထိုအရာများပါ ကုန်မှ ရပ်သည်။ ထို့နောက် task queue မှ တစ်ခုသာ ယူပြီး stack ပေါ် တင်ကာ စက်ဝိုင်း ပြန်လည်သည်။ ထို့ကြောင့် `setTimeout(fn, 0)` သည် ချက်ချင်း မ run ဘဲ sync code နှင့် microtask အားလုံး ပြီးမှသာ run သည်။

### Conceptual Foundation — callback မှ retry အထိ

**Synchronous vs asynchronous**။ Synchronous code သည် call stack ပေါ်တွင် အစဉ်လိုက် run သည် — တစ်ကြောင်းပြီးမှ နောက်တစ်ကြောင်း။ Asynchronous အလုပ် (timer, fetch, file read) သည် host environment ထံ လွှဲအပ်ခံရပြီး ရလဒ်ရောက်မှ callback သည် queue မှတစ်ဆင့် stack ပေါ် ပြန်တက်သည်။ **Callback** ဆိုသည်မှာ "နောက်မှ ပြန်ခေါ်မည့် function" ဖြစ်သည်။ Callback ကို callback အတွင်း ထပ်ခေါ်လျှင် nesting နက်လာပြီး **callback hell** ဖြစ်သည် — error handling လည်း တစ်ဆင့်ချင်း ပြန်ရေးရသဖြင့် ဖတ်ရ ခက်ခဲသည်။

**Main thread ကို မပိတ်ရ**။ `while` loop ဖြင့် ကြာမြင့်စွာ တွက်ချက်ခြင်း၊ synchronous file read ကြီးများသည် stack ကို သိမ်းထားသဖြင့် queue ထဲမှ မည်သည့် callback မျှ မ run နိုင်ပါ — browser တွင် UI ခဲသွားပြီး Node တွင် request အားလုံး ရပ်သွားသည်။ ကြာမြင့်သည့်အလုပ်ကို async API ဖြင့် လွှဲရမည်။

**Promise ၏ state သုံးခု**။ `new Promise((resolve, reject) => ...)` ဖြင့် ဖန်တီးသည်။ `resolve(value)` ခေါ်လျှင် fulfilled၊ `reject(reason)` ခေါ်လျှင် rejected ဖြစ်သည်။ Settled ပြီးလျှင် state မပြောင်းတော့ပါ — resolve နှစ်ခါ ခေါ်လျှင် ဒုတိယအကြိမ်ကို လျစ်လျူရှုသည်။ `.then(onFulfilled)` သည် Promise အသစ် ပြန်ပေးသဖြင့် chain ဆက်၍ ရသည် — callback က value ပြန်လျှင် နောက် `.then` က ထို value ရသည်၊ Promise ပြန်လျှင် ထို Promise ၏ ရလဒ်ကို စောင့်သည်။ Rejection သည် chain တစ်လျှောက် စီးဆင်းပြီး `.catch` ရောက်မှ ရပ်သည်။ Callback API ကို wrap လုပ်ရာတွင် error-first callback `(err, data)` ကို `err ? reject(err) : resolve(data)` ဖြင့် ပြောင်းသည်။ `fetch` သည် Promise ပြန်သည့် HTTP API ဖြစ်သည် — သို့သော် 404/500 တွင် reject မလုပ်ဘဲ `response.ok` ကို ကိုယ်တိုင် စစ်ရမည် (module 05 တွင် အသေးစိတ် လေ့လာမည်)။

**async/await**။ `async` function သည် အမြဲ Promise ပြန်သည် — return value ကို Promise ဖြင့် အလိုအလျောက် ထုပ်ပေးသည်။ `await` သည် ထို function ကိုသာ ခဏ ရပ်စေပြီး thread ကို မပိတ်ပါ — caller သည် ဆက် run နေသည်။ Rejected promise ကို `await` လုပ်လျှင် throw ဖြစ်သဖြင့် `try/catch` ဖြင့် ဖမ်းရသည်။ **Sequential vs parallel** — `await a(); await b();` သည် a ပြီးမှ b စသဖြင့် အချိန်ပေါင်းရသည်။ `await Promise.all([a(), b()])` သည် နှစ်ခုလုံး တစ်ပြိုင်နက် စပြီး အချိန်သည် အကြာဆုံးတစ်ခုသာ ဖြစ်သည်။ Dependency မရှိလျှင် parallel ကို ရွေးရမည်။

**Promise combinators** — policy လေးမျိုး —

- `Promise.all` — အားလုံး fulfilled မှ ရလဒ် array ရသည်၊ တစ်ခု reject လျှင် ချက်ချင်း reject (**fail-fast**)။
- `Promise.allSettled` — အားလုံး settle သည့်အထိ စောင့်ပြီး `{status, value/reason}` array ပြန်သည်၊ မည်သည့်အခါမျှ reject မလုပ် (**wait-for-all**)။
- `Promise.race` — ပထမဆုံး settle သည့် result (အောင်/ပျက် မရွေး) ကို ယူသည် (**first-wins**) — timeout pattern တွင် သုံးသည်။
- `Promise.any` — ပထမဆုံး fulfilled ကို ယူသည်၊ အားလုံး rejected မှသာ `AggregateError` ဖြင့် reject (**first-success**)။

**Error handling**။ Catch မတပ်ထားသည့် rejected promise သည် **unhandled rejection** ဖြစ်သည် — sync throw ကဲ့သို့ ချက်ချင်း မကျဘဲ တိတ်ဆိတ်စွာ ပျောက်သွားနိုင်သဖြင့် production တွင် အန္တရာယ်ကြီးသည်။ Node တွင် default အားဖြင့် process ကို crash စေသည်။ `class ValidationError extends Error` ကဲ့သို့ custom Error ဖြင့် failure အမျိုးအစား ခွဲခြားနိုင်သည်။ Error ကို wrap လုပ်ရာတွင် `new Error("context", { cause: err })` ဖြင့် မူရင်း error ကို ထိန်းသိမ်းရမည် — stack trace နှင့် အကြောင်းရင်း မပျောက်စေရန်။ **Retry with backoff** — transient failure (network ခဏပြတ်ခြင်း) အတွက် `baseMs * 2^(attempt-1)` ဖြင့် စောင့်ချိန် တိုးကာ ပြန်ကြိုးစားသည် — ချက်ချင်း ပြန်ခေါ်လျှင် ဝန်ထုပ်ဝန်ပိုး ပိုကြီးစေသဖြင့် backoff သည် စံနည်းလမ်း ဖြစ်သည်။

### Step-by-Step Examples — event loop အစဉ်မှ retry အထိ

**အဆင့် ၁ — event loop အစဉ်ကို တိုက်ရိုက် ကြည့်ခြင်း။** `code/src/event-loop-demo.js` ကို run ရမည် —

```bash
cd modules/04_async_javascript/code && node src/event-loop-demo.js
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

Sync code နှစ်ကြောင်း ပြီးမှ microtask နှစ်ခု၊ ထို့နောက် task များ run သည်။ Task A အတွင်းမှ ထည့်သည့် microtask (7) သည် task B (8) မတိုင်မီ run သည်ကို သတိပြုရမည် — microtask priority ၏ သက်သေ ဖြစ်သည်။

**အဆင့် ၂ — Promise states, wrapping, chaining။** `node src/promises-demo.js` ၏ တကယ် run ရလဒ် —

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

Error-first callback ကို Promise အဖြစ် wrap ပြီး chain ဖြင့် `10 -> 20 -> "value=20"` ဆင့်ကဲ ပြောင်းထားသည်။ Fetch-like response တွင် `ok` စစ်ပြီးမှ parse လုပ်ပုံကို ပြထားသည်။

**အဆင့် ၃ — async/await ၏ flow နှင့် timing။** `node src/async-await-demo.js` ၏ တကယ် run ရလဒ် —

```
ASYNC return is Promise: true -> value 42
AWAIT-FLOW before await | caller continues | after await
TRY/CATCH success -> ok attempts=1
TRY/CATCH failure -> caught: load: transient failure (attempt 1)
SEQUENTIAL ~60ms (30+30)
PARALLEL   ~31ms (max 30)
ASYNC-AWAIT-DEMO-OK
```

`await` ကြားတွင် caller ဆက် run နေကြောင်း "caller continues" အစဉ်က သက်သေခံသည်။ 30ms task နှစ်ခုကို sequential await လုပ်လျှင် ~60ms၊ `Promise.all` ဖြင့် parallel လုပ်လျှင် ~31ms ဖြစ်သည် (timer resolution အရ အနည်းငယ် ကွဲနိုင်သည်)။

**အဆင့် ၄ — combinator လေးမျိုး။** `node src/combinators-demo.js` ၏ တကယ် run ရလဒ် —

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

`all` သည် တစ်ခုပျက်လျှင် ချက်ချင်း reject လုပ်ပြီး `allSettled` သည် ပျက်သည့်တိုင် အားလုံးကို စောင့်ကာ status ဖြင့် ခွဲပြသည်။ `any` သည် အားလုံးပျက်မှ `AggregateError` ပေးသည်။

**အဆင့် ၅ — error handling နှင့် retry backoff။** `node src/errors-demo.js` ၏ တကယ် run ရလဒ် —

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

Backoff schedule သည် 10ms, 20ms ဖြင့် exponential တိုးသည်။ Retries ကုန်လျှင် error ကို ပြန်ပစ်ပြီး caller က ဆုံးဖြတ်ခွင့် ရှိသည်။

**Figure 2 — MCP tool call ၏ async round-trip**

```mermaid
sequenceDiagram
  participant A as Agent (MCP client)
  participant L as Event loop
  participant S as MCP server (tool)
  A->>L: await client.callTool("add", {a:3,b:4})
  L->>S: tools/call request (JSON-RPC)
  Note over A: await ရပ်နေသော်လည်း thread မပိတ်ပါ
  S-->>L: result {content:[{type:"text",text:"7"}]}
  L-->>A: Promise fulfilled -> value 7
  S-->>L: error object {code:-32602, message:"invalid params"}
  L-->>A: Promise rejected -> try/catch ဖမ်းသည်
```

**ပုံရှင်းလင်းချက် (Figure 2):** MCP tool call တစ်ခုသည် Promise round-trip တစ်ခု ဖြစ်သည် — client က request ပို့ပြီး await ဖြင့် စောင့်သည်၊ server ၏ JSON-RPC result သည် fulfilled value အဖြစ် ပြန်ရောက်သည်။ Server က JSON-RPC error object ပြန်လျှင် client SDK က rejection အဖြစ် ပြောင်းပေးသဖြင့် `try/catch` ဖြင့် ဖမ်းရသည်။ Fan-out (tool များစွာ တစ်ပြိုင်နက်ခေါ်ခြင်း) တွင် `Promise.allSettled` သည် တစ်ခုပျက်သော်လည်း ကျန်ရလဒ်များ မဆုံးရှုံးစေပါ။

## နည်းလမ်း နှိုင်းယှဉ်ချက် — callback vs Promise vs async/await

| အချက် | Callback | Promise (.then) | async/await |
|---|---|---|---|
| ဖတ်ရလွယ်ကူမှု | နိမ့် — nesting နက်လာနိုင် | အလယ် — chain ဖြင့် ပြားသည် | မြင့် — sync ပုံစံ top-to-bottom |
| Error handling | အဆင့်တိုင်း err စစ်ရ | `.catch` တစ်ခုတည်း နောက်ဆုံးဖမ်း | `try/catch` — sync နှင့်တူ |
| Parallel fan-out | ကိုယ်တိုင် ရေတွက်ရ | `Promise.all/allSettled` | `await Promise.all(...)` |
| Sequential flow | nesting ဖြင့် | chain ဖြင့် | `await` တစ်ကြောင်းချင်း |
| အခြေခံယန္တရား | queue + callback | state machine + microtask | Promise အပေါ် syntax layer |

နိဂုံး — သုံးခုလုံးသည် event loop တစ်ခုတည်းပေါ်တွင် run သည်။ async/await သည် Promise ကို အစားထိုးခြင်း မဟုတ်ဘဲ ဖတ်ရလွယ်အောင် ထုပ်ပေးခြင်း ဖြစ်သည်။ Combinator များသည် မည်သည့် style တွင်မဆို လိုအပ်သည်။

**Combinator policy နှိုင်းယှဉ်ချက်** —

| Combinator | တစ်ခု reject လျှင် | ရလဒ် | သင့်တော်သည့်နေရာ |
|---|---|---|---|
| `Promise.all` | ချက်ချင်း reject (fail-fast) | value array | အားလုံး မရှိမဖြစ်လိုသည့် batch |
| `Promise.allSettled` | ဆက်စောင့် (wait-for-all) | status object array | dashboard fan-out, batch job |
| `Promise.race` | ပထမဆုံး settle ကိုယူ | တစ်ခုတည်း | timeout, အမြန်ဆုံး mirror |
| `Promise.any` | အောင်မြင်တစ်ခုရှိလျှင် ဆက် | ပထမ success | redundant source များ |

## AI နှင့် ဆက်စပ်မှု (AI Connection)

MCP (Model Context Protocol) client တစ်ခု၏ နေ့စဉ်အလုပ်သည် async round-trip များ ဖြစ်သည်။ Agent က tool ခေါ်လျှင် client သည် `tools/call` JSON-RPC request ပို့ပြီး response ပြန်လာမည့် Promise ကို `await` လုပ်သည် — ဤ module တွင် သင်ခဲ့သည့် async/await ပင် ဖြစ်သည်။ Server ၏ result သည် fulfilled value၊ JSON-RPC error object (`{code, message, data}`) သည် rejection ဖြစ်လာသဖြင့် `try/catch` ဖြင့် ဖမ်းပြီး model ထံ error ရလဒ် ပြန်ပို့ရသည်။ Error code `-32602` (invalid params) ကဲ့သို့ typed failure များကို custom Error class ဖြင့် ခွဲခြားကိုင်တွယ်ခြင်းသည် ဤ module ၏ error handling pattern အတိုင်း ဖြစ်သည်။

Agent တစ်ခုသည် tool များစွာကို တစ်ပြိုင်နက် ခေါ်လိုသောအခါ (ဥပမာ — file သုံးဖိုင် တစ်ပြိုင်နက်ဖတ်ခြင်း) `Promise.allSettled` fan-out သည် စံနည်းလမ်း ဖြစ်သည် — tool တစ်ခု ပျက်သော်လည်း ကျန်ရလဒ်များဖြင့် ဆက်လက် စဉ်းစားနိုင်သည်။ Transient failure (server ခဏ busy ဖြစ်ခြင်း) အတွက် retry with backoff သည်လည်း ထိုနည်းတူ လိုအပ်သည်။ TypeScript ၏ MCP SDK တွင် `callTool` သည် `Promise` return type ဖြင့် ကြေညာထားသဖြင့် ဤ module ၏ သဘောတရားများသည် တိုက်ရိုက် အသုံးဝင်မည် ဖြစ်သည်။ Streamable HTTP transport တွင် fetch/JSON ပုံစံကို module 05 တွင် ဆက်လက် လေ့လာမည်။

## လက်တွေ့ဥပမာ

Module ၏ project — `code/src/task-runner.js` (async task runner: Promise.all/allSettled fan-out + retry with backoff)။ Fake task များသည် `setTimeout`-based ဖြစ်၍ network/server မလိုပါ။ အဓိက အပိုင်း —

```javascript
import { makeTask, retryWithBackoff } from "./tasks.js";

async function runBatch(label, tasks) {
  const results = await Promise.allSettled(tasks.map((t) => t()));
  const ok = results.filter((r) => r.status === "fulfilled");
  const failed = results.filter((r) => r.status === "rejected");
  console.log(`${label}: ${ok.length} ok, ${failed.length} failed`);
  return { ok: ok.length, failed: failed.length };
}

const resilient = await retryWithBackoff(makeTask("flaky-report", 5, 2), {
  retries: 3,
  baseMs: 10,
  onRetry: ({ attempt, waitMs }) => console.log(`attempt ${attempt} -> backoff ${waitMs}ms`),
});
```

Run command နှင့် တကယ် run ရလဒ် —

```bash
cd modules/04_async_javascript/code && node src/task-runner.js
```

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

Batch timing (26ms) သည် timer resolution အရ run တိုင်း အနည်းငယ် ကွဲနိုင်သည်။ `makeTask(name, ms, failTimes)` ၏ attempt counter သည် closure ထဲတွင် ရှိသဖြင့် retry တိုင်း မှတ်မိသည် — module 02 ၏ closure သဘောတရားကို လက်တွေ့ သုံးထားခြင်း ဖြစ်သည်။

## သတိထားရမည့်အချက်များ

1. **Main thread ကို ပိတ်ခြင်း** — sync loop ကြီးများသည် queue အားလုံးကို ရပ်စေသည်။ ကြာမြင့်သည့်အလုပ်ကို async ဖြင့် လွှဲရမည်။
2. **`setTimeout(fn, 0)` သည် ချက်ချင်း မ run** — sync code နှင့် microtask အားလုံး ပြီးမှသာ run သည်။ Output အစဉ်ကို ခန့်မှန်းရာတွင် အမြဲ သတိထားရမည်။
3. **Unhandled rejection** — `.catch` သို့မဟုတ် `try/catch` မရှိလျှင် error တိတ်ဆိတ်စွာ ပျောက်နိုင်သည် (Node တွင် process crash ဖြစ်နိုင်သည်)။ Rejection တိုင်းကို ဖမ်းရမည်။
4. **Sequential await မလိုအပ်ဘဲ သုံးခြင်း** — dependency မရှိသည့် request များကို တစ်ခုချင်း await လုပ်လျှင် အချိန် ပေါင်းသွားသည်။ `Promise.all`/`allSettled` ဖြင့် parallel လုပ်ရမည်။
5. **`Promise.all` ၏ fail-fast ဆုံးရှုံးမှု** — တစ်ခုပျက်လျှင် ကျန်ရလဒ်များ ဆုံးရှုံးသည်။ Partial result လိုလျှင် `allSettled` ကို ရွေးရမည်။
6. **`fetch` သည် 404 တွင် reject မလုပ်** — `response.ok` ကို ကိုယ်တိုင် စစ်ရမည်။
7. **Retry တွင် backoff မပါခြင်း** — ချက်ချင်း ပြန်ခေါ်ခြင်းသည် ပျက်နေသည့် server ကို ပိုမို ဝန်ပိစေသည်။ Exponential backoff နှင့် retry limit ထားရမည်။
8. **Settled promise ကို ပြန်ပြောင်း၍ မရ** — resolve/reject နှစ်ခါ ခေါ်လျှင် ဒုတိယအကြိမ် လျစ်လျူရှုခံရသည်။ State machine ကို နားလည်ထားရမည်။

## မိမိကိုယ်ကို စစ်ဆေးခြင်း — Knowledge Check

ဤအပိုင်းသည် chapter 4 ၏ checkpoint ဖြစ်သည် — event loop၊ Promise၊ async/await၊ combinator၊ error handling ငါးခုလုံး ပြန်စစ်ရမည်။

**မေးခွန်း ၁** — `setTimeout(fn, 0)` နှင့် `Promise.resolve().then(fn2)` တွင် မည်သည့် callback အရင် run သနည်း။
**အဖြေ** — `fn2` (microtask) အရင် run သည်။ Stack အလွတ်ဖြစ်လျှင် microtask queue ကို အရင် ကုန်အောင် run ပြီးမှ task queue မှ `fn` ကို ယူသည်။

**မေးခွန်း ၂** — async function တစ်ခုက `return 42` ဟု ရေးလျှင် caller ဘာရသနည်း။
**အဖြေ** — `Promise` တစ်ခု ရသည် (fulfilled value 42)။ async function သည် အမြဲ Promise ပြန်သဖြင့် caller က `await` သို့မဟုတ် `.then` ဖြင့် ဖြည်ယူရမည်။

**မေးခွန်း ၃** — API သုံးခုအနက် တစ်ခုပျက်သော်လည်း ကျန်နှစ်ခု၏ ရလဒ်ကို လိုချင်လျှင် မည်သည့် combinator သုံးမည်နည်း။
**အဖြေ** — `Promise.allSettled`။ Status object array ပြန်ပေးသဖြင့် fulfilled နှင့် rejected ကို ခွဲခြား ကိုင်တွယ်နိုင်သည်။ `Promise.all` ဆိုလျှင် တစ်ခုပျက်ရုံဖြင့် အားလုံး ဆုံးရှုံးမည်။

**မေးခွန်း ၄** — Retry with backoff တွင် baseMs=10 ဖြစ်လျှင် ပထမနှင့် ဒုတိယ စောင့်ချိန် မည်မျှနည်း။
**အဖြေ** — 10ms နှင့် 20ms (`10 * 2^0`, `10 * 2^1`)။ Exponential backoff သည် ပျက်နေသည့် service ကို ဝန်မပိစေရန် စောင့်ချိန် တိုးပေးခြင်း ဖြစ်သည်။

## Technical review notes

- Node **v26.10.0** (asdf shim) ဖြင့် `code/src/*.js` ခုနစ်ဖိုင်လုံးကို run စစ်ခဲ့သည် — အားလုံး exit 0၊ နောက်ဆုံးလိုင်း `*-OK` marker ထွက်သည်။ `tasks.js` သည် library ဖြစ်၍ output မထုတ်ပါ။
- `lab.py` ကို Python 3.12.14 ဖြင့် run စစ်ခဲ့သည် — `[PASS] All 4/4 exercises passed successfully.`၊ exit 0။ Stdlib သာ သုံးပြီး network မလိုပါ။
- Timing output (`SEQUENTIAL ~60ms`, `PARALLEL ~31ms`, batch `26ms`) သည် `Date.now()` တိုင်းတာမှု ဖြစ်သဖြင့် run တိုင်း အနည်းငယ် ကွဲနိုင်သည် — ဖော်ပြထားသည့် ကိန်းများသည် စမ်းသပ်စဉ်က တကယ် run ရလဒ် ဖြစ်သည်။
- သမိုင်းအချက်များ — Brendan Eich (1995, Netscape, ရက် ၁၀)၊ ECMA-262 (1997)၊ ES2015/ES6 (Promise, let/const, class, module)၊ Ryan Dahl (Node.js, 2009)၊ async/await (ES2017)၊ allSettled/any (ES2020) — ကို WRITING_RULES ၏ အချက်များနှင့် ကိုက်ညီအောင် စစ်ခဲ့သည်။
- `errors-demo.js` တွင် unhandled rejection ကို `process.on("unhandledRejection")` listener ဖြင့် တမင် ဖမ်းပြထားသည် — သင်ခန်းစာအတွက်သာ ဖြစ်ပြီး production code တွင် ဤ pattern ကို အားမပေးပါ။ Rejection တိုင်းကို ဖန်တီးသည့်နေရာတွင် ဖမ်းရမည်။
- Fake task များသည် `setTimeout`-based ဖြစ်၍ server/port မဖွင့်ပါ — demo အားလုံး in-process ပြီးဆုံးသည်။
