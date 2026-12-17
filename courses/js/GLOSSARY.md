# Glossary — JavaScript + TypeScript Foundations: From Zero to MCP-Ready

ဤ glossary သည် Part 1 (JavaScript, module 00–05) နှင့် Part 2 (TypeScript, module 06–20) ၏ vocabulary များကို စုစည်းထားသည်။ Term များကို English အတိုင်းထားပြီး မြန်မာလို ရှင်းလင်းထားသည်။ Module အလိုက် အုပ်စုဖွဲ့ထားသည်။

## 00 — Module 00 — Course မိတ်ဆက်နှင့် ပြင်ဆင်မှု

*Part 1 — JavaScript*

| Term | မြန်မာ ရှင်းလင်းချက် | တွေ့ရသည့်နေရာ |
|---|---|---|
| **Term** | မြန်မာ ရှင်းလင်းချက် | တွေ့ရသည့်နေရာ |
| **JavaScript** | Browser နှင့် server နှစ်ခုလုံးတွင် run နိုင်သည့် dynamic programming ဘာသာစကား။ Brendan Eich က ၁၉၉၅ ခုနှစ်တွင် Netscape ၌ ရေးသားခဲ့သည်။ | course အားလုံး၊ module 01 |
| **ECMAScript** | JavaScript ၏ တရားဝင် စံသတ်မှတ်ချက် (ECMA-262)။ ဘာသာစကား၏ syntax နှင့် သဘောတရားများကို သတ်မှတ်သည်။ | module 01 — what-is-javascript |
| **Runtime** | Code ကို တကယ် run ပေးသည့် ပတ်ဝန်းကျင်။ Engine (ဥပမာ V8) နှင့် host API (ဥပမာ Node ၏ fs) ပေါင်းစပ်ထားခြင်း ဖြစ်သည်။ | module 00 — environment check |
| **Node.js** | V8 engine ကို browser ပြင်ပတွင် run နိုင်အောင် တည်ဆောက်ထားသည့် JavaScript runtime။ Ryan Dahl က ၂၀၀၉ ခုနှစ်တွင် ထုတ်ဝေခဲ့သည်။ | module 00 — tools၊ code run နည်း |
| **TypeScript** | JavaScript ပေါ်တွင် static type layer တင်ထားသည့် superset။ Compile ပြီးလျှင် ရိုးရိုး JavaScript ဖြစ်သွားသည်။ | module 00 — MCP ချိတ်ဆက်ပုံ |
| **MCP (Model Context Protocol)** | AI model နှင့် ပြင်ပ tool/data များကို ချိတ်ဆက်သည့် open standard။ Anthropic က ၂၀၂၄ ခုနှစ် နိုဝင်ဘာလတွင် ထုတ်ဝေခဲ့သည်။ | module 00 — AI Connection |
| **ES module** | `import`/`export` ဖြင့် code ကို ဖိုင်ခွဲ စီမံသည့် စံနည်း။ Package.json တွင် `"type": "module"` လိုအပ်သည်။ | module 00 — setup၊ module 03 |
| **package.json** | Node project ၏ metadata ဖိုင်။ နာမည်၊ version၊ module type၊ dependency များကို သတ်မှတ်သည်။ | module 00 — Exercise 4 |
| **Dependency** | Project က မှီခိုသည့် ပြင်ပ package။ ဤ course တွင် dependency လုံးဝ မသုံးပါ — Node built-in သာ သုံးသည်။ | module 00 — setup |
| **Prerequisite** | သင်ခန်းစာ တစ်ခုကို မသင်မီ ပြီးမြောက်ထားရမည့် အခြားသင်ခန်းစာ။ Module အစဉ်ကို သတ်မှတ်သည်။ | module 00 — Exercise 2 |
| **REPL** | Read-Eval-Print Loop — expression တစ်ခုချင်း ရိုက်ထည့် run နိုင်သည့် interactive ပတ်ဝန်းကျင်။ `node -i` ဖြင့် ဖွင့်သည်။ | module 00 — run နည်း နှိုင်းယှဉ်ချက် |
| **Built-in API** | Runtime တွင် အသင့်ပါလာသည့် function/object။ ဥပမာ Node ၏ `fetch`, `structuredClone`, `setTimeout`။ ထည့်သွင်းစရာ မလိုပါ။ | module 00 — Exercise 3 |
| **Topological order** | Dependency ရှိသည့် အရာများကို မှီခိုမှု အစဉ်အတိုင်း စီသည့် နည်း။ Prerequisite အရင် ပြီးမှ နောက်တစ်ခု ဆက်ခြင်း ဖြစ်သည်။ | module 00 — Exercise 2 |

## 01 — Module 01 — Runtime နှင့် Syntax အခြေခံ

*Part 1 — JavaScript*

| Term | မြန်မာ ရှင်းလင်းချက် | တွေ့ရသည့်နေရာ |
|---|---|---|
| **ECMAScript (ECMA-262)** | JavaScript ၏ တရားဝင် စံသတ်မှတ်ချက်။ Syntax နှင့် semantics ကို သတ်မှတ်သည်။ JavaScript သည် ထိုစံကို implement လုပ်ထားခြင်း ဖြစ်သည်။ | 01.1 — what-is-javascript |
| **Engine (V8)** | JavaScript code ကို parse, compile, execute လုပ်ပေးသည့် စက်။ Google က Chrome အတွက် တည်ဆောက်ခဲ့ပြီး Node.js ကလည်း သုံးသည်။ | 01.1–01.2 — environments.js |
| **Host environment** | Engine အပြင် API များ ထောက်ပံ့သည့် ပတ်ဝန်းကျင်။ Node တွင် fs/process ရပြီး browser တွင် DOM ရသည်။ | 01.1 — language/engine/host |
| **Multi-paradigm** | Programming ပုံစံ အမျိုးမျိုး (procedural, functional, object-oriented) ကို ဘာသာစကား တစ်ခုတည်းတွင် ပံ့ပိုးခြင်း။ | 01.1 — multi-paradigm.js |
| **Strict mode** | တင်းကျပ်သည့် စည်းမျဉ်းဖြင့် run သည့် mode။ ကြေညာမထားသည့် variable assign လုပ်လျှင် ReferenceError တက်သည်။ ES module သည် အမြဲ strict ဖြစ်သည်။ | 01.2 — strict/sloppy |
| **Block scope** | `{}` block အတွင်းသာ မြင်ရသည့် scope။ let နှင့် const သည် block scope ဖြစ်သည်။ | 01.3 — variables.js |
| **Function scope** | Function တစ်ခုလုံးအတွင်း မြင်ရသည့် scope။ var သည် function scope ဖြစ်ပြီး block အတွင်း ကန့်သတ်၍ မရပါ။ | 01.3 — varScope() |
| **Hoisting** | ကြေညာချက်များကို scope ထိပ်သို့ ရွှေ့ထားသကဲ့သို့ အလုပ်လုပ်ခြင်း။ var သည် undefined ဖြင့် hoist ဖြစ်ပြီး let/const သည် TDZ ထဲ ရှိနေသည်။ | 01.3 — HOIST-VAR |
| **TDZ (Temporal Dead Zone)** | let/const variable ကို hoist ဖြစ်ပြီးနောက် ကြေညာသည့်နေရာ မရောက်မီ ကြားကာလ။ ဤကာလအတွင်း ဖတ်လျှင် ReferenceError တက်သည်။ | 01.3 — TDZ demo |
| **Primitive** | Immutable ဖြစ်ပြီး value အတိုင်း သိမ်းသည့် type — string, number, boolean, null, undefined, symbol, bigint။ | 01.4 — types.js |
| **Reference semantics** | Object assignment သည် object ကို မကူးဘဲ ညွှန်းဆိုမှု (reference) ကိုသာ ကူးခြင်း။ နာမည် ၂ ခုက object တစ်ခုတည်းကို ညွှန်းနိုင်သည်။ | 01.4 — REFERENCE demo |
| **typeof** | Value ၏ type ကို string အဖြစ် ပြန်ပေးသည့် operator။ `typeof null` သည် `"object"` ဖြစ်သည် (သမိုင်းကြောင်း quirk)။ | 01.4 — typeof ဇယား |
| **BigInt** | Number.MAX_SAFE_INTEGER ကျော်သည့် integer များကို တိကျစွာ ကိုင်တွယ်ရန် type။ Literal တွင် `n` suffix ထည့်သည် (`10n`)။ | 01.4 — BIGINT demo |
| **Type coercion** | Operator က value ၏ type ကို အလိုအလျောက် ပြောင်းလဲခြင်း။ `"3" + 4` → `"34"`၊ `"3" - 4` → `-1`။ | 01.5 — operators.js |
| **Falsy / truthy** | Boolean context တွင် false အဖြစ် သတ်မှတ်သည့် value ၈ ခု (false, 0, -0, 0n, "", null, undefined, NaN) နှင့် ကျန်အားလုံး truthy။ | 01.5 — FALSY/TRUTHY |
| **Short-circuiting** | Logical operator က ဒုတိယ operand ကို မလိုဘဲ ရလဒ် ထုတ်ပေးခြင်း။ `&&`, `||`, `??` သည် operand တစ်ခုခုကို ပြန်ပေးသည်။ | 01.5 — AND/OR/NULLISH |
| **Nullish coalescing (??)** | ဘယ်ဘက် operand သည် null/undefined ဖြစ်မှသာ ညာဘက် fallback ကို သုံးသည့် operator။ `0 ?? "x"` → `0`။ | 01.5 — NULLISH vs OR-ZERO |
| **Runtime validation** | Run နေစဉ် value ၏ type ကို စစ်ဆေးခြင်း။ `validateNumber` သည် typeof ဖြင့် စစ်ပြီး မှားလျှင် TypeError throw သည် — zod ၏ အသေးစား နမူနာ။ | 01.5 — validate.js/calculator.js |

## 02 — Module 02 — Control Flow နှင့် Functions

*Part 1 — JavaScript*

