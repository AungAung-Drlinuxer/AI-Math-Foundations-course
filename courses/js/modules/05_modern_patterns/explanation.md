# Module 05 — Modern Patterns — API Client၊ Debounce/Throttle နှင့် Immutability

![Modern Patterns — API Client နှင့် Utility](../../images/ch05_modern_patterns.svg)

*Figure — fetch/AbortController/response.json() ၏ request လမ်းကြောင်းနှင့် debounce/throttle timing utility — `?.`/`??` သည် null/undefined ကို ဘေးကင်းစွာ ကိုင်တွယ်ပြီး structuredClone သည် deep copy ဖြစ်သည်။*

## ဇာတ်လမ်းအစ

Search box တစ်ခုတွင် user က "javascript" ဟု ရိုက်ထည့်သည် — keystroke တစ်ခုတိုင်း fetch တစ်ခု ထွက်သွားသဖြင့် API သည် စက္ကန့်ပိုင်းအတွင်း request ဆယ်ချီ လက်ခံလိုက်ရသည်။ တစ်ဖက်တွင် settings form တစ်ခုက `state.user.prefs.theme` ကို ဖတ်ရာ `prefs` မပါသည့် user တစ်ဦးအတွက် app တစ်ခုလုံး crash သွားသည် — "Cannot read properties of undefined"။ နောက်တစ်နေ့တွင် developer တစ်ဦးက `{ ...state }` ဖြင့် copy လုပ်ပြီး nested object ကို ပြင်လိုက်ရာ မူရင်း state ပါ ပြောင်းသွားပြီး undo feature တစ်ခုလုံး ပျက်သွားသည်။ ဤပြဿနာ သုံးခုလုံးသည် modern JavaScript pattern များဖြင့် တိုက်ရိုက် ဖြေရှင်းနိုင်သည် — debounce ဖြင့် keystroke rate ကို ထိန်းခြင်း၊ `?.`/`??` ဖြင့် missing field ကို ဘေးကင်းစွာ ဖတ်ခြင်း၊ `structuredClone`/immutable update ဖြင့် state ကို ကာကွယ်ခြင်း။

ဤ module သည် course ၏ နောက်ဆုံးအခန်း ဖြစ်သည်။ Runtime၊ syntax၊ function၊ data၊ async တို့ကို သင်ပြီးနောက် production codebase တစ်ခုတွင် နေ့စဉ် သုံးရမည့် pattern များကို စုစည်းပေးသည်။ MCP client တစ်ခု၏ HTTP transport၊ rate limiting၊ capability access အားလုံးသည် ဤ pattern များပေါ်တွင် တည်ဆောက်ထားခြင်း ဖြစ်သည်။

သင်ခန်းစာကို အောက်ပါအစဉ်အတိုင်း ဖတ်ရမည် —

1. **Introduction** — pattern မလိုလျှင် ဖြစ်လာမည့် ပြဿနာများကို သိရမည် (ဤအပိုင်း)။
2. **Intuitive Explanation** — နေ့စဉ်ဘဝ ဥပမာဖြင့် pattern များကို နားလည်ရမည်။
3. **Visual Explanation** — plate နှင့် Mermaid diagram များဖြင့် မြင်ရမည်။
4. **Conceptual Foundation** — `?.`/`??`, fetch, debounce/throttle, clone, best practice ကို တိကျစွာ လေ့လာရမည်။
5. **Step-by-Step Examples** — mapper မှ API client အထိ အဆင့်ဆင့် လိုက်ရမည်။
6. **AI Connection** — MCP Streamable HTTP နှင့် ချိတ်ဆက်ရမည်။
7. **Implementation** — JSON API client project ကို ကိုယ်တိုင် run ရမည်။
8. **Knowledge Check** — မိမိကိုယ်တိုင် ပြန်ဖြေရမည်။

## သမိုင်းနောက်ခံ

**JavaScript — Brendan Eich, 1995**။ Brendan Eich သည် Netscape တွင် ၁၉၉၅ ခုနှစ်က ရက် ၁၀ အတွင်း ဘာသာစကား၏ ပထမ prototype ကို ရေးသားခဲ့သည်။ ၁၉၉၇ ခုနှစ်တွင် ECMA-262 စံ ဖြစ်လာသည်။ Browser တွင်သာ ရှိခဲ့သော ဘာသာစကားကို **Ryan Dahl** က ၂၀၀၉ ခုနှစ်တွင် Node.js ဖြင့် server-side သို့ ယူဆောင်လာခဲ့သည် — ယနေ့ `fetch` နှင့် `structuredClone` ကဲ့သို့ browser API များ Node တွင်ပါ built-in ရှိလာခြင်းသည် ထိုလမ်းကြောင်း၏ ဆက်လက်ဖြစ်ထွန်းမှု ဖြစ်သည်။

