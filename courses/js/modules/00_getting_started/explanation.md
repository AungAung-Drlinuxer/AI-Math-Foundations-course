# Module 00 — Course မိတ်ဆက်နှင့် ပြင်ဆင်မှု

![Course map](../../images/ch00_course_map.svg)

*Figure — Course ၏ module ၆ ခုနှင့် သင်ယူမှု လမ်းကြောင်း — အခြေခံ (00–02)၊ Data နှင့် Async (03–05)၊ ထို့နောက် MCP Full Course ၏ TypeScript prerequisites ဆီသို့။*

## ဇာတ်လမ်းအစ

AI assistant တစ်ခုသည် GitHub repository တစ်ခုကို ဖတ်ပြီး pull request ဖွင့်ပေးနိုင်သည်။ Chat app တစ်ခုသည် database ထဲမှ data ကို ဆွဲထုတ်ပြီး အဖြေပေးနိုင်သည်။ ဤအရာများ၏ နောက်ကွယ်တွင် Model Context Protocol (MCP) ရှိသည် — AI model နှင့် ပြင်ပ tool/data များကို ချိတ်ဆက်သည့် open standard ဖြစ်သည်။ MCP server များကို TypeScript ဖြင့် တည်ဆောက်သည်။ TypeScript သည် JavaScript ပေါ်တွင် type layer တင်ထားသည့် ဘာသာစကား ဖြစ်သည်။ ထို့ကြောင့် JavaScript ကို မသိဘဲ TypeScript/MCP ကို သင်ယူခြင်းသည် အုတ်မြစ် မခိုင်ဘဲ အထပ်ထပ် ဆောက်သကဲ့သို့ ဖြစ်သည် — `typeof`၊ object reference၊ async စသည့် သဘောတရားများသည် compile ပြီးလျှင်လည်း runtime တွင် အလုပ်လုပ်နေဆဲ ဖြစ်သည်။

ဤ course သည် ထိုအုတ်မြစ်ကို တည်ဆောက်ပေးမည်။ သုညမှ စတင်၍ module ၅ ခုအတွင်း runtime mental model၊ syntax၊ function၊ data၊ async၊ modern pattern အားလုံးကို လေ့လာပြီး MCP Full Course ၏ module 01_prerequisites (TypeScript) ဆီသို့ အဆင်သင့် ဖြစ်စေမည်။

သင်ခန်းစာကို အောက်ပါအစဉ်အတိုင်း ဖတ်ရမည် —

1. **Introduction** — course ၏ ရည်ရွယ်ချက်နှင့် ဖွဲ့စည်းပုံကို သိရမည် (ဤအပိုင်း)။
2. **Intuitive Explanation** — နေ့စဉ်ဘဝ ဥပမာဖြင့် course ၏ လမ်းကြောင်းကို နားလည်ရမည်။
3. **Visual Explanation** — course map ပုံနှင့် diagram ဖြင့် မြင်ရမည်။
4. **Conceptual Foundation** — module တစ်ခုစီ၏ သင်ယူမှု ရလဒ်၊ tool များ၊ setup ကို တိကျစွာ လေ့လာရမည်။
5. **Step-by-Step Examples** — environment စစ်ခြင်းနှင့် code run ခြင်းကို အဆင့်ဆင့် လိုက်ရမည်။
6. **AI Connection** — JavaScript မှ MCP အထိ တံတားကို ချိတ်ဆက်ရမည်။
7. **Implementation** — lab နှင့် check_environment.js ကို ကိုယ်တိုင် run ရမည်။
8. **Knowledge Check** — မိမိကိုယ်တိုင် ပြန်ဖြေရမည်။

## သမိုင်းနောက်ခံ

**JavaScript — Brendan Eich, 1995**။ Netscape တွင် Brendan Eich က ရက် ၁၀ အတွင်း ရေးသားခဲ့သည့် ဘာသာစကား ဖြစ်သည်။ Browser scripting အတွက် ရည်ရွယ်ခဲ့သော်လည်း ယနေ့တွင် server၊ mobile၊ desktop၊ AI tooling အားလုံးတွင် run နေသည်။

