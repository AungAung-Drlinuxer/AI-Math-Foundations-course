# Module 03 — Data နှင့် Objects

![Array၊ object၊ prototype နှင့် module](../../images/ch03_data_objects.svg)

*Figure — Data ၏ ပုံသဏ္ဌာန်များ — array ၏ အစဉ်လိုက် တန်ဖိုးများ၊ object ၏ key-value များ၊ prototype ကွင်းဆက်နှင့် ES module ၏ import/export နယ်နိမိတ်များကို တစ်ပုံတည်းတွင် ပြထားသည်။*

## ဇာတ်လမ်းအစ

E-commerce app တစ်ခု၏ order API သည် record ငါးခု ပြန်ပို့သည်။ Developer တစ်ဦးက revenue စုစည်းရန် loop ရေးသည်။ ပထမ run တွင် အဖြေ မှန်သကဲ့သို့ ထင်ရသည်။ သို့သော် record တစ်ခု၏ price သည် `"25"` ဟူသော string ဖြစ်နေပြီး qty သည် `0` ဖြစ်နေသည် — စုစည်းမှုတွင် `"25"` သည် string concatenation ထဲ ရောပါသွားသည်။ ထို့ပြင် record များကို filter လုပ်ရင်း မူရင်း array ကို mutate မိသဖြင့် နောက်တစ်ကြိမ် တွက်ချက်မှုတွင် data ပျောက်သွားသည်။ Bug နှစ်ခုလုံး၏ အရင်းအမြစ်သည် **data structure ၏ စည်းမျဉ်းများကို မသိခြင်း** ဖြစ်သည် — array method တစ်ခုချင်းစီသည် mutating လား၊ non-mutating လား၊ object သည် reference ဖြင့် မျှသုံးခံရသည်ဆိုသော အချက်များ ဖြစ်သည်။

ဤ module သည် ထိုစည်းမျဉ်းများကို တည်ဆောက်ပေးမည် ဖြစ်သည်။ Array သည် အစဉ်လိုက် တန်ဖိုးများကို သိမ်းသည်။ Object သည် key-value အဖြစ် အမည်ရှိ data ကို သိမ်းသည်။ Destructuring၊ spread၊ rest သည် ဤ data များကို ဖြုတ်ထုတ်၊ ဖြန့်၊ စုပေးသည်။ Prototype chain သည် object များ method မျှဝေပုံ ဖြစ်ပြီး class syntax သည် ၎င်း၏ ဖတ်ရလွယ်သော အလွှာ ဖြစ်သည်။ ES module သည် code ကို ဖိုင်များအဖြစ် ခွဲကာ သီးခြား scope နှင့် ရှင်းလင်းသော import/export နယ်နိမိတ် ပေးသည်။ ဤ module ပြီးလျှင် data pipeline project နှင့် ES module library project နှစ်ခုကို ကိုယ်တိုင် run နိုင်မည် ဖြစ်သည်။

သင်ခန်းစာကို အောက်ပါအစဉ်အတိုင်း ဖတ်ရမည် —

1. **Introduction** — data structure ၏ စည်းမျဉ်းများ အဘယ်ကြောင့် လိုအပ်သည်ကို သိရမည် (ဤအပိုင်း)။
2. **Intuitive Explanation** — နေ့စဉ်ဘဝ ဥပမာဖြင့် စာရင်း၊ ကတ်ပြား၊ ပုံစံခွက်ကို နားလည်ရမည်။
3. **Visual Explanation** — plate ပုံနှင့် diagram များဖြင့် pipeline နှင့် prototype lookup ကို မြင်ရမည်။
4. **Conceptual Foundation** — array method၊ object၊ destructuring/spread/rest၊ prototype/class၊ module ကို တိကျစွာ လေ့လာရမည်။
5. **Step-by-Step Examples** — code ဖိုင်များကို အဆင့်ဆင့် run ၍ ရလဒ်ဖတ်ရမည်။
6. **AI Connection** — MCP tool result transformation နှင့် SDK ၏ class/module ဖွဲ့စည်းပုံကို ချိတ်ဆက်ရမည်။
7. **Implementation** — data pipeline နှင့် ES module library project များကို ကိုယ်တိုင် run ရမည်။
8. **Knowledge Check** — မိမိကိုယ်တိုင် ပြန်ဖြေရမည်။

## သမိုင်းနောက်ခံ

**Brendan Eich သည် ၁၉၉၅ ခုနှစ်တွင် Netscape ၌ JavaScript ကို ရက် ၁၀ အတွင်း ရေးသားခဲ့သည်။** Object model ကို Self ဘာသာစကား၏ prototype-based inheritance မှ ယူခဲ့သည် — class နှင့် instance ခွဲခြားသည့် Java ပုံစံ မဟုတ်ဘဲ object များက အခြား object များနှင့် တိုက်ရိုက် ချိတ်ဆက်သည့် ပုံစံ ဖြစ်သည်။ Array သည်လည်း object ၏ အထူးပုံစံ တစ်ခုသာ ဖြစ်ပြီး `length` property နှင့် index key များ ပါဝင်သည်။

**၁၉၉၇ ခုနှစ်တွင် ECMA-262 စံ ပထမဆုံး ထွက်ပေါ်လာခဲ့သည်။** Ecma International သည် ဘာသာစကားကို စံသတ်မှတ်ပေးခဲ့သည်။ Array method အများစု (`push`, `pop`, `slice`, `concat`) သည် ဤခေတ်ကတည်းက ပါဝင်ခဲ့သည်။ `map`, `filter`, `reduce`, `forEach`, `some`, `every` တို့ကို ECMAScript 5 (၂၀၀၉) တွင် ထည့်သွင်းခဲ့သည် — ဤ method များသည် ယနေ့ data transformation ၏ အဓိက ကိရိယာများ ဖြစ်သည်။