**ES2015 (ES6)** သည် let/const, class, Promise, module ကို မိတ်ဆက်ခဲ့ပြီး modern codebase ၏ အခြေခံ ဖြစ်လာသည်။ **Optional chaining (`?.`) နှင့် nullish coalescing (`??`)** ကို ECMAScript 2020 တွင် ထည့်သွင်းခဲ့သည် — ထိုမတိုင်မီက nested null check များကို `&&` chain ဖြင့် ရေးခဲ့ရသည်။ **fetch** သည် browser တွင် XMLHttpRequest ကို အစားထိုးရန် Promise-based API အဖြစ် ပေါ်လာပြီး Node.js 18 တွင် global built-in ဖြစ်လာသည်။ **structuredClone** သည် HTML spec ၏ structured clone algorithm ကို browser နှင့် Node (v17+) တွင် global function အဖြစ် ရရှိစေခြင်း ဖြစ်သည် — `JSON.parse(JSON.stringify(x))` hack နှင့် lodash ၏ `cloneDeep` ကို အစားထိုးနိုင်သည့် built-in နည်းလမ်း ဖြစ်သည်။

## အခြေခံသဘောတရား

### Intuitive Explanation — စာတိုက်၊ မီးပွိုင့်နှင့် မိတ္တူ

`?.` သည် အထပ်ထပ်ရှိသော စာတိုက်ပုံးတန်းတစ်ခုတွင် ပုံးနံပါတ် ရှာသကဲ့သို့ ဖြစ်သည် — အဆင့်တစ်ခုတွင် ပုံးမရှိလျှင် ဆက်မရှာဘဲ "မတွေ့ပါ" (undefined) ဟု ပြန်လာသည်။ ပုံးမရှိဘဲ လက်ထိုးဖွင့်ကြည့်ခြင်း (error) မဖြစ်တော့ပါ။ `??` သည် "ပုံးထဲတွင် စာမရှိမှသာ (null/undefined) backup စာသုံးမည်" ဟူသော စည်းမျဉ်း ဖြစ်သည် — စာထဲတွင် သုည (0) သို့မဟုတ် စာလုံးအလွတ် ("") ရေးထားလျှင် ထိုတန်ဖိုးအတိုင်း လက်ခံသည်။ `||` ကမူ "စာမရှိ၊ သုညရေးထား၊ အလွတ်ရေးထား — အားလုံးကို backup ဖြင့် အစားထိုးမည်" ဟု ဆုံးဖြတ်သဖြင့် တရားဝင် သုညတန်ဖိုးများပါ ပျောက်တတ်သည်။

Debounce သည် မီးပွိုင့်မဟုတ်ဘဲ စောင့်ဆိုင်းခန်းတစ်ခု ဖြစ်သည် — လူတစ်ဦး ဝင်လာတိုင်း စောင့်ချိန် ပြန်စသည်။ လူဝင်မှု ရပ်သွားမှ (activity pause) တံခါးဖွင့်သည်။ Throttle သည် မီးပွိုင့် ဖြစ်သည် — အချိန်ခြားနားချက် တစ်ခုအတွင်း တစ်ကြိမ်သာ ဖြတ်ခွင့်ပြုသည်။ လူဘယ်နှစ်ဦး လာလာ စည်းမျဉ်း မပြောင်းပါ။ Shallow copy သည် အိမ်၏ သော့ကို မိတ္တူကူးခြင်း ဖြစ်သည် — အိမ်ထဲရှိ ပစ္စည်း (nested object) သည် မူရင်းနှင့် မျှသုံးနေဆဲ ဖြစ်သည်။ `structuredClone` သည် အိမ်တစ်လုံးလုံးကို ပစ္စည်းအားလုံးနှင့်တကွ အသစ်ဆောက်ခြင်း ဖြစ်သည်။

### Visual Explanation — request လမ်းကြောင်းနှင့် timing ပုံစံ

အထက်ပါ plate တွင် fetch(url) မှ response.json() အထိ GET/POST လမ်းကြောင်း၊ AbortController ၏ cancel အခန်းကဏ္ဍ၊ debounce (activity ရပ်ပြီးမှ တစ်ကြိမ်) နှင့် throttle (interval တစ်ခုလျှင် အများဆုံး တစ်ကြိမ်) တို့ကို ပြထားသည်။

**Figure 1 — fetch request ၏ အဆင့်ဆင့် လမ်းကြောင်း**

```mermaid
sequenceDiagram
  participant C as API client
  participant A as AbortController
  participant S as Open Library server
  C->>A: controller ဖန်တီး + timeout timer စ
  C->>S: fetch(url, {signal}) — GET search.json
  alt network အောင်မြင်
    S-->>C: Response (status 200)
    C->>C: response.ok စစ် — true
    C->>C: await response.json() — parse
    C-->>C: {source:"live", docs:[...]}
  else network ပျက် / timeout
    A->>S: abort() — in-flight request cancel
    S-->>C: AbortError / TypeError
    C-->>C: catch -> local fixture {source:"fixture"}
  end
```