**ECMAScript စံ — ECMA-262, 1997**။ JavaScript ကို စံသတ်မှတ်ရန် Ecma International က ECMA-262 specification ကို ၁၉၉၇ ခုနှစ်တွင် ထုတ်ဝေခဲ့သည်။ **ECMAScript 2015 (ES6)** သည် let/const/class/Promise/module ကို မိတ်ဆက်ခဲ့ပြီး ခေတ်သစ် JavaScript ၏ အခြေခံ ဖြစ်လာသည်။ ဤ course သည် ES2015 နောက်ပိုင်း syntax ကိုသာ သုံးသည်။

**Node.js — Ryan Dahl, 2009**။ Ryan Dahl က Google ၏ V8 engine ကို browser ပြင်ပတွင် run နိုင်အောင် တည်ဆောက်ခဲ့သည်။ Event-driven, non-blocking I/O ဖြင့် server-side JavaScript ကို လက်တွေ့ကျစေခဲ့သည်။ ဤ course ၏ code အားလုံးသည် Node v26.10.0 တွင် run သည်။

**TypeScript — Anders Hejlsberg, Microsoft, 2012**။ JavaScript ပေါ်တွင် static type layer တင်ပေးသည့် superset ဖြစ်သည်။ Compile ပြီးလျှင် ရိုးရိုး JavaScript ဖြစ်သွားသဖြင့် JavaScript ၏ သဘောတရား အားလုံးသည် TypeScript တွင်လည်း အလုပ်လုပ်သည်။

**MCP — Anthropic, 2024 ခုနှစ် နိုဝင်ဘာလ ၂၅ ရက်**။ Anthropic က Model Context Protocol ကို open-source အဖြစ် ထုတ်ဝေခဲ့သည်။ AI assistant များနှင့် data source/tool များကို universal standard ဖြင့် ချိတ်ဆက်ရန် ဖြစ်သည်။ TypeScript SDK နှင့် Python SDK တို့ ပါဝင်ပြီး ဤ course ပြီးလျှင် ဆက်လက် သင်ယူမည့် MCP Full Course သည် ထို SDK ကို သုံးမည် ဖြစ်သည်။

## အခြေခံသဘောတရား

### Intuitive Explanation — အဆောက်အအုံ ဆောက်သကဲ့သို့ သင်ယူခြင်း

အဆောက်အအုံ တစ်လုံး ဆောက်ရာတွင် အုတ်မြစ်၊ အထပ်၊ အမိုး ဟူ၍ အစဉ် ရှိသည်။ အုတ်မြစ် မခိုင်ဘဲ အထပ် ဆောက်လျှင် ပြိုကျမည်။ ဤ course တွင် module 00–02 သည် အုတ်မြစ် ဖြစ်သည် — runtime၊ syntax၊ control flow၊ function။ Module 03–05 သည် အထပ် ဖြစ်သည် — data structure၊ async၊ modern pattern။ MCP Full Course သည် အမိုး ဖြစ်သည် — ထိုအားလုံးပေါ်တွင် AI tool များ တည်ဆောက်ခြင်း ဖြစ်သည်။

သင်ယူမှု လမ်းကြောင်းကို ခရီးစဉ် တစ်ခုအဖြစ် မြင်ယောင်ပါ — module တစ်ခုသည် မြို့တစ်မြို့ ဖြစ်ပြီး နောက်မြို့သို့ သွားရန် လမ်း (prerequisite) ရှိရမည်။ Module 01 ၏ variable/type သဘောတရား မပါဘဲ module 03 ၏ object/array ကို နားလည်၍ မရပါ။ Module 04 ၏ Promise မပါဘဲ module 05 ၏ fetch ကို နားလည်၍ မရပါ။ ထို့ကြောင့် အစဉ်လိုက် သွားရမည် — ကျော်၍ မရပါ။