**ECMAScript 2015 (ES6) သည် အကြီးမားဆုံး အဆင့်မြှင့်တင်မှု ဖြစ်ခဲ့သည်။** `class` syntax (prototype ၏ syntactic sugar)၊ `Map`/`Set`၊ destructuring၊ spread/rest၊ `for...of`၊ ES module system တို့ကို မိတ်ဆက်ခဲ့သည်။ Object spread (`{...obj}`) သည် ES2018 တွင် ပါလာခဲ့သည်။ `Object.entries`/`Object.values` သည် ES2017၊ `Object.hasOwn` သည် ES2022 ဖြစ်သည်။ ဤ module ၏ code အားလုံးသည် ဤခေတ်သစ် syntax ကို သုံးသည်။

**Node.js ကို Ryan Dahl က ၂၀၀၉ ခုနှစ်တွင် ထုတ်ဝေခဲ့သည်။** Node တွင် ES module support ကို တရားဝင် ထည့်သွင်းခဲ့ပြီး `package.json` ၏ `"type": "module"` ဖြင့် ဖိုင်တိုင်းကို ESM အဖြစ် သတ်မှတ်နိုင်သည်။ `structuredClone` ကို Node v17 တွင် built-in အဖြစ် ထည့်သွင်းခဲ့သည်။ ဤ course ၏ code အားလုံးကို Node v26.10.0 တွင် run စစ်ထားသည်။ MCP TypeScript SDK သည် ESM subpath import (`@modelcontextprotocol/sdk/server/mcp.js`) ကို သုံးသဖြင့် ဤ module ၏ module သဘောတရားသည် တိုက်ရိုက် အသုံးဝင်မည် ဖြစ်သည်။

## အခြေခံသဘောတရား

### Intuitive Explanation — စာရင်း၊ ကတ်ပြားနှင့် ပုံစံခွက်

**Array ကို နံပါတ်တပ် စာရင်းနှင့် နှိုင်းယှဉ်နိုင်သည်။** စာရင်းတွင် အစဉ် ရှိသည် — ပထမ၊ ဒုတိယ၊ တတိယ။ ပစ္စည်း ထပ်ထည့်ခြင်း (`push`)၊ နောက်ဆုံးတစ်ခု ဖြုတ်ခြင်း (`pop`) သည် စာရင်းကိုယ်တိုင်ကို ပြင်သည် (mutating)။ စာရင်း၏ မိတ္တူ ကူးပြီး အပိုင်း ဖြတ်ခြင်း (`slice`) သည် မူရင်းကို မထိပါ (non-mutating)။ စာရင်း တစ်ခုလုံးကို ပုံစံတစ်ခု အတိုင်း ပြောင်းခြင်း (`map`)၊ သတ်မှတ်ချက်နှင့် ကိုက်ညီသည်များသာ ရွေးခြင်း (`filter`)၊ တစ်ခုတည်းသော အဖြေအဖြစ် စုပေါင်းခြင်း (`reduce`) တို့သည် မူရင်း စာရင်းကို မပြင်ဘဲ ရလဒ် အသစ် ပြန်ပေးသည်။

**Object ကို အမည်တပ် ကတ်ပြားနှင့် နှိုင်းယှဉ်နိုင်သည်။** ကတ်ပြားတွင် "အမည်"၊ "ရာထူး" ကဲ့သို့ ကွက်များ ရှိသည် — key ဖြင့် ဖတ်သည်၊ key ဖြင့် ပြင်သည်။ ကတ်ပြား တစ်ခုကို အမည် နှစ်ခုဖြင့် ခေါ်သုံးလျှင် (reference) တစ်ခုမှ ပြင်လိုက်သော အချက်သည် နှစ်ခုလုံးတွင် မြင်ရသည် — ကတ်ပြား တစ်ခုတည်းသာ ရှိသောကြောင့် ဖြစ်သည်။

**Prototype ကို ပုံစံခွက်နှင့် နှိုင်းယှဉ်နိုင်သည်။** ပုံစံခွက် တစ်ခုမှ ထုတ်သမျှ ပစ္စည်းတိုင်းသည် တူညီသော ပုံသဏ္ဌာန် ရှိသည်။ ပစ္စည်း တစ်ခုတွင် ကိုယ်ပိုင် အမှတ်အသား (own property) ရှိနိုင်သည်။ သို့သော် ပုံသဏ္ဌာန် (method) သည် ပုံစံခွက်ပေါ်တွင်သာ ရှိသည် — ပစ္စည်းတိုင်းက မျှသုံးသည်။ ပစ္စည်းတွင် မရှိသော အချက်ကို ရှာလျှင် ပုံစံခွက်ဆီသို့ တက်ရှာသည် — ဤသည်မှာ prototype chain lookup ဖြစ်သည်။ `class` syntax သည် ဤပုံစံခွက် စနစ်ကို ဖတ်ရလွယ်အောင် ရေးထားသော အလွှာသာ ဖြစ်သည်။

**Module ကို သီးခြား အခန်းများနှင့် နှိုင်းယှဉ်နိုင်သည်။** အခန်း တစ်ခုစီ (ဖိုင် တစ်ခုစီ) တွင် ကိုယ်ပိုင် ပစ္စည်း (scope) ရှိသည်။ အပြင်လူ သုံးစေချင်သော ပစ္စည်းကိုသာ တံခါးမှ ထုတ်ပေးသည် (export)။ အခြား အခန်းမှ လိုချင်လျှင် တံခါးမှ တောင်းယူရသည် (import)။ ထုတ်မပေးထားသော ပစ္စည်းသည် အပြင်မှ မမြင်ရပါ။

### Visual Explanation — pipeline နှင့် prototype lookup

