# Module 05 — Solutions

အောက်ပါ code များသည် `modules/05_modern_patterns/code/src/` မှ ကောက်နုတ်ထားသော အဖြေများ ဖြစ်သည်။ Output အားလုံးသည် Node v26.10.0 ဖြင့် တကယ် run ရလဒ်များ ဖြစ်သည်။

Run command —

```bash
export PATH="$HOME/.asdf/shims:$PATH"
cd modules/05_modern_patterns/code
node src/optional-nullish-demo.js
node src/api-client.js
node src/debounce-throttle-demo.js
node src/clone-immutable-demo.js
node src/best-practices-demo.js
```

## Exercise 1 — `?.`/`??` ဖြင့် API mapper

`src/optional-nullish-demo.js` ၏ mapper နှင့် semantics အပိုင်း —

```javascript
function mapBook(doc) {
  return {
    title: doc?.title ?? "(untitled)",
    author: doc?.author_name?.[0] ?? "(unknown author)",
    year: doc?.first_publish_year ?? null,
    editions: doc?.edition_count ?? 0,
  };
}
const incomplete = { title: "Draft Notes" }; // author/year မပါ
console.log("MAPPER incomplete ->", JSON.stringify(mapBook(incomplete)));
console.log("MAPPER null doc   ->", JSON.stringify(mapBook(null)));

console.log("?? with 0   =", 0 ?? 99);
console.log("|| with 0   =", 0 || 99);
```

တကယ် run ရလဒ် (`node src/optional-nullish-demo.js`) —

```
?. deep value      = Aung
?. missing branch  = undefined
?. call missing fn = undefined
?. array index     = undefined
?? with 0   = 0
?? with ''  = 
|| with 0   = 99
|| with ''  = fallback
MAPPER incomplete -> {"title":"Draft Notes","author":"(unknown author)","year":null,"editions":0}
MAPPER null doc   -> {"title":"(untitled)","author":"(unknown author)","year":null,"editions":0}
COMBINED (flag || null) ?? 'default' = default
OPTIONAL-NULLISH-OK
```

ရှင်းလင်းချက် — `?.` သည် null/undefined branch တွင် ရပ်တန့်ပြီး undefined ပြန်သဖြင့် `doc` ကိုယ်တိုင် null ဖြစ်လျှင်လည်း mapper သည် crash မဖြစ်ပါ။ `??` သည် null/undefined မှသာ default သုံးသဖြင့် `edition_count: 0` ကဲ့သို့ တရားဝင် သုညကို ထိန်းသိမ်းသည်။ `||` ဆိုလျှင် 0 ကိုပါ အစားထိုးပစ်မည်။

## Exercise 2 — fetch API client + AbortController + fallback

`src/api-client.js` ၏ client function —

```javascript
export async function searchBooks(query, { limit = 3, timeoutMs = 8000 } = {}) {
  const controller = new AbortController();
  const timer = setTimeout(() => controller.abort(), timeoutMs);
  try {
    const url = `${BASE}?q=${encodeURIComponent(query)}&limit=${limit}`;
    const res = await fetch(url, { signal: controller.signal });
    if (!res.ok) {
      throw new Error(`HTTP ${res.status}`); // fetch သည် 404 တွင် reject မလုပ်ပါ
    }
    const data = await res.json();
    return { source: "live", numFound: data.numFound, docs: data.docs ?? [] };
  } catch (err) {
    const reason = err.name === "AbortError" ? "timeout/abort" : err.message;
    console.log(`FALLBACK network failed (${reason}) -> using local fixture`);
    return { source: "fixture", numFound: searchFixture.numFound, docs: searchFixture.docs };
  } finally {
    clearTimeout(timer);
  }
}
```

တကယ် run ရလဒ် — live branch (`node src/api-client.js`၊ network ရှိစဉ်) —

```
GET source=live numFound=3021
BOOK {"title":"JavaScript","author":"David Flanagan","year":1996}
BOOK {"title":"JavaScript","author":"Douglas Crockford","year":2008}
BOOK {"title":"Eloquent Javascript","author":"Marijn Haverbeke","year":2009}
POST request body = {"title":"New Book"}
POST response     = 201 {"id":1,"title":"New Book"}
ABORT caught error name = AbortError
API-CLIENT-OK
```

Fallback branch ကို အတည်ပြုရန် fetch ကို တမင် ပျက်စေပြီး run ခြင်း —