Tool များကို လက်သမား၏ ကိရိယာသေတ္တာနှင့် နှိုင်းယှဉ်နိုင်သည်။ Node သည် လက်သမား၏ စက် (JavaScript ကို run ပေးသည်)၊ terminal သည် အလုပ်ခုံ၊ editor သည် လက်ကိုင်ကိရိယာ၊ Python သည် စစ်ဆေးရေးကိရိယာ (lab များ run ပေးသည်)။ ကိရိယာ မပြည့်စုံလျှင် အလုပ် မစတင်နိုင်ပါ — ထို့ကြောင့် module 00 တွင် environment ကို အရင် စစ်ရခြင်း ဖြစ်သည်။

### Visual Explanation — course map နှင့် dependency လမ်းကြောင်း

အထက်ပါ plate ပုံတွင် module ၆ ခုကို အုပ်စု ၃ ခု ခွဲထားသည် — အခြေခံ (00 Getting Started, 01 Runtime & Syntax, 02 Control Flow & Functions)၊ Data နှင့် Async (03 Data & Objects, 04 Async JavaScript, 05 Modern Patterns)၊ ထို့နောက် ဆက်လက် လမ်းကြောင်း (MCP Full Course ၏ TypeScript Prerequisites မှ Tool → Agent အထိ)။ Projects များကိုလည်း ဖော်ပြထားသည် — console calculator နှင့် closure counter (01–02)၊ data pipeline နှင့် ES library (03)၊ async runner နှင့် API client (04–05)။

**Figure 1 — သင်ယူမှု dependency လမ်းကြောင်း**

```mermaid
flowchart TD
  M00["00 Getting Started"] --> M01["01 Runtime & Syntax"]
  M01 --> M02["02 Control Flow & Functions"]
  M02 --> M03["03 Data & Objects"]
  M03 --> M04["04 Async JavaScript"]
  M04 --> M05["05 Modern Patterns"]
  M05 --> TS["MCP Full Course — TypeScript Prerequisites"]
  TS --> AG["Tool → Agent"]
```

**ပုံရှင်းလင်းချက် (Figure 1):** Module တစ်ခုစီသည် နောက်တစ်ခု၏ prerequisite ဖြစ်သည်။ မြားများသည် သင်ယူရမည့် အစဉ်ကို ပြသည် — 00 မှ 05 အထိ တစ်ဆင့်ချင်း တက်ရမည်။ 05 ပြီးလျှင် MCP Full Course ၏ TypeScript prerequisites ဆီသို့ ရောက်ပြီး ထိုမှ tool/agent တည်ဆောက်ခြင်း ဆီသို့ ဆက်သွားသည်။ Lab ၏ Exercise 2 သည် ဤ dependency logic ကို Python ဖြင့် ပြန်ရေးစစ်ထားသည်။

### Conceptual Foundation — course ဖွဲ့စည်းပုံ၊ tool များ၊ setup

**Course ၏ ဖွဲ့စည်းပုံ** — module ၆ ခု၊ သင်ခန်းစာ ၃၀ ခု (source syllabus ၏ lesson ၂၅ ခု + ဤ module ၏ အဖွင့် သင်ခန်းစာ ၅ ခု)၊ exercise ၂၄ ခု (module တိုင်း ၄ ခု)၊ lab ၆ ခု (Python standard library — network မလို)၊ code project ၅ ခု (module 01–05 — plain ESM JavaScript, dependency မလို)။ Module တိုင်းတွင် ဖိုင် ၇ ခု ရှိသည် — README.md, explanation.md, exercise.md, solution.md, lab.py, vocabulary.md, quiz.md။ Module 01–05 တွင် `code/` folder ထပ်ပါသည်။

**Module တစ်ခုစီ၏ သင်ယူမှု ရလဒ်များ** —

- **00_getting_started** — course ပုံစံ၊ MCP ချိတ်ဆက်ပုံ၊ environment ပြင်ဆင်မှု။
- **01_runtime_and_syntax** — JavaScript ၏ သဘောသဘာဝ (language + engine + ecosystem)၊ run နည်း ၄ မျိုး၊ let/const/var၊ data type နှင့် typeof၊ operator နှင့် coercion။
- **02_control_flow_and_functions** — strict equality၊ if/switch/ternary၊ loop၊ function declaration/expression/arrow၊ scope/closure/hoisting/TDZ။
- **03_data_and_objects** — array method (map/filter/reduce)၊ object၊ destructuring/spread/rest၊ prototype/class၊ ES module (import/export)။
- **04_async_javascript** — callback နှင့် event loop၊ Promise၊ async/await၊ combinator (all/allSettled/race/any)၊ async error handling။
- **05_modern_patterns** — optional chaining/nullish, fetch နှင့် JSON API, debounce/throttle, structuredClone, best practice.

