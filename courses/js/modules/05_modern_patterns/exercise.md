# Module 05 — Exercises

လေ့ကျင့်ခန်း ၄ ခုလုံးသည် JavaScript (Node v26.10.0) ဖြင့် ဖြေနိုင်သည်။ Python lab (`lab.py`) တွင် သဘောတရားတူ simulation အဖြေများ ရှိပြီး solution.md တွင် တကယ် run ရလဒ်များ ဖော်ပြထားသည်။ မိမိကိုယ်တိုင် အရင်ရေးပြီးမှ solution ကို ကြည့်ရန် အကြံပြုသည်။

## Exercise 1 — `?.`/`??` ဖြင့် API mapper

Open Library ၏ search doc ကဲ့သို့ field များ ပျောက်နိုင်သည့် payload ကို crash မဖြစ်စေဘဲ UI object အဖြစ် ပြောင်းသည့် mapper ရေးရမည်။

လိုအပ်ချက် —

1. `doc?.title ?? "(untitled)"` ပုံစံဖြင့် missing branch ကို ဘေးကင်းစွာ ဖတ်ရမည် — `doc` ကိုယ်တိုင် null ဖြစ်လျှင်လည်း error မတက်ရပါ။
2. `author_name` သည် array ဖြစ်၍ `doc?.author_name?.[0] ?? "(unknown author)"` ဖြင့် ပထမ author ကို ယူရမည်။
3. `0 ?? 99` သည် 0၊ `0 || 99` သည် 99 ဖြစ်ကြောင်း assert ဖြင့် စစ်ရမည် — `??` နှင့် `||` ၏ ကွာခြားချက်ကို လက်တွေ့ ပြရမည်။
4. `??` ကို `||`/`&&` နှင့် တိုက်ရိုက်ရောရေး၍ မရကြောင်း ခွင်းကွင်းဖြင့် ခွဲရေးပြရမည်။

အဆင့်များ —

1. `code/src/optional-nullish-demo.js` ကို ဖတ်ပြီး `mapBook` ၏ ပုံစံကို နားလည်ရမည်။
2. မိမိဘာသာ `mapMovie(doc)` ကဲ့သို့ mapper တစ်ခု ရေးပြီး title/director/year field များအတွက် default ပေးရမည်။
3. `node src/optional-nullish-demo.js` run ၍ ရလဒ်တိုက်ရမည်။

အောင်မြင်မှုကို စစ်သည့် နည်းလမ်း — `MAPPER incomplete -> {"title":"Draft Notes","author":"(unknown author)","year":null,"editions":0}` နှင့် `MAPPER null doc -> {"title":"(untitled)",...}` ပေါ်လာပြီး `?? with 0 = 0`၊ `|| with 0 = 99` ဖြစ်ရမည်။ နောက်ဆုံးလိုင်း `OPTIONAL-NULLISH-OK` ဖြင့် ဆုံးရမည်။

## Exercise 2 — fetch API client + AbortController + fallback

JSON API client တစ်ခု တည်ဆောက်ရမည် — GET request၊ response.ok စစ်ခြင်း၊ JSON parse၊ timeout abort၊ network ပျက်လျှင် local fixture ဖြင့် ဆက်လုပ်ခြင်း။

လိုအပ်ချက် —

1. `fetch(url, { signal })` ဖြင့် GET ပို့ပြီး `AbortController` + `setTimeout` ဖြင့် timeout ထားရမည်။
2. `response.ok` မစစ်ဘဲ `json()` မခေါ်ရ — 404 တွင် fetch သည် reject မလုပ်ကြောင်း ရှင်းပြနိုင်ရမည်။
3. Catch branch တွင် `source: "fixture"` ဖြင့် local data ပြန်ပြီး fallback ကြောင်း log ထုတ်ရမည်။
4. `finally` တွင် `clearTimeout(timer)` ခေါ်ရမည် — မခေါ်လျှင် process ဆက်မပြီးနိုင်ကြောင်း သိရမည်။
5. POST request ပုံစံ (`method`, `content-type: application/json`, `JSON.stringify(body)`) ကို local stand-in ဖြင့် ပြရမည်။

အဆင့်များ —

1. `code/src/api-client.js` ၏ `searchBooks` ကို ဖတ်ပြီး try/catch/finally ပုံစံကို နားလည်ရမည်။
2. `node src/api-client.js` run ရမည် — network ရှိလျှင် `GET source=live`၊ မရှိလျှင် `FALLBACK ... -> using local fixture` နှင့် `GET source=fixture` ထွက်မည်။ နှစ်မျိုးလုံး မှန်ကန်သော ရလဒ် ဖြစ်သည်။
3. Offline branch ကို အတည်ပြုလိုလျှင် fetch ကို တမင် ပျက်စေပြီး ထပ် run ရမည် (solution.md တွင် နည်းလမ်း ပါသည်)။