အထက်ပါ plate ပုံတွင် array ၏ index-based သိမ်းဆည်းပုံ၊ object ၏ key-value ဖွဲ့စည်းပုံ၊ prototype chain ၏ အလွှာလိုက် ချိတ်ဆက်ပုံနှင့် module ၏ export/import နယ်နိမိတ်ကို ပြထားသည်။ Data pipeline တစ်ခုတွင် raw record များသည် validate → filter → map → reduce အဆင့်များကို ဖြတ်သန်းပြီး summary တစ်ခု ဖြစ်လာပုံကို အောက်ပါ figure များတွင် အသေးစိတ် ကြည့်ရမည်။

**Figure 1 — data pipeline ၏ အဆင့်များ**

```mermaid
flowchart TD
  A["raw records ၅ ခု"] --> B["validate — isValid"]
  B --> C["filter — valid ၂ ခုသာ ကျန်"]
  C --> D["map — record တိုင်းကို line item ပြောင်း"]
  D --> E["reduce — summary တစ်ခု စုပေါင်း"]
  E --> F["revenue 271, average 135.5"]
  B --> G["rejected ids 2,4,5"]
  G --> H["string price, qty 0, price missing"]
```

**ပုံရှင်းလင်းချက် (Figure 1):** Raw record ငါးခုထဲမှ price သည် finite number ဖြစ်ပြီး qty သည် 0 ထက်ကြီးသော record နှစ်ခုသာ filter ကို ဖြတ်ကျော်သည်။ `map` သည် record တိုင်းကို `{id, name, total}` ပုံစံ ပြောင်းသည် — ဤအဆင့်တွင် destructuring ဖြင့် field များ ဖြုတ်ထုတ်သည်။ `reduce` သည် line item များကို summary object တစ်ခုအဖြစ် စုပေါင်းသည်။ အဆင့်တိုင်းသည် မူရင်း array ကို မပြင်ပါ — non-mutating pipeline ဖြစ်သည်။ Rejected record သုံးခု၏ အကြောင်းရင်း (string price၊ qty 0၊ price missing) ကို သီးခြား ဖော်ပြနိုင်သည်။

### Conceptual Foundation — array မှ module အထိ တိကျသော စည်းမျဉ်းများ

**၁. Arrays နှင့် array methods** — Array သည် အစဉ်လိုက် collection ဖြစ်ပြီး dynamic ဖြစ်သည် — runtime တွင် ကြီးထွား၊ ကျုံ့နိုင်သည်။ `length` property သည် အရေအတွက်ကို ပြသည်။ Method များကို အုပ်စု နှစ်ခု ခွဲရမည် —
- **Mutating** — `push` (နောက်ဆုံးတွင် ထည့်)၊ `pop` (နောက်ဆုံး ဖြုတ်)၊ `shift`/`unshift` (ရှေ့တွင် ဖြုတ်/ထည့်)၊ `splice` (အလယ်တွင် ဖြုတ်/ထည့်)၊ `sort`၊ `reverse`။ မူရင်း array ကို ပြင်သည်။
- **Non-mutating** — `slice(start, end)` (အပိုင်း ကူး — end မပါ)၊ `concat` (ဆက်)၊ `map` (တစ်ခုချင်း ပြောင်း)၊ `filter` (ရွေး)၊ `reduce` (စုပေါင်း)၊ `find` (ကိုက်ညီသည့် ပထမတစ်ခု)၊ `some` (တစ်ခုခု ကိုက်ညီလား)၊ `every` (အားလုံး ကိုက်ညီလား)၊ `includes`။ ရလဒ် အသစ် ပြန်ပေးပြီး မူရင်းကို မထိပါ။

Transformation trio — `map` သည် element တိုင်းကို function ဖြင့် ပြောင်းပြီး array အသစ် ပြန်သည်။ `filter` သည် predicate true ဖြစ်သော element များကိုသာ ထားသည်။ `reduce((acc, v) => ..., initial)` သည် accumulator ဖြင့် တစ်ခုတည်းသော တန်ဖိုးအဖြစ် လျှော့ချသည် — initial value ပေးခြင်းက array ဗလာဖြစ်လျှင်ပင် လုံခြုံစေသည်။ Search/test — `find` သည် ပထမ ကိုက်ညီသည့် တန်ဖိုး (မတွေ့လျှင် `undefined`)၊ `some`/`every` သည် boolean ပြန်သည်။

**၂. Objects နှင့် properties** — Object သည် key-value collection ဖြစ်သည်။ Property access နည်း နှစ်မျိုး — dot (`user.name`) နှင့် bracket (`user["role"]`)။ Bracket သည် dynamic key (variable ထဲမှ key) အတွက် မရှိမဖြစ် ဖြစ်သည်။ Property ထည့်ခြင်း (`user.level = 2`)၊ ပြင်ခြင်း (`user.role = "mentor"`)၊ ဖျက်ခြင်း (`delete user.level`)။ မရှိသော key ဖတ်လျှင် `undefined` ရသည် — error မတက်ပါ။ Method သည် property အဖြစ် သိမ်းထားသော function ဖြစ်ပြီး `this` သည် ခေါ်သည့် object ကို ညွှန်းသည်။ `Object.keys`/`Object.values`/`Object.entries` သည် key array၊ value array၊ `[key, value]` pair array ပြန်သည် — string key များအတွက် insertion order ထိန်းသိမ်းသည်။ Computed property name (`{ [field]: 95 }`) သည် key ကို expression မှ ယူသည်။ Object သည် reference ဖြင့် သိမ်းသည် — `const alias = user;` ဆိုလျှင် နာမည် နှစ်ခု၊ object တစ်ခု ဖြစ်သည်။