**Tools and Technologies** —

- **Node.js v26.10.0** — JavaScript runtime။ asdf shim (`~/.asdf/shims/node`) ဖြင့် ထည့်သွင်းထားသည်။ Terminal တွင် `export PATH="$HOME/.asdf/shims:$PATH"` လုပ်ပြီးမှ node ကို သုံးရမည်။
- **Python 3.12** — lab များ run ရန်။ Standard library သာ သုံးသဖြင့် package ထည့်စရာ မလိုပါ။
- **Terminal** — command run ရန်။ Bash ကို သုံးသည်။
- **Editor** — VS Code (သို့) မိမိ နှစ်သက်ရာ text editor။ Syntax highlighting ရှိရမည်။
- **Browser (optional)** — browser console တွင် JavaScript စမ်းရန်။ ဤ course ၏ code သည် Node တွင် run သဖြင့် browser မလိုပါ။

**Source Code Setup** — repo သည် `~/Documents/JavaScript-Foundations-course` တွင် ရှိသည်။ Module 01–05 ၏ `code/package.json` တွင် `"type": "module"` ပါသဖြင့် ES module (import/export) ကို သုံးနိုင်သည်။ Dependency လုံးဝ မလိုပါ — Node built-in (`node:assert`, `node:test`, `fetch`, `structuredClone`, `setTimeout`) သာ သုံးသည်။ Code run နည်း —

```bash
export PATH="$HOME/.asdf/shims:$PATH"
cd modules/01_runtime_and_syntax/code
node src/hello.js
```

**Figure 2 — module တစ်ခု၏ ဖိုင်ဖွဲ့စည်းပုံ**

```mermaid
flowchart TD
  R["README.md — မိတ်ဆက်"] --> E["explanation.md — သင်ခန်းစာ"]
  E --> X["exercise.md — လေ့ကျင့်ခန်း ၄ ခု"]
  X --> S["solution.md — အဖြေ + run ရလဒ်"]
  S --> L["lab.py — offline Python lab"]
  L --> V["vocabulary.md — ဝေါဟာရ"]
  V --> Q["quiz.md — MCQ ၆ ခု"]
  E --> C["code/ — JavaScript project (01–05)"]
```

**ပုံရှင်းလင်းချက် (Figure 2):** ဖတ်ရှုနည်း အစဉ်ကို ပြထားခြင်း ဖြစ်သည် — README မှ စ၍ explanation ကို ဖတ်၊ exercise ကို ကိုယ်တိုင် လုပ်၊ solution နှင့် တိုက်၊ lab run၊ vocabulary နှင့် quiz ဖြင့် မိမိကိုယ်ကို စစ်။ Code project သည် explanation ၏ ဥပမာများနှင့် ချိတ်ဆက်ထားသည်။ ဤဖွဲ့စည်းပုံသည် MCP Full Course ၏ module များနှင့် တူညီသဖြင့် နောက် course တွင်လည်း အလွယ်တကူ လိုက်နာနိုင်သည်။

### Step-by-Step Examples — environment စစ်ခြင်းမှ code run ခြင်းအထိ

**အဆင့် ၁ — Node version စစ်ခြင်း။** Terminal တွင် —

```bash
export PATH="$HOME/.asdf/shims:$PATH"
node --version
```

တကယ် run ရလဒ် —

```
v26.10.0
```

**အဆင့် ၂ — environment check script run ခြင်း။** Repo root မှ —

```bash
node modules/00_getting_started/check_environment.js
```

တကယ် run ရလဒ် —

```
PASS: node-version (found 26.10.0, need 18 or newer)
PASS: fetch (global fetch is built in from Node 18)
PASS: structuredClone (global structuredClone is built in)
PASS: bigint (bigint literals are supported)
PASS: json (JSON round-trip works)
ENV-OK
```

