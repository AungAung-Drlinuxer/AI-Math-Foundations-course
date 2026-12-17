# Module 01 — Runtime နှင့် Syntax အခြေခံ

![Runtime and syntax plate](../../images/ch01_runtime_syntax.svg)

*Figure — Source file မှ engine၊ call stack၊ heap အထိ — value များ မည်သို့ နေထိုင်သနည်း။ Primitive နှင့် object ၏ ကွာခြားချက်၊ let/const/var ၏ scope၊ typeof နှင့် coercion ကို တစ်ပုံတည်းတွင် ပြထားသည်။*

## ဇာတ်လမ်းအစ

Developer အသစ်တစ်ဦးသည် `"3" + 4` ကို ရိုက်ထည့်ပြီး `34` ရလာသောအခါ အံ့သြသွားသည်။ `"3" - 4` ကို ရိုက်ထည့်သောအခါ `-1` ရလာသည်။ တူညီသည့် string နှင့် number ဖြစ်ပါလျက် အဘယ်ကြောင့် `+` နှင့် `-` သည် ကွဲပြားစွာ အလုပ်လုပ်သနည်း။ နောက်တစ်ဦးသည် `for` loop ထဲတွင် callback များ သိမ်းထားပြီး အားလုံးက `3` ကိုသာ ပြန်ပေးနေသည်ကို တွေ့ရသည်။ ဤပြဿနာများသည် syntax error မဟုတ်ပါ — JavaScript ၏ runtime သဘောတရားကို မသိခြင်းမှ ဖြစ်သည်။

ဤ module သည် ထို runtime သဘောတရားကို အခြေခံမှ တည်ဆောက်ပေးမည်။ JavaScript ဆိုသည်မှာ အဘယ်နည်း၊ engine က code ကို မည်သို့ run သနည်း၊ variable သည် memory ထဲတွင် မည်သို့ နေထိုင်သနည်း၊ value ၏ type ကို မည်သို့ စစ်သနည်း၊ operator သည် type ကို မည်သို့ ပြောင်းလဲသနည်း — ဤမေးခွန်း ၅ ခု၏ အဖြေသည် နောက် module အားလုံး၏ အုတ်မြစ် ဖြစ်သည်။ MCP server တစ်ခုသည် JSON message များကို ကိုင်တွယ်ရာတွင် ဤသဘောတရားများကို နေ့စဉ် သုံးနေရမည် ဖြစ်သည်။

သင်ခန်းစာကို အောက်ပါအစဉ်အတိုင်း ဖတ်ရမည် —

1. **Introduction** — ပြဿနာနှင့် module ၏ ရည်ရွယ်ချက်ကို သိရမည် (ဤအပိုင်း)။
2. **Intuitive Explanation** — နေ့စဉ်ဘဝ ဥပမာဖြင့် runtime သဘောတရားကို နားလည်ရမည်။
3. **Visual Explanation** — plate ပုံနှင့် Mermaid diagram ဖြင့် execution ကို မြင်ရမည်။
4. **Conceptual Foundation** — language/engine/host အလွှာ၊ run နည်း၊ variable, type, operator ကို တိကျစွာ လေ့လာရမည်။
5. **Step-by-Step Examples** — code demo များကို အဆင့်ဆင့် run ရမည်။
6. **AI Connection** — JavaScript သဘောတရားများကို MCP/TypeScript နှင့် ချိတ်ဆက်ရမည်။
7. **Implementation** — lab နှင့် calculator checkpoint ကို ကိုယ်တိုင် run ရမည်။
8. **Knowledge Check** — မိမိကိုယ်တိုင် ပြန်ဖြေရမည်။

## သမိုင်းနောက်ခံ

**JavaScript — Brendan Eich, 1995**။ Netscape Communications တွင် Brendan Eich က ၁၉၉၅ ခုနှစ်တွင် ရက် ၁၀ အတွင်း ရေးသားခဲ့သည်။ မူလနာမည်မှာ Mocha ဖြစ်ပြီး LiveScript ဟု ပြောင်းကာ နောက်ဆုံး JavaScript ဖြစ်လာသည်။ Java နှင့် ဆက်စပ်မှု မရှိပါ — marketing အကြောင်းရင်းဖြင့် နာမည် တူအောင် ပေးထားခြင်းသာ ဖြစ်သည်။

**ECMAScript စံ — ECMA-262, 1997**။ JavaScript ကို စံသတ်မှတ်ရန် Ecma International က ၁၉၉၇ ခုနှစ်တွင် ECMA-262 specification ကို ထုတ်ဝေခဲ့သည်။ ECMAScript သည် စံ၏ နာမည် ဖြစ်ပြီး JavaScript သည် ထိုစံကို implement လုပ်ထားသည့် ဘာသာစကား ဖြစ်သည်။ **ECMAScript 2015 (ES6)** သည် let/const/class/Promise/module/arrow function ကို မိတ်ဆက်ခဲ့ပြီး ခေတ်သစ် JavaScript ၏ အခြေခံ ဖြစ်လာသည်။ ဤ course သည် ES2015 နောက်ပိုင်း syntax ကိုသာ သုံးသည်။