```bash
node --input-type=module -e 'globalThis.fetch = async () => { throw new TypeError("fetch failed (simulated offline)"); }; await import("./src/api-client.js");'
```

တကယ် run ရလဒ် — fallback branch —

```
FALLBACK network failed (fetch failed (simulated offline)) -> using local fixture
GET source=fixture numFound=3021
BOOK {"title":"JavaScript: The Definitive Guide","author":"David Flanagan","year":1996}
BOOK {"title":"Eloquent JavaScript","author":"Marijn Haverbeke","year":2011}
BOOK {"title":"You Don't Know JS Yet","author":"Kyle Simpson","year":2020}
POST request body = {"title":"New Book"}
POST response     = 201 {"id":1,"title":"New Book"}
ABORT caught error name = AbortError
API-CLIENT-OK
```

ရှင်းလင်းချက် — Live ရလဒ်၏ title/numFound သည် Open Library ၏ လက်ရှိ data ဖြစ်ပြီး အချိန်နှင့်အမျှ ပြောင်းနိုင်သည်။ Fixture သည် ထိုပုံစံအတိုင်း local stand-in data ဖြစ်သည်။ `response.ok` စစ်ခြင်းသည် fetch ၏ အဓိက ထောင်ချောက် ဖြစ်သည် — 404/500 တွင် promise သည် fulfilled ဖြစ်နေဆဲ ဖြစ်သည်။ POST နှင့် abort demo သည် server/port မဖွင့်ဘဲ local stand-in ဖြင့် ပြထားသည်။

## Exercise 3 — debounce/throttle utilities

`src/debounce-throttle-demo.js` ၏ utility နှစ်ခု —

```javascript
export function debounce(fn, waitMs) {
  let timer = null;
  let lastArgs = null;
  function debounced(...args) {
    lastArgs = args;
    if (timer !== null) clearTimeout(timer); // activity ဆက်ရှိနေလျှင် နောက်ရွှေ့သည်
    timer = setTimeout(() => {
      timer = null;
      fn(...lastArgs);
    }, waitMs);
  }
  debounced.cancel = () => {
    if (timer !== null) clearTimeout(timer);
    timer = null;
  };
  debounced.flush = () => {
    if (timer !== null) {
      clearTimeout(timer);
      timer = null;
      fn(...lastArgs);
    }
  };
  return debounced;
}

export function throttle(fn, intervalMs) {
  let lastRun = -Infinity;
  function throttled(...args) {
    const now = Date.now();
    if (now - lastRun >= intervalMs) {
      lastRun = now;
      fn(...args);
    }
  }
  return throttled;
}
```

တကယ် run ရလဒ် (`node src/debounce-throttle-demo.js`) —

```
DEBOUNCE calls = ["javascript"]
DEBOUNCE cancel -> calls = []
DEBOUNCE flush -> calls = ["important"]
THROTTLE 3 runs from 12 events: [0,5,10]
DEBOUNCE-THROTTLE-OK
```

ရှင်းလင်းချက် — Keystroke ၅ ခုသည် 10ms ခြား ဝင်လာပြီး waitMs (40ms) ထက် မြန်သဖြင့် timer အမြဲ ပြန်ရွှေ့ခံရသည် — activity ရပ်ပြီးနောက် နောက်ဆုံး value ("javascript") ဖြင့် တစ်ကြိမ်သာ run သည်။ Cancel သည် pending timer ကို ဖျက်သဖြင့် run သုည၊ flush သည် ချက်ချင်း run သည်။ Throttle သည် 10ms ခြား event ၁၂ ခုကို 50ms interval ဖြင့် ၃ ကြိမ်သာ ခွင့်ပြုသည် — ပထမ event (0) သည် leading edge ဖြစ်၍ ချက်ချင်း run သည်။ Run count သည် setTimeout resolution အရ ၂–၄ အတွင်း ကွဲနိုင်သဖြင့် assert ကို range ဖြင့် စစ်ထားသည်။

## Exercise 4 — shallow copy အန္တရာယ်နှင့် immutable update

`src/clone-immutable-demo.js` ၏ သုံးပုံစံ —