| Term | မြန်မာ ရှင်းလင်းချက် | တွေ့ရသည့်နေရာ |
|---|---|---|
| **strict equality (`===`)** | Type coercion မလုပ်ဘဲ type နှင့် တန်ဖိုး နှစ်ခုလုံး တူညီမှ true ပြန်သည့် နှိုင်းယှဉ်မှု။ Production code ၏ ပုံမှန် ရွေးချယ်မှု ဖြစ်သည်။ | comparison.js၊ calculator guard |
| **loose equality (`==`)** | Type ပြောင်းပြီး နှိုင်းယှဉ်သည့် legacy operator။ `1 == "1"` true၊ `null == undefined` true ဖြစ်သည်။ ဖတ်ရုံသာ သုံးသင့်သည်။ | comparison.js |
| **Object.is** | SameValue equality — NaN နှစ်ခုကို တူညီသည်ဟု သတ်မှတ်ပြီး `0` နှင့် `-0` ကို ခွဲခြားသည်။ | comparison.js |
| **reference equality** | Object နှင့် array များတွင် `===` သည် memory ထဲရှိ နေရာ (identity) ကိုသာ စစ်ခြင်း။ Contents တူသော်လည်း object သီးခြား ဖြစ်လျှင် false ဖြစ်သည်။ | comparison.js၊ lab exercise_1 |
| **coercion** | JavaScript က တန်ဖိုး၏ type ကို အလိုအလျောက် ပြောင်းလဲခြင်း။ `==` နှင့် relational operator များတွင် ဖြစ်ပေါ်သည်။ | comparison.js၊ conditionals.js |
| **truthy / falsy** | Boolean context တွင် true ကဲ့သို့ (သို့) false ကဲ့သို့ ဆက်ဆံခံရသည့် တန်ဖိုးများ။ Falsy စာရင်း — false, 0, -0, 0n, "", null, undefined, NaN။ | conditionals.js |
| **guard clause** | Function အစတွင် မမှန်သော input ကို စစ်ပြီး early return လုပ်သည့် pattern။ Nested else များကို ရှောင်စေသည်။ | calculator.js၊ conditionals.js |
| **ternary operator** | `cond ? a : b` — statement မဟုတ်ဘဲ expression ဖြစ်သဖြင့် template string ထဲတွင် တိုက်ရိုက် သုံးနိုင်သည်။ | calculator.js |
| **for...of / for...in** | `for...of` သည် iterable ၏ တန်ဖိုးများကို လှည့်ပတ်သည်။ `for...in` သည် object ၏ key များကို ထုတ်သည် — prototype key များပါ ပါနိုင်၍ သတိထားရမည်။ | loops.js |
| **arrow function** | `=>` syntax ဖြင့် ရေးသော function။ ကိုယ်ပိုင် `this` နှင့် `arguments` object မရှိပါ။ Callback အဖြစ် အသင့်တော်ဆုံး ဖြစ်သည်။ | functions.js၊ closure-counter.js |
| **rest parameter** | `...args` — ပိုနေသည့် argument များကို array စစ်စစ် အဖြစ် စုပေးသည့် parameter။ | functions.js၊ closure-counter.js |
| **lexical scope** | Variable ၏ မြင်နိုင်မှုသည် code ရေးထားသည့် နေရာ (စာသား တည်ဆောက်ပုံ) ပေါ်တွင် မူတည်ခြင်း။ ခေါ်သည့် နေရာ ပေါ်တွင် မမူတည်ပါ။ | scope-hoisting.js၊ closure-counter.js |
| **closure** | မိမိ မွေးဖွားရာ lexical environment ကို မှတ်မိနေသော function။ Outer function ပြီးဆုံးသွားသော်လည်း variable များ ဆက်ရှိနေသည်။ | closure-counter.js၊ lab exercise_3 |
| **hoisting** | Declaration များသည် scope အစတွင် မှတ်ပုံတင်ပြီး ဖြစ်ခြင်း။ Assignment က မူလနေရာတွင်သာ ဖြစ်ပေါ်သည်။ | scope-hoisting.js၊ calculator.js |
| **Temporal Dead Zone (TDZ)** | `let`/`const` variable သည် scope အစမှ ကြေညာချက် စာကြောင်းအထိ ဖတ်၍ မရသော ကာလ။ ဖတ်လျှင် ReferenceError တက်သည်။ | scope-hoisting.js |
| **scope chain** | Variable ရှာဖွေရာတွင် လက်ရှိ scope မှ အပြင် scope သို့ တစ်ဆင့်ချင်း တက်ရှာသည့် ကွင်းဆက်။ အနီးဆုံး binding က အနိုင်ရသည်။ | scope-hoisting.js၊ lab exercise_4 |
| **debounce** | ခေါ်ဆိုမှုများ ဆက်တိုက် ဝင်လာလျှင် နောက်ဆုံးတစ်ခုကိုသာ နှောင့်နှေးကာ run စေသည့် closure + timer pattern။ MCP client rate limit တွင် သုံးသည်။ | closure-counter.js (fake clock preview) |
| **once** | Function တစ်ခုကို မည်မျှပင် ခေါ်စေ ကိုယ်ထည် တစ်ကြိမ်သာ run စေသည့် closure pattern။ | closure-counter.js၊ lab exercise_3 |

## 03 — Module 03 — Data နှင့် Objects

*Part 1 — JavaScript*

| Term | မြန်မာ ရှင်းလင်းချက် | တွေ့ရသည့်နေရာ |
|---|---|---|
| **array** | အစဉ်လိုက် တန်ဖိုးများကို index ဖြင့် သိမ်းသည့် collection။ Dynamic ဖြစ်၍ runtime တွင် ကြီးထွား/ကျုံ့နိုင်သည်။ | arrays-objects.js၊ pipeline.js |
| **mutating method** | မူရင်း array ကို တိုက်ရိုက် ပြင်သည့် method — `push`, `pop`, `splice`, `sort`, `reverse`။ | arrays-objects.js၊ lab exercise_1 |
| **non-mutating method** | မူရင်းကို မထိဘဲ ရလဒ် အသစ် ပြန်သည့် method — `slice`, `map`, `filter`, `reduce`, `concat`။ | arrays-objects.js၊ pipeline.js |
| **map** | Element တိုင်းကို function ဖြင့် ပြောင်းပြီး array အသစ် ပြန်သည့် transformation method။ | arrays-objects.js၊ pipeline.js |
| **filter** | Predicate true ဖြစ်သော element များကိုသာ ရွေးပြီး array အသစ် ပြန်သည့် method။ | arrays-objects.js၊ pipeline.js |
| **reduce** | Accumulator ဖြင့် element အားလုံးကို တစ်ခုတည်းသော တန်ဖိုးအဖြစ် စုပေါင်းသည့် method။ Initial value ပေးသင့်သည်။ | arrays-objects.js၊ pipeline.js၊ lib/math-utils.js |
| **object** | Key-value အဖြစ် အမည်ရှိ data ကို သိမ်းသည့် collection။ Reference ဖြင့် သိမ်းသည်။ | arrays-objects.js၊ lab exercise_2 |
| **computed property name** | Key ကို expression/variable မှ ယူသည့် syntax — `{ [field]: 95 }`။ | arrays-objects.js |
| **Object.keys / values / entries** | Object ၏ key array၊ value array၊ `[key, value]` pair array ပြန်သည့် static method များ။ String key များအတွက် insertion order ထိန်းသိမ်းသည်။ | arrays-objects.js၊ lab exercise_2 |
| **destructuring** | Array/object မှ တန်ဖိုးများကို variable များထဲ ဖြုတ်ထုတ်သည့် syntax။ Array တွင် နေရာ၊ object တွင် key အမည် အရေးကြီးသည်။ Default value ပေးနိုင်သည်။ | destructure-spread.js၊ lab exercise_3 |
| **spread** | `...` ဖြင့် array/object ကို ဖြန့်ချသည့် syntax — copy နှင့် merge အတွက် သုံးသည်။ Object merge တွင် နောက်မှ လာသော key အနိုင်ရသည်။ Shallow ဖြစ်သည်။ | destructure-spread.js |
| **rest** | `...` ဖြင့် ကျန်သည့် အစိတ်အပိုင်းများကို array/object အသစ်အဖြစ် စုသည့် syntax။ Destructuring နှင့် function parameter တွင် သုံးသည်။ | destructure-spread.js၊ lab exercise_3 |
| **shallow copy** | အပေါ်ယံ အလွှာသာ ကူးသည့် copy။ Nested object/array သည် reference အတိုင်း မျှသုံးခံရသည်။ Spread ၏ သဘာဝ ဖြစ်သည်။ | destructure-spread.js၊ lab exercise_3 |
| **structuredClone** | Node built-in deep clone function။ အလွှာအားလုံး ကူးသဖြင့် မူရင်းနှင့် သီးခြား ဖြစ်သည်။ | destructure-spread.js |
| **prototype chain** | Object ၏ internal prototype link များ ဆက်သွယ်ထားသည့် ကွင်းဆက်။ Property ရှာရာတွင် own → prototype → ... → null အထိ တက်ရှာသည်။ | prototypes.js၊ lab exercise_4 |
| **Object.hasOwn** | Property သည် object ၏ own property ဟုတ်မဟုတ် စစ်သည့် static method (ES2022)။ Prototype မှ ရသော property အတွက် false ပြန်သည်။ | prototypes.js |
| **class / extends / super** | Prototype mechanism ၏ syntactic sugar။ `extends` ဖြင့် inherit လုပ်သည်၊ `super` ဖြင့် parent constructor ခေါ်သည် — `this` မသုံးမီ ခေါ်ရမည်။ | prototypes.js၊ lib/logger.js |
| **instanceof** | Prototype chain ပေါ်တွင် constructor ၏ prototype ရှိမရှိ လျှောက်စစ်သည့် operator။ | prototypes.js၊ lab exercise_4 |
| **named export** | ဖိုင် တစ်ခုတွင် များစွာ ရှိနိုင်သည့် export။ Import တွင် အမည် တိုက်ရိုက် ကိုက်ညီရမည် — `import { sum } from ...`။ | lib/math-utils.js၊ modules-demo.js |
| **default export** | ဖိုင် တစ်ခုတွင် တစ်ခုသာ ရှိသည့် export။ Import တွင် မိမိ ကြိုက်ရာ အမည် ပေးနိုင်သည် — `import Logger from ...`။ | lib/logger.js၊ modules-demo.js |
| **barrel file** | Re-export များဖြင့် library ကို entry point တစ်ခုတည်း ဖြစ်စေသည့် `index.js`။ Re-export သည် binding အတိုင်း ဖြစ်သည်။ | lib/index.js၊ modules-demo.js |
| **dynamic import** | `await import(path)` ဖြင့် runtime တွင် လိုအပ်မှ load လုပ်ခြင်း။ Promise ပြန်ပြီး module namespace object ရသည်။ Module သည် path အလိုက် cache ဖြစ်သည်။ | modules-demo.js၊ lab exercise_4 |

## 04 — Module 04 — Async JavaScript — Event Loop၊ Promise နှင့် async/await

*Part 1 — JavaScript*