**ပုံရှင်းလင်းချက် (Figure 1):** Request တစ်ခုသည် controller ၏ signal နှင့် ချိတ်ဆက်ထားသည် — timeout ကျော်လျှင် `abort()` က in-flight request ကို cancel လုပ်ပြီး `AbortError` ဖြစ်စေသည်။ Response ရောက်လျှင် `ok` ကို အရင်စစ်ရသည် — fetch သည် 404 တွင် reject မလုပ်ပါ။ JSON parse သည် ဒုတိယ await ဖြစ်သည်။ Network ပျက်လျှင် catch branch က local fixture ဖြင့် ဆက်လုပ်သဖြင့် demo သည် offline တွင်လည်း ပြီးဆုံးသည်။

### Conceptual Foundation — modern pattern ငါးမျိုး

**Optional chaining (`?.`)** — `obj?.a?.b` သည် အဆင့်တစ်ခုတွင် null/undefined တွေ့လျှင် ချက်ချင်း ရပ်တန့်ပြီး undefined ပြန်သည် (short-circuit)။ Property access (`obj?.a`)၊ method call (`obj.fn?.()`)၊ array index (`arr?.[0]`) သုံးပုံစံလုံး ရသည်။ `&&` chain (`obj && obj.a && obj.a.b`) ၏ အစားထိုး ဖြစ်သော်လည်း ကွာခြားချက် ရှိသည် — `&&` သည် falsy အားလုံး (0, "") တွင် ရပ်နိုင်သဖြင့် တရားဝင် falsy တန်ဖိုးကို ဖြတ်မိနိုင်သည်။ `?.` သည် null/undefined မှသာ ရပ်သည်။

**Nullish coalescing (`??`)** — `a ?? b` သည် a က null/undefined ဖြစ်မှသာ b ကို သုံးသည်။ `||` သည် falsy အားလုံးကို အစားထိုးသဖြင့် `0 || 99` သည် 99 ဖြစ်သွားသည် — quantity 0၊ volume 0 ကဲ့သို့ တရားဝင် သုညများ ပျောက်ဆုံးစေသည့် bug ဖြစ်သည်။ `??` နှင့် `||`/`&&` ကို ခွင်းကွင်းမပါဘဲ တိုက်ရိုက် ရောရေး၍ မရပါ (SyntaxError) — `(a || b) ?? c` ဟု ခွဲရေးရမည်။ **API mapper** တွင် နှစ်ခုပေါင်းသုံးသည် — `doc?.author_name?.[0] ?? "(unknown author)"` သည် missing branch ကို ဘေးကင်းစွာ ဖြတ်ပြီး default ပေးသည်။

**fetch နှင့် JSON APIs** — `fetch(url, options)` သည် Promise ပြန်သည်။ GET တွင် URL query ကို `encodeURIComponent` ဖြင့် encode ရမည်။ Response ရောက်လျှင် (၁) `response.ok` (status 200–299) စစ်၊ (၂) `await response.json()` ဖြင့် parse — နှစ်ဆင့်လုံး await လိုသည်။ **POST** တွင် `method: "POST"`၊ `headers: {"content-type": "application/json"}`၊ `body: JSON.stringify(payload)` သတ်မှတ်ရမည် — body ကို stringify မလုပ်လျှင် server က object ကို နားမလည်ပါ။ Content type မကိုက်လျှင် parse error ဖြစ်နိုင်သဖြင့် header သည် စာချုပ် ဖြစ်သည်။ **API client** တစ်ခုသည် base URL၊ timeout၊ error handling၊ response mapping ကို function တစ်ခုတည်းတွင် စုစည်းပေးသည်။ **AbortController** — `controller.signal` ကို fetch ထဲ ပေးပြီး `controller.abort()` ခေါ်လျှင် request cancel ဖြစ်ကာ `AbortError` reject ဖြစ်သည်။ Timeout pattern မှာ `setTimeout(() => controller.abort(), ms)` ဖြစ်သည်။ Browser တွင် CORS (cross-origin policy) နှင့် credentials (cookie ပါ/မပါ) ကိုလည်း ထည့်စဉ်းစားရသည် — Node တွင် CORS ကန့်သတ်ချက် မရှိပါ။ axios ကဲ့သို့ library သည် 4xx/5xx တွင် throw လုပ်ပေးသော်လည်း fetch သည် မလုပ်ပေးသဖြင့် `ok` စစ်ခြင်းသည် fetch သုံးသူ၏ တာဝန် ဖြစ်သည်။