`ENV-OK` ပေါ်လာလျှင် environment အဆင်သင့် ဖြစ်သည်။ `FAIL` ပေါ်လာလျှင် Node version ကို အရင် စစ်ရမည်။

**အဆင့် ၃ — ပထမဆုံး JavaScript file run ခြင်း။**

```bash
cd modules/01_runtime_and_syntax/code
node src/hello.js
```

တကယ် run ရလဒ် —

```
HELLO: JavaScript is running
NODE: v26.10.0
SUM: 2 + 3 = 5
HELLO-OK
```

**အဆင့် ၄ — lab run ခြင်း။** Repo root မှ —

```bash
python3 modules/00_getting_started/lab.py
```

တကယ် run ရလဒ် —

```
  modules: 6, lessons: 30 (25 source + 5 intro)
  exercises: 24, labs: 6
[OK] exercise_1 — course inventory passed
  order: 00 -> 01 -> 02 -> 03 -> 04 -> 05
  after 05: MCP Full Course: Build AI Apps with TypeScript (module 01_prerequisites)
[OK] exercise_2 — learning path passed
  v16.20.2: TOO OLD (major 16)
  v18.20.4: OK (major 18)
  v20.11.1: OK (major 20)
  v26.10.0: OK (major 26)
  built-in APIs needed: fetch, setTimeout, structuredClone
[OK] exercise_3 — environment requirements passed
  package.json: name=js-foundations-01, type=module, dependencies=0
  module 01 code/src files: 8 (calculator.js, environments.js, hello.js, multi-paradigm.js, operators.js, types.js, validate.js, variables.js)
[OK] exercise_4 — source code setup passed
[PASS] All 4/4 exercises passed successfully.
```

**အဆင့် ၅ — course အားလုံး၏ lab run ခြင်း။**

```bash
python3 run_all_labs.py
```

Module အားလုံး၏ lab ကို run ပြီး `[PASS]`/`[FAIL]` ဖြင့် အကျဉ်းချုပ် ပြသည်။ ဤ module ပြီးစီးချိန်တွင် module 00 နှင့် 01 သာ `[PASS]` ဖြစ်မည် — ကျန် module များကို နောက်မှ ရေးမည် ဖြစ်သည်။

## နည်းလမ်း နှိုင်းယှဉ်ချက် — JavaScript run နည်းများ

| နည်းလမ်း | သင့်တော်သည့်နေရာ | အားသာချက် | ကန့်သတ်ချက် |
|---|---|---|---|
| Browser console | UI စမ်းသပ်ခြင်း၊ DOM | ချက်ချင်း feedback၊ install မလို | Node API (fs, process) မရ |
| Node REPL (`node -i`) | အမြန် စမ်းသပ်ခြင်း | expression တစ်ခုချင်း run နိုင် | file သိမ်း၍ မရ |
| Node script (`node file.js`) | ဤ course ၏ ပုံမှန်နည်း | file သိမ်းနိုင်၊ ပြန် run နိုင် | terminal လိုသည် |
| `node -e "code"` | one-liner စမ်းသပ်ခြင်း | file မဖွင့်ဘဲ run နိုင် | ရှည်လျှင် ဖတ်ရ ခက် |

ဤ course တွင် Node script ကို အဓိက သုံးသည် — code သည် file ထဲတွင် ရှိသဖြင့် ပြန်လည် စစ်ဆေး၍ ရပြီး lab နှင့် ချိတ်ဆက်နိုင်သည်။

## AI နှင့် ဆက်စပ်မှု (AI Connection)

MCP server တစ်ခု၏ နေ့စဉ်အလုပ်သည် JSON message ကိုင်တွယ်ခြင်း ဖြစ်သည်။ Client က `tools/call` request ပို့လျှင် argument များသည် JSON object အဖြစ် ရောက်လာသည်။ ထို JSON သည် JavaScript object အဖြစ် parse ဖြစ်ပြီးမှ handler ထဲ ရောက်သည် — ထို့ကြောင့် JavaScript ၏ object/type သဘောတရားသည် MCP ၏ အခြေခံ ဖြစ်သည်။ ဤ course ၏ module တစ်ခုစီသည် MCP ၏ အစိတ်အပိုင်း တစ်ခုနှင့် ချိတ်ဆက်သည် —