| Term | မြန်မာ ရှင်းလင်းချက် | တွေ့ရသည့်နေရာ |
|---|---|---|
| **Synchronous** | Call stack ပေါ်တွင် အစဉ်လိုက် run ခြင်း — တစ်ကြောင်းပြီးမှ နောက်တစ်ကြောင်း။ | Module 04 · Conceptual Foundation |
| **Asynchronous** | ကြာမြင့်သည့်အလုပ်ကို host ထံ လွှဲပြီး ရလဒ်ရောက်မှ callback ပြန်ခေါ်ခြင်း။ Thread ကို မပိတ်ပါ။ | Module 04 · Intuitive Explanation |
| **Callback** | နောက်မှ ပြန်ခေါ်မည့် function အဖြစ် လက်ဆင့်ကမ်း ပေးထားသော function။ Error-first ပုံစံ `(err, data)` သည် Node ၏ စံ ဖြစ်သည်။ | Module 04 · Conceptual Foundation |
| **Callback hell** | Callback အတွင်း callback ထပ်ခေါ်သဖြင့် nesting နက်လာပြီး ဖတ်ရခက်သည့် code ပုံစံ။ Promise ဖြင့် ဖြေရှင်းသည်။ | Module 04 · သမိုင်းနောက်ခံ |
| **Call stack** | လက်ရှိ run နေသည့် function များ၏ စာရင်း။ Stack အလွတ်ဖြစ်မှသာ callback များ run နိုင်သည်။ | Module 04 · Visual Explanation |
| **Event loop** | Stack အလွတ်ဖြစ်လျှင် microtask အားလုံး run ပြီး task queue မှ တစ်ခုယူသည့် စက်ဝိုင်း။ | Module 04 · Visual Explanation |
| **Microtask queue** | Promise `.then`/`await` ဆက်လက်အလုပ်များ၏ queue — task queue ထက် ဦးစားပေး ခံရသည်။ | Module 04 · Visual Explanation |
| **Task queue** | `setTimeout`၊ I/O callback များ၏ queue — တစ်ကြိမ်လျှင် တစ်ခုသာ ယူ run သည်။ | Module 04 · Visual Explanation |
| **Promise** | Async အလုပ်၏ နောက်ဆုံးရလဒ်ကို ကိုယ်စားပြုသည့် object — pending/fulfilled/rejected state သုံးခု။ | Module 04 · Conceptual Foundation |
| **Settled** | Promise တစ်ခု fulfilled သို့မဟုတ် rejected ဖြစ်သွားခြင်း — နောက်ထပ် state မပြောင်းတော့ပါ။ | Module 04 · Conceptual Foundation |
| **async/await** | Promise အပေါ် syntax layer — async function သည် အမြဲ Promise ပြန်ပြီး await က ထို function ကိုသာ ခဏရပ်သည်။ | Module 04 · Conceptual Foundation |
| **Promise.all** | Fail-fast combinator — အားလုံးအောင်မှ value array၊ တစ်ခုပျက်လျှင် ချက်ချင်း reject။ | Module 04 · Conceptual Foundation |
| **Promise.allSettled** | Wait-for-all combinator — status object array ပြန်ပြီး မည်သည့်အခါမျှ reject မလုပ်။ | Module 04 · Conceptual Foundation |
| **Promise.race / Promise.any** | Race — ပထမဆုံး settle ကိုယူ၊ Any — ပထမဆုံး success ကိုယူ၊ အားလုံးပျက်မှ AggregateError။ | Module 04 · Conceptual Foundation |
| **Unhandled rejection** | Catch မတပ်ထားသည့် rejected promise — တိတ်ဆိတ်စွာ ပျောက်နိုင်ပြီး Node တွင် process crash ဖြစ်နိုင်သည်။ | Module 04 · သတိထားရမည့်အချက်များ |
| **Error cause** | `new Error(msg, { cause: err })` ဖြင့် မူရင်း error ကို ထိန်းသိမ်းခြင်း — context မပျောက်စေရန်။ | Module 04 · Conceptual Foundation |
| **Retry with backoff** | Transient failure အတွက် `baseMs * 2^(attempt-1)` စောင့်ချိန်တိုးကာ ပြန်ကြိုးစားခြင်း။ | Module 04 · လက်တွေ့ဥပမာ |
| **Fan-out** | အလုပ်များစွာကို တစ်ပြိုင်နက် ခွဲဝေခေါ်ယူခြင်း — combinator ဖြင့် policy ထိန်းချုပ်သည်။ | Module 04 · AI နှင့် ဆက်စပ်မှု |

## 05 — Module 05 — Modern Patterns — API Client၊ Debounce/Throttle နှင့် Immutability

*Part 1 — JavaScript*

| Term | မြန်မာ ရှင်းလင်းချက် | တွေ့ရသည့်နေရာ |
|---|---|---|
| **Optional chaining (`?.`)** | Property/method/index access တွင် null/undefined တွေ့လျှင် ရပ်တန့်ပြီး undefined ပြန်ခြင်း — error မတက်ပါ။ | Module 05 · Conceptual Foundation |
| **Nullish coalescing (`??`)** | ဘယ်ဘက်တန်ဖိုး null/undefined ဖြစ်မှသာ ညာဘက် default ကို သုံးခြင်း — 0 နှင့် "" ကို ထိန်းသိမ်းသည်။ | Module 05 · Conceptual Foundation |
| **Short-circuit** | Logical operator သည် ရလဒ် သေချာသွားလျှင် ကျန်အပိုင်းကို မဆက်တွက်ဘဲ ရပ်ခြင်း။ | Module 05 · Conceptual Foundation |
| **API mapper** | ပြင်ပ JSON payload ကို ကိုယ်ပိုင် UI object အဖြစ် ဘေးကင်းစွာ ပြောင်းသည့် function — default ပေးခြင်း ပါဝင်သည်။ | Module 05 · Step-by-Step Examples |
| **fetch** | Promise-based HTTP request API — network failure မှသာ reject လုပ်ပြီး HTTP error status တွင် fulfilled ဖြစ်နေဆဲ။ | Module 05 · Conceptual Foundation |
| **response.ok** | HTTP status 200–299 ဖြစ်ကြောင်း ပြသည့် boolean — `json()` parse မလုပ်မီ စစ်ရမည်။ | Module 05 · Conceptual Foundation |
| **AbortController** | `signal` ကို fetch ထဲပေးပြီး `abort()` ခေါ်လျှင် in-flight request cancel ဖြစ်စေသည့် controller။ | Module 05 · Conceptual Foundation |
| **AbortError** | Abort ဖြစ်သွားသည့် request မှ reject ဖြစ်လာသည့် error ၏ name — timeout fallback ခွဲခြားရာတွင် သုံးသည်။ | Module 05 · လက်တွေ့ဥပမာ |
| **Fixture / fallback** | Network မရလျှင် အသုံးပြုရန် ကြိုတင်ထားသည့် local stand-in data — demo သည် offline တွင်လည်း ပြီးဆုံးစေသည်။ | Module 05 · လက်တွေ့ဥပမာ |
| **Debounce** | Call တိုင်း timer ပြန်ရွှေ့ပြီး activity ရပ်မှ waitMs ကြာမှ တစ်ကြိမ် run သည့် rate-control pattern။ | Module 05 · Conceptual Foundation |
| **Throttle** | Interval တစ်ခုအတွင်း အများဆုံး တစ်ကြိမ်သာ run ခွင့်ပြုသည့် pattern — leading edge တွင် ချက်ချင်း run။ | Module 05 · Conceptual Foundation |
| **Cancel / flush** | Pending debounce call ကို ဖျက်ခြင်း (cancel) သို့မဟုတ် ချက်ချင်း run ခြင်း (flush) — unmount တွင် cancel လိုအပ်သည်။ | Module 05 · Conceptual Foundation |
| **Shallow copy** | တစ်လွှာသာ copy ခြင်း — nested object များသည် reference အတိုင်း မျှသုံးနေဆဲ ဖြစ်သည်။ | Module 05 · Conceptual Foundation |
| **DataCloneError** | Clone မလုပ်နိုင်သည့် တန်ဖိုး (function, DOM node) ပါလျှင် structuredClone ပစ်သည့် error။ | Module 05 · လက်တွေ့ဥပမာ |
| **Immutable update** | ပြောင်းသည့် branch ကိုသာ spread ဖြင့် အသစ်ဆောက်ပြီး ကျန် branch ကို reference အတိုင်း ထားခြင်း။ | Module 05 · Conceptual Foundation |
| **Pure function** | Input တူလျှင် output တူပြီး side effect မရှိသည့် function — test ရလွယ်ပြီး predict လုပ်ရလွယ်သည်။ | Module 05 · Conceptual Foundation |
| **Trust boundary** | မယုံရသည့် data (user input, API response, model output) ဝင်လာသည့် နေရာ — parse ပြီး schema စစ်ရမည်။ | Module 05 · Conceptual Foundation |
| **Rate limiting** | Request ခေါ်ယူမှု အကြိမ်ရေကို ကန့်သတ်ခြင်း — throttle/debounce သည် client-side rate limit ၏ အခြေခံ ဖြစ်သည်။ | Module 05 · AI နှင့် ဆက်စပ်မှု |
| **Streamable HTTP** | MCP ၏ HTTP POST + JSON-RPC transport — fetch/JSON pattern များဖြင့် တိုက်ရိုက် တည်ဆောက်ထားသည်။ | Module 05 · AI နှင့် ဆက်စပ်မှု |

## 06 — Module 06 — TypeScript ကို အဘယ်ကြောင့် သုံးရသနည်း

*Part 2 — TypeScript*

| Term | မြန်မာ ရှင်းလင်းချက် | တွေ့ရသည့်နေရာ |
|---|---|---|
| **Static analysis** | Code ကို run မလုပ်ဘဲ source အဆင့်တွင် စစ်ဆေးခြင်း။ TypeScript ၏ type စစ်ဆေးမှုသည် static analysis ဖြစ်သည်။ | 06.2 — static analysis အလွှာ |
| **Compile-time** | `tsc` က code ကို စစ်ဆေး/ပြောင်းလဲသည့် အချိန်ကာလ။ Type error များကို ဤအဆင့်တွင် ဖမ်းမိသည်။ | 06.1–06.3 — runtime နှင့် နှိုင်းယှဉ်ချက် |
| **Type erasure** | Compile ပြီးလျှင် type annotation များကို ဖယ်ရှားခြင်း။ ထွက်လာသော JavaScript တွင် type မကျန်တော့ပါ။ | 06.2 — erasure demo |
| **`tsc`** | TypeScript compiler။ `.ts` ဖိုင်ကို type စစ်ပြီး JavaScript အဖြစ် ထုတ်ပေးသည်။ `tsc --noEmit` ဖြင့် စစ်သက်သက် လုပ်နိုင်သည်။ | 06.2 — compiler workflow |
| **Type annotation** | Variable, parameter, return တို့၏ type ကို `: type` ပုံစံဖြင့် explicit ရေးသားခြင်း။ | 06.3 — annotation ဥပမာ |
| **Contract** | Function တစ်ခုက လက်ခံမည့် input နှင့် ပြန်မည့် output အပေါ် သတ်မှတ်ချက်။ Type သည် compile ချိန် စာချုပ် ဖြစ်သည်။ | 06.5 — type နှင့် test |
| **`any`** | Type စစ်ဆေးမှုကို ပိတ်လိုက်သော escape hatch။ မည်သည့် operation ကိုမဆို ခွင့်ပြုသဖြင့် အန္တရာယ် ရှိသည်။ | 06.6 — သတိပြုရန် |
| **`unknown`** | မည်သည့်တန်ဖိုးကိုမဆို လက်ခံသော်လည်း အသုံးမပြုမီ စစ်ဆေးရန် တွန်းအားပေးသော type။ ပြင်ပ data အတွက် သင့်တော်သည်။ | 06.6 — any နှင့် နှိုင်းယှဉ်ချက် |
| **Narrowing** | စစ်ဆေးမှု (typeof, Array.isArray, ===) ဖြင့် ကျယ်ပြန့်သော type ကို တိကျသော type အဖြစ် ကျဉ်းစေခြင်း။ | 06.6 — unknown စစ်ဆေးပုံ |
| **Optional property** | Object type တွင် `?` ပါသော property။ မရှိလျှင် `undefined` ဖြစ်နိုင်သဖြင့် ဖတ်မီ စစ်ရမည်။ | lab.ts — exercise_4, exercise_6 |
| **Type stripping** | Node.js က `.ts` ဖိုင်မှ type များကို ဖယ်ပြီး JavaScript အဖြစ် တိုက်ရိုက် run သည့် လုပ်ဆောင်ချက်။ Node 22.6 အထက်တွင် ရနိုင်သည်။ | lab.ts header — run command |
| **Editor feedback** | Type စစ်ဆေးမှုကို editor က နောက်ခံတွင် လုပ်ပေးသဖြင့် autocomplete နှင့် error ကို ရိုက်နေစဉ် မြင်ရခြင်း။ | 06.4 — editor workflow |
| **Test** | Runtime အပြုအမူ (တွက်ချက်မှု၊ edge case) ကို စစ်ဆေးသည့် code။ Type စစ်ဆေးမှုနှင့် တာဝန် မတူပါ။ | 06.5 — type နှင့် test တာဝန် |