```javascript
// 1) Shallow copy — nested object များ မျှသုံးနေဆဲ
const shallow = { ...state };
shallow.user.prefs.theme = "light";
console.log("SHALLOW original theme after edit =", state.user.prefs.theme);
state.user.prefs.theme = "dark"; // ပြန်ထားသည်

// 2) structuredClone — built-in deep clone
const deep = structuredClone(state);
deep.user.prefs.theme = "light";
deep.tags.push("async");

// 3) Immutable update — ပြောင်းသည့် branch ကိုသာ အသစ်တည်ဆောက်ခြင်း
const next = {
  ...state,
  user: {
    ...state.user,
    prefs: { ...state.user.prefs, fontSize: 16 },
  },
};
assert.equal(next.tags, state.tags); // မပြောင်းသည့် branch သည် reference မျှသုံးသည်
```

တကယ် run ရလဒ် (`node src/clone-immutable-demo.js`) —

```
SHALLOW original theme after edit = light
DEEP original theme = dark | original tags = ["js","mcp"]
IMMUTABLE old fontSize = 14 | new fontSize = 16
CLONE LIMIT function -> DataCloneError
CLONE RICH Date/Set/Map -> 1970-01-01T00:00:00.000Z 2 v
JSON ROUNDTRIP loses types -> string {}
CLONE-IMMUTABLE-OK
```

ရှင်းလင်းချက် — Spread သည် တစ်လွှာသာ copy သဖြင့် nested edit က မူရင်းကို ပြောင်းစေသည်။ `structuredClone` သည် nested အားလုံးကို သီးခြားခွဲပေးပြီး Date/Set/Map type များပါ ထိန်းသိမ်းသည်။ Function ပါလျှင် `DataCloneError` ပစ်သည်။ JSON round-trip သည် Date ကို string၊ Set ကို `{}` အဖြစ် ပြောင်းပစ်သဖြင့် type ပျောက်သည်။ Immutable update တွင် မပြောင်းသည့် `tags` branch သည် reference အတိုင်း မျှသုံးထားသဖြင့် change detection (reference နှိုင်းယှဉ်ခြင်း) အတွက် သင့်တော်သည်။

## Best practices demo

`node src/best-practices-demo.js` ၏ တကယ် run ရလဒ် —

```
CLARITY applyDiscount(1000, 15) = 850
PURE pureAdd(2,3) = 5 | impure counter after 2 calls = 2
TRUST valid   -> {"a":3,"b":4}
TRUST invalid -> a and b must be numbers
TRUST malformed -> SyntaxError
BEST-PRACTICES-OK
```

ရှင်းလင်းချက် — Guard clause ဖြင့် input စစ်ပြီးမှ တွက်ချက်ခြင်း (clarity)၊ side effect မရှိသည့် pure function၊ ပြင်ပ JSON ကို parse ပြီး type စစ်မှသာ လက်ခံခြင်း (trust boundary) တို့ကို ပြထားသည်။ MCP tool handler ၏ zod validation သည် ဤ trust boundary pattern ၏ ဆက်လက်အလွှာ ဖြစ်သည်။

## Python lab ဖြင့် ပြန်စစ်ခြင်း

```bash
python3 modules/05_modern_patterns/lab.py
```

တကယ် run ရလဒ် —

```
  ?. deep value = 'Aung'; missing branch = None (undefined)
  ?? keeps 0 and ''; || replaces them (0 || 99 = 99)
  mapper incomplete -> {"title": "Draft Notes", "author": "(unknown author)", "year": null}
[OK] exercise_1 — optional chaining and nullish coalescing passed
  live: source=live numFound=3
  network failed (HTTP 404) -> local fixture
  404: response.ok False -> fallback source=fixture
  network failed (fetch failed) -> local fixture
  offline: source=fixture docs[0].title='JavaScript'
  network failed (AbortError: The operation was aborted.) -> local fixture
  abort: cancelled request falls back to fixture
[OK] exercise_2 — fetch client with fallback passed
  debounce: 5 keystrokes -> 1 run at tick 80 value='javascript'
  debounce cancel at tick 60 (before deadline 80) -> 0 runs
  throttle: 12 events -> 3 runs at ticks [0, 50, 100]
[OK] exercise_3 — debounce and throttle scheduling passed
  shallow: editing nested prefs changed original theme -> 'light'
  deep: original theme='dark' tags=['js', 'mcp']
  immutable: old fontSize=14 new fontSize=16; tags branch shared = True
  clone limit: DataCloneError: function could not be cloned
[OK] exercise_4 — shallow vs deep clone and immutability passed
[PASS] All 4/4 exercises passed successfully.
```

Lab သည် network မလိုပါ — fetch client ကို Python dict/list ဖြင့် simulate လုပ်ပြီး live/404/offline/abort လေးမျိုးလုံးကို deterministic စစ်ထားသည်။