**V8 engine — Google, 2008**။ Chrome browser အတွက် Google က V8 ကို တည်ဆောက်ခဲ့သည်။ JavaScript ကို machine code အဖြစ် compile လုပ်ပြီး run သဖြင့် မြန်ဆန်သည်။ Node.js သည် ဤ V8 ကိုပင် သုံးသည်။

**Node.js — Ryan Dahl, 2009**။ Ryan Dahl က V8 engine ကို browser ပြင်ပတွင် run နိုင်အောင် တည်ဆောက်ခဲ့သည်။ Event-driven, non-blocking I/O ဖြင့် server-side JavaScript ကို လက်တွေ့ကျစေခဲ့သည်။ ဤ course ၏ code အားလုံးသည် Node v26.10.0 တွင် run သည်။

**TypeScript — Anders Hejlsberg, Microsoft, 2012**။ JavaScript ပေါ်တွင် static type layer တင်ပေးသည့် superset ဖြစ်သည်။ Compile ပြီးလျှင် ရိုးရိုး JavaScript ဖြစ်သွားသဖြင့် ဤ module ၏ သဘောတရား အားလုံးသည် TypeScript တွင်လည်း အလုပ်လုပ်သည်။ MCP ၏ TypeScript SDK သည် ဤအခြေခံပေါ်တွင် တည်ဆောက်ထားခြင်း ဖြစ်သည်။

## အခြေခံသဘောတရား

### Intuitive Explanation — စက်ရုံ၊ အလုပ်သမား၊ ကုန်ကြမ်း

JavaScript ကို စက်ရုံ တစ်ရုံအဖြစ် မြင်ယောင်ပါ။ **ECMAScript specification** သည် စက်ရုံ၏ ဒီဇိုင်းစာတမ်း ဖြစ်သည် — မည်သည့်စက်က မည်သို့ အလုပ်လုပ်ရမည်ကို သတ်မှတ်သည်။ **V8 engine** သည် ထိုဒီဇိုင်းအတိုင်း တည်ဆောက်ထားသည့် စက် ဖြစ်သည် — code ကို ဖတ်ပြီး လုပ်ဆောင်ပေးသည်။ **Node.js (သို့) browser** သည် စက်ရုံအဆောက်အအုံ ဖြစ်သည် — စက်အပြင် လျှပ်စစ်၊ ရေ၊ ကုန်ကြမ်းပို့ဆောင်ရေး (API) များ ထောက်ပံ့ပေးသည်။ ဒီဇိုင်းစာတမ်း တစ်ခုတည်းဖြင့် စက်ရုံ မတည်ဆောက်နိုင်ပါ — စက်နှင့် အဆောက်အအုံ လိုအပ်သည်။ ထို့ကြောင့် "JavaScript" ဟု ပြောလျှင် အလွှာ ၃ ခုလုံးကို ဆိုလိုခြင်း ဖြစ်သည်။

Variable ကို ကုန်ပစ္စည်း သိမ်းသည့် နေရာနှင့် နှိုင်းယှဉ်နိုင်သည်။ **Primitive value** (number, string, boolean) သည် စာရွက်ပေါ် ရေးထားသည့် ဂဏန်းကဲ့သို့ ဖြစ်သည် — မိတ္တူကူးလျှင် သီးခြားစာရွက် ဖြစ်သွားပြီး တစ်ခုကို ပြင်လျှင် အခြားတစ်ခု မပြောင်းပါ။ **Object** သည် ပစ္စည်းသိမ်းဂိုဒေါင် ဖြစ်သည် — `b = a` ဟု ရေးလျှင် ဂိုဒေါင်ကို ကူးခြင်း မဟုတ်ဘဲ ဂိုဒေါင်သို့ သွားသည့် လမ်းညွှန် (reference) ကိုသာ ကူးခြင်း ဖြစ်သည်။ ထို့ကြောင့် `b` မှ ပြင်လျှင် `a` ကလည်း ပြောင်းသွားသည် — ဂိုဒေါင် တစ်ခုတည်း ဖြစ်သောကြောင့် ဖြစ်သည်။

`let` နှင့် `const` ကို အိမ်ခန်း ငှားခြင်းနှင့် နှိုင်းယှဉ်နိုင်သည်။ `const` သည် ငှားထားသည့် အိမ်ခန်း ဖြစ်သည် — အိမ်ခန်းထဲမှ ပရိဘောဂ (object ၏ property) ကို ရွှေ့နိုင်သော်လည်း အိမ်ခန်းလိပ်စာ (binding) ကို ပြောင်း၍ မရပါ။ `let` သည် လိပ်စာ ပြောင်းခွင့် ရှိသည့် ငှားခြင်း ဖြစ်သည်။ `var` သည် ဟောင်းနွမ်းသည့် စည်းမျဉ်း ဖြစ်သည် — အိမ်တစ်လုံးလုံး (function) အတွက် လိပ်စာ တစ်ခုတည်း သုံးသဖြင့် အခန်းတိုင်းတွင် ရောထွေးကုန်သည်။ ထို့ကြောင့် ခေတ်သစ် code တွင် `const` ကို အရင် သုံးပြီး လိုအပ်မှ `let` သုံးသည်။