**၃. Destructuring, spread, rest** — Destructuring သည် array/object မှ တန်ဖိုးများကို variable များထဲ ဖြုတ်ထုတ်သည့် syntax ဖြစ်သည်။ Array destructuring တွင် **နေရာ** အရေးကြီးသည် — `const [first, , third] = arr;` သည် ဒုတိယကို ကျော်သည်။ Object destructuring တွင် **key အမည်** အရေးကြီးသည် — `const { name, role = "guest" } = obj;` တွင် default value ပါနိုင်သည်၊ `{ name: displayName }` ဖြင့် အမည် ပြောင်းနိုင်သည်။ Rest (`...tail`၊ `...rest`) သည် ကျန်သည့် အစိတ်အပိုင်းများကို စုသည် — array တွင် array အသစ်၊ object တွင် object အသစ် ရသည်။ Spread (`[...nums]`၊ `{...base}`) သည် ဖြန့်ချသည် — copy နှင့် merge အတွက် သုံးသည်။ Object merge တွင် နောက်မှ လာသော key က အနိုင်ရသည်။ **Shallow copy သတိပြုရန်** — spread သည် အလွှာ တစ်ခုသာ ကူးသည်။ Nested object/array သည် reference အတိုင်း မျှသုံးခံရသည်။ Deep clone လိုလျှင် `structuredClone` (Node built-in) သုံးရမည်။ Immutable update pattern — `{ ...state, count: state.count + 1 }` သည် မူရင်း state ကို မပြင်ဘဲ အသစ် ဖန်တီးသည်။

**၄. Prototypes နှင့် classes** — Object တိုင်းတွင် internal prototype link ရှိသည်။ Property ဖတ်သောအခါ engine သည် own property တွင် အရင် ရှာပြီး မတွေ့လျှင် prototype သို့ တက်ရှာသည် — chain အဆုံး (`null`) အထိ ဖြစ်သည်။ `Object.create(proto)` သည် proto နှင့် ချိတ်ဆက်ထားသော object အသစ် ဖန်တီးသည်။ `Object.hasOwn(obj, key)` သည် own property ဟုတ်မဟုတ် စစ်သည်။ `Object.getPrototypeOf(obj)` သည် prototype ကို ပြန်သည်။ Constructor function (`function Tool(name) { this.name = name; }` + `Tool.prototype.label = ...`) သည် class မတိုင်မီ ခေတ်က pattern ဖြစ်သည် — `new Tool("hammer")` သည် prototype နှင့် ချိတ်ဆက်ထားသော instance ဖန်တီးသည်။ `class` syntax သည် ဤ mechanism အတိုင်း၏ syntactic sugar ဖြစ်သည် — `constructor`၊ method၊ `extends` (inheritance)၊ `super` (parent constructor ခေါ်ခြင်း — `this` မသုံးမီ ခေါ်ရမည်)။ Method များသည် prototype ပေါ်တွင် ရှိသဖြင့် instance အားလုံး မျှသုံးသည် — memory ချွေတာသည်။ `instanceof` သည် prototype chain ပေါ်တွင် constructor ၏ prototype ရှိမရှိ လျှောက်စစ်သည်။

**၅. ES modules — import နှင့် export** — Module တစ်ခုစီတွင် ကိုယ်ပိုင် scope ရှိသည် — global namespace ညစ်ညမ်းမှု မရှိပါ။ **Named export** — `export function sum(...) {}` — ဖိုင် တစ်ခုတွင် များစွာ ရှိနိုင်သည်။ Import တွင် အမည် တိုက်ရိုက် ကိုက်ညီရမည် — `import { sum, mean } from "./lib/math-utils.js";`။ **Default export** — `export default class Logger {...}` — ဖိုင် တစ်ခုတွင် တစ်ခုသာ။ Import တွင် မိမိ ကြိုက်ရာ အမည် ပေးနိုင်သည် — `import Logger from "./lib/logger.js";`။ **Barrel file** — `index.js` က `export { sum } from "./math-utils.js";` ဖြင့် re-export လုပ်ကာ library ကို entry point တစ်ခုတည်း ဖြစ်စေသည်။ Re-export သည် binding အတိုင်း ဖြစ်သဖြင့် barrel မှ ရသော class သည် direct import နှင့် တူညီသည်။ **Dynamic import** — `await import("./lib/math-utils.js")` သည် Promise ပြန်ပြီး module namespace object ရသည် — လိုအပ်မှ load လုပ်ခြင်း (lazy loading) ဖြစ်သည်။ Module သည် path အလိုက် cache ဖြစ်သည် — ဒုတိယ import သည် namespace object အတိုင်း ပြန်ရသည်။ Node ESM တွင် relative import သည် `.js` extension မပါမဖြစ် လိုသည်။

**Figure 2 — prototype chain lookup**

```mermaid
flowchart TD
  A["rect.area() ခေါ်"] --> B{"rect တွင် area ရှိသလား"}
  B -->|"မရှိ"| C["Rectangle.prototype သို့ တက်"]
  C --> D{"area ရှိသလား"}
  D -->|"ရှိ"| E["တွေ့ပြီ — width * height run"]
  D -->|"မရှိသည့် property ဆိုလျှင်"| F["Shape.prototype သို့ ဆက်တက်"]
  F --> G["Object.prototype သို့ ဆက်တက်"]
  G --> H["null — chain အဆုံး၊ undefined ပြန်"]
```

**ပုံရှင်းလင်းချက် (Figure 2):** `rect` instance တွင် `width`/`height` သာ own property ဖြစ်သည်။ `area` method သည် `Rectangle.prototype` ပေါ်တွင် ရှိသဖြင့် တစ်ဆင့် တက်ရှာပြီး တွေ့သည်။ `describe` သည် `Shape.prototype` ပေါ်တွင် ရှိ၍ နှစ်ဆင့် တက်ရသည်။ မည်သည့်အလွှာတွင်မျှ မရှိလျှင် `Object.prototype` အထိ တက်ပြီး `null` တွင် ရပ်ကာ `undefined` ပြန်သည်။ Method များသည် prototype ပေါ်တွင် တစ်ခုတည်း ရှိသဖြင့် instance ထောင်ချီ ဖန်တီးသော်လည်း memory တွင် method copy တစ်ခုသာ ရှိသည်။

**Figure 3 — ES module ၏ import/export နယ်နိမိတ်**