## 07 — Module 07 — TypeScript ကို စတင် တပ်ဆင်ခြင်း

*Part 2 — TypeScript*

| Term | မြန်မာ ရှင်းလင်းချက် | တွေ့ရသည့်နေရာ |
|---|---|---|
| **devDependency** | Development အတွက်သာ လိုအပ်သော dependency။ `typescript` ကို `--save-dev` ဖြင့် ထည့်ပြီး production bundle တွင် မပါဝင်ပါ။ | 07.2 — npm install --save-dev |
| **`tsconfig.json`** | Project ၏ compiler configuration ဖိုင်။ မည်သည့်ဖိုင်ကို စစ်မည်၊ မည်သို့ ထုတ်မည်ကို သတ်မှတ်သည်။ | 07.3 — config အစိတ်အပိုင်းများ |
| **`compilerOptions`** | tsconfig ၏ အဓိက အပိုင်း။ `target`, `module`, `strict`, `outDir` ကဲ့သို့သော compiler အပြုအမူများကို ထိန်းချုပ်သည်။ | 07.3 — options ဇယား |
| **`include` / `exclude`** | `include` က စစ်ဆေးမည့် ဖိုင်များကို glob ဖြင့် ရွေးသည်။ `exclude` က ထိုစာရင်းထဲမှ ဖယ်ရှားသည်။ | 07.3 — glob ဥပမာ |
| **Glob** | ဖိုင်လမ်းကြောင်း pattern။ `*` သည် folder တစ်ခုအတွင်း၊ `**` သည် folder အဆင့်ဆင့်ကို ကိုက်ညီစေသည်။ | lab.ts — exercise_1 |
| **`outDir` / `rootDir`** | `rootDir` သည် source ၏ အမြစ်၊ `outDir` သည် output ၏ အမြစ်။ Source tree ကို outDir အောက်တွင် ထင်ဟပ်စေသည်။ | 07.4 — compile loop |
| **`noEmit`** | ဖိုင် မထုတ်ဘဲ type စစ်ဆေးမှုသာ လုပ်သည့် option။ CI ၏ merge gate အဖြစ် သုံးသည်။ | 07.4 — tsc --noEmit |
| **`strict`** | တင်းကျပ်သော စစ်ဆေးမှု အစုအဝေးကို ဖွင့်သည့် option။ `strictNullChecks`, `noImplicitAny` တို့ ပါဝင်သည်။ | 07.3 — strict flag |
| **`sourceMap`** | `.js` ဖိုင်ဘေးတွင် `.js.map` ထုတ်ပေးသည့် option။ Stack trace ကို မူရင်း `.ts` လိုင်းသို့ ပြန်ချိတ်နိုင်သည်။ | 07.5 — sourceMap demo |
| **`--enable-source-maps`** | Node.js ၏ flag။ Map ဖိုင်ကို ဖတ်ပြီး stack trace တွင် `.ts` လိုင်းနံပါတ် ပြစေသည်။ | 07.5 — node run command |
| **`extends`** | Child config က base config ကို ဆက်ခံခြင်း။ `compilerOptions` သည် key တစ်ခုချင်း ပေါင်းပြီး top-level field များ အစားထိုးခံရသည်။ | 07.6 — monorepo config |
| **`module: "NodeNext"`** | Node.js ၏ module စည်းမျဉ်းအတိုင်း compile ရန် option။ `moduleResolution: "NodeNext"` နှင့် တွဲသုံးသည်။ | 07.6 — showConfig output |
| **`target`** | ထုတ်ပေးမည့် JavaScript ၏ ဗားရှင်း (ဥပမာ `es2022`)။ Syntax အဆင့်ကို ဆုံးဖြတ်သည်။ | 07.3 — options ဇယား |
| **`tsc --showConfig`** | Config အားလုံး ပေါင်းစည်းပြီးသော ရလဒ်ကို မြင်သာအောင် ထုတ်ပြသည့် command။ `extends` resolution ကို စစ်ရာတွင် သုံးသည်။ | 07.6 — showConfig |
| **Compile loop** | `.ts` ရေး → `tsc` စစ် → `dist/*.js` ထုတ် → node ဖြင့် run ဟူသော အလုပ်လည်ပတ်ပုံ။ | 07.4 — Figure |

## 08 — Module 08 — အခြေခံ type များနှင့် annotation

*Part 2 — TypeScript*

| Term | မြန်မာ ရှင်းလင်းချက် | တွေ့ရသည့်နေရာ |
|---|---|---|
| **Primitive type** | `string`, `number`, `boolean`, `null`, `undefined`, `symbol`, `bigint` ကဲ့သို့သော အခြေခံ type များ။ တန်ဖိုးတစ်ခုတည်းကို ကိုယ်စားပြုသည်။ | 08.2 — primitive ဇယား |
| **Annotation** | `: type` ပုံစံဖြင့် type ကို explicit ကြေညာခြင်း။ Variable, parameter, return နေရာများတွင် သုံးသည်။ | 08.1–08.2 — annotation ဥပမာ |
| **`void`** | Function သည် တန်ဖိုး မပြန်ကြောင်း ဖော်ပြသော return type။ Callback များတွင် အသုံးများသည်။ | 08.3 — void နှင့် never |
| **`never`** | မည်သည့်တန်ဖိုးမျှ မရှိသော type။ Throw လုပ်သော သို့မဟုတ် အဆုံးမရှိ loop function ၏ return type ဖြစ်သည်။ | 08.3 — never ဥပမာ |
| **Array type** | `number[]` သို့မဟုတ် `Array<number>` ပုံစံ။ Element အားလုံး type တူညီရမည်။ | 08.4 — array |
| **Tuple** | အရှည်နှင့် နေရာအလိုက် type ပုံသေ သတ်မှတ်ထားသော array — ဥပမာ `[string, number]`။ | 08.4 — tuple ဇယား |
| **`readonly` array** | `readonly string[]` — element များကို ပြင်၍ မရသော array type။ Push/splice ကဲ့သို့ mutation ကို compile ချိန်တွင် တားသည်။ | 08.4 — readonlyLessons |
| **Object type** | `{ name: string; joined?: string }` ကဲ့သို့ property များ၏ type ကို ဖော်ပြသော shape။ | 08.5 — object shape |
| **Structural typing** | Type compatibility ကို အမည်ဖြင့် မဟုတ်ဘဲ shape ဖြင့် ဆုံးဖြတ်ခြင်း။ Property ကိုက်ညီလျှင် assign လုပ်နိုင်သည်။ | 08.5 — structural typing |
| **Excess property checking** | Object literal ကို တိုက်ရိုက် ပေးသောအခါ type တွင် မပါသော property ကို ဖမ်းခြင်း (TS2353)။ Variable မှတစ်ဆင့် ပေးလျှင် မစစ်ပါ။ | 08.5 — naem typo ဥပမာ |
| **Type assertion** | `value as Record<string, unknown>` ကဲ့သို့ compiler ကို type တစ်ခုအဖြစ် ယုံကြည်စေခြင်း။ Runtime စစ်ဆေးမှု မပါဝင်ပါ။ | lab.ts — exercise_3 cast |

## 09 — Module 09 — Type Inference နှင့် Explicit Annotation

*Part 2 — TypeScript*

| Term | မြန်မာ ရှင်းလင်းချက် | တွေ့ရသည့်နေရာ |
|---|---|---|
| **Type inference** | Initializer, return expression, context တို့မှ compiler က type ကို အလိုအလျောက် ကောက်ယူခြင်း။ Annotation မလိုဘဲ type ရသည်။ | 09.1–09.2 — inference အခြေခံ |
| **Widening** | Literal type ကို ကျယ်ပြန့်သော type အဖြစ် ချဲ့ခြင်း။ `let x = "a"` သည် `string` ဖြစ်သွားသည်။ | 09.2 — const နှင့် let |
| **`const` inference** | `const x = "a"` သည် literal type `"a"` ကို ထိန်းသိမ်းသည်။ Binding ကို ပြင်၍ မရသောကြောင့် ဖြစ်သည်။ | 09.2 — const ဇယား |
| **Return type inference** | Function ၏ return expression မှ return type ကို ကောက်ယူခြင်း။ Explicit ရေးစရာ မလိုသော်လည်း boundary တွင် ရေးသင့်သည်။ | 09.3 — return inference |
| **Contextual typing** | Callback parameter ၏ type ကို ပတ်ဝန်းကျင် (ဥပမာ `.sort`, `.map` ၏ signature) မှ ရခြင်း။ Annotation မရေးဘဲ type မှန်သည်။ | 09.3 — contextual typing |
| **Evolving `any`** | Initializer မရှိသော `let x;` တွင် compiler က နောက်မှ assign သည့်တန်ဖိုးအလိုက် type ပြောင်းလဲပေးခြင်း။ Annotation ရေးခြင်းက ပိုကောင်းသည်။ | 09.4 — let x ဇယား |
| **Empty array annotation** | ဗလာ array တွင် element type မရှိသဖြင့် `const out: string[] = []` ဟု ရေးရသည်။ Annotation မပါလျှင် evolving `any[]` ဖြစ်သည်။ | 09.4 — lab exercise_1 |
| **`as const`** | Expression ကို အကျဉ်းဆုံး literal type ဖြင့် ထိန်းသိမ်းခြင်း။ Array သည် readonly tuple ဖြစ်လာပြီး object property များသည် literal ဖြစ်လာသည်။ | 09.5 — ROUTES |
| **Readonly tuple** | `as const` array ၏ type — ဥပမာ `readonly ["debug", "info", "warn"]`။ အရှည်နှင့် element တန်ဖိုး ပုံသေ ဖြစ်သည်။ | 09.5 — LEVELS |
| **`keyof typeof`** | Object type ၏ key များကို union အဖြစ် ထုတ်ယူခြင်း။ `keyof typeof ROUTES` သည် `"home" \| "course" \| "lab"` ဖြစ်သည်။ | lab.ts — RouteKey |
| **`(typeof ARR)[number]`** | Tuple ၏ element အားလုံးကို union အဖြစ် ဆင်းသက်ခြင်း။ `Level` သည် `"debug" \| "info" \| "warn"` ဖြစ်လာသည်။ | lab.ts — Level |
| **`satisfies`** | Expression ၏ shape ကို target type နှင့် စစ်ဆေးပြီး ရလဒ် type ကို မချဲ့ဘဲ ထိန်းသိမ်းခြင်း။ Annotation ကဲ့သို့ type ကို အစားမထိုးပါ။ | 09.6 — MODES |
| **`as const satisfies`** | နှစ်ခု တွဲသုံးခြင်း — `as const` က literal ကို ထိန်းပြီး `satisfies` က shape ကို စစ်သည်။ | 09.6 — Config ဥပမာ |
| **Explicit annotation** | Type ကို ကိုယ်တိုင် ရေးသားခြင်း။ Exported function signature, parameter, ဗလာ array တို့တွင် ထည့်သင့်သည်။ | 09.4 — annotation နေရာများ |