**Debounce** — `debounce(fn, waitMs)` သည် closure ထဲတွင် timer ကို သိမ်းသည်။ Call တစ်ခု ဝင်တိုင်း ရှိပြီး timer ကို `clearTimeout` လုပ်ပြီး အသစ်ပြန်စသည် — activity ရပ်ပြီး waitMs ကြာမှ fn တစ်ကြိမ် run သည်။ Search input အတွက် စံနည်းလမ်း ဖြစ်သည်။ **Throttle** — `throttle(fn, intervalMs)` သည် နောက်ဆုံး run ချိန်ကို မှတ်ထားပြီး interval မပြည့်မီ call များကို လျစ်လျူရှုသည် — leading edge (ပထမ call ချက်ချင်း run) ပုံစံ ဖြစ်သည်။ Scroll/resize handler အတွက် သင့်သည်။ **Cancel/flush** — component unmount တွင် pending debounce call ကို `cancel()` ဖြင့် ဖျက်ရမည် (memory leak နှင့် မလိုအပ်သော request ကာကွယ်ရန်)၊ အရေးကြီးသည့် pending call ကို `flush()` ဖြင့် ချက်ချင်း run နိုင်သည်။

**Shallow copy vs deep clone** — spread (`{ ...obj }`)၊ `Object.assign`၊ `slice()` တို့သည် တစ်လွှာသာ copy သည် — nested object များသည် reference အတိုင်း မျှသုံးနေဆဲ ဖြစ်သည်။ `structuredClone(obj)` သည် built-in deep clone ဖြစ်ပြီး Date, Map, Set, RegExp, ArrayBuffer, circular reference များပါ ကိုင်တွယ်နိုင်သည်။ ကန့်သတ်ချက် — function, DOM node, Error ၏ အချို့အစိတ်အပိုင်းများကို clone မလုပ်နိုင်ဘဲ `DataCloneError` ပစ်သည်။ `JSON.parse(JSON.stringify(x))` သည် Date ကို string အဖြစ်၊ Set/Map ကို object အဖြစ် ပြောင်းပစ်သဖြင့် type ပျောက်သည်။ **Immutable update** — ပြောင်းသည့် branch ကိုသာ spread ဖြင့် အသစ်ဆောက်ပြီး မပြောင်းသည့် branch ကို reference အတိုင်း ထားသည် — React/state library များ၏ change detection (reference နှိုင်းယှဉ်ခြင်း) အတွက် အဓိက လိုအပ်ချက် ဖြစ်သည်။ **When not to clone** — data ကြီးများကို မလိုအပ်ဘဲ clone လုပ်လျှင် memory/CPU ကုန်သည်။ ပြောင်းမည့် branch ကိုသာ immutable update လုပ်ခြင်းသည် အမြဲ ပိုသက်သာသည်။

**Best practices** — (၁) **Clarity over cleverness** — ရည်ရွယ်ချက် ထင်ရှားသည့် အမည်၊ guard clause၊ one-liner လိမ်မာမှုထက် ဖတ်ရလွယ်မှု။ (၂) **Pure function** — input တူလျှင် output တူ၊ side effect မရှိ — test ရလွယ်ပြီး predict လုပ်ရလွယ်သည်။ (၃) **Consistent module boundaries** — public API ကို export ဖြင့်သာ ဖွင့်ပြီး internal helper များကို ဝှက်ထားသည်။ (၄) **Security/trust boundaries** — ပြင်ပ JSON (user input, API response, model output) ကို မယုံရ — parse ပြီး schema စစ်ပြီးမှ သုံးရမည်။ ဤသည်မှာ MCP server ၏ zod validation အထိ ဆက်စပ်နေသည်။ (၅) **Linting** — ESLint ကဲ့သို့ linter ဖြင့် unused variable၊ missing await၊ ban-list pattern များကို commit မတိုင်မီ ဖမ်းရမည်။

**Review checklist** — code review တစ်ခုတွင် အောက်ပါအချက်များကို စစ်ရမည် —

1. Async call တိုင်းတွင် error handling (try/catch သို့ .catch) ရှိသလား။
2. ပြင်ပ data ကို `?.`/`??` ဖြင့် ဘေးကင်းစွာ ဖတ်ပြီး schema စစ်ထားသလား။
3. `response.ok` စစ်ပြီးမှ `json()` parse လုပ်သလား။
4. Expensive handler များတွင် debounce/throttle တပ်ထားသလား — cancel/flush လိုအပ်သလား။
5. State update သည် immutable ဖြစ်သလား — shallow copy ဖြင့် nested mutation မလုပ်မိဘူးလား။
6. Function သည် pure ဖြစ်နိုင်သလား — side effect ကို boundary တစ်ခုတည်းတွင် စုထားသလား။