```mermaid
flowchart LR
  subgraph lib["code/src/lib/"]
    M["math-utils.js — named exports sum, mean, round2, clamp"]
    L["logger.js — default export Logger"]
    I["index.js — barrel re-exports"]
    M --> I
    L --> I
  end
  P["pipeline.js"] -->|"import { sum, mean, round2 }"| M
  D["modules-demo.js"] -->|"import Logger (default)"| L
  D -->|"import { sum, Logger } (barrel)"| I
  D -->|"await import() — dynamic"| M
```

**ပုံရှင်းလင်းချက် (Figure 3):** Library ၏ ဖိုင် သုံးခုသည် export နယ်နိမိတ် ရှင်းလင်းစွာ ရှိသည် — `math-utils.js` သည် named export လေးခု၊ `logger.js` သည် default export တစ်ခု၊ `index.js` သည် နှစ်ခုလုံးကို re-export လုပ်သော barrel ဖြစ်သည်။ Consumer ဖိုင်များသည် လိုအပ်သည့် export ကိုသာ import လုပ်သည် — export မလုပ်ထားသော internal code သည် အပြင်မှ မသုံးနိုင်ပါ။ Dynamic import သည် runtime တွင် လိုအပ်မှ load လုပ်ပြီး module cache ကြောင့် နောက်တစ်ကြိမ် import သည် object အတိုင်း ပြန်ရသည်။ ဤဖွဲ့စည်းပုံသည် MCP TypeScript SDK ၏ subpath export ပုံစံနှင့် တူညီသည်။

### Step-by-Step Examples — ဖိုင်များကို အဆင့်ဆင့် run ခြင်း

ဥပမာ ၅ ခုကို အောက်ပါ အစဉ်အတိုင်း run ရမည်။ Output တိုင်းသည် တကယ် run ရလဒ် ဖြစ်သည်။

**အဆင့် ၁ — array method များ (`arrays-objects.js`)။** Mutating (`push`/`pop`) နှင့် non-mutating (`slice`/`map`/`filter`/`reduce`) ကို ခွဲခြား ပြသည်။ `scores = [72, 88, 95, 61, 88]` ပေါ်တွင် filter(>= 70) သည် `[72, 88, 95, 88]`၊ reduce(sum) သည် `343`၊ average သည် `85.75` ရသည်။ Object ဖက်တွင် keys/values/entries နှင့် computed key ကို ပြသည်။

```bash
cd modules/03_data_and_objects/code && node src/arrays-objects.js
```

နောက်ဆုံးလိုင်းသည် `ARRAYS-OBJECTS-OK` ဖြစ်ရမည်။ `scores unchanged -> [72,88,95,61,88]` လိုင်းက non-mutating သဘောကို သက်သေပြသည်။

**အဆင့် ၂ — destructuring/spread/rest (`destructure-spread.js`)။** Array hole (`[first, , third]`)၊ object default (`role = "guest"`)၊ rename (`{ name: displayName }`)၊ rest (`...tail`, `...rest`)၊ spread merge၊ immutable update၊ shallow share၊ `structuredClone` ကို အစဉ်လိုက် ပြသည်။

```bash
node src/destructure-spread.js
```

`shallow share -> state.items=["x","y"]` နှင့် `structuredClone -> deep.items=["x","z"]` နှစ်လိုင်းသည် shallow/deep ကွာခြားချက်၏ အဓိက သက်သေ ဖြစ်သည်။ နောက်ဆုံးလိုင်း `DESTRUCTURE-OK`။

**အဆင့် ၃ — prototype နှင့် class (`prototypes.js`)။** `Object.create(animalProto)` ဖြင့် chain ချိတ်ဆက်ပုံ၊ constructor function (`Tool.prototype.label`)၊ `class Shape`/`Rectangle extends Shape`၊ `instanceof`၊ method မျှဝေမှု (`rect.area === r2.area`) ကို ပြသည်။

```bash
node src/prototypes.js
```

`own "describe"? -> false` နှင့် `shared area method -> true` နှစ်လိုင်းသည် method သည် instance တွင် မဟုတ်ဘဲ prototype ပေါ်တွင် ရှိကြောင်း သက်သေပြသည်။ နောက်ဆုံးလိုင်း `PROTOTYPES-OK`။

**အဆင့် ၄ — data pipeline project (`pipeline.js`)။** Raw record ငါးခု → validate → filter → map → reduce → summary။ Library ၏ `sum`, `mean`, `round2` ကို import လုပ် သုံးသည်။

```bash
node src/pipeline.js
```

`revenue -> 271`၊ `average order -> 135.5`၊ `rejected ids -> 2,4,5` ရရမည်။ နောက်ဆုံးလိုင်း `PIPELINE-OK`။

**အဆင့် ၅ — ES module library project (`modules-demo.js`)။** Named import၊ default import၊ barrel import၊ dynamic import၊ module cache identity ကို ပြသည်။

```bash
node src/modules-demo.js
```

`barrel Logger === direct Logger -> true` နှင့် `module cache: same namespace object -> true` နှစ်လိုင်းသည် re-export နှင့် cache ၏ binding သဘောကို သက်သေပြသည်။ နောက်ဆုံးလိုင်း `MODULES-OK`။

## နည်းလမ်း နှိုင်းယှဉ်ချက် — mutating vs non-mutating နှင့် export ပုံစံများ

| အချက် | Mutating method | Non-mutating method |
|---|---|---|
| ဥပမာ | `push`, `pop`, `splice`, `sort`, `reverse` | `slice`, `map`, `filter`, `reduce`, `concat` |
| မူရင်း array | ပြင်သည် | မထိပါ — အသစ် ပြန်သည် |
| Return value | များသောအားဖြင့် အရေအတွက်/ဖြုတ်လိုက်သည့် တန်ဖိုး | array အသစ် (သို့) တန်ဖိုး တစ်ခု |
| သုံးသင့်သည့်နေရာ | stack/queue ကဲ့သို့ တမင် ပြင်လိုသည့်အခါ | data pipeline၊ immutable state |
| အန္တရာယ် | မျှသုံးထားသော array ပါ ပြောင်းသွားနိုင်သည် | shallow copy ဖြစ်၍ nested reference မျှနေနိုင်သည် |