## 10 — Module 10 — Union နှင့် Literal Type များ

*Part 2 — TypeScript*

| Term | မြန်မာ ရှင်းလင်းချက် | တွေ့ရသည့်နေရာ |
|---|---|---|
| **Union type** | `A \| B` ပုံစံ — တန်ဖိုးသည် member တစ်ခုခု ဖြစ်နိုင်သည်။ Member အားလုံးတွင် ရှိသော operation ကိုသာ ခွင့်ပြုသည်။ | 10.2 — union အခြေခံ |
| **Literal type** | တန်ဖိုးတစ်ခုတည်းကို type အဖြစ် သတ်မှတ်ခြင်း — `"pending"`, `42`, `true`။ | 10.3 — literal union |
| **String literal union** | `"pending" \| "success" \| "error"` ကဲ့သို့ ခွင့်ပြုထားသော စာသားအစု။ စာလုံးပေါင်း လွဲမှုကို compile ချိန်တွင် ဖမ်းသည်။ | 10.3 — Status |
| **Result union** | အောင်မြင်မှုနှင့် အမှား variant နှစ်ခု ပါသော union — `{ ok: true; data: ... } \| { ok: false; error: ... }`။ | 10.4 — LoadResult |
| **Discriminant** | Variant တိုင်းတွင် တန်ဖိုး မတူညီဘဲ ပါဝင်သော literal property (ဥပမာ `ok`)။ ၎င်းကို စစ်ပြီး branch ခွဲသည်။ | 10.4 — result.ok စစ်ဆေးပုံ |
| **Discriminated union** | Discriminant ပါသော object union။ Module 13 တွင် အပြည့်အဝ လေ့လာမည်။ | 10.4 — result union အခြေခံ |
| **Exhaustiveness** | Union ၏ member အားလုံးကို ကိုင်တွယ်ပြီးကြောင်း စစ်ဆေးခြင်း။ `switch` တွင် case အားလုံး ပါဝင်ရမည်။ | 10.5 — never စစ်ဆေးပုံ |
| **`assertNever`** | `never` type လက်ခံသော helper။ Member အသစ် ကျန်နေလျှင် compile error ဖြစ်စေပြီး runtime တွင်လည်း throw လုပ်သည်။ | lab.ts — exercise_5 |
| **Union array** | `Array<string \| number>` — element တစ်ခုချင်းသည် union ဖြစ်သည်။ `typeof` ဖြင့် ခွဲ၍ ကိုင်တွယ်ရသည်။ | 10.6 — exercise_6 |
| **`typeof` guard** | Primitive union ကို ခွဲရန် `typeof value === "string"` စစ်ဆေးမှု။ Branch အတွင်း type ကျဉ်းသွားသည်။ | 10.2 — Figure 1 |
| **`as const` union derivation** | `as const` array မှ `(typeof ARR)[number]` ဖြင့် literal union ဆင်းသက်ခြင်း။ | 10.3 — ROLES ဥပမာ |
| **`enum` ရှောင်ခြင်း** | Union သည် runtime object မဖန်တီးသဖြင့် bundle ပိုသေးပြီး JSON စာသားနှင့် တိုက်ရိုက် ကိုက်ညီသည်။ | 10.8 — မေးခွန်း ၅ အဖြေ |
| **Default branch** | `switch` ၏ နောက်ဆုံး လမ်းကြောင်း။ Exhaustive ဖြစ်လျှင် မလိုအပ်ဘဲ `assertNever` ဖြင့် အကာအကွယ် ယူနိုင်သည်။ | 10.5 — default + never |

## 11 — Module 11 — Function နှင့် Parameter များကို Type ပေးခြင်း

*Part 2 — TypeScript*

| Term | မြန်မာ ရှင်းလင်းချက် | တွေ့ရသည့်နေရာ |
|---|---|---|
| **function signature** | Parameter များ၏ type နှင့် return type ကို ကြေငြာထားသော စာချုပ်။ Function body ကို မဖတ်ဘဲ ခေါ်ဆိုသူအား မည်သည့် input လက်ခံပြီး မည်သည့် output ပြန်မည်ကို အာမခံသည်။ | explanation.md အပိုဒ် ၂၊ lab.ts |
| **parameter type annotation** | Parameter အမည်နောက်တွင် `: type` ဖြင့် ရေးသော ကြေညာချက်။ Body အတွင်း ထို parameter ၏ အသုံးပြုခွင့်ကို သတ်မှတ်ပေးသည်။ | explanation.md အပိုဒ် ၂၊ exercise_1 |
| **return type annotation** | Parameter စာရင်းအပြီးတွင် `: type` ဖြင့် ရေးသော ကြေညာချက်။ Body ၏ ပြန်တန်ဖိုးများနှင့် မကိုက်ညီလျှင် compile error ဖြစ်သည်။ | explanation.md အပိုဒ် ၂၊ exercise_3 |
| **optional parameter (`?`)** | `name?: string` ကဲ့သို့ ပေးလျှင် `string | undefined` ဖြစ်သည်။ Argument မထည့်ဘဲ ခေါ်နိုင်ပြီး body အတွင်း `undefined` ဖြစ်နိုင်ခြေကို ထည့်တွက်ရမည်။ | explanation.md အပိုဒ် ၃၊ exercise_4 |
| **default parameter** | `role: string = "guest"` — argument မပါလျှင် သို့မဟုတ် `undefined` ပေးလျှင် default တန်ဖိုးကို သုံးသည်။ Optional နှင့် မတူဘဲ body အတွင်း `undefined` မဖြစ်တော့ပါ။ | explanation.md အပိုဒ် ၃၊ exercise_1 |
| **rest parameter (`...args`)** | ပိုနေသော argument များကို typed array အဖြစ် စုပေးသည့် parameter။ နောက်ဆုံး parameter ဖြစ်ရမည်။ | explanation.md အပိုဒ် ၃၊ exercise_2 |
| **callback** | အခြား function တစ်ခုထံ parameter အဖြစ် ပေးအပ်သော function။ Function type expression ဖြင့် ၎င်း၏ signature ကို သတ်မှတ်သည်။ | explanation.md အပိုဒ် ၅၊ exercise_5 |
| **function type expression** | `(a: number, b: number) => number` ကဲ့သို့ function ၏ shape ကို type အဖြစ် ရေးခြင်း။ Type alias သို့မဟုတ် inline နှစ်မျိုးလုံး သုံးနိုင်သည်။ | explanation.md အပိုဒ် ၅၊ module 14 |
| **overload signature** | Implementation တစ်ခုတည်းအတွက် input အလိုက် ကွဲပြားသော ခေါ်ဆိုနိုင်မှု ပုံစံများကို ကြေငြာခြင်း။ ခေါ်ဆိုသူသည် overload များကိုသာ မြင်ရသည်။ | explanation.md အပိုဒ် ၆၊ exercise_6 |
| **implementation signature** | Overload အားလုံးနှင့် ကိုက်ညီအောင် ရေးရသော ကိုယ်ထည် signature။ ပြင်ပမှ တိုက်ရိုက် ခေါ်၍ မရပါ။ | explanation.md အပိုဒ် ၆ |
| **higher-order function** | Function ကို parameter အဖြစ် လက်ခံသော သို့မဟုတ် function ပြန်သော function။ `map`, `filter` တို့သည် ဥပမာများ ဖြစ်သည်။ | explanation.md အပိုဒ် ၇ |
| **contextual typing** | Callback ၏ parameter type များကို လက်ခံမည့် function ၏ signature မှ အလိုအလျောက် သိရှိခြင်း။ Callback ရေးရာတွင် annotation ထပ်ရေးစရာ မလိုပါ။ | explanation.md အပိုဒ် ၅၊ ၇ |

## 12 — Module 12 — Type Narrowing နှင့် Type Guard များ

*Part 2 — TypeScript*