### Visual Explanation — source မှ execution အထိ

အထက်ပါ plate ပုံတွင် source file (.js) သည် engine (V8) ထဲ ရောက်ပြီး parse → compile → run ဖြစ်သည်ကို ပြထားသည်။ Call stack တွင် execution frame များ စီထားပြီး heap တွင် object/closure များ နေထိုင်သည်။ Primitive ၇ မျိုးနှင့် object ၏ reference semantics၊ let/const/var ၏ block scope/TDZ/hoisting၊ typeof နှင့် coercion သတိပေးချက်များကို တစ်ပုံတည်းတွင် စုစည်းထားသည်။

**Figure 1 — JavaScript ၏ အလွှာ ၃ ခု**

```mermaid
flowchart TD
  SPEC["ECMAScript (ECMA-262) — language spec"] --> ENGINE["V8 engine — parse, compile, execute"]
  ENGINE --> NODE["Node.js host — fs, process, fetch, setTimeout"]
  ENGINE --> BROWSER["Browser host — DOM, window, fetch"]
  NODE --> CODE["ဤ course ၏ code — node src/*.js"]
  BROWSER --> UI["Browser UI code — DOM manipulation"]
```

**ပုံရှင်းလင်းချက် (Figure 1):** Spec သည် စည်းမျဉ်း ဖြစ်ပြီး engine သည် ထိုစည်းမျဉ်းကို run ပေးသည့် စက် ဖြစ်သည်။ Host environment (Node သို့မဟုတ် browser) သည် engine အပြင် API များ ထောက်ပံ့သည်။ တူညီသည့် V8 engine ဖြစ်သော်လည်း Node တွင် DOM မရှိသကဲ့သို့ browser တွင် fs မရှိပါ — host API များ ကွဲပြားသောကြောင့် ဖြစ်သည်။ ဤ course သည် Node host ကို သုံးသဖြင့် DOM API မသုံးပါ။

**Figure 2 — code run သည့် အစဉ်**

```mermaid
sequenceDiagram
  participant S as Source (.js)
  participant E as V8 Engine
  participant C as Call Stack
  participant H as Heap
  S->>E: node src/hello.js
  E->>E: parse (syntax စစ်)
  E->>E: compile (bytecode/machine code)
  E->>C: execution frame တင်
  C->>H: object ဖန်တီးလျှင် heap တွင် သိမ်း
  C-->>S: console.log output
```

**ပုံရှင်းလင်းချက် (Figure 2):** Engine သည် code ကို အရင် parse လုပ်သည် — syntax error ရှိလျှင် ဤအဆင့်တွင် တန်းပေါ်ပြီး code လုံးဝ မ run ပါ။ Syntax မှန်လျှင် compile လုပ်ပြီး call stack တွင် frame တင်ကာ run သည်။ Object များကို heap တွင် သိမ်းပြီး primitive များကို stack/frame ထဲတွင် တိုက်ရိုက် ထားသည်။ ဤပုံစံသည် နောက် module ၏ closure နှင့် event loop ကို နားလည်ရန် အခြေခံ ဖြစ်သည်။

### Conceptual Foundation — language, run နည်း, variable, type, operator

**JavaScript သည် အရာ ၃ ခု ဖြစ်သည်** — (၁) language spec (ECMAScript)၊ (၂) engine (V8, SpiderMonkey, JavaScriptCore)၊ (၃) ecosystem (npm package များ၊ framework များ၊ tooling)။ "JavaScript" ဟု ပြောလျှင် ဤအလွှာ ၃ ခုလုံးကို ဆိုလိုသည်။ ECMAScript သည် syntax နှင့် semantics ကို သတ်မှတ်ပြီး `fetch`, `fs`, DOM ကဲ့သို့ API များသည် host environment က ထောက်ပံ့ခြင်း ဖြစ်သည် — spec ထဲတွင် မပါပါ။ ထို့ကြောင့် `typeof document` သည် Node တွင် `undefined` ဖြစ်ပြီး browser တွင် `object` ဖြစ်သည်။

**Multi-paradigm** — JavaScript သည် scripting ဘာသာစကားသာ မဟုတ်ပါ။ Procedural (function ဖြင့် အဆင့်ဆင့်)၊ functional (map/filter/reduce ဖြင့် value ပြောင်း)၊ object-oriented (class ဖြင့် state စုစည်း) — paradigm ၃ မျိုးလုံးကို ပံ့ပိုးသည်။ `multi-paradigm.js` တွင် ဤ ၃ မျိုးလုံးကို ပြထားသည်။

**JavaScript run နည်း ၄ မျိုး** —

- **Browser console** — DevTools ၏ console တွင် ရိုက်ထည့် run ခြင်း။ DOM API ရသည်။ ချက်ချင်း feedback ရသော်လည်း file သိမ်း၍ မရပါ။
- **Node REPL** (`node -i`) — terminal တွင် expression တစ်ခုချင်း run ခြင်း။ `2 + 3` ရိုက်လျှင် `5` ပြသည်။ စမ်းသပ်ရန် သင့်တော်သည်။
- **Node script** (`node file.js`) — ဤ course ၏ ပုံမှန်နည်း။ File ထဲ code ရေးပြီး run ခြင်း ဖြစ်သည်။ ပြန်လည် စစ်ဆေးနိုင်ပြီး lab နှင့် ချိတ်ဆက်နိုင်သည်။
- **`node -e "code"`** — one-liner run ခြင်း။ File မဖွင့်ဘဲ အမြန် စမ်းနိုင်သည်။