ဤ module ပြီးဆုံးခြင်းသည် JavaScript track ၏ နောက်ဆုံးအခန်း (25/25 lesson) ပြီးဆုံးခြင်း ဖြစ်သည် — runtime၊ syntax၊ function၊ data၊ async၊ modern pattern အားလုံး လွှမ်းခြုံပြီးဖြစ်၍ TypeScript/React/Node framework သို့ ဆက်လက်လေ့လာနိုင်ပြီ ဖြစ်သည်။

### Step-by-Step Examples — mapper မှ best practice အထိ

**အဆင့် ၁ — `?.` နှင့် `??` ၏ semantics။** `node src/optional-nullish-demo.js` ၏ တကယ် run ရလဒ် —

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

`??` သည် 0 နှင့် "" ကို ထိန်းသိမ်းပြီး `||` သည် အစားထိုးပစ်သည်ကို တိုက်ရိုက် နှိုင်းယှဉ်ပြထားသည်။

**အဆင့် ၂ — API client (live fetch)။** `node src/api-client.js` ၏ တကယ် run ရလဒ် (network ရှိစဉ်) —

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

Open Library ၏ live ရလဒ် ဖြစ်သည် — numFound သည် အချိန်နှင့်အမျှ ပြောင်းနိုင်သည်။ POST နှင့် abort ကို server မဖွင့်ဘဲ local stand-in ဖြင့် ပြထားသည်။

**အဆင့် ၃ — fallback branch။** Fetch ကို တမင် ပျက်စေပြီး run စစ်ခဲ့သည့် တကယ် run ရလဒ် —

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

Network မရလျှင် fixture ဖြင့် ဆက်လုပ်ကြောင်း `source=fixture` က အတည်ပြုသည်။

**အဆင့် ၄ — debounce/throttle timing။** `node src/debounce-throttle-demo.js` ၏ တကယ် run ရလဒ် —

```
DEBOUNCE calls = ["javascript"]
DEBOUNCE cancel -> calls = []
DEBOUNCE flush -> calls = ["important"]
THROTTLE 3 runs from 12 events: [0,5,10]
DEBOUNCE-THROTTLE-OK
```

Keystroke ၅ ခုမှ search တစ်ကြိမ်သာ ထွက်သည်။ Cancel လုပ်လျှင် သုည၊ flush လုပ်လျှင် ချက်ချင်း တစ်ကြိမ်။ 10ms ခြား event ၁၂ ခုကို 50ms throttle က ၃ ကြိမ်သာ ခွင့်ပြုသည်။

**အဆင့် ၅ — clone နှင့် immutability။** `node src/clone-immutable-demo.js` ၏ တကယ် run ရလဒ် —

```
SHALLOW original theme after edit = light
DEEP original theme = dark | original tags = ["js","mcp"]
IMMUTABLE old fontSize = 14 | new fontSize = 16
CLONE LIMIT function -> DataCloneError
CLONE RICH Date/Set/Map -> 1970-01-01T00:00:00.000Z 2 v
JSON ROUNDTRIP loses types -> string {}
CLONE-IMMUTABLE-OK
```

Shallow copy တွင် nested edit က မူရင်းကို ပြောင်းစေပြီး deep clone တွင် မပြောင်းပါ။ JSON round-trip သည် Date ကို string၊ Set ကို `{}` အဖြစ် ပြောင်းပစ်သည်။

**Figure 2 — debounce နှင့် throttle ၏ ဆုံးဖြတ်ချက်**

```mermaid
flowchart TD
  E["event ဝင်လာ (keystroke/scroll)"] --> Q{"မည်သည့် strategy?"}
  Q -->|"debounce"| D["ရှိပြီး timer ကို clearTimeout"]
  D --> D2["timer အသစ် — waitMs ပြန်စ"]
  D2 --> D3{"waitMs အတွင်း event ထပ်ဝင်?"}
  D3 -->|"ဟုတ်"| D
  D3 -->|"မဟုတ်"| D4["fn တစ်ကြိမ် run — နောက်ဆုံး value"]
  Q -->|"throttle"| T{"now - lastRun >= interval?"}
  T -->|"ဟုတ်"| T2["fn ချက်ချင်း run + lastRun မှတ်"]
  T -->|"မဟုတ်"| T3["call ကို လျစ်လျူရှု"]
```

**ပုံရှင်းလင်းချက် (Figure 2):** Debounce သည် event တိုင်းတွင် timer ကို ပြန်ရွှေ့သဖြင့် activity ရပ်မှသာ run သည် — နောက်ဆုံး value ကိုသာ သုံးသည်။ Throttle သည် နောက်ဆုံး run ချိန်နှင့် interval ကို နှိုင်းယှဉ်ပြီး leading edge တွင် ချက်ချင်း run သည် — activity ဆက်ရှိနေသော်လည်း ပုံမှန် အကြိမ်ရေ ထွက်သည်။ Search input အတွက် debounce၊ scroll/resize အတွက် throttle ဟူသည်မှာ လက်တွေ့ လမ်းညွှန် ဖြစ်သည်။