| Term | မြန်မာ ရှင်းလင်းချက် | တွေ့ရသည့်နေရာ |
|---|---|---|
| **narrowing** | Union type တစ်ခုကို စစ်ဆေးမှုတစ်ခု၏ branch အတွင်း ပိုကျဉ်းသော type အဖြစ် ပြောင်းလဲ သတ်မှတ်ခြင်း။ Type checker ၏ control-flow analysis က လုပ်ဆောင်သည်။ | explanation.md အပိုဒ် ၂၊ lab.ts |
| **type guard** | Narrowing ဖြစ်ပေါ်စေသော စစ်ဆေးမှု expression။ `typeof`, `in`, `instanceof`, truthiness နှင့် custom predicate များ ပါဝင်သည်။ | explanation.md အပိုဒ် ၃–၇ |
| **`typeof` narrowing** | Primitive တန်ဖိုးများကို `"string"`, `"number"`, `"boolean"` စသည်ဖြင့် ခွဲခြားခြင်း။ `typeof null` သည် `"object"` ဖြစ်သဖြင့် null ကို သီးခြား စစ်ရမည်။ | explanation.md အပိုဒ် ၃၊ exercise_1 |
| **truthiness narrowing** | `if (value)` ဖြင့် falsy တန်ဖိုးများ (`""`, `0`, `false`, `null`, `undefined`, `NaN`) ကို ဖယ်ခြင်း။ တန်ဖိုးရှိသော `0` နှင့် `""` ကိုပါ ဖယ်မိနိုင်၍ သတိထားရမည်။ | explanation.md အပိုဒ် ၄၊ exercise_2 |
| **`in` operator** | `"radius" in shape` — object တစ်ခုတွင် property ရှိမရှိ စစ်ပြီး object union ကို ခွဲခြားခြင်း။ Discriminant မရှိသော union များအတွက် အသုံးဝင်သည်။ | explanation.md အပိုဒ် ၅၊ exercise_3 |
| **`instanceof`** | Class instance ဟုတ်မဟုတ် prototype chain ဖြင့် စစ်ခြင်း။ `Error` နှင့် custom error class များကို ခွဲရာတွင် သုံးသည်။ | explanation.md အပိုဒ် ၆၊ exercise_5 |
| **type predicate (`value is T`)** | Custom function ၏ return type အဖြစ် ရေးသော ကြေညာချက်။ Function မှ true ပြန်လျှင် ခေါ်ဆိုသူဘက်တွင် argument ကို `T` အဖြစ် narrow လုပ်ပေးသည်။ | explanation.md အပိုဒ် ၇၊ exercise_4 |
| **discriminant** | Variant တိုင်းတွင် တူညီသော အမည်ဖြင့် ပါပြီး တန်ဖိုးမှာ literal ဖြစ်သည့် field။ ၎င်းကို စစ်ခြင်းဖြင့် variant တစ်ခုလုံး narrow ဖြစ်သည်။ | explanation.md အပိုဒ် ၂၊ module 13 |
| **control-flow analysis** | Assignment၊ return၊ throw နှင့် branch များအလိုက် variable ၏ type ကို လိုက်လံ တွက်ချက်သော type checker ၏ လုပ်ငန်းစဉ်။ | explanation.md အပိုဒ် ၈၊ exercise_6 |
| **exhaustiveness check** | Union ၏ variant အားလုံး ကိုင်တွယ်ပြီးကြောင်း `never` ဖြင့် သေချာစေခြင်း။ Variant အသစ် ထပ်ထည့်လျှင် compile error ဖြင့် သတိပေးသည်။ | explanation.md အပိုဒ် ၉၊ module 13 |
| **early return guard** | Function အစတွင် မမှန်သော input ကို စစ်ပြီး ချက်ချင်း ပြန်ထွက်ခြင်း။ ကျန် body သည် narrow ဖြစ်ပြီးသား type ဖြင့် ဆက်ရေးနိုင်သည်။ | explanation.md အပိုဒ် ၈၊ lab.ts |

## 13 — Module 13 — Discriminated Unions

*Part 2 — TypeScript*

| Term | မြန်မာ ရှင်းလင်းချက် | တွေ့ရသည့်နေရာ |
|---|---|---|
| **discriminated union** | Variant တိုင်းတွင် တူညီသော အမည်ရှိ literal field တစ်ခုပါသည့် union type။ ထို field ကို စစ်ခြင်းဖြင့် variant တစ်ခုလုံး ခွဲခြားနိုင်သည်။ | explanation.md အပိုဒ် ၂၊ lab.ts |
| **discriminant (tag)** | Variant ခွဲခြားပေးသော literal field — `status`, `type`, `kind`, `ok` ကဲ့သို့။ တန်ဖိုးသည် string သို့မဟုတ် boolean literal ဖြစ်ရမည်။ | explanation.md အပိုဒ် ၂၊ exercise_1 |
| **variant** | Discriminated union အတွင်းရှိ object shape တစ်ခု။ Discriminant တန်ဖိုး တစ်ခုနှင့် တစ်ခုတည်း သက်ဆိုင်သည်။ | explanation.md အပိုဒ် ၂၊ AsyncState |
| **invalid state** | Optional field များဖြင့် ရေးသောအခါ ဖြစ်နိုင်ခြေ မရှိသင့်သော ပေါင်းစပ်မှုများ (ဥပမာ — loading ဖြစ်လျက် data ပါခြင်း)။ Discriminated union က ဖယ်ရှားပေးသည်။ | explanation.md အပိုဒ် ၁ |
| **Result type** | `{ ok: true; data: T } | { ok: false; error: string }` — အောင်မြင်ခြင်းနှင့် မအောင်မြင်ခြင်းကို throw မလုပ်ဘဲ type ဖြင့် ဖော်ပြသော pattern။ | explanation.md အပိုဒ် ၄၊ exercise_5 |
| **reducer** | State နှင့် action ကို လက်ခံပြီး state အသစ် ပြန်သော function။ Action union ၏ discriminant ကို switch ဖြင့် ခွဲကာ ကိုင်တွယ်သည်။ | explanation.md အပိုဒ် ၄၊ exercise_2 |
| **handler dispatch** | Discriminant တန်ဖိုးအလိုက် သက်ဆိုင်ရာ handler သို့ ပို့ဆောင်ခြင်း။ Switch သို့မဟုတ် `Record` ဇယားဖြင့် ရေးနိုင်သည်။ | explanation.md အပိုဒ် ၄၊ exercise_3 |
| **literal type** | `"success"`, `true` ကဲ့သို့ တန်ဖိုး တစ်ခုတည်းသာ လက်ခံသော type။ Discriminant ၏ အခြေခံ ဖြစ်သည်။ | explanation.md အပိုဒ် ၂၊ module 10 |
| **loose object** | Discriminant မရှိဘဲ optional field များသာ ပါသော ပုံစံဟောင်း object။ တိကျသော variant သို့ ပြောင်းလဲ စစ်ဆေးရသည်။ | explanation.md အပိုဒ် ၅၊ exercise_6 |
| **JSON-RPC message** | `method` ပါသော request၊ `result` သို့မဟုတ် `error` ပါသော response၊ `id` မပါသော notification ဟူ၍ variant ခွဲထားသော protocol message။ Discriminated union ၏ လက်တွေ့ ဥပမာ ဖြစ်သည်။ | AI Connection အပိုဒ်၊ MCP SDK |

## 14 — Module 14 — Interfaces and Type Aliases

*Part 2 — TypeScript*

| Term | မြန်မာ ရှင်းလင်းချက် | တွေ့ရသည့်နေရာ |
|---|---|---|
| **interface** | Object ၏ shape ကို အမည်ပေးသော ကြေညာချက်။ Field များ၊ method များနှင့် extends ဆက်နွယ်မှုကို ဖော်ပြနိုင်ပြီး declaration merging ရှိသည်။ | explanation.md အပိုဒ် ၂၊ Product |
| **type alias** | `type Name = ...` ဖြင့် မည်သည့် type expression ကိုမဆို အမည်ပေးခြင်း။ Union, intersection, function type, tuple များ ဖော်ပြနိုင်သည်။ | explanation.md အပိုဒ် ၃၊ ProductWithTimestamps |
| **extends (interface)** | Interface တစ်ခုက အခြား interface များ၏ field များကို ဆက်ခံခြင်း။ `interface A extends B, C` — များစွာ ဆက်ခံနိုင်သည်။ | explanation.md အပိုဒ် ၂၊ AuditedProduct |
| **intersection (`&`)** | Type နှစ်ခု၏ field အားလုံး ပေါင်းစပ်ထားသော type။ `Product & Timestamps` သည် field နှစ်ခုလုံး၏ shape ကို တောင်းဆိုသည်။ | explanation.md အပိုဒ် ၃၊ exercise_2 |
| **declaration merging** | Interface အမည်တူ ကြေညာချက်များကို compiler က အလိုအလျောက် ပေါင်းစည်းခြင်း။ Type alias တွင် ဤလုပ်ဆောင်ချက် မရှိပါ။ | explanation.md အပိုဒ် ၄ |
| **`implements`** | Class တစ်ခုက interface ၏ shape ကို ဖြည့်စွမ်းမည်ဟု အာမခံခြင်း။ Method သို့မဟုတ် field ကျန်လျှင် compile error ဖြစ်သည်။ | explanation.md အပိုဒ် ၆၊ exercise_6 |
| **`Record<K, V>`** | Key အမျိုးအစား `K`၊ တန်ဖိုး အမျိုးအစား `V` ရှိသော object type။ Literal union key ဆိုလျှင် key အားလုံး ဖုံးလွှမ်းကြောင်း compile-time တွင် စစ်သည်။ | explanation.md အပိုဒ် ၅၊ exercise_5 |
| **index signature** | `[key: string]: number` — မည်သည့် string key မဆို လက်ခံသော object shape။ မရှိသော key ဖတ်လျှင် runtime တွင် `undefined` ရနိုင်၍ `in` ဖြင့် စစ်သင့်သည်။ | explanation.md အပိုဒ် ၅၊ exercise_3 |
| **function type alias** | `type Comparator = (a: number, b: number) => number` — function signature ကို အမည်ပေးခြင်း။ Parameter အဖြစ် လက်ခံရာတွင် သုံးသည်။ | explanation.md အပိုဒ် ၃၊ exercise_4 |
| **mapped type** | ရှိပြီးသား type ၏ key များကို လှည့်ပတ်ပြီး type အသစ် တည်ဆောက်ခြင်း။ `Partial<T>`, `Readonly<T>` တို့သည် built-in ဥပမာများ ဖြစ်သည်။ | explanation.md အပိုဒ် ၃ |
| **structural typing** | Type ကိုက်ညီမှုသည် အမည်ပေါ်တွင် မမူတည်ဘဲ shape ပေါ်တွင် မူတည်ခြင်း။ Field များ ကိုက်ညီလျှင် interface အမည် မတူသော်လည်း assign လုပ်နိုင်သည်။ | explanation.md အပိုဒ် ၂၊ ၆ |
| **excess property check** | Object literal ကို type သို့ assign လုပ်ရာတွင် ထို type မရှိသော field ပါလျှင် error ပေးခြင်း။ Variable မှတစ်ဆင့် ပေးလျှင် ဤစစ်ဆေးမှု မရှိပါ။ | explanation.md အပိုဒ် ၇၊ module 13 |

## 15 — Module 15 — Generics Fundamentals

*Part 2 — TypeScript*