- **Module 01 (typeof/coercion)** → MCP server တွင် runtime validation။ Model က number နေရာတွင် string ထုတ်တတ်သဖြင့် `typeof` စစ်ခြင်း (သို့) zod schema ဖြင့် validate လုပ်ခြင်း လိုအပ်သည်။
- **Module 02 (closure)** → debounce/throttle → MCP client ၏ rate limit ကာကွယ်မှု။
- **Module 03 (object/JSON/module)** → JSON-RPC message ၏ ပုံစံ၊ ES module ဖြင့် server code ဖွဲ့စည်းခြင်း။
- **Module 04 (Promise/async)** → tool call ၏ await၊ fetch ၏ Promise၊ error handling။
- **Module 05 (fetch/structuredClone)** → HTTP API client၊ immutable state update။

TypeScript သည် JavaScript ၏ superset ဖြစ်သဖြင့် ဤ course တွင် သင်သမျှ အားလုံးသည် TypeScript တွင် တိုက်ရိုက် အလုပ်လုပ်သည်။ ကွာခြားချက်မှာ type annotation ထပ်ပါလာခြင်းသာ ဖြစ်သည် — runtime သဘောတရား (coercion, reference, event loop) သည် အတူတူပင် ဖြစ်သည်။ ထို့ကြောင့် ဤ course ကို ပြီးမြောက်အောင် သင်ယူခြင်းသည် MCP Full Course အတွက် အကောင်းဆုံး ပြင်ဆင်မှု ဖြစ်သည်။

## လက်တွေ့ဥပမာ

`check_environment.js` ၏ အဓိက အပိုင်း —

```javascript
const version = process.versions.node;
const major = Number(version.split(".")[0]);
check("node-version", major >= 18, `found ${version}, need 18 or newer`);
check("fetch", typeof fetch === "function", "global fetch is built in from Node 18");
check("structuredClone", typeof structuredClone === "function", "global structuredClone is built in");
```

Run command နှင့် တကယ် run ရလဒ် —

```bash
node modules/00_getting_started/check_environment.js
```

```
PASS: node-version (found 26.10.0, need 18 or newer)
PASS: fetch (global fetch is built in from Node 18)
PASS: structuredClone (global structuredClone is built in)
PASS: bigint (bigint literals are supported)
PASS: json (JSON round-trip works)
ENV-OK
```

ဤ output ၏ လိုင်းတိုင်းသည် အဓိပ္ပာယ် ရှိသည် — node-version က runtime အဆင်သင့်ဖြစ်ကြောင်း၊ fetch/structuredClone က built-in API များ ရှိကြောင်း၊ bigint က ခေတ်သစ် syntax ပံ့ပိုးကြောင်း၊ json က data round-trip အလုပ်လုပ်ကြောင်း သက်သေပြသည်။

## သတိထားရမည့်အချက်များ

- **Node version နိမ့်ခြင်း** — v18 အောက်တွင် `fetch` နှင့် `structuredClone` built-in မရှိပါ။ `node --version` ဖြင့် အရင် စစ်ရမည်။
- **asdf shim PATH မထည့်ခြင်း** — `export PATH="$HOME/.asdf/shims:$PATH"` မလုပ်လျှင် system ၏ node အဟောင်း (သို့) node မရှိခြင်း ဖြစ်နိုင်သည်။ Terminal session အသစ်တိုင်း ထည့်ရမည်။
- **Module အစဉ် ကျော်ခြင်း** — module 01 ၏ type သဘောတရား မပါဘဲ module 03 ကို ဖတ်လျှင် reference semantics ကို နားလည်မည် မဟုတ်ပါ။ Dependency အစဉ်ကို လိုက်နာရမည်။
- **Dependency ထည့်ခြင်း** — ဤ course ၏ code သည် Node built-in သာ သုံးသည်။ npm package ထည့်လျှင် setup ရှုပ်ထွေးပြီး lab ၏ offline သဘော ပျက်သည်။
- **`code/` folder ကို module 00 တွင် ရှာခြင်း** — module 00 တွင် code/ မရှိပါ။ `check_environment.js` သည် module root တွင် ရှိသည်။
- **Git commit ကိုယ်တိုင် လုပ်ခြင်း** — ဤ course ၏ commit ကို orchestrator က လုပ်သည်။ သင်ယူသူသည် code ပြင်ဆင် run စစ်နိုင်သော်လည်း commit/push မလုပ်ရ။