## နည်းလမ်း နှိုင်းယှဉ်ချက်

**`?.`/`??` vs `&&`/`||`** —

| အချက် | `?.` / `??` | `&&` / `||` |
|---|---|---|
| ရပ်တန့်သည့် condition | null/undefined သာ | falsy အားလုံး (0, "", false, NaN) |
| `0 ?? 99` / `0 || 99` | 0 (တန်ဖိုး ထိန်းသိမ်း) | 99 (အစားထိုးခံရ) |
| Nested access | `a?.b?.c` — တိုတောင်းရှင်းလင်း | `a && a.b && a.b.c` — ရှည်ထွက် |
| Default ပေးခြင်း | null/undefined မှသာ | falsy ဖြစ်လျှင် အမြဲ |
| ရောသုံးခြင်း | ခွင်းကွင်းလို — `(a || b) ?? c` | `||`/`&&` အချင်းချင်း ရော၍ရ |

**Debounce vs throttle vs clone နည်းလမ်းများ** —

| အချက် | Debounce | Throttle |
|---|---|---|
| Run သည့်အချိန် | activity ရပ်ပြီး waitMs ကြာမှ | interval တစ်ခုလျှင် အများဆုံး တစ်ကြိမ် |
| ဆက်တိုက် event အောက်တွင် | လုံးဝ မ run နိုင် (နောက်ဆုံးမှ တစ်ကြိမ်) | ပုံမှန် အကြိမ်ရေ ထွက် |
| သင့်တော်သည့်နေရာ | search input, form autosave | scroll, resize, mousemove |
| Cancel/flush | လိုအပ် — unmount တွင် ဖျက်ရ | leading edge ဖြစ်၍ မလို |

| Copy နည်း | နက်ရှိုင်းမှု | Date/Set/Map | Function |
|---|---|---|---|
| Spread / slice | တစ်လွှာ (shallow) | reference မျှသုံး | reference မျှသုံး |
| JSON round-trip | deep | type ပျောက် (string/{}) | ပျောက်ဆုံး |
| structuredClone | deep | အပြည့်အစုံ ထိန်းသိမ်း | DataCloneError |

## AI နှင့် ဆက်စပ်မှု (AI Connection)

MCP ၏ **Streamable HTTP transport** သည် HTTP POST ပေါ်တွင် JSON-RPC message များ ပို့ခြင်း ဖြစ်သည် — ဤ module ၏ fetch + JSON.stringify body + content-type header + response.json() parse ပုံစံအတိုင်း ဖြစ်သည်။ Client က request တစ်ခု ပို့လျှင် server သည် JSON response (သို့) SSE stream ပြန်သည် — `AbortController` ဖြင့် cancel နိုင်ခြင်းသည် long-running tool call ကို ရပ်တန့်ရာတွင် လိုအပ်သည်။ Timeout မထားလျှင် ပျက်နေသည့် server ကြောင့် agent တစ်ခုလုံး ရပ်သွားနိုင်သည်။

**Debounce/throttle → rate limiting**။ Agent တစ်ခုသည် tool ကို အလွန်အကျွံ မခေါ်စေရန် client-side rate limit လိုအပ်သည် — throttle သည် "interval တစ်ခုလျှင် အများဆုံး တစ်ကြိမ်" ဟူသော စည်းမျဉ်းကို တိုက်ရိုက် implement လုပ်ပေးသည်။ Search ကဲ့သို့ user input နှင့် ချိတ်ဆက်ထားသည့် tool ခေါ်ယူမှုတွင် debounce သည် မလိုအပ်သော request များကို ဖြတ်တောက်ပေးသည်။

**`?.`/`??` → safe capability access**။ MCP server ၏ capabilities object တွင် `tools`, `resources`, `prompts` အကုန် မပါနိုင်ပါ — `serverCapabilities?.tools?.listChanged ?? false` ကဲ့သို့ ဖတ်ခြင်းသည် missing capability ကြောင့် crash မဖြစ်စေပါ။ Model ထုတ်ပေးသည့် JSON argument တွင် field များ ပျောက်နိုင်သဖြင့် mapper pattern (`args?.query ?? ""`) သည် tool handler များ၏ ပထမဆုံး အကာအကွယ် ဖြစ်သည်။ ထို့နောက် zod/schema validation ဖြင့် ထပ်စစ်ခြင်းသည် trust boundary ၏ ဒုတိယအလွှာ ဖြစ်သည်။

**structuredClone → immutable message handling**။ MCP message history ကို ပြင်ရာတွင် မူရင်း message များကို မထိခိုက်စေရန် immutable update (သို့) deep clone လိုအပ်သည် — conversation branch တစ်ခု ပြောင်းလျှင် အခြား branch များ မပျက်စေရန် ဖြစ်သည်။ ဤ module ၏ clone demo သည် ထိုအခြေခံကို ပေးသည်။