| Term | မြန်မာ ရှင်းလင်းချက် | တွေ့ရသည့်နေရာ |
|---|---|---|
| **generic** | Type parameter ဖြင့် input နှင့် output ၏ type ဆက်နွယ်မှုကို ထိန်းသိမ်းသော function သို့မဟုတ် interface။ Type အလိုက် ထပ်ရေးစရာ မလိုတော့ပါ။ | explanation.md အပိုဒ် ၂၊ exercise_1 |
| **type parameter (`T`)** | Generic ၏ placeholder type။ ခေါ်ဆိုသည့်အခါ argument မှ infer လုပ်သည် သို့မဟုတ် `<string>` ကဲ့သို့ ကိုယ်တိုင် ပေးသည်။ | explanation.md အပိုဒ် ၂၊ lab.ts |
| **type argument** | Generic ကို ခေါ်ရာတွင် `<...>` အတွင်း ပေးသော တိကျသည့် type။ Array ဗလာကဲ့သို့ infer မလုပ်နိုင်သော အခြေအနေတွင် လိုအပ်သည်။ | explanation.md အပိုဒ် ၂၊ exercise_1 |
| **type inference** | Argument ၏ type မှ type parameter ကို compiler က အလိုအလျောက် ဆုံးဖြတ်ခြင်း။ ပုံမှန်အားဖြင့် type argument ကိုယ်တိုင် ပေးစရာ မလိုပါ။ | explanation.md အပိုဒ် ၂၊ exercise_2 |
| **generic interface** | `interface ApiResponse<T> { data: T }` — envelope သည် တူညီပြီး payload type သည် ကွဲပြားနိုင်သော interface။ | explanation.md အပိုဒ် ၃၊ ApiResponse |
| **default type parameter** | `interface Box<T = string>` — type argument မပေးလျှင် default ကို သုံးသည်။ `Box` သည် `Box<string>` ဖြစ်သည်။ | explanation.md အပိုဒ် ၃၊ exercise_6 |
| **constraint (`T extends ...`)** | Type parameter လက်ခံနိုင်သော type ကို ကန့်သတ်ခြင်း။ `T extends { length: number }` ဆိုလျှင် body အတွင်း `length` ကို ဖတ်နိုင်သည်။ | explanation.md အပိုဒ် ၄၊ exercise_5 |
| **`keyof T`** | Type `T` ၏ key အမည်များကို union အဖြစ် ထုတ်ပေးသော operator။ `keyof Product` သည် `"id" | "name" | "price"` ဖြစ်သည်။ | explanation.md အပိုဒ် ၄၊ exercise_4 |
| **indexed access (`T[K]`)** | `T` type ၏ `K` key သက်ဆိုင်ရာ value type ကို ထုတ်ယူခြင်း။ `"price"` အတွက် `number` ရသည်။ | explanation.md အပိုဒ် ၄၊ exercise_4 |
| **multiple type parameters** | `pair<A, B>(first: A, second: B): [A, B]` — type parameter တစ်ခုထက်ပို သုံးခြင်း။ တစ်ခုချင်းစီ သီးခြား infer ဖြစ်သည်။ | explanation.md အပိုဒ် ၅၊ exercise_2 |
| **`z.infer<typeof schema>`** | Zod schema မှ TypeScript type ကို အလိုအလျောက် ထုတ်ယူခြင်း။ Validation schema နှင့် static type ကို တစ်သားတည်း ဖြစ်စေသည်။ | AI Connection အပိုဒ်၊ MCP SDK |
| **type erasure** | Generic အပါအဝင် type အားလုံးသည် compile ပြီးလျှင် ဖယ်ရှားခံရပြီး runtime တွင် မကျန်ခြင်း။ `T` ကို runtime တွင် တိုက်ရိုက် ဖတ်၍ မရပါ။ | explanation.md အပိုဒ် ၆ |

## 16 — Module 16 — tsconfig နှင့် Compiler Options

*Part 2 — TypeScript*

| Term | မြန်မာ ရှင်းလင်းချက် | တွေ့ရသည့်နေရာ |
|---|---|---|
| **tsconfig.json** | TypeScript compiler ၏ သတ်မှတ်ချက် ဖိုင်။ ဖိုင် ရွေးချယ်ခြင်း နှင့် compiler option ဟူ၍ အလွှာ နှစ်ခု ပါဝင်သည်။ | 16.၂ — နှစ်အလွှာ |
| **compilerOptions** | `target`, `module`, `strict` ကဲ့သို့ compiler ၏ အပြုအမူကို ထိန်းချုပ်သည့် option များ စုစည်းရာ object။ | 16.၂ — option ဇယား |
| **extends** | အခြား config ဖိုင်မှ သတ်မှတ်ချက်များကို ဆက်ခံခြင်း။ `compilerOptions` ကို shallow merge လုပ်ပြီး child ၏ တန်ဖိုးက နောက်ဆုံး အနိုင်ရသည်။ | 16.၄ — extends chain |
| **include** | compile လုပ်မည့် ဖိုင်များကို glob pattern ဖြင့် ရွေးချယ်ခြင်း။ မသတ်မှတ်လျှင် `**/*` ဖြစ်သည်။ | 16.၃ — ဖိုင် ရွေးချယ်ခြင်း |
| **exclude** | `include` က ရွေးထားသည့် ဖိုင်များထဲမှ ဖယ်ထုတ်မည့် pattern များ။ မသတ်မှတ်လျှင် `node_modules` စသည့် default သုံးခု ပါဝင်သည်။ | 16.၃ — default exclude |
| **files** | ဖိုင် တစ်ခုချင်း အတိအကျ စာရင်း။ `exclude` နှင့် တိုက်ဆိုင်သော်လည်း `files` က အနိုင်ရသည်။ | 16.၃ — files wins |
| **target** | ထုတ်ပေးမည့် JavaScript ၏ syntax အဆင့်။ ဥပမာ — ES2022။ ES5 ကဲ့သို့ ဟောင်းသော target များကို ဖယ်ရှားပြီး ဖြစ်သည်။ | 16.၅ — target |
| **module** | ထုတ်ပေးမည့် module system — `CommonJS`, `NodeNext`, `preserve` စသည်။ | 16.၅ — module |
| **moduleResolution** | import specifier မှ ဖိုင်ကို ရှာဖွေသည့် နည်းဗျူဟာ။ `NodeNext` module သည် `NodeNext` resolution ကိုသာ လက်ခံသည်။ | 16.၅ — resolution pairing |
| **NodeNext** | Node.js ၏ ESM/CJS စည်းမျဉ်းအတိုင်း compile နှင့် resolve လုပ်သည့် mode။ MCP server project အတွက် သင့်တော်သည်။ | 16.၅ — NodeNext |
| **paths** | import alias ကို ဖိုင် path သို့ ချိတ်ဆက်သည့် mapping။ target သည် relative path ဖြစ်ရမည်။ | 16.၆ — paths alias |
| **baseUrl** | non-relative import များ၏ အခြေခံ folder။ ယခု TypeScript version တွင် ဖယ်ရှားခံရပြီး `paths` ကိုသာ သုံးရမည်။ | 16.၆ — baseUrl removed |
| **noEmit** | JavaScript output မထုတ်ဘဲ type စစ်ဆေးခြင်းသာ လုပ်ခြင်း။ `tsc --noEmit` CI gate ၏ အခြေခံ ဖြစ်သည်။ | 16.၇ — application config |
| **declaration** | `.d.ts` type declaration ဖိုင် ထုတ်ပေးခြင်း။ library project များအတွက် လိုအပ်သည်။ | 16.၇ — library config |
| **skipLibCheck** | dependency များ၏ `.d.ts` ဖိုင်များကို စစ်ဆေးမှု ကျော်ခြင်း။ compile အမြန်စေသော်လည်း library type error ကို ဖုံးကွယ်နိုင်သည်။ | 16.၂ — option ဇယား |
| **tsc --showConfig** | extends merge ပြီးနောက် အမှန်တကယ် အသုံးပြုမည့် config ကို ထုတ်ပြသည့် command။ CI နှင့် editor ကွာခြားမှုကို ရှာရာတွင် သုံးသည်။ | 16.၈ — သတိပြုရန် |

## 17 — Module 17 — Strict Mode နှင့် Tooling

*Part 2 — TypeScript*

| Term | မြန်မာ ရှင်းလင်းချက် | တွေ့ရသည့်နေရာ |
|---|---|---|
| **strict** | strict family flag အားလုံးကို တစ်ပြိုင်နက် ဖွင့်သည့် master switch။ flag တစ်ခုချင်း explicit ရေးလျှင် ထိုတန်ဖိုးက အနိုင်ရသည်။ | 17.2 — strict family |
| **strictNullChecks** | `null` နှင့် `undefined` ကို type ထဲ ထည့်သွင်း စစ်ဆေးခြင်း။ မစစ်မီ nullable value ကို ဖတ်လျှင် compile error တက်သည်။ | 17.2 — nullable error |
| **noImplicitAny** | type မရေးထားသော parameter သို့မဟုတ် variable ကို `any` အဖြစ် အလိုအလျောက် မသတ်မှတ်စေခြင်း။ | 17.2 — flag ဇယား |
| **noImplicitThis** | `this` ၏ type ကို မသိရလျှင် error ပေးခြင်း။ class နှင့် callback များတွင် အရေးပါသည်။ | 17.2 — flag ဇယား |
| **strictFunctionTypes** | function parameter များ၏ contravariance ကို တင်းကျပ်စွာ စစ်ခြင်း။ callback type မှားယွင်းမှုကို ဖမ်းသည်။ | 17.2 — flag ဇယား |
| **strictPropertyInitialization** | class property တစ်ခုစီကို constructor အတွင်း သို့မဟုတ် ကြေညာချိန်တွင် တန်ဖိုး သတ်မှတ်စေခြင်း။ | 17.2 — flag ဇယား |
| **useUnknownInCatchVariables** | `catch (error)` ၏ type ကို `any` မဟုတ်ဘဲ `unknown` ဖြစ်စေခြင်း။ narrow လုပ်ပြီးမှ ဖတ်ရမည်။ | 17.5 — unknown error |
| **alwaysStrict** | ထုတ်ပေးသော JavaScript ဖိုင်တိုင်းတွင် `"use strict"` ထည့်ခြင်း။ | 17.2 — flag ဇယား |
| **strictBindCallApply** | `bind`, `call`, `apply` တို့၏ argument များကို function signature နှင့် ကိုက်ညီအောင် စစ်ခြင်း။ | 17.2 — flag ဇယား |
| **strictBuiltinIteratorReturn** | iterator ၏ `return()` method ပြန်တန်ဖိုးကို `undefined` နှင့် တွဲစစ်ခြင်း။ | 17.2 — flag ဇယား |
| **Optional chaining (?.)** | object သည် null/undefined ဖြစ်လျှင် ဆက်မဖတ်ဘဲ `undefined` ပြန်သည့် operator။ | 17.4 — `name?.trim()` |
| **unknown** | မည်သည့် value မဆို ဖြစ်နိုင်သော type။ narrowing မလုပ်မီ မည်သည့် operation မျှ မလုပ်ရပါ။ | 17.5 — catch variable |
| **@ts-expect-error** | နောက်လိုင်းတွင် error ရှိမည်ဟု မျှော်လင့်ကြောင်း ကြေညာခြင်း။ error ပျောက်လျှင် TS2578 ထွက်သဖြင့် ဖိနှိပ်ချက်ကို စစ်ဆေးနိုင်သည်။ | 17.6 — suppression |
| **@ts-ignore** | error ကို အခြေအနေ မခွဲဘဲ ဖုံးကွယ်ခြင်း။ error ပျောက်သွားလျှင် သတိမပေးသဖြင့် ရှောင်ရမည်။ | 17.6 — ignore vs expect |
| **ESLint** | code quality နှင့် bug pattern များကို စစ်သည့် linter။ `tsc` မဖမ်းသော floating promise ကဲ့သို့ ပြဿနာကို ဖမ်းသည်။ | 17.7 — tooling |
| **typescript-eslint** | ESLint ကို TypeScript AST ဖြင့် အလုပ်လုပ်စေသည့် plugin/parser စုံ။ type-aware rules များ ပါဝင်သည်။ | 17.7 — tooling |
| **tsc --noEmit** | output မထုတ်ဘဲ type စစ်ဆေးခြင်းသာ လုပ်သည့် command။ CI merge gate ၏ အဓိက အဆင့် ဖြစ်သည်။ | 17.8 — CI gate |
| **CI gate** | pull request တိုင်းတွင် typecheck နှင့် lint အောင်မှ merge ခွင့်ပြုသည့် အလိုအလျောက် စစ်ဆေးမှု အတားအဆီး။ | 17.8 — pipeline |