| အချက် | Named export | Default export |
|---|---|---|
| ဖိုင် တစ်ခုတွင် အရေအတွက် | များစွာ | တစ်ခုသာ |
| Import syntax | `import { sum } from "./lib/math-utils.js"` | `import Logger from "./lib/logger.js"` |
| Import အမည် | export အမည်နှင့် တူရမည် (as ဖြင့် ပြောင်းနိုင်) | မိမိ ကြိုက်ရာ အမည် |
| Barrel re-export | `export { sum } from ...` | `export { default as Logger } from ...` |
| သင့်တော်သည့်အရာ | utility function စုစည်းမှု | ဖိုင်၏ အဓိက တန်ဖိုး တစ်ခု (class ကဲ့သို့) |

နိဂုံး — Data pipeline တွင် non-mutating method ကို ပုံမှန် သုံးရမည်။ Library တစ်ခုတွင် utility များကို named export၊ အဓိက class ကို default export ဖြင့် ခွဲခြား ထုတ်ပေးခြင်းက ဖတ်ရလွယ်သော API ဖြစ်စေသည်။

## AI နှင့် ဆက်စပ်မှု (AI Connection)

**map/filter/reduce → MCP tool result transformation။** MCP tool call တစ်ခု၏ result သည် JSON array ဖြစ်လာတတ်သည် — ဥပမာ search tool က record များစွာ ပြန်သည်။ Agent ဖက်တွင် ထို result ကို ပြသရန် (သို့) နောက် tool call အတွက် ပြင်ရန် transformation လိုသည် — `filter` ဖြင့် မလိုအပ်သည်များ ဖယ်၊ `map` ဖြင့် ပုံစံ ပြောင်း၊ `reduce` ဖြင့် အနှစ်ချုပ် စုပေါင်း။ ဤ module ၏ `pipeline.js` သည် ထိုလုပ်ငန်းစဉ် အတိုင်း ဖြစ်သည် — raw record → validate → filter → map → reduce → summary။ Tool result ကို မပြင်ဘဲ (non-mutating) ပြောင်းလဲခြင်းက မူရင်း payload ကို ပြန်စစ်ရန် လုံခြုံစေသည်။

**`===` validation → schema နှင့် type check။** Pipeline ၏ `isValid` သည် `typeof record.price === "number"` ဖြင့် string price ကို ပယ်ချသည် — module 02 ၏ strict equality စိတ်ဓာတ် ဖြစ်သည်။ TypeScript MCP SDK တွင် zod schema (`z.number()`) သည် ဤစစ်ဆေးမှုကို library အဆင့်ဖြင့် လုပ်ပေးသည်။ Model ထုတ် JSON တွင် `"25"` ကဲ့သို့ string ရောလာနိုင်သဖြင့် runtime validation မရှိလျှင် pipeline တစ်ခုလုံး ညစ်ညမ်းနိုင်သည်။

**Prototype/class → SDK class hierarchy။** MCP TypeScript SDK သည် class များစွာဖြင့် ဖွဲ့စည်းထားသည် — `McpServer`၊ `Client`၊ transport class များ။ ဤ class များသည် prototype chain ဖြင့် method မျှဝေသည် — instance တိုင်းတွင် method copy မရှိပါ။ `extends` ဖြင့် transport အမျိုးအစားသစ် ထပ်ထည့်နိုင်သည်။ SDK ၏ class ဖွဲ့စည်းပုံကို နားလည်ရန် ဤ module ၏ prototype chain သဘောတရားသည် အခြေခံ ဖြစ်သည်။

**ES module → SDK subpath import။** MCP SDK ကို `import { McpServer } from "@modelcontextprotocol/sdk/server/mcp.js";` ဖြင့် import လုပ်သည် — ဤသည်မှာ package ၏ subpath export ဖြစ်ပြီး ဤ module ၏ `./lib/math-utils.js` import နှင့် သဘောတရား တူညီသည်။ Package ၏ `exports` field က မည်သည့် subpath ကို ခွင့်ပြုသည်ကို သတ်မှတ်သည် — barrel file ၏ entry point သဘော ဖြစ်သည်။ Dynamic `import()` သည် agent တွင် tool implementation ကို လိုအပ်မှ load လုပ်ရာတွင် သုံးနိုင်သည်။

**Destructuring/spread → tool argument shaping။** Tool handler တစ်ခုသည် argument object မှ `{ query, limit = 10 }` ဖြင့် ဖြုတ်ထုတ်ပြီး default ပေးနိုင်သည်။ Result ပြန်ပို့ရာတွင် `{ ...result, source: "cache" }` ဖြင့် field ထပ်ထည့်နိုင်သည် — မူရင်း result ကို မပြင်ဘဲ ဖြစ်သည်။

## လက်တွေ့ဥပမာ

**Project ၁ — data pipeline (`code/src/pipeline.js`)။** Validate → filter → map → reduce အဆင့်များဖြင့် raw record ငါးခုမှ summary ထုတ်သည် —

```javascript
// Step 1 — validate: keep only records with a finite numeric price and qty > 0
function isValid(record) {
  return (
    typeof record.price === "number" &&
    Number.isFinite(record.price) &&
    typeof record.qty === "number" &&
    record.qty > 0
  );
}
const valid = rawRecords.filter(isValid);

// Step 2 — map: transform each record into a line item with a computed total
const lineItems = valid.map(({ id, name, price, qty }) => ({
  id,
  name,
  total: round2(price * qty),
}));

// Step 3 — reduce: aggregate the pipeline into one summary object
const summary = lineItems.reduce(
  (acc, item) => {
    acc.count += 1;
    acc.revenue = round2(acc.revenue + item.total);
    acc.totals.push(item.total);
    return acc;
  },
  { count: 0, revenue: 0, totals: [] },
);
summary.average = round2(mean(summary.totals));
```