## မိမိကိုယ်ကို စစ်ဆေးခြင်း — Knowledge Check

**မေးခွန်း ၁။** ဤ course တွင် module ဘယ်နှစ်ခု၊ သင်ခန်းစာ ဘယ်နှစ်ခု ရှိသနည်း။
**အဖြေ ၁။** Module ၆ ခု (00–05)၊ သင်ခန်းစာ ၃၀ ခု (source lesson ၂၅ + အဖွင့် ၅)။ Exercise ၂၄ ခု၊ lab ၆ ခု ရှိသည်။

**မေးခွန်း ၂။** Module 05 ပြီးလျှင် မည်သည့် course ဆီသို့ ဆက်သွားရမည်နည်း။
**အဖြေ ၂။** MCP Full Course: Build AI Apps with TypeScript ၏ module 01_prerequisites (TypeScript) ဆီသို့ ဆက်သွားရမည်။

**မေးခွန်း ၃။** ဤ course ၏ code အဘယ်ကြောင့် npm dependency မလိုသနည်း။
**အဖြေ ၃။** Node built-in API (`fetch`, `structuredClone`, `node:assert`, `node:test`, `setTimeout`) သာ သုံးသောကြောင့် ဖြစ်သည်။ Dependency မရှိသဖြင့် install မလိုဘဲ offline run နိုင်သည်။

**မေးခွန်း ၄။** `ENV-OK` ပေါ်လာရန် မည်သည့်အချက်များ စစ်သနည်း။
**အဖြေ ၄။** Node version 18 အထက်၊ global fetch၊ global structuredClone၊ bigint support၊ JSON round-trip — ငါးချက်လုံး pass ဖြစ်ရမည်။

## Technical review notes

- Node v26.10.0 (asdf shim) ဖြင့် `check_environment.js`၊ `node src/hello.js`၊ lab နှစ်ခုလုံးကို run စစ်ပြီး — exit 0။ Output များကို အတိုင်း ကူးထည့်ထားသည်။
- သမိုင်းအချက်များ (Brendan Eich 1995 Netscape ရက် ၁၀၊ ECMA-262 1997၊ ES2015/ES6၊ Ryan Dahl Node.js 2009၊ Anders Hejlsberg TypeScript Microsoft 2012) သည် WRITING_RULES ၏ verified facts ဖြစ်သည်။ MCP ကို Anthropic က 2024-11-25 တွင် open-source လုပ်ကြောင်း Anthropic ၏ announcement နှင့် သတင်းရင်းမြစ်များဖြင့် စစ်ဆေးထားသည်။
- `run_all_labs.py` ၏ ရလဒ်သည် module 02–05 မရေးသေးချိန်တွင် `[FAIL]` ဖြစ်နိုင်သည် — ဤ module ၏ တာဝန် မဟုတ်ပါ။ Module 00 နှင့် 01 ၏ lab သည် `[PASS]` ဖြစ်ကြောင်း သီးခြား စစ်ထားသည်။
- Lab သည် Python 3.12.14၊ standard library သာ၊ network မသုံး၊ deterministic ဖြစ်သည်။ Exercise 4 သည် module 01 ၏ code ဖိုင်များကို filesystem မှ ဖတ်စစ်သဖြင့် module 01 ရေးပြီးမှ run ရမည်။
- Course ခေါင်းစဉ်ကို COURSE_TITLE.md အတိုင်း တူညီစွာ သုံးထားသည် — "JavaScript Foundations: From Zero to MCP-Ready" (မြန်မာ — JavaScript အခြေခံ — သုညမှ MCP အဆင့်သို့)။