## 18 — Module 18 — Async နှင့် Promise ကို Type ပေးခြင်း

*Part 2 — TypeScript*

| Term | မြန်မာ ရှင်းလင်းချက် | တွေ့ရသည့်နေရာ |
|---|---|---|
| **async function** | အလုပ်ကို အဆင့်လိုက် ဆောင်ရွက်နိုင်သော function။ plain value ပြန်သော်လည်း return type သည် အမြဲ `Promise<T>` ဖြစ်သည်။ | 18.1–18.2 |
| **Promise<T>** | အနာဂတ်တွင် ရလာမည့် `T` တန်ဖိုးကို ကိုယ်စားပြုသော object။ type parameter သည် resolve ဖြစ်မည့် တန်ဖိုး၏ type ဖြစ်သည်။ | 18.2 — type parameter |
| **await** | Promise ပြီးဆုံးသည်အထိ စောင့်ပြီး တန်ဖိုးကို ထုတ်ယူခြင်း။ `Promise<T>` ကို `T` အဖြစ် unwrap လုပ်သည်။ | 18.3 — unwrap |
| **Unwrap** | `await` လုပ်ပြီးနောက် Promise အခွံ ဖယ်ရှားခံရခြင်း။ `Promise<number \| null>` သည် `number \| null` ဖြစ်လာသည်။ | 18.3 — null check after await |
| **Pending / fulfilled / rejected** | Promise ၏ အခြေအနေ သုံးမျိုး — မပြီးသေး၊ အောင်မြင်စွာ ပြီးဆုံး၊ မအောင်မြင်ဘဲ ပြီးဆုံး။ | 18.1 — promise states |
| **Tuple type** | `[string, number]` ကဲ့သို့ အလုံးရေနှင့် နေရာအလိုက် type သတ်မှတ်ထားသော array type။ `Promise.all` က ထို type ကို ထိန်းသိမ်းသည်။ | 18.4 — tuple preservation |
| **Rejection** | Promise မအောင်မြင်ခြင်း။ `throw` လုပ်သော value မည်သည့် type မဆို ဖြစ်နိုင်သည် — Error မဟုတ်လည်း ရသည်။ | 18.5 — non-Error rejection |
| **catch (error: unknown)** | strict mode တွင် catch variable သည် `unknown` ဖြစ်သည်။ `instanceof Error` စစ်ပြီးမှ `.message` ဖတ်ရမည်။ | 18.5 — narrowing |
| **instanceof Error** | value သည် Error (သို့မဟုတ် subclass) ဖြစ်ကြောင်း စစ်သည့် narrowing နည်း။ TypeError လည်း ပါဝင်သည်။ | 18.5 — guard |
| **Floating promise** | `await` မလုပ်ဘဲထားသော Promise။ အလုပ် မပြီးမီ နောက်လိုင်း run သဖြင့် bug ဖြစ်စေသည် — ESLint က ဖမ်းသည်။ | 18.1 — ပြဿနာ |

## 19 — Module 19 — Zod ဖြင့် Runtime Validation

*Part 2 — TypeScript*

| Term | မြန်မာ ရှင်းလင်းချက် | တွေ့ရသည့်နေရာ |
|---|---|---|
| **Zod** | schema ကြေညာပြီး runtime validation လုပ်ပေးသော library။ schema မှ static type ကိုပါ ထုတ်ယူနိုင်သည်။ | 19.2 — schema |
| **Schema** | data ၏ shape၊ type နှင့် ကန့်သတ်ချက်များကို ကြေညာထားသော object — `z.object({...})`။ | 19.2 — UserSchema |
| **z.infer** | schema မှ TypeScript type ကို ထုတ်ယူသည့် helper။ validator နှင့် type တစ်ခုတည်းမှ လာသဖြင့် မကိုက်ညီမှု မဖြစ်နိုင်ပါ။ | 19.2 — single source |
| **parse** | data ကို စစ်ပြီး မအောင်လျှင် throw လုပ်ခြင်း။ အောင်လျှင် typed data ပြန်သည်။ | 19.3 — parse vs safeParse |
| **safeParse** | throw မလုပ်ဘဲ `{ success: true, data }` သို့မဟုတ် `{ success: false, error }` result ပြန်ခြင်း။ API boundary အတွက် သင့်တော်သည်။ | 19.3 — result branch |
| **issues** | validation error တစ်ခုချင်း၏ စာရင်း။ `path` နှင့် `code` ပါဝင်သဖြင့် မည်သည့် field မှားကြောင်း တိကျစွာ ပြနိုင်သည်။ | 19.3 — error.issues |
| **path** | issue ဖြစ်ပွားရာ field ၏ တည်နေရာ — nested object တွင် `["profile", "name"]` ကဲ့သို့ array ဖြစ်သည်။ | 19.3 — issue.path |
| **z.enum** | သတ်မှတ်ထားသော literal တန်ဖိုးများထဲမှ တစ်ခုကိုသာ လက်ခံခြင်း။ အပြင်ဘက် value အားလုံး ငြင်းပယ်သည်။ | 19.4 — role enum |
| **optional** | field မရှိလျှင် လက်ခံခြင်း။ ရှိလာလျှင်မူ သတ်မှတ်ထားသော စည်းမျဉ်းအတိုင်း စစ်သည် — `min(1)` ဆိုလျှင် string အလွတ် မရပါ။ | 19.4 — nested optional |
| **default** | field မရှိသောအခါ အလိုအလျောက် ဖြည့်ပေးသော တန်ဖိုး။ output type တွင် ထို field သည် မဖြစ်မနေ ပါဝင်လာသည်။ | 19.4 — QuerySchema |
| **coerce** | input ကို အရင် type ပြောင်းပြီးမှ စစ်ခြင်း — `z.coerce.number()` သည် `"2"` ကို `2` အဖြစ် ဖတ်သည်။ | 19.4 — query string |
| **trim** | string ၏ အစွန်းရှိ whitespace ကို ဖယ်ရှားခြင်း။ validation မတိုင်မီ သန့်ရှင်းစေသည်။ | 19.4 — q field |
| **strictObject** | schema တွင် မကြေညာထားသော key ပါလာလျှင် ငြင်းပယ်ခြင်း။ သာမန် `z.object` သည် ထို key များကို ဖြတ်ထုတ်ရုံသာ ဖြစ်သည်။ | 19.4 — unrecognized_keys |
| **as cast** | type ကို compiler အား အတင်းပြောခြင်းသာ ဖြစ်ပြီး runtime တွင် ဘာမှ မစစ်ပါ။ ပြင်ပ data အတွက် အန္တရာယ်ရှိသည်။ | 19.1 — ပြဿနာ |
| **Boundary pattern** | နယ်စပ်တွင် တစ်ကြိမ်သာ စစ်ပြီး အတွင်းပိုင်းသို့ typed data ပို့ခြင်း။ function တိုင်း ပြန်စစ်စရာ မလိုတော့ပါ။ | 19.5 — API boundary |

## 20 — Module 20 — JavaScript မှ TypeScript သို့ ရွှေ့ခြင်း

*Part 2 — TypeScript*

| Term | မြန်မာ ရှင်းလင်းချက် | တွေ့ရသည့်နေရာ |
|---|---|---|
| **allowJs** | `.js` ဖိုင်များကို TypeScript project အတွင်း လက်ခံခြင်း။ migration အဆင့် ၁ ၏ အဓိက flag ဖြစ်သည်။ | 20.2 — js + ts အတူနေခြင်း |
| **checkJs** | `.js` ဖိုင်များကိုပါ type စစ်ဆေးခြင်း။ JSDoc comment များကို type အဖြစ် အသုံးပြုသည်။ | 20.2 — checkJs |
| **JSDoc** | comment အတွင်း `@param`, `@returns` ရေးပြီး type ပေးသည့် နည်း။ `.js` ဖိုင်ကို rename မလုပ်မီ အရင် အသုံးပြုနိုင်သည်။ | 20.3 — JSDoc typing |
| **@param / @returns** | JSDoc tag များ — parameter ၏ type နှင့် return type ကို ကြေညာသည်။ | 20.3 — JSDoc tags |
| **Migration stage** | allowJs → checkJs → strict ဟူ၍ တစ်ဆင့်ချင်း တင်းကျပ်လာသော အဆင့်များ။ lab ၏ exercise_6 က အဆင့် ခွဲခြားပြသည်။ | 20.6 — stage classification |
| **Dependency order** | import ခံရသော ဖိုင်ကို အရင် rename လုပ်ခြင်း။ leaf မှ အထက်သို့ တက်သည့် အစဉ် ဖြစ်သည်။ | 20.4 — rename order |
| **Topological sort** | dependency graph ကို အစဉ်တကျ စီခြင်း။ cycle ရှိလျှင် မည်သည့် ဖိုင်မှ မစတင်နိုင်ဘဲ ရပ်တန့်သည်။ | 20.4 — exercise_3 |
| **Ambient declaration** | implementation မပါဘဲ type သာ ကြေညာသော `.d.ts` ဖိုင်။ type မရှိသော package ကို ဖုံးအုပ်ရာတွင် သုံးသည်။ | 20.5 — .d.ts |
| **declare module** | module တစ်ခုလုံး၏ type ကို ambient အဖြစ် ကြေညာခြင်း။ `declare module "legacy-lib"` ပုံစံ ဖြစ်သည်။ | 20.5 — module declaration |
| **@types** | DefinitelyTyped မှ ထုတ်ဝေသော type declaration package များ — ဥပမာ `@types/node`။ | 20.5 — @types install |
| **any** | စစ်ဆေးမှု အားလုံး ပိတ်သော type။ migration အတွင်း ယာယီ လက်ခံနိုင်သော်လည်း debt အဖြစ် မှတ်ထားရမည်။ | 20.6 — any debt |
| **Typed boundary** | unknown data ဝင်လာရာ နေရာတွင် တစ်ကြိမ်တည်း narrow လုပ်ပြီး အတွင်းပိုင်းသို့ typed value ပို့ခြင်း။ | 20.1 — exercise_1 |
| **Type predicate** | `(tag): tag is string` ပုံစံ — filter callback အတွင်း type narrow ဖြစ်စေသော ကြေညာချက်။ | 20.3 — normalize |
| **Legacy data** | type မပါဘဲ ရောက်လာသော ဟောင်း data — `Record<string, unknown>` အဖြစ် ခံယူပြီး စစ်ထုတ်ရသည်။ | 20.1–20.3 |