## လက်တွေ့ဥပမာ

Module ၏ project — `code/src/api-client.js` (JSON API client: Open Library search + AbortController + fixture fallback)။ အဓိက အပိုင်း —

```javascript
import { searchFixture } from "./fixture.js";

export async function searchBooks(query, { limit = 3, timeoutMs = 8000 } = {}) {
  const controller = new AbortController();
  const timer = setTimeout(() => controller.abort(), timeoutMs);
  try {
    const url = `${BASE}?q=${encodeURIComponent(query)}&limit=${limit}`;
    const res = await fetch(url, { signal: controller.signal });
    if (!res.ok) {
      throw new Error(`HTTP ${res.status}`);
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

Run command နှင့် တကယ် run ရလဒ် (network ရှိစဉ်) —

```bash
cd modules/05_modern_patterns/code && node src/api-client.js
```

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

`finally` ထဲတွင် `clearTimeout(timer)` ခေါ်ခြင်းသည် request အောင်မြင်သွားလျှင် timeout timer ကျန်မနေစေရန် ဖြစ်သည် — timer ကျန်လျှင် process ဆက်မပြီးနိုင်ပါ။ POST demo သည် Open Library read-only ဖြစ်၍ local stand-in (request ပုံစံပြ + echo response) ဖြင့်သာ ပြသည် — server/port မဖွင့်ပါ။ Best practice demo (`node src/best-practices-demo.js`) ၏ တကယ် run ရလဒ် —

```
CLARITY applyDiscount(1000, 15) = 850
PURE pureAdd(2,3) = 5 | impure counter after 2 calls = 2
TRUST valid   -> {"a":3,"b":4}
TRUST invalid -> a and b must be numbers
TRUST malformed -> SyntaxError
BEST-PRACTICES-OK
```

## သတိထားရမည့်အချက်များ

1. **`||` ဖြင့် default ပေးခြင်း** — `count || 10` သည် count=0 ကို 10 ဖြင့် အစားထိုးပစ်သည်။ `??` ကို သုံးရမည်။
2. **`?.` သည် error ကို လုံးဝ မကာကွယ်** — null/undefined မှသာ ရပ်သည်။ Type မှားနေသည့် object (ဥပမာ string) တွင် method မရှိလျှင် `?.()` က undefined ပြန်သော်လည်း အခြား access များတွင် error ဖြစ်နိုင်သေးသည်။
3. **`??` နှင့် `||`/`&&` တိုက်ရိုက်ရောရေးခြင်း** — SyntaxError ဖြစ်သည်။ ခွင်းကွင်းဖြင့် ခွဲရမည်။
4. **fetch ၏ 404 ကို မစစ်ခြင်း** — `response.ok` မစစ်ဘဲ `json()` ခေါ်လျှင် error body ကို data ဟု ထင်မိနိုင်သည်။
5. **AbortController timer ကို မရှင်းခြင်း** — `clearTimeout` မလုပ်လျှင် timer ကျန်ပြီး process မပြီးဆုံးနိုင်ပါ။ `finally` တွင် ရှင်းရမည်။
6. **Debounce cancel မလုပ်ခြင်း** — unmount ပြီးနောက် pending call run သွားလျှင် memory leak နှင့် မလိုအပ်သော request ဖြစ်သည်။
7. **Shallow copy ကို deep copy ဟု ထင်ခြင်း** — spread သည် nested object များကို မျှသုံးနေဆဲ ဖြစ်သည်။ Nested edit မလုပ်မီ clone နည်းလမ်း မှန်ကန်ကြောင်း စစ်ရမည်။
8. **structuredClone တွင် function ပါခြင်း** — `DataCloneError` ပစ်သည်။ Function/class instance ပါသည့် data ကို clone မလုပ်ရ — immutable update ဖြင့် အစားထိုးရမည်။
9. **မလိုအပ်ဘဲ clone လုပ်ခြင်း** — data ကြီးတစ်ခုလုံးကို clone လုပ်ခြင်းထက် ပြောင်းသည့် branch ကိုသာ အသစ်ဆောက်ခြင်းက သက်သာသည်။
10. **ပြင်ပ JSON ကို ယုံခြင်း** — parse အောင်မြင်ရုံဖြင့် schema မှန်သည်ဟု မဆိုနိုင်ပါ။ Type စစ်ပြီးမှ သုံးရမည်။

## မိမိကိုယ်ကို စစ်ဆေးခြင်း — Knowledge Check

**မေးခွန်း ၁** — `0 ?? 5` နှင့် `0 || 5` ၏ ရလဒ် ကွာခြားချက်မှာ အဘယ်နည်း။
**အဖြေ** — `0 ?? 5` သည် 0 ဖြစ်သည် (null/undefined မှသာ default သုံး)။ `0 || 5` သည် 5 ဖြစ်သည် (0 သည် falsy ဖြစ်၍ အစားထိုးခံရ)။ တရားဝင် သုညတန်ဖိုး ထိန်းသိမ်းလိုလျှင် `??` သုံးရမည်။

**မေးခွန်း ၂** — fetch သည် HTTP 500 ရလျှင် reject ဖြစ်သလား။ မည်သို့ စစ်ရမည်နည်း။
**အဖြေ** — မဖြစ်ပါ။ Network failure မှသာ reject လုပ်သည်။ `response.ok` (200–299 စစ်) ကို ကိုယ်တိုင် စစ်ပြီး false ဖြစ်လျှင် error throw ရမည်။

**မေးခွန်း ၃** — keystroke တိုင်း fetch ထွက်နေသည့် search box ကို မည်သည့် utility ဖြင့် ပြင်မည်နည်း — debounce လား throttle လား။
**အဖြေ** — Debounce။ User ရိုက်နေစဉ် timer ပြန်ရွှေ့ပြီး ရိုက်မှု ရပ်မှ တစ်ကြိမ်သာ fetch ထွက်သည်။ Throttle ဆိုလျှင် ရိုက်နေစဉ်လည်း ပုံမှန် request များ ဆက်ထွက်နေမည်။

**မေးခွန်း ၄** — `{ ...state }` ဖြင့် copy ပြီး `copy.user.prefs.theme` ပြောင်းလျှင် မူရင်း state ပြောင်းသလား။ ဘာကြောင့်လဲ။
**အဖြေ** — ပြောင်းသည်။ Spread သည် shallow copy ဖြစ်၍ nested object များသည် reference အတိုင်း မျှသုံးနေဆဲ ဖြစ်သည်။ `structuredClone` (သို့) ပြောင်းသည့် branch အထိ spread ဆင့်ကဲ လုပ်သည့် immutable update သုံးရမည်။

## Technical review notes

- Node **v26.10.0** (asdf shim) ဖြင့် `code/src/*.js` ခုနစ်ဖိုင်လုံးကို run စစ်ခဲ့သည် — အားလုံး exit 0၊ နောက်ဆုံးလိုင်း `*-OK` marker ထွက်သည်။ `fixture.js` သည် data file ဖြစ်၍ output မထုတ်ပါ။
- `api-client.js` ကို **live** (Open Library network ရှိစဉ်) နှင့် **fallback** (fetch ကို တမင် ပျက်စေပြီး) နှစ်မျိုးလုံး run စစ်ခဲ့သည် — live တွင် `GET source=live numFound=3021`၊ fallback တွင် `GET source=fixture` ထွက်သည်။ ဖော်ပြထားသည့် output နှစ်ခုလုံးသည် တကယ် run ရလဒ် ဖြစ်သည်။ Live ရလဒ်၏ numFound/title စာရင်းသည် Open Library ၏ လက်ရှိ data ပေါ် မူတည်၍ ပြောင်းနိုင်သည်။
- `lab.py` ကို Python 3.12.14 ဖြင့် run စစ်ခဲ့သည် — `[PASS] All 4/4 exercises passed successfully.`၊ exit 0။ Stdlib သာ သုံးပြီး network မလိုပါ။
- POST demo သည် Open Library read-only API ဖြစ်၍ local stand-in ဖြင့် ပြထားသည် — တကယ့် POST request မပို့ပါ။ Abort demo သည်လည်း in-process promise + DOMException("...", "AbortError") ဖြင့် ပြထားသည်။ Server/port မဖွင့်ပါ။
- Debounce/throttle demo ၏ timing (10ms/40ms/50ms) သည် setTimeout resolution အရ အနည်းငယ် ကွဲနိုင်သော်လည်း assert range ဖြင့် စစ်ထားသဖြင့် တည်ငြိမ်သည်။ Throttle run count (3) သည် စမ်းသပ်စဉ်က တကယ် run ရလဒ် ဖြစ်သည်။
- သမိုင်းအချက်များ — Brendan Eich (1995, Netscape, ရက် ၁၀)၊ ECMA-262 (1997)၊ ES2015/ES6၊ Ryan Dahl (Node.js, 2009)၊ `?.`/`??` (ES2020)၊ fetch (Node 18+ global)၊ structuredClone (Node 17+) — ကို စစ်ခဲ့သည်။
- သတိပြုရန် — `structuredClone` သည် Error object ကို အချို့ runtime တွင် clone လုပ်နိုင်သော်လည်း function/DOM node ကို မလုပ်နိုင်ပါ။ ဤ demo တွင် function case ကိုသာ စစ်ထားသည်။