Run command နှင့် တကယ် run ရလဒ် —

```bash
cd modules/03_data_and_objects/code && node src/pipeline.js
```

```
raw records      -> 5
valid records    -> 2 (ids 1,3)
rejected ids     -> 2,4,5
line items       -> [{"id":1,"name":"keyboard","total":91},{"id":3,"name":"monitor","total":180}]
revenue          -> 271
average order    -> 135.5
sum check        -> 271
PIPELINE-OK
```

Record 2 (string price `"25"`)၊ record 4 (qty 0)၊ record 5 (price missing) တို့သည် validate တွင် ပယ်ချခံရသည်။ မူရင်း array သည် မပြောင်းလဲပါ — `rawRecords[1].price` သည် `"25"` အတိုင်း ကျန်ကြောင်း assert ဖြင့် စစ်ထားသည်။

**Project ၂ — ES module library (`code/src/lib/` + `modules-demo.js`)။** Named export၊ default export၊ barrel၊ dynamic import အားလုံး ပါဝင်သည် —

```javascript
// Module 03 — ES module library: math utilities (named exports)
export function sum(values) {
  return values.reduce((acc, v) => acc + v, 0);
}

export function mean(values) {
  if (values.length === 0) {
    return null;
  }
  return sum(values) / values.length;
}

export function round2(value) {
  return Math.round(value * 100) / 100;
}

export function clamp(value, min, max) {
  return Math.min(Math.max(value, min), max);
}
```

```javascript
// Module 03 — ES module library: logger (default export)
export default class Logger {
  constructor(prefix) {
    this.prefix = prefix;
    this.lines = [];
  }
  log(message) {
    const line = `[${this.prefix}] ${message}`;
    this.lines.push(line);
    console.log(line);
    return line;
  }
}
```

```javascript
// Module 03 — barrel file: re-exports give the library one entry point
export { sum, mean, round2, clamp } from "./math-utils.js";
export { default as Logger } from "./logger.js";
```

```bash
cd modules/03_data_and_objects/code && node src/modules-demo.js
```

တကယ် run ရလဒ် —

```
[modules] clamp(15, 0, 10)  -> 10
[modules] mean([2, 4, 6])   -> 4
[modules] sum([1, 2, 3])    -> 6
[modules] round2(1.005)     -> 1
[modules] barrel Logger === direct Logger -> true
[modules] dynamic import keys -> clamp,mean,round2,sum
[modules] module cache: same namespace object -> true
MODULES-OK
```

Barrel မှ ရသော `Logger` သည် direct import နှင့် binding အတိုင်း ဖြစ်ကြောင်း `Logger === BarrelLogger` assert က သက်သေပြသည်။ Dynamic import နှစ်ကြိမ်သည် namespace object အတိုင်း ပြန်ရသည် — module cache ဖြစ်သည်။

## သတိထားရမည့်အချက်များ

- **Mutating method ကို pipeline ထဲ သုံးမိခြင်း** — `sort`၊ `splice`၊ `push` သည် မူရင်း array ကို ပြင်သည်။ မျှသုံးထားသော array ဖြစ်လျှင် အခြား နေရာများပါ ပြောင်းသွားမည်။ Pipeline တွင် non-mutating method (`slice`, `map`, `filter`) ကိုသာ သုံးရမည်။
- **Shallow copy trap** — `{ ...state }` သည် အလွှာ တစ်ခုသာ ကူးသည်။ `shallow.items.push("y")` သည် မူရင်း `state.items` ကိုပါ ပြောင်းသည်။ Deep clone လိုလျှင် `structuredClone` သုံးရမည်။
- **Object reference မျှဝေမှု** — `const alias = user;` သည် copy မဟုတ်ပါ။ Alias မှ ပြင်လျှင် မူရင်းတွင် မြင်ရသည်။ Copy လိုလျှင် spread (သို့) `structuredClone` သုံးရမည်။
- **`reduce` တွင် initial value မပေးခြင်း** — array ဗလာဖြစ်လျှင် initial မပါသော `reduce` သည် TypeError တက်သည်။ Initial value ပေးခြင်းက လုံခြုံစေသည်။
- **Floating point rounding** — `round2(1.005)` သည် `1` ဖြစ်သည် (1.01 မဟုတ်ပါ) — `1.005 * 100` သည် binary floating point တွင် `100.49999...` ဖြစ်သောကြောင့် ဖြစ်သည်။ ငွေကြေး တွက်ချက်မှုတွင် integer cent (သို့) decimal library သုံးသင့်သည်။
- **Node ESM တွင် extension မပါခြင်း** — `import ... from "./lib/math-utils"` သည် Node ESM တွင် error တက်သည်။ `.js` extension မပါမဖြစ် ထည့်ရမည်။
- **`for...in` ဖြင့် array လှည့်ခြင်း** — key များသည် string ဖြစ်ပြီး prototype key များပါ ပါနိုင်သည်။ Array အတွက် `for...of` (သို့) array method သုံးရမည်။
- **`this` ဆုံးရှုံးခြင်း** — method ကို variable ထဲ ဖြုတ်ထုတ်ပြီး ခေါ်လျှင် (`const f = counter.increment; f();`) `this` သည် မူရင်း object မဟုတ်တော့ပါ။ Method ကို object ပေါ်မှ တိုက်ရိုက် ခေါ်ရမည် (သို့) `bind` သုံးရမည်။
- **`super` မခေါ်မီ `this` သုံးခြင်း** — derived class ၏ constructor ထဲတွင် `super()` မခေါ်မီ `this` သုံးလျှင် ReferenceError တက်သည်။

## မိမိကိုယ်ကို စစ်ဆေးခြင်း — Knowledge Check