Engine သည် file ကို parse → compile → execute လုပ်သည်။ Syntax error ရှိလျှင် parse အဆင့်တွင် ရပ်ပြီး `SyntaxError` ပေါ်သည် — code တစ်ကြောင်းမှ မ run ပါ။ Runtime error (ဥပမာ undefined variable ဖတ်ခြင်း) သည် run နေစဉ်မှ ပေါ်သည်။

**Strict mode နှင့် sloppy mode** — ES module သည် အမြဲ strict mode ဖြစ်သည်။ Script file တွင် `"use strict";` ထည့်လျှင် strict ဖြစ်သည်။ Strict mode တွင် ကြေညာမထားသည့် variable ကို assign လုပ်လျှင် `ReferenceError` တက်သည်။ Sloppy mode တွင်မူ global variable အဖြစ် အလိုအလျောက် ဖန်တီးပေးသည် — ဤအချက်သည် bug ၏ အရင်းအမြစ် ဖြစ်သည်။ ဤ course ၏ code သည် ESM ဖြစ်သဖြင့် strict mode အမြဲ ဖြစ်သည်။

**Variable — let, const, var** —

- **const** — binding ကို ပြန် assign ၍ မရပါ။ Object ဖြစ်လျှင် property များ ပြင်နိုင်သည် (binding သည် object ကို ညွှန်းထားခြင်းသာ ဖြစ်သောကြောင့်)။ Default အဖြစ် const ကို သုံးရမည်။
- **let** — block scope ရှိပြီး ပြန် assign နိုင်သည်။ Loop counter, ပြောင်းလဲမည့် value များအတွက် သုံးသည်။
- **var** — function scope ရှိသည် (block scope မဟုတ်)။ Hoisting ကြောင့် ကြေညာမတိုင်မီ ဖတ်လျှင် `undefined` ရသည်။ Legacy code တွင်သာ တွေ့ရမည် — code အသစ်တွင် မသုံးရ။

**Hoisting နှင့် TDZ** — var ၏ ကြေညာချက်သည် function ထိပ်သို့ hoist ဖြစ်ပြီး `undefined` ဖြင့် initialize ခံရသည်။ let/const လည်း hoist ဖြစ်သော်လည်း ကြေညာသည့်နေရာ မရောက်မီ **Temporal Dead Zone (TDZ)** ထဲ ရှိနေသဖြင့် ဖတ်လျှင် `ReferenceError` တက်သည်။ var loop bug သည် var ၏ binding တစ်ခုတည်းကို callback အားလုံး မျှသုံးခြင်းကြောင့် ဖြစ်သည် — let သည် iteration တိုင်း binding အသစ် ဖန်တီးပေးသဖြင့် ပြဿနာ မရှိပါ။

**Data type — primitive နှင့် object** — Primitive ၇ မျိုး ရှိသည် — string, number, boolean, null, undefined, symbol, bigint။ Primitive သည် immutable ဖြစ်ပြီး value အတိုင်း သိမ်းသည်။ Object (plain object, array, function, Date စသည်) သည် reference semantics ဖြစ်ပြီး heap တွင် နေထိုင်သည်။ `typeof` သည် type ကို string အဖြစ် ပြန်ပေးသည် — `typeof null` သည် `"object"` ဖြစ်သည် (သမိုင်းကြောင်းအရ quirk — ပြင်၍ မရတော့ပါ)။ `typeof []` လည်း `"object"` ဖြစ်သဖြင့် array စစ်ရန် `Array.isArray()` သုံးရမည်။

**undefined vs null** — undefined သည် "တန်ဖိုး မသတ်မှတ်ရသေး" ဖြစ်ပြီး null သည် "တန်ဖိုး မရှိကြောင်း တမင် သတ်မှတ်ထားခြင်း" ဖြစ်သည်။ `null == undefined` သည် true ဖြစ်သော်လည်း `null === undefined` သည် false ဖြစ်သည်။

**Number gotchas** — JavaScript ၏ number အားလုံးသည် IEEE 754 double-precision float ဖြစ်သည်။ ထို့ကြောင့် `0.1 + 0.2 === 0.3` သည် false ဖြစ်သည် (`0.30000000000000004` ရသည်)။ `Number.MAX_SAFE_INTEGER` (9007199254740991) ကျော်လျှင် integer တိကျမှု ပျောက်သည် — ထိုအခါ bigint (`10n`) သုံးရမည်။ ငွေရေးကြေးရေး app များတွင် cent ကို integer အဖြစ် သိမ်းခြင်း (သို့) decimal library သုံးခြင်း ဖြင့် ဖြေရှင်းသည်။