အောင်မြင်မှုကို စစ်သည့် နည်းလမ်း — `BOOK {"title":...}` လိုင်း ၃ ခု၊ `POST response = 201 {"id":1,"title":"New Book"}`၊ `ABORT caught error name = AbortError` ပေါ်လာပြီး `API-CLIENT-OK` ဖြင့် ဆုံးရမည်။ Live run တွင် numFound ကိန်းသည် Open Library ၏ လက်ရှိ data ပေါ် မူတည်၍ ကွဲနိုင်သည်။

## Exercise 3 — debounce/throttle utilities

Closure + `setTimeout` ဖြင့် debounce နှင့် throttle ကို ရေးပြီး timing ဖြင့် run စစ်ရမည်။

လိုအပ်ချက် —

1. `debounce(fn, waitMs)` — call တိုင်း ရှိပြီး timer ကို `clearTimeout` လုပ်ပြီး အသစ်ပြန်စရမည်။ နောက်ဆုံး args ကိုသာ သုံးရမည်။
2. `cancel()` နှင့် `flush()` method နှစ်ခု တပ်ရမည် — cancel လျှင် pending call ပျက်၊ flush လျှင် ချက်ချင်း run။
3. `throttle(fn, intervalMs)` — `lastRun` မှတ်ပြီး interval မပြည့်မီ call များကို လျစ်လျူရှုရမည်။ Leading edge (ပထမ call ချက်ချင်း run) ဖြစ်ရမည်။
4. Keystroke ၅ ခု (10ms ခြား) ကို 40ms debounce ဖြင့် search တစ်ကြိမ်သာ ထွက်ကြောင်း စစ်ရမည်။

အဆင့်များ —

1. `code/src/debounce-throttle-demo.js` ကို ဖတ်ပြီး closure ထဲ timer/lastRun သိမ်းပုံကို နားလည်ရမည်။
2. မိမိဘာသာ debounce ကို ပြန်ရေးပြီး `node src/debounce-throttle-demo.js` ၏ ရလဒ်နှင့် တိုက်ရမည်။
3. Throttle ကို interval 50ms ဖြင့် event ၁၂ ခု (10ms ခြား) ပေါ်တွင် စစ်ရမည် — run အကြိမ်ရေ ၂ မှ ၄ အတွင်း ဖြစ်ရမည်။

အောင်မြင်မှုကို စစ်သည့် နည်းလမ်း — `DEBOUNCE calls = ["javascript"]`၊ `DEBOUNCE cancel -> calls = []`၊ `DEBOUNCE flush -> calls = ["important"]`၊ `THROTTLE 3 runs from 12 events: [0,5,10]` ပေါ်လာပြီး `DEBOUNCE-THROTTLE-OK` ဖြင့် ဆုံးရမည်။ Throttle ၏ run count သည် timing resolution အရ ၂–၄ အတွင်း ကွဲနိုင်သည်။

## Exercise 4 — shallow copy အန္တရာယ်နှင့် immutable update

Shallow copy ၏ nested mutation အန္တရာယ်ကို ပြပြီး `structuredClone` နှင့် immutable update ဖြင့် ပြင်ရမည်။

လိုအပ်ချက် —

1. `{ ...state }` ဖြင့် copy ပြီး `copy.user.prefs.theme` ပြောင်းလျှင် မူရင်း state ပါ ပြောင်းကြောင်း ပြရမည်။
2. `structuredClone(state)` ဖြင့် deep copy ပြီး nested edit လုပ်လျှင် မူရင်း မပြောင်းကြောင်း assert ဖြင့် စစ်ရမည်။
3. Immutable update — ပြောင်းသည့် branch (`user.prefs`) ကိုသာ spread ဆင့်ကဲ အသစ်ဆောက်ပြီး မပြောင်းသည့် branch (`tags`) ကို reference အတိုင်း ထားရမည်။
4. `structuredClone({ fn: () => 1 })` သည် `DataCloneError` ပစ်ကြောင်း ပြရမည်။ JSON round-trip တွင် Date/Set type ပျောက်ကြောင်း နှိုင်းယှဉ်ရမည်။

အဆင့်များ —

1. `code/src/clone-immutable-demo.js` ကို ဖတ်ပြီး shallow/deep/immutable သုံးပုံစံကို ခွဲခြားရမည်။
2. မိမိ state object တစ်ခု (ဥပမာ cart `{items:[...], coupon:{...}}`) ဖြင့် သုံးပုံစံလုံး ပြန်စမ်းရမည်။
3. `node src/clone-immutable-demo.js` run ၍ ရလဒ်တိုက်ရမည်။

အောင်မြင်မှုကို စစ်သည့် နည်းလမ်း — `SHALLOW original theme after edit = light`၊ `DEEP original theme = dark | original tags = ["js","mcp"]`၊ `IMMUTABLE old fontSize = 14 | new fontSize = 16`၊ `CLONE LIMIT function -> DataCloneError`၊ `JSON ROUNDTRIP loses types -> string {}` ပေါ်လာပြီး `CLONE-IMMUTABLE-OK` ဖြင့် ဆုံးရမည်။