**မေးခွန်း ၁။** `map`၊ `filter`၊ `reduce` သုံးခု၏ တာဝန်ကို တစ်ကြောင်းစီ ရှင်းပြပါ။
**အဖြေ ၁။** `map` သည် element တိုင်းကို function ဖြင့် ပြောင်းပြီး array အသစ် ပြန်သည်။ `filter` သည် predicate true ဖြစ်သော element များကိုသာ ရွေးပြီး array အသစ် ပြန်သည်။ `reduce` သည် accumulator ဖြင့် element အားလုံးကို တစ်ခုတည်းသော တန်ဖိုးအဖြစ် စုပေါင်းသည်။ သုံးခုလုံး non-mutating ဖြစ်သည်။

**မေးခွန်း ၂။** `const copy = { ...state }; copy.items.push("y");` လုပ်လျှင် `state.items` အဘယ်ကြောင့် ပြောင်းသွားသနည်း။
**အဖြေ ၂။** Spread သည် shallow copy ဖြစ်သည် — အပေါ်ယံ အလွှာသာ ကူးပြီး nested array/object များသည် reference အတိုင်း မျှသုံးခံရသည်။ `copy.items` နှင့် `state.items` သည် array တစ်ခုတည်း ဖြစ်သည်။ Deep copy လိုလျှင် `structuredClone(state)` သုံးရမည်။

**မေးခွန်း ၃။** `class Rectangle extends Shape` တွင် `rect.describe()` သည် Rectangle ထဲတွင် မရှိပါ။ Engine သည် မည်သို့ ရှာတွေ့သနည်း။
**အဖြေ ၃။** Prototype chain lookup ဖြစ်သည် — `rect` ၏ own property တွင် အရင် ရှာပြီး မတွေ့လျှင် `Rectangle.prototype`၊ ထို့နောက် `Shape.prototype` သို့ တက်ရှာသည်။ `describe` သည် `Shape.prototype` ပေါ်တွင် ရှိ၍ တွေ့သည်။ Method သည် prototype ပေါ်တွင် တစ်ခုတည်း ရှိသဖြင့် instance အားလုံး မျှသုံးသည်။

**မေးခွန်း ၄။** Named export နှင့် default export ၏ import syntax မည်သို့ ကွဲပြားသနည်း။
**အဖြေ ၄။** Named export ကို `import { sum } from "./lib/math-utils.js";` ဖြင့် import လုပ်သည် — အမည် တိုက်ရိုက် ကိုက်ညီရမည်။ Default export ကို `import Logger from "./lib/logger.js";` ဖြင့် import လုပ်သည် — မိမိ ကြိုက်ရာ အမည် ပေးနိုင်သည်။ Node ESM တွင် relative path ၌ `.js` extension မပါမဖြစ် လိုသည်။

## Technical review notes

- Code ဖိုင် ၈ ခု (`arrays-objects.js`, `destructure-spread.js`, `prototypes.js`, `pipeline.js`, `modules-demo.js`, `lib/math-utils.js`, `lib/logger.js`, `lib/index.js`) အားလုံး Node v26.10.0 ဖြင့် run စစ်ပြီး — entry point ငါးခုလုံး exit code 0၊ marker (`ARRAYS-OBJECTS-OK`, `DESTRUCTURE-OK`, `PROTOTYPES-OK`, `PIPELINE-OK`, `MODULES-OK`) ထွက်သည်။ Lib ဖိုင် သုံးခုသည် import ဖြင့် run စစ်ခံရသည်။ ဖော်ပြထားသော output တိုင်းသည် တကယ် run ရလဒ် ဖြစ်သည်။
- `round2(1.005)` သည် `1` ပြန်သည်ကို တကယ် run ရလဒ်အတိုင်း ဖော်ပြထားသည် — IEEE 754 binary floating point ၏ `1.005 * 100 = 100.49999999999999` ဖြစ်ခြင်းကြောင့် ဖြစ်သည်။ ဤသည်မှာ bug မဟုတ်ဘဲ သင်ခန်းစာ အချက် ဖြစ်သည်။
- `lab.py` ကို Python 3.12.14 ဖြင့် run စစ်ပြီး — `[PASS] All 4/4 exercises passed successfully.` ရသည်။ JS value model တွင် missing key ကို `None` (undefined) ဖြင့် ကိုယ်စားပြုထားသည်။ Prototype chain ကို dict ၏ `"__proto__"` key ဖြင့် simulate လုပ်ထားသည် — real JS engine ၏ internal slot မဟုတ်ပါ။
- သမိုင်းအချက်များ — Eich ၏ ၁၉၉၅ ရက် ၁၀ ဇာတ်ကြောင်း၊ ECMA-262 (၁၉၉၇)၊ ES5 (၂၀၀၉) ၏ array method များ၊ ES2015 ၏ class/module/destructuring၊ Object spread (ES2018)၊ `Object.entries`/`values` (ES2017)၊ `Object.hasOwn` (ES2022)၊ Ryan Dahl ၏ Node.js (၂၀၀၉)၊ `structuredClone` (Node v17) — သည် မှတ်တမ်းတင်ခံထားရသည့် အချက်များ ဖြစ်သည်။ Prototype model ကို Self မှ ယူခဲ့သည်ဟူသော အချက်သည် Eich ၏ ဒီဇိုင်း ရင်းမြစ် ဖြစ်သည်။
- MCP SDK ၏ subpath import (`@modelcontextprotocol/sdk/server/mcp.js`) သည် package `exports` field ၏ ခွင့်ပြုချက်ဖြင့် resolve ဖြစ်သည် — lab ၏ `import_ok` simulate တွင် bare specifier ကို ခွင့်ပြုထားသည်မှာ ဤအချက်ကြောင့် ဖြစ်သည်။
- Demo အားလုံး in-process ပြီးဆုံးသည် — server မပါ၊ port မဖွင့်ပါ၊ network မလိုပါ။ `structuredClone` သည် Node built-in ဖြစ်သည်။