**Operator နှင့် coercion** — `+` သည် operand တစ်ခုခု string ဖြစ်လျှင် string concatenation လုပ်သည် (`"3" + 4` → `"34"`)။ `-`, `*`, `/` သည် string ကို number အဖြစ် ပြောင်းပြီး တွက်သည် (`"3" - 4` → `-1`)။ `==` သည် type ကွဲလျှင် coercion လုပ်ပြီး နှိုင်းယှဉ်သည် (`1 == "1"` → true)။ `===` သည် type နှင့် value နှစ်ခုလုံး တူမှ true ဖြစ်သည်။ Truthy/falsy — falsy value ၈ ခု ရှိသည် (false, 0, -0, 0n, "", null, undefined, NaN)။ ကျန်အားလုံး truthy ဖြစ်သည် — `"0"`, `"false"`, `[]`, `{}` ပင် truthy ဖြစ်သည်။ Logical operator (`&&`, `||`, `??`) သည် operand တစ်ခုခုကို ပြန်ပေးပြီး short-circuit လုပ်သည်။ `??` သည် null/undefined ဖြစ်မှသာ fallback သုံးသဖြင့် `0 || "x"` နှင့် `0 ?? "x"` ကွဲပြားသည်။

### Step-by-Step Examples — hello မှ calculator အထိ

**အဆင့် ၁ — ပထမဆုံး script run ခြင်း။** `code/` folder မှ —

```bash
export PATH="$HOME/.asdf/shims:$PATH"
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

**အဆင့် ၂ — language/engine/host ခွဲခြားခြင်း။**

```bash
node src/environments.js
```

တကယ် run ရလဒ် —

```
ENGINE-V8: 14.6.202.34-node.34
HOST-NODE: v26.10.0
FETCH-TYPE: function
STRUCTUREDCLONE-TYPE: function
DOM-TYPE: undefined
ENVIRONMENTS-OK
```

V8 version သည် engine ၏ version ဖြစ်ပြီး Node version သည် host ၏ version ဖြစ်သည်။ `fetch` သည် Node host က ထောက်ပံ့သည့် API ဖြစ်ပြီး DOM သည် Node တွင် မရှိပါ။

**အဆင့် ၃ — variable scope စမ်းခြင်း။**

```bash
node src/variables.js
```

တကယ် run ရလဒ် —

```
CONST: JavaScript Foundations
CONST-OBJECT: 5
LET-BLOCK: 99
LET-OUTER: 10
VAR-FUNCTION-SCOPE: visible in the whole function
VAR-LOOP: [ 3, 3, 3 ]
LET-LOOP: [ 0, 1, 2 ]
HOIST-VAR: undefined
HOIST-VAR-AFTER: 7
TDZ: ReferenceError
VARIABLES-OK
```

`VAR-LOOP` တွင် callback ၃ ခုလုံး `3` ပြသည် — var binding တစ်ခုတည်း မျှသုံးသောကြောင့် ဖြစ်သည်။ `LET-LOOP` တွင် `0, 1, 2` ရသည် — iteration တိုင်း binding အသစ် ဖြစ်သောကြောင့် ဖြစ်သည်။ `TDZ` တွင် let variable ကို ကြေညာမတိုင်မီ ဖတ်သဖြင့် ReferenceError တက်သည်။

**အဆင့် ၄ — type နှင့် typeof စမ်းခြင်း။**

```bash
node src/types.js
```

တကယ် run ရလဒ် —

```
TYPEOF: text -> string
TYPEOF: 42 -> number
TYPEOF: true -> boolean
TYPEOF: null -> object
TYPEOF: undefined -> undefined
TYPEOF: Symbol(id) -> symbol
TYPEOF: 10n -> bigint
TYPEOF-OBJECT: object
TYPEOF-ARRAY: object
TYPEOF-FUNCTION: function
NULL-QUIRK: true
NULL-VS-UNDEFINED: false true
PRIMITIVE: immutable IMMUTABLE
REFERENCE: 2 2 true
REFERENCE-DISTINCT: false
FLOAT: 0.30000000000000004
FLOAT-EQ: false
MAX-SAFE: 9007199254740991
BIGINT: 9007199254740993n
TYPES-OK
```

`REFERENCE: 2 2 true` သည် `b = a` ပြီး `b.count = 2` လုပ်လျှင် `a.count` လည်း 2 ဖြစ်သွားကြောင်း ပြသည် — object တစ်ခုတည်း ဖြစ်သောကြောင့် ဖြစ်သည်။ `REFERENCE-DISTINCT: false` သည် content တူသော်လည်း object သီးခြား ဖြစ်ကြောင်း ပြသည်။

**အဆင့် ၅ — operator နှင့် coercion စမ်းခြင်း။**

```bash
node src/operators.js
```

တကယ် run ရလဒ် —

```
PLUS-TRAP: 34
MINUS: -1
MULTIPLY: 12
DIVIDE: 5
EXPLICIT: 7
LOOSE: true
STRICT: false
NULL-LOOSE: true
NULL-STRICT: false
NAN-EQ: false false
OBJECT-IS-NAN: true
FALSY: false, false, false, false, false, false, false, false
TRUTHY: true true true true
AND: 0
OR: fallback
NULLISH: 0
OR-ZERO: fallback
COMPOUND: 9
OPERATORS-OK
```

`PLUS-TRAP: 34` သည် string concatenation ဖြစ်ပြီး `MINUS: -1` သည် number subtraction ဖြစ်သည် — operator အလိုက် coercion ကွဲပြားသည်။ `NULLISH: 0` နှင့် `OR-ZERO: fallback` ကွာခြားချက်သည် `??` နှင့် `||` ၏ အဓိက ကွာခြားချက် ဖြစ်သည်။

**အဆင့် ၆ — chapter checkpoint (calculator)။**

```bash
node src/calculator.js
```

တကယ် run ရလဒ် —

```
ADD: 7
REJECTED: a must be a number, got string
REJECTED: a must be a number, got boolean
JSON-TYPES: string number
CONVERTED: 7
CALCULATOR-OK
```

Calculator သည် `validateNumber` ဖြင့် type စစ်ပြီးမှ ပေါင်းသည် — string `"3"` နှင့် boolean `true` ကို ငြင်းပယ်သည်။ JSON payload ထဲတွင် number သည် string အဖြစ် ပါလာနိုင်သဖြင့် `Number()` ဖြင့် explicit ပြောင်းပြီးမှ သုံးသည်။ ဤသည်မှာ MCP server ၏ runtime validation ၏ အသေးစား နမူနာ ဖြစ်သည်။

## နည်းလမ်း နှိုင်းယှဉ်ချက် — var vs let vs const

| အချက် | var | let | const |
|---|---|---|---|
| Scope | Function scope | Block scope | Block scope |
| Reassign | ရသည် | ရသည် | မရပါ |
| Hoisting | `undefined` ဖြင့် hoist | TDZ (ဖတ်လျှင် ReferenceError) | TDZ (ဖတ်လျှင် ReferenceError) |
| Loop binding | တစ်ခုတည်း မျှသုံး | iteration တိုင်း အသစ် | iteration တိုင်း အသစ် |
| Object property ပြင်ခြင်း | ရသည် | ရသည် | ရသည် (binding မပြောင်းလျှင်) |
| ခေတ်သစ် အသုံးပြုမှု | Legacy ဖတ်ရန်သာ | ပြန် assign လိုလျှင် | Default — အရင် သုံးရမည် |

`==` နှင့် `===` နှိုင်းယှဉ်ချက် — `==` သည် type coercion လုပ်ပြီး နှိုင်းယှဉ်သဖြင့် `1 == "1"` true ဖြစ်သည်။ `===` သည် type နှင့် value နှစ်ခုလုံး တူမှ true ဖြစ်သဖြင့် `1 === "1"` false ဖြစ်သည်။ Production code တွင် `===` ကိုသာ သုံးရမည် — `==` ၏ coercion သည် ခန့်မှန်းရ ခက်သော bug များ ဖြစ်စေသည်။

## AI နှင့် ဆက်စပ်မှု (AI Connection)

MCP server တစ်ခု၏ အလုပ်သည် JSON-RPC message ကိုင်တွယ်ခြင်း ဖြစ်သည်။ Client က `tools/call` request ပို့လျှင် argument များသည် JSON object အဖြစ် ရောက်လာသည်။ `JSON.parse` ပြီးလျှင် JavaScript object ဖြစ်လာပြီး handler ထဲ ရောက်သည် — ဤ module ၏ object/reference သဘောတရားသည် ထိုနေရာတွင် တိုက်ရိုက် အလုပ်လုပ်သည်။

**typeof → runtime validation** — AI model သည် tool argument ကို မှားယွင်းသည့် type ဖြင့် ထုတ်တတ်သည်။ Number လိုချင်သည့်နေရာတွင် string `"3"` ပို့လာနိုင်သည်။ `typeof` ဖြင့် စစ်ခြင်း (သို့) zod schema ဖြင့် validate လုပ်ခြင်း လိုအပ်သည်။ ဤ module ၏ `validate.js` သည် ထိုအလုပ်၏ အသေးစား နမူနာ ဖြစ်သည် — `typeof value !== "number"` ဖြစ်လျှင် TypeError throw သည်။ MCP TypeScript SDK တွင် zod schema သည် ဤအလုပ်ကို ပိုမို ပြည့်စုံစွာ လုပ်ပေးသည်။

**Coercion trap → zod schema** — `"3" + 4` က `34` ဖြစ်သွားသကဲ့သို့ model ၏ string output ကို number အဖြစ် မစစ်ဘဲ သုံးလျှင် tool call မှားယွင်းမည်။ Zod ၏ `z.number()` သည် string ကို ငြင်းပယ်ပြီး `z.coerce.number()` သည် explicit ပြောင်းပေးသည် — ဤ module ၏ `Number()` conversion နှင့် တူညီသည့် သဘောတရား ဖြစ်သည်။

**Reference semantics → immutable state** — MCP server ၏ state ကို object ဖြင့် သိမ်းလျှင် reference မျှသုံးမှုကြောင့် မတော်တဆ mutation ဖြစ်နိုင်သည်။ Module 05 ၏ `structuredClone` သည် ဤပြဿနာကို ဖြေရှင်းမည် ဖြစ်သည်။ ဤ module တွင် reference ၏ သဘောတရားကို အရင် နားလည်ထားရမည်။

**let/const → TypeScript** — TypeScript တွင် `const` နှင့် `let` သည် အတူတူပင် ဖြစ်ပြီး type annotation ထပ်ပါလာသည် (`const x: number = 5`)။ Runtime သဘောတရား (TDZ, hoisting, block scope) သည် ပြောင်းလဲခြင်း မရှိပါ။ ထို့ကြောင့် ဤ module ကို နားလည်လျှင် TypeScript ၏ variable ကြေညာချက်ကို အလွယ်တကူ နားလည်နိုင်မည် ဖြစ်သည်။

## လက်တွေ့ဥပမာ

`validate.js` ၏ အဓိက အပိုင်း —

```javascript
export function validateNumber(value, name) {
  if (typeof value !== "number") {
    throw new TypeError(`${name} must be a number, got ${typeof value}`);
  }
  if (Number.isNaN(value)) {
    throw new TypeError(`${name} must not be NaN`);
  }
  return value;
}
```

Run command နှင့် တကယ် run ရလဒ် —

```bash
node --input-type=module -e 'import { validateNumber } from "/home/aungaung/Documents/JavaScript-Foundations-course/modules/01_runtime_and_syntax/code/src/validate.js"; try { validateNumber(NaN, "a"); } catch (err) { console.log("REJECTED:", err.message); } console.log("VALID:", validateNumber(42, "a"));'
```

```
REJECTED: a must not be NaN
VALID: 42
```

ဤ output သည် validation ၏ အဆင့် ၂ ဆင့်ကို ပြသည် — type စစ်ခြင်းနှင့် NaN စစ်ခြင်း။ `typeof NaN` သည် `"number"` ဖြစ်သဖြင့် type check တစ်ခုတည်းဖြင့် မလုံလောက်ပါ — `Number.isNaN()` ဖြင့် ထပ်စစ်ရမည်။ ဤအချက်သည် MCP tool argument validation တွင် အရေးကြီးသည်။

## သတိထားရမည့်အချက်များ

- **var loop bug** — `for (var i ...)` ထဲ callback သိမ်းလျှင် အားလုံး နောက်ဆုံး value ကို မျှသုံးသည်။ `let` သုံးလျှင် iteration တိုင်း binding အသစ် ဖြစ်သဖြင့် ပြဿနာ မရှိပါ။
- **Coercion trap** — `"3" + 4` သည် `34` ဖြစ်သည်။ Number ပေါင်းလိုလျှင် `Number("3") + 4` ဖြင့် explicit ပြောင်းရမည်။ `+` သည် string concatenation ကို ဦးစားပေးသည်။
- **`==` သုံးခြင်း** — `1 == "1"` true ဖြစ်သဖြင့် type မှားနေသော်လည်း လက်ခံသွားနိုင်သည်။ `===` ကိုသာ သုံးရမည်။
- **`typeof null` quirk** — `"object"` ပြန်ပေးသည်။ Null စစ်ရန် `value === null` သုံးရမည် — typeof ဖြင့် မစစ်ရ။
- **`typeof []`** — `"object"` ပြန်ပေးသည်။ Array စစ်ရန် `Array.isArray()` သုံးရမည်။
- **Float precision** — `0.1 + 0.2 === 0.3` false ဖြစ်သည်။ ငွေရေးကြေးရေး တွက်ချက်မှုတွင် float ကို တိုက်ရိုက် မသုံးရ — integer cent (သို့) decimal library သုံးရမည်။
- **NaN equality** — `NaN === NaN` false ဖြစ်သည်။ NaN စစ်ရန် `Number.isNaN()` သုံးရမည်။
- **`||` နှင့် `??` ရောသုံးခြင်း** — `0 || "fallback"` သည် `"fallback"` ပြန်ပေးသော်လည်း `0 ?? "fallback"` သည် `0` ပြန်ပေးသည်။ Zero/empty string ကို တန်ဖိုးရှိအဖြစ် ထားလိုလျှင် `??` သုံးရမည်။
- **TDZ** — let/const ကို ကြေညာမတိုင်မီ ဖတ်လျှင် ReferenceError တက်သည်။ Var ကဲ့သို့ undefined ရမည်ဟု မယူဆရ။
- **Sloppy mode global leak** — `"use strict"` မပါသည့် script တွင် ကြေညာမထားသည့် variable assign လုပ်လျှင် global ဖြစ်သွားသည်။ ESM သုံးလျှင် strict အမြဲ ဖြစ်သဖြင့် ဤပြဿနာ မရှိပါ။

## မိမိကိုယ်ကို စစ်ဆေးခြင်း — Knowledge Check

**မေးခွန်း ၁။** `"3" + 4` နှင့် `"3" - 4` ၏ ရလဒ်ကို ဖော်ပြပါ။ အဘယ်ကြောင့် ကွဲပြားသနည်း။
**အဖြေ ၁။** `"3" + 4` → `"34"` (string concatenation)၊ `"3" - 4` → `-1` (number subtraction)။ `+` သည် operand တစ်ခုခု string ဖြစ်လျှင် concatenation လုပ်ပြီး `-` သည် string ကို number အဖြစ် ပြောင်းကာ တွက်သောကြောင့် ဖြစ်သည်။

**မေးခွန်း ၂။** `typeof null` သည် အဘယ်နည်း။ အဘယ်ကြောင့် ထိုသို့ ဖြစ်သနည်း။
**အဖြေ ၂။** `"object"` ဖြစ်သည်။ JavaScript ၏ အစောပိုင်း implementation တွင် type tag သုညသည် object ကို ကိုယ်စားပြုခဲ့ပြီး null သည် pointer သုည ဖြစ်သောကြောင့် object အဖြစ် မှားယွင်း သတ်မှတ်ခံခဲ့ရသည်။ ယနေ့အထိ ပြင်၍ မရတော့ပါ — backward compatibility ကြောင့် ဖြစ်သည်။

**မေးခွန်း ၃။** var loop bug ကို ဖော်ပြပါ။ မည်သို့ ဖြေရှင်းသနည်း။
**အဖြေ ၃။** `for (var i ...)` ထဲ callback သိမ်းလျှင် var binding တစ်ခုတည်းကို မျှသုံးသဖြင့် callback အားလုံး နောက်ဆုံး value (3) ကို ပြန်ပေးသည်။ `let` သုံးလျှင် iteration တိုင်း binding အသစ် ဖန်တီးပေးသဖြင့် callback တိုင်း မိမိ iteration ၏ value ကို မှန်ကန်စွာ ပြန်ပေးသည်။

**မေးခွန်း ၄။** `0 || "fallback"` နှင့် `0 ?? "fallback"` ၏ ရလဒ်ကို ဖော်ပြပါ။
**အဖြေ ၄။** `0 || "fallback"` → `"fallback"` (0 သည် falsy ဖြစ်သောကြောင့်)။ `0 ?? "fallback"` → `0` (0 သည် null/undefined မဟုတ်သောကြောင့်)။ `??` သည် null/undefined ဖြစ်မှသာ fallback သုံးသည်။

## Technical review notes

- Node v26.10.0 (asdf shim) ဖြင့် `src/` ဖိုင် ၈ ဖိုင်လုံး (`hello.js`, `environments.js`, `multi-paradigm.js`, `variables.js`, `types.js`, `operators.js`, `validate.js`, `calculator.js`) ကို run စစ်ပြီး — exit 0။ Output များကို အတိုင်း ကူးထည့်ထားသည်။ Marker များ — HELLO-OK, ENVIRONMENTS-OK, MULTI-PARADIGM-OK, VARIABLES-OK, TYPES-OK, OPERATORS-OK, CALCULATOR-OK။
- `validate.js` ၏ NaN rejection ကို `node --input-type=module -e` ဖြင့် သီးခြား run စစ်ထားသည် — `REJECTED: a must not be NaN`, `VALID: 42`။
- Lab (`lab.py`) ကို Python 3.12.14 ဖြင့် run စစ်ပြီး — exit 0, `[PASS] All 4/4 exercises passed successfully.`။ Standard library သာ၊ network မသုံး၊ deterministic။
- သမိုင်းအချက်များ (Brendan Eich 1995 Netscape ရက် ၁၀၊ ECMA-262 1997၊ ES2015/ES6၊ V8 Google 2008၊ Ryan Dahl Node.js 2009၊ Anders Hejlsberg TypeScript Microsoft 2012) သည် WRITING_RULES ၏ verified facts ဖြစ်သည်။ Mocha → LiveScript → JavaScript နာမည်ပြောင်းခြင်းသည် သမိုင်းအရ မှတ်တမ်းတင်ထားသည့် အချက် ဖြစ်သည်။
- V8 version (`14.6.202.34-node.34`) သည် run စစ်သည့် Node v26.10.0 ၏ တကယ့် version ဖြစ်သည် — အခြား Node version တွင် ကွဲပြားနိုင်သည်။
- `typeof null === "object"` quirk ၏ သမိုင်းကြောင်း ရှင်းလင်းချက်သည် အကျဉ်းချုပ် ဖြစ်သည် — အသေးစိတ် implementation history သည် spec ၏ annex တွင် ရှိသည်။
- Source syllabus ၏ lesson ၅ ခု (what-is-javascript, running-javascript, variables-let-const-var, data-types-and-typeof, operators-and-type-coercion) ၏ section ခေါင်းစဉ် အားလုံးကို ဤ explanation တွင် လွှမ်းခြုံထားသည် — three things at once, ECMAScript vs JavaScript, where JS runs, multi-paradigm, four run ways, browser console, REPL/script, engine pipeline, strict/sloppy, variables name values, const/let/var, hoisting preview, naming style, two families, primitives, objects, typeof, undefined vs null, number gotchas, operators act on values, + trap, == vs ===, truthy/falsy, logical short-circuit, increment/compound, chapter checkpoint။
- Naming style — camelCase ကို variable/function အတွက် သုံးသည် (`courseName`, `validateNumber`)။ Constant အတွက် UPPER_SNAKE_CASE သုံးနိုင်သော်လည်း ဤ module တွင် camelCase ကို တစ်သမတ်တည်း သုံးထားသည်။
