# Module 02 — Control Flow နှင့် Functions

![Scope နှင့် closure](../../images/ch02_scope_closure.svg)

*Figure — Scope ကွင်းဆက်၊ closure ၏ မှတ်ဉာဏ်နှင့် hoisting — function တစ်ခုသည် ၎င်းမွေးဖွားရာ environment ကို မည်သို့ ဆက်လက် မှတ်မိနေသည်ကို ပြထားသည်။*

## ဇာတ်လမ်းအစ

AI agent တစ်ခုသည် MCP server ကို tool call များ ဆက်တိုက် ပို့နေသည်။ Client ၏ rate limit ကို ကာကွယ်ရန် developer တစ်ဦးက counter တစ်ခု ရေးသည် — call တစ်ခုစီတိုင်း ရေတွက်မည်၊ သတ်မှတ်ချက် ပြည့်လျှင် ခေတ္တ ရပ်မည်။ ပထမ အကြိုးအထုပ်တွင် counter သည် အလုပ်လုပ်သကဲ့သို့ ထင်ရသည်။ သို့သော် tool call callback များအားလုံးက တန်ဖိုး တစ်ခုတည်းကိုသာ ပြန်ပြနေသည် — loop ထဲတွင် `var` ဖြင့် ကြေညာထားသောကြောင့် ဖြစ်သည်။ ထို့ပြင် model က ပို့လိုက်သည့် `"0"` ဟူသော string ကို `==` ဖြင့် စစ်မိသဖြင့် condition တစ်ခု လမ်းကြောင်း လွဲသွားသည်။ Bug နှစ်ခုလုံး၏ အရင်းအမြစ်သည် syntax မဟုတ်ပါ — **control flow နှင့် scope ၏ စည်းမျဉ်းများကို မသိခြင်း** ဖြစ်သည်။

ဤ module သည် ထိုစည်းမျဉ်းများကို တည်ဆောက်ပေးမည် ဖြစ်သည်။ Program တစ်ခုသည် တန်ဖိုးများကို နှိုင်းယှဉ်ရမည်၊ ဆုံးဖြတ်ချက် ချရမည်၊ အလုပ်ကို ထပ်ခါထပ်ခါ လုပ်ရမည်၊ ထိုအလုပ်များကို Function (လုပ်ဆောင်ချက်) အဖြစ် ထုပ်ပိုးရမည်။ Function များသည် ၎င်းတို့ ရေးထားသည့် နေရာ၏ variable များကို မှတ်မိနေရမည် — ဤအရည်အသွေးကို closure ဟု ခေါ်ပြီး MCP client ၏ debounce၊ counter၊ once-initialization pattern အားလုံး၏ အခြေခံ ဖြစ်သည်။ ဤ module ပြီးလျှင် console calculator နှင့် closure counter project နှစ်ခုကို ကိုယ်တိုင် run နိုင်မည် ဖြစ်သည်။

သင်ခန်းစာကို အောက်ပါအစဉ်အတိုင်း ဖတ်ရမည် —

1. **Introduction** — အဘယ်ကြောင့် ဤသဘောတရားများ လိုအပ်သည်ကို သိရမည် (ဤအပိုင်း)။
2. **Intuitive Explanation** — နေ့စဉ်ဘဝ ဥပမာဖြင့် ဆုံးဖြတ်ချက်၊ ထပ်လုပ်ခြင်း၊ မှတ်ဉာဏ်ကို နားလည်ရမည်။
3. **Visual Explanation** — plate ပုံနှင့် diagram များဖြင့် scope ကွင်းဆက်ကို မြင်ရမည်။
4. **Conceptual Foundation** — equality၊ conditionals၊ loops၊ functions၊ scope/closure/hoisting ကို တိကျစွာ လေ့လာရမည်။
5. **Step-by-Step Examples** — code ဖိုင်များကို အဆင့်ဆင့် run ၍ ရလဒ်ဖတ်ရမည်။
6. **AI Connection** — MCP client/server ရေးရာတွင် ဤအခြေခံများ မည်သို့ သုံးသည်ကို ချိတ်ဆက်ရမည်။
7. **Implementation** — calculator နှင့် closure counter project များကို ကိုယ်တိုင် run ရမည်။
8. **Knowledge Check** — မိမိကိုယ်တိုင် ပြန်ဖြေရမည်။

## သမိုင်းနောက်ခံ

**Brendan Eich သည် ၁၉၉၅ ခုနှစ်တွင် Netscape ၌ JavaScript ကို ရက် ၁၀ အတွင်း ရေးသားခဲ့သည်။** ထိုအချိန်က browser တွင် form validation ကဲ့သည့် အလုပ်သေးများကို လုပ်ရန် scripting ဘာသာစကား လိုအပ်ခဲ့သည်။ Eich သည် syntax ကို C/Java နှင့် ဆင်တူအောင် ရေးသော်လည်း function များကို first-class value အဖြစ် ဆက်ဆံသည့် အချက်ကို Scheme ဘာသာစကားမှ ယူခဲ့သည် — function ကို variable ထဲ ထည့်နိုင်ခြင်း၊ argument အဖြစ် ပေးပို့နိုင်ခြင်း၊ return ပြန်နိုင်ခြင်းတို့ ဖြစ်သည်။ ဤဒီဇိုင်း ဆုံးဖြတ်ချက်ကြောင့် closure သည် JavaScript ၏ သဘာဝ အစိတ်အပိုင်း ဖြစ်လာခဲ့သည်။

**၁၉၉၇ ခုနှစ်တွင် ECMA-262 စံ ပထမဆုံး ထွက်ပေါ်လာခဲ့သည်။** Ecma International သည် ဘာသာစကားကို စံသတ်မှတ်ပေးခဲ့ပြီး ECMAScript ဟူသော အမည် ရရှိခဲ့သည်။ `if`/`switch`/`for`/`while` ကဲ့သည့် control flow ပုံစံများသည် C မိသားစု ဘာသာစကားများ၏ အမွေ ဖြစ်သည်။ သို့သော် `var` ၏ function scope နှင့် hoisting အပြုအမူများသည် နောက်ပိုင်းတွင် အမှားများစွာ၏ အရင်းအမြစ် ဖြစ်လာခဲ့သည်။

**ECMAScript 2015 (ES6) သည် အကြီးမားဆုံး အဆင့်မြှင့်တင်မှု ဖြစ်ခဲ့သည်။** `let`/`const` ဖြင့် block scope၊ `class` syntax၊ `Promise`၊ `module` system၊ arrow function၊ rest parameter၊ destructuring တို့ကို မိတ်ဆက်ခဲ့သည်။ `var` ၏ loop bug ကို `let` က ဖြေရှင်းပေးခဲ့ပြီး Temporal Dead Zone (TDZ) ဟူသော စည်းမျဉ်းသစ် ပါလာခဲ့သည်။ ယနေ့ ရေးသားသမျှ code တွင် `const` ကို ပုံမှန်၊ `let` ကို ပြောင်းလဲရန် လိုမှသာ သုံးရမည် ဟူသော စံသည် ဤခေတ်မှ စတင်ခဲ့သည်။

**Node.js ကို Ryan Dahl က ၂၀၀၉ ခုနှစ်တွင် ထုတ်ဝေခဲ့သည်။** Google ၏ V8 engine ကို browser ပြင်ပတွင် run နိုင်အောင် လုပ်ခဲ့ပြီး JavaScript ကို server-side ဘာသာစကား ဖြစ်လာစေခဲ့သည်။ ဤ course ၏ code အားလုံးကို Node v26.10.0 တွင် run စစ်ထားသည်။ MCP TypeScript SDK သည်လည်း Node ပေါ်တွင် run သဖြင့် ဤ module ၏ သဘောတရားများသည် တိုက်ရိုက် အသုံးဝင်မည် ဖြစ်သည်။

## အခြေခံသဘောတရား

### Intuitive Explanation — မီးပွိုင့်၊ ဟင်းချက်နည်းနှင့် မှတ်စုစာအုပ်

**Conditionals ကို မီးပွိုင့်နှင့် နှိုင်းယှဉ်နိုင်သည်။** မီးစိမ်းလျှင် သွားမည်၊ မီးနီလျှင် ရပ်မည်၊ မီးဝါလျှင် အရှိန်လျှော့မည် — အခြေအနေ တစ်ခုစီအတွက် လမ်းကြောင်း တစ်ခုစီ ရှိသည်။ `if`/`else if`/`else` သည် ထိုဆုံးဖြတ်ချက် သစ်ပင် ဖြစ်သည်။ `switch` သည် လမ်းကြောင်း များစွာကို တံဆိပ် (case) ဖြင့် တိုက်ရိုက် ခွဲပေးသည့် လမ်းဆုံ ဖြစ်သည်။ Ternary (`? :`) သည် ဆုံးဖြတ်ချက် တစ်ခုတည်းကို စာကြောင်း တစ်ကြောင်းထဲ ထည့်ရေးခြင်း ဖြစ်သည်။

**Loops ကို ဟင်းချက်နည်းနှင့် နှိုင်းယှဉ်နိုင်သည်။** "အရောင် ရွှေဝါဖြစ်သည်အထိ မွှေပါ" ဟူသည်မှာ `while` ဖြစ်သည် — အခြေအနေ မှန်နေသမျှ ထပ်လုပ်မည်။ "ကြက်သွန် ၅ လုံး လှီးပါ" ဟူသည်မှာ အကြိမ်ရေ သိထားသော `for` ဖြစ်သည်။ ပန်းကန်ထဲရှိ ပစ္စည်း တစ်ခုချင်းစီကို ကိုင်တွယ်ခြင်းသည် `for...of` ဖြစ်သည်။ အလုပ် တစ်ဝက်တွင် ရပ်ရန် `break`၊ ပစ္စည်း တစ်ခုကို ကျော်ရန် `continue` သုံးသည်။

**Closure ကို ကိုယ်ပိုင် မှတ်စုစာအုပ် ပါသော စက်ကလေးနှင့် နှိုင်းယှဉ်နိုင်သည်။** Counter စက်ကလေး တစ်ခုစီတွင် မိမိ၏ ရေတွက်မှုကို ရေးထားသည့် စာအုပ် ရှိသည်။ စက်ကလေးကို အပြင်လူက စာအုပ်ကို တိုက်ရိုက် မဖတ်နိုင်ပါ — ခလုတ် (function) နှိပ်မှသာ အဖြေ ထွက်လာသည်။ စက်ကလေး နှစ်ခုသည် စာအုပ် နှစ်အုပ် သီးခြားစီ ရှိသဖြင့် တစ်ခု၏ ရေတွက်မှုသည် အခြားတစ်ခုကို မထိခိုက်ပါ။ ထို့ပြင် စက်ကလေးကို တည်ဆောက်သူ အလုပ်ပြီးသွားသော်လည်း စာအုပ်သည် ပျောက်မသွားပါ — ဤအချက်သည် closure ၏ အနှစ်သာရ ဖြစ်သည်။

**Hoisting ကို နာမည်တပ်ခြင်းနှင့် နေရာချခြင်း ခွဲထားသော စာရင်းနှင့် နှိုင်းယှဉ်နိုင်သည်။** အခန်း တစ်ခု စတင်သည်နှင့် variable အမည်များကို စာရင်းသွင်းပြီး ဖြစ်သည် (`var` — တန်ဖိုး `undefined` ဖြင့်၊ function declaration — ကိုယ်ထည် အပြည့်ဖြင့်)။ သို့သော် `let`/`const` ၏ တန်ဖိုးသည် ၎င်း၏ ကြေညာချက် စာကြောင်း မရောက်မီ ထိုင်ခုံ ရှိသော်လည်း ထိုင်ခွင့် မရှိပါ — ဤကာလကို Temporal Dead Zone ဟု ခေါ်သည်။

### Visual Explanation — scope ကွင်းဆက်နှင့် closure ၏ မှတ်ဉာဏ်

အထက်ပါ plate ပုံတွင် scope ကွင်းဆက်ကို အလွှာလိုက် ပြထားသည် — global scope၊ function scope၊ block scope။ အတွင်းအလွှာမှ variable တစ်ခုကို ရှာသောအခါ engine သည် အနီးဆုံး အလွှာမှ စ၍ အပြင်ဘက်သို့ တစ်ဆင့်ချင်း တက်ရှာသည်။ Closure ဖြစ်ပေါ်ပုံကိုလည်း ပြထားသည် — inner function သည် outer function ၏ variable ကို ညွှန်းထားသဖြင့် outer function ပြီးဆုံးသွားသော်လည်း ထို variable သည် memory တွင် ဆက်လက် ရှိနေသည်။

**Figure 1 — equality ဆုံးဖြတ်ချက် လမ်းကြောင်း**

```mermaid
flowchart TD
  A["တန်ဖိုး နှစ်ခု နှိုင်းယှဉ်မည်"] --> B{"ဘာကို စစ်ချင်သနည်း"}
  B -->|"type ပါ တူညီမှု"| C["=== သုံး"]
  B -->|"NaN သို့ -0 ခွဲခြားမှု"| D["Object.is သုံး"]
  B -->|"object ပါဝင်"| E{"reference တူသလား"}
  E -->|"တူ"| F["true — object တစ်ခုတည်း"]
  E -->|"မတူ"| G["false — contents တူသော်လည်း identity မတူ"]
  C --> H{"type တူသလား"}
  H -->|"မတူ"| I["false — coercion မလုပ်"]
  H -->|"တူ"| J["တန်ဖိုး နှိုင်းယှဉ်"]
```

**ပုံရှင်းလင်းချက် (Figure 1):** နှိုင်းယှဉ်မှု တစ်ခု မရေးမီ မိမိ စစ်လိုသည့် အဓိပ္ပာယ်ကို အရင် ဆုံးဖြတ်ရမည်။ Type ပါ တူညီမှု လိုလျှင် `===` သည် ပုံမှန် ရွေးချယ်မှု ဖြစ်သည်။ `NaN` နှင့် `-0` ကဲ့သည့် ထူးခြားတန်ဖိုးများကို ခွဲခြားရန် `Object.is` လိုသည်။ Object နှစ်ခု၏ ပါဝင်သည့် တန်ဖိုးများ တူညီခြင်းသည် `===` အတွက် မလုံလောက်ပါ — reference (ညွှန်းရာ နေရာ) တူညီမှသာ true ဖြစ်သည်။ `==` ကို ဤလမ်းကြောင်းထဲမှ တမင် ဖယ်ထားသည် — coercion ကြောင့် ရလဒ် ခန့်မှန်းရ ခက်သောကြောင့် ဖြစ်သည်။

### Conceptual Foundation — equality မှ closure အထိ တိကျသော စည်းမျဉ်းများ

**၁. Strict equality နှင့် comparison** — `===` သည် type coercion မလုပ်ပါ။ Type မတူလျှင် ချက်ချင်း false ဖြစ်သည် (`1 === "1"` → false)။ `==` သည် type ပြောင်းပြီး နှိုင်းယှဉ်သဖြင့် `1 == "1"` → true၊ `null == undefined` → true ဖြစ်သည် — ဤသည်မှာ legacy code ဖတ်ရန် သိထားရမည့် အချက် ဖြစ်ပြီး ကိုယ်တိုင် ရေးရာတွင် `===` ကိုသာ သုံးရမည်။ `Object.is` သည် SameValue equality ဖြစ်သည် — `Object.is(NaN, NaN)` → true (`NaN === NaN` သည် false)၊ `Object.is(0, -0)` → false (`0 === -0` သည် true)။ Object နှင့် array များတွင် `===` သည် reference identity ကိုသာ စစ်သည် — `{id:1} === {id:1}` သည် false ဖြစ်သည်။ Relational operator (`<`, `>`, `<=`, `>=`) တွင် string နှစ်ခု ယှဉ်လျှင် lexicographic order ဖြစ်သဖြင့် `"10" < "9"` သည် true ဖြစ်သည် — ကိန်းများကို နှိုင်းယှဉ်မီ `Number()` ဖြင့် ပြောင်းရမည်။ **Safe comparison checklist** — (က) ပုံမှန်တွင် `===` သုံး၊ (ခ) `NaN`/`-0` လိုလျှင် `Object.is`၊ (ဂ) mixed input ကို `Number()` ဖြင့် ရှင်းလင်းစွာ ပြောင်း၊ (ဃ) object များကို တိုက်ရိုက် မယှဉ်ဘဲ id (သို့) field ကို ယှဉ်။

**၂. Conditionals** — `if`/`else` သည် ဆုံးဖြတ်ချက် သစ်ပင် ဖြစ်သည်။ `switch` သည် တန်ဖိုး တစ်ခုကို case များစွာနှင့် တိုက်ရိုက် ကိုက်ညီစေသည် — သတိပြုရန်မှာ `switch` သည် `===` ဖြင့် ကိုက်ညီမှု စစ်ခြင်း ဖြစ်ပြီး `break` မထည့်လျှင် နောက် case သို့ ဆက်ကျ (fall-through) သည်။ Ternary (`cond ? a : b`) သည် statement မဟုတ်ဘဲ **expression** ဖြစ်သဖြင့် template string ထဲတွင် တိုက်ရိုက် သုံးနိုင်သည်။ Truthy check (`if (value)`) နှင့် explicit comparison (`if (value !== undefined)`) သည် မတူပါ — `0`၊ `""`၊ `false`၊ `null`၊ `undefined`၊ `NaN`၊ `-0`၊ `0n` တို့သည် falsy ဖြစ်ပြီး `"0"`၊ `[]`၊ `{}` တို့သည် truthy ဖြစ်သည်။ တန်ဖိုး `0` ဖြစ်နိုင်ခြေ ရှိလျှင် truthy check မသုံးဘဲ explicit comparison သုံးရမည်။ Optional chaining (`?.`) ကို condition ထဲတွင် သုံးနိုင်သည် — `if (response?.data?.user?.name)` သည် field မရှိလျှင် error မတက်ဘဲ undefined ဖြင့် ရပ်သည်။ Guard clause (မှားသည့် input ကို function အစတွင် စစ်ပြီး early return ခြင်း) သည် nested else များကို ရှောင်သည့် production pattern ဖြစ်သည်။

**၃. Loops** — classic `for (let i = 0; i < n; i += 1)` သည် index ကို ကိုယ်တိုင် ထိန်းချုပ်သည်။ `while` သည် condition ကို အရင် စစ်ပြီး ကိုယ်ထည်ကို run သည်၊ `do...while` သည် ကိုယ်ထည်ကို အနည်းဆုံး တစ်ကြိမ် run ပြီးမှ စစ်သည်။ `for...of` သည် iterable (array, string, Map, Set) ၏ **တန်ဖိုး** များကို လှည့်ပတ်သည် — array အတွက် အကြံပြုသည့် ပုံစံ ဖြစ်သည်။ `for...in` သည် object ၏ **key** များကို ထုတ်သည် — key များသည် string ဖြစ်ပြီး prototype chain မှ key များပါ ပါနိုင်သဖြင့် သတိထား သုံးရမည် (ကိုယ်ပိုင် key သာ လိုလျှင် `Object.keys` သုံး)။ `break` သည် loop တစ်ခုလုံးမှ ထွက်သည်၊ `continue` သည် လက်ရှိ အကြိမ်ကို ကျော်၍ နောက်အကြိမ်သို့ သွားသည်။ ရလဒ် array အသစ် တည်ဆောက်ခြင်း ဖြစ်လျှင် loop အစား `map`/`filter` ကို သုံးခြင်းက ပိုဖတ်ရ လွယ်ကူသည် — module 03 တွင် အပြည့်အစုံ လေ့လာမည်။

**၄. Functions** — Function သည် အပြုအမူကို ထုပ်ပိုးသည့် အဓိက ယူနစ် ဖြစ်သည်။ ပုံစံ သုံးမျိုး ရှိသည် —
- **Declaration** — `function add(a, b) { return a + b; }` — hoisted ဖြစ်သဖြင့် ကြေညာချက် မတိုင်မီ ခေါ်နိုင်သည်။
- **Expression** — `const add = function (a, b) { ... };` — function သည် တန်ဖိုး ဖြစ်ပြီး variable ထဲ ထည့်သည်။ Hoisting မရှိပါ။
- **Arrow** — `const add = (a, b) => a + b;` — syntax အတိုဆုံး၊ ကိုယ်ပိုင် `this` နှင့် `arguments` object မရှိပါ။ Callback အဖြစ် သုံးရန် အသင့်တော်ဆုံး ဖြစ်သည်။

Rest parameter (`function sum(...numbers)`) သည် ပိုနေသည့် argument များကို array စစ်စစ် အဖြစ် စုပေးသည်။ Default parameter (`function greet(name = "guest")`) သည် argument မပေးလျှင် ပုံမှန်တန်ဖိုး သုံးသည်။ `return` သည် တန်ဖိုး ပြန်ပေးပြီး function ကို ချက်ချင်း ရပ်စေသည် (early exit)။ `return` မပါလျှင် function သည် `undefined` ပြန်သည်။

**၅. Scope, closures, hoisting** — **Lexical scope** ဟူသည်မှာ variable ၏ မြင်နိုင်မှုသည် code ရေးထားသည့် နေရာ (စာသား တည်ဆောက်ပုံ) ပေါ်တွင် မူတည်ခြင်း ဖြစ်သည် — ခေါ်သည့် နေရာ ပေါ်တွင် မမူတည်ပါ။ **Scope chain lookup** — engine သည် variable ကို လက်ရှိ scope တွင် အရင် ရှာပြီး မတွေ့လျှင် အပြင် scope သို့ တစ်ဆင့်ချင်း တက်ရှာသည်။ အနီးဆုံး binding က အနိုင်ရသည်။

**Closure** သည် မိမိ မွေးဖွားရာ lexical environment ကို မှတ်မိနေသော function ဖြစ်သည်။ Outer function ပြီးဆုံးသွားသော်လည်း inner function က ထို environment ၏ variable ကို ဆက်ညွှန်းနေသမျှ ထို variable သည် memory တွင် ရှိနေသည်။ Counter factory တစ်ခု ခေါ်တိုင်း environment အသစ် တစ်ခု ဖြစ်ပေါ်သဖြင့် counter နှစ်ခုသည် အပြန်အလှန် မထိခိုက်ပါ။ လက်တွေ့ pattern များ — counter (private state)၊ `once` (တစ်ကြိမ်သာ run စေခြင်း)၊ debounce (ခေါ်ဆိုမှုများကို နှောင့်နှေး စုပေါင်းခြင်း)။

**Hoisting** — declaration များသည် scope အစတွင် မှတ်ပုံတင်ပြီး ဖြစ်သည်၊ assignment များကမူ မူလနေရာတွင်သာ ဖြစ်ပေါ်သည်။ `var` သည် `undefined` ဖြင့် initialize ခံရသည်။ Function declaration သည် ကိုယ်ထည် အပြည့်ဖြင့် ရရှိသည်။ `let`/`const` သည် scope အစမှ ကြေညာချက် စာကြောင်းအထိ **TDZ** ထဲတွင် ရှိသည် — ထိုကာလအတွင်း ဖတ်လျှင် `ReferenceError` တက်သည်။ ဤစည်းမျဉ်းသည် "မကြေညာရသေးသော variable ကို သုံးမိခြင်း" အမှားကို စောစော ဖမ်းပေးသည်။

**Figure 2 — closure counter ၏ environment သံဝါသ**

```mermaid
sequenceDiagram
  participant M as main code
  participant F as createCounter(10)
  participant E as environment (count=10)
  participant I as increment function
  M->>F: createCounter(10) ခေါ်
  F->>E: count = 10 ဖန်တီး
  F-->>M: increment/value/reset ပြန်ပေး
  Note over F: createCounter ပြီးဆုံး — သို့သော် E ဆက်ရှိ
  M->>I: increment() ခေါ်
  I->>E: count ကို ဖတ်၊ +1 လုပ် (11)
  I-->>M: 11 ပြန်
  M->>I: increment() ထပ်ခေါ်
  I->>E: count (11) -> 12
  I-->>M: 12 ပြန်
```

**ပုံရှင်းလင်းချက် (Figure 2):** `createCounter(10)` သည် environment တစ်ခု ဖန်တီးပြီး function သုံးခု ပြန်ပေးကာ ပြီးဆုံးသွားသည်။ သို့သော် ပြန်ပေးလိုက်သည့် function များက `count` ကို ဆက်ညွှန်းနေသဖြင့် environment သည် memory တွင် ကျန်ရစ်သည်။ နောက်မှ `increment()` ခေါ်သောအခါ ထို environment ထဲမှ `count` ကို ဖတ်ပြီး ပြင်သည်။ `createCounter(0)` ဖြင့် နောက်ထပ် ခေါ်လျှင် environment အသစ် သီးခြား ဖြစ်ပေါ်သဖြင့် counter နှစ်ခု လွတ်လပ်စွာ ရေတွက်နိုင်သည်။ ဤပုံစံသည် MCP client ၏ rate limiter၊ debounce timer တို့၏ အခြေခံ ဖြစ်သည်။

### Step-by-Step Examples — ဖိုင်များကို အဆင့်ဆင့် run ခြင်း

**အဆင့် ၁ — equality စည်းမျဉ်းများကို တိုက်ရိုက် ကြည့်ခြင်း။** `code/src/comparison.js` ကို run ရမည် —

```bash
cd modules/02_control_flow_and_functions/code && node src/comparison.js
```

တကယ် run ရလဒ် —

```
1 === "1"                      -> false
0 === false                    -> false
null === undefined             -> false
"" === 0                       -> false
1 == "1"                       -> true
null == undefined              -> true
Object.is(NaN, NaN)            -> true
NaN === NaN                    -> false
Object.is(0, -0)               -> false
0 === -0                       -> true
{id:1} === {id:1}              -> false
a === c (same reference)       -> true
"10" < "9" (strings)           -> true
10 < 9 (numbers)               -> false
"2" > 1 (coerced)              -> true
COMPARISON-OK
```

`===` နှင့် `==` ၏ ကွာခြားချက်၊ `Object.is` ၏ NaN/-0 အပြုအမူ၊ object reference identity၊ string relational trap အားလုံးကို တစ်ဖိုင်တည်းတွင် တွေ့နိုင်သည်။

**အဆင့် ၂ — conditionals နှင့် guard clause။** `node src/conditionals.js` ၏ တကယ် run ရလဒ် —

```
if (count)            -> skipped
if (count !== undefined) -> ran
falsy count truthy?   -> 0
"0"/[] truthy?        -> true
parsePort(8080)       -> {"ok":true,"port":8080}
parsePort("8080")     -> {"ok":false,"error":"port must be a number"}
parsePort(70000)      -> {"ok":false,"error":"port out of range"}
response?.data?.user?.name -> Aung
empty?.data?.user?.name    -> undefined
condition: user name present
CONDITIONALS-OK
```

`count = 0` သည် falsy ဖြစ်၍ truthy check ကျော်သွားသော်လည်း explicit comparison က မှန်ကန်စွာ ဖမ်းမိသည်။ `parsePort` သည် guard clause ဖြင့် input ကို အဆင့်ဆင့် စစ်ပြီး early return လုပ်သည်။

**အဆင့် ၃ — loops အမျိုးအစားအားလုံး။** `node src/loops.js` ၏ တကယ် run ရလဒ် —

```
for squares      -> [1,4,9,16]
while countdown  -> [3,2,1]
do...while tries -> 2
for...of         -> ["hello Aung","hello Mya","hello Ko"]
for...in keys    -> ["host","port"]
break/continue   -> [1,3,5]
filter evens     -> [2,4,6]
LOOPS-OK
```

**အဆင့် ၄ — function ပုံစံ သုံးမျိုးနှင့် rest parameter။** `node src/functions.js` ၏ တကယ် run ရလဒ် —

```
declaration      -> function declaration
expression       -> square(6) = 36
arrow            -> double(7) = 14, add(2, 3) = 5
rest params      -> sumAll(1, 2, 3, 4) = 10
default param    -> hello guest, hello Aung
early return     -> 5
no return        -> undefined
callback         -> [2,4,6]
FUNCTIONS-OK
```

Declaration သည် ကြေညာချက် မတိုင်မီ ခေါ်၍ ရကြောင်း ပထမလိုင်းက သက်သေပြသည်။ `return` မပါသော လမ်းကြောင်းသည် `undefined` ပြန်ကြောင်းလည်း တွေ့ရသည်။

**အဆင့် ၅ — hoisting၊ TDZ၊ var loop bug။** `node src/scope-hoisting.js` ၏ တကယ် run ရလဒ် —

```
hoisted() before definition -> function declaration
typeof x before var x       -> undefined
let access in TDZ           -> ReferenceError
const expression in TDZ     -> ReferenceError
scope chain lookup          -> outer
var loop callbacks          -> [3,3,3]
let loop callbacks          -> [0,1,2]
SCOPE-OK
```

`var` loop ၏ callback သုံးခုလုံးက `3` ကိုသာ ပြန်သည် — binding တစ်ခုတည်း မျှသုံးသောကြောင့် ဖြစ်သည်။ `let` loop တွင် အကြိမ်တိုင်း binding အသစ် ဖြစ်ပေါ်သဖြင့် `[0,1,2]` ရသည်။ ဤသည်မှာ ဇာတ်လမ်းအစတွင် ဖော်ပြခဲ့သော bug ၏ တိုက်ရိုက် သက်သေ ဖြစ်သည်။

**Figure 3 — hoisting နှင့် TDZ ၏ အချိန်မျဉ်း**

```mermaid
flowchart TD
  A["scope ဝင်ခြင်း"] --> B["declaration များ မှတ်ပုံတင်"]
  B --> C["var x -> undefined ဖြင့် ရရှိ"]
  B --> D["function f -> ကိုယ်ထည်အပြည့် ရရှိ"]
  B --> E["let y -> TDZ ထဲ ဝင်"]
  E --> F{"ကြေညာချက် စာကြောင်း ရောက်ပြီလား"}
  F -->|"မရောက်သေး"| G["ဖတ်လျှင် ReferenceError"]
  F -->|"ရောက်ပြီ"| H["y = 2 — TDZ ပြီးဆုံး၊ သုံးနိုင်"]
  C --> I["code ကို အစဉ်လိုက် run"]
  D --> I
  H --> I
```

**ပုံရှင်းလင်းချက် (Figure 3):** Scope တစ်ခု စတင်သည်နှင့် declaration အားလုံး မှတ်ပုံတင်ပြီး ဖြစ်သည် — ဤသည်မှာ hoisting ဖြစ်သည်။ သို့သော် ရရှိပုံ မတူပါ — `var` သည် `undefined` ဖြင့်၊ function declaration သည် ကိုယ်ထည် အပြည့်ဖြင့်၊ `let`/`const` သည် TDZ ထဲတွင် သော့ခတ်လျက် ရှိသည်။ ကြေညာချက် စာကြောင်း run ပြီးမှသာ TDZ ပြီးဆုံးသည်။ ထို့ကြောင့် "hoisting ကြောင့် let ကို အရင် သုံးနိုင်သည်" ဟူသော နားလည်မှု မှားယွင်းသည် — declaration သည် ရှိပြီးသား ဖြစ်သော်လည်း ဖတ်ခွင့် မရှိသေးပါ။

## နည်းလမ်း နှိုင်းယှဉ်ချက် — equality နှင့် function ပုံစံများ

| အချက် | `==` (loose) | `===` (strict) | `Object.is` |
|---|---|---|---|
| Type coercion | လုပ်သည် | မလုပ်ပါ | မလုပ်ပါ |
| `1` vs `"1"` | true | false | false |
| `NaN` vs `NaN` | false | false | true |
| `0` vs `-0` | true | true | false |
| `null` vs `undefined` | true | false | false |
| သုံးသင့်သည့်နေရာ | legacy code ဖတ်ရန်သာ | ပုံမှန် နှိုင်းယှဉ်မှုအားလုံး | NaN/-0 ခွဲခြားရန် |

| အချက် | Declaration | Expression | Arrow |
|---|---|---|---|
| Hoisting | ရှိသည် (ကိုယ်ထည်ပါ) | မရှိပါ (variable စည်းမျဉ်းအတိုင်း) | မရှိပါ |
| ကိုယ်ပိုင် `this` | ရှိသည် | ရှိသည် | မရှိပါ (အပြင်မှ ဆက်ခံ) |
| `arguments` object | ရှိသည် | ရှိသည် | မရှိပါ (rest သုံး) |
| အသင့်တော်ဆုံး အသုံး | နာမည်ရှိ utility | တန်ဖိုးအဖြစ် သိမ်းရန် | callback၊ closure |

နိဂုံး — `===` သည် ပုံမှန်၊ `Object.is` သည် အထူးကိစ္စ၊ `==` သည် ဖတ်ရုံသာ ဖြစ်သည်။ Function ပုံစံ သုံးမျိုးလုံးသည် တူညီသည့် အလုပ်ကို လုပ်နိုင်သော်လည်း hoisting နှင့် `this` စည်းမျဉ်း ကွဲပြားသဖြင့် နေရာအလိုက် ရွေးရမည်။

## AI နှင့် ဆက်စပ်မှု (AI Connection)

**Closure → debounce → MCP client rate limit။** MCP client တစ်ခုသည် tool call များကို အလွန်အကျွံ မပို့ရန် debounce pattern သုံးသည် — ခေါ်ဆိုမှုများ ဆက်တိုက် ဝင်လာလျှင် နောက်ဆုံး တစ်ခုကိုသာ နှောင့်နှေးကာ run စေခြင်း ဖြစ်သည်။ ဤ pattern ၏ နှလုံးသားသည် closure ဖြစ်သည် — timer handle ကို private variable ထဲ သိမ်းထားပြီး ခေါ်ဆိုမှုတိုင်းတွင် အဟောင်းကို ဖျက်ကာ အသစ် စောင့်သည်။ ဤ module ၏ `closure-counter.js` ထဲတွင် debounce ၏ အသေးစား ဗားရှင်းကို injectable timer ဖြင့် run ပြထားသည် — `["a","b","c"]` သုံးခု ဆက်ပို့သော်လည်း `["c"]` တစ်ခုသာ ထွက်သည်။ Module 05 တွင် `setTimeout` အစစ်ဖြင့် အပြည့်အစုံ တည်ဆောက်မည် ဖြစ်သည်။

**`===` vs `==` → schema validation။** MCP server ၏ tool argument သည် model ထုတ် JSON ဖြစ်သဖြင့် `"3"` (string) နှင့် `3` (number) ရောလာနိုင်သည်။ `==` ဖြင့် စစ်လျှင် ဤကွာခြားချက် ပျောက်သွားပြီး bug ဖြစ်ပေါ်သည်။ ထို့ကြောင့် TypeScript MCP SDK တွင် zod schema ဖြင့် runtime validation လုပ်သည် — `z.number()` သည် string `"3"` ကို ပယ်ချသည်။ ဤသည်မှာ `===` ၏ "type ပါ တူညီမှ လက်ခံမည်" ဟူသော စိတ်ဓာတ်ကို library အဆင့်ထိ တင်ထားခြင်း ဖြစ်သည်။ ဤ module ၏ calculator guard clause (`typeof value === "number"`) သည် ထို validation ၏ အသေးဆုံး ပုံစံ ဖြစ်သည်။

**Guard clause → tool handler ၏ input စစ်ဆေးမှု။** MCP tool handler တစ်ခု၏ ပထမ အလုပ်သည် argument စစ်ဆေးခြင်း ဖြစ်ရမည် — မှားလျှင် error content ပြန်ပြီး ချက်ချင်း ထွက်ရမည်။ ဤ module ၏ `parsePort` နှင့် `calculate` သည် ထိုပုံစံ အတိုင်း ရေးထားသည်။

**Scope → module boundary။** Lexical scope ၏ "အပြင်မှ မမြင်ရ" ဟူသော သဘောတရားသည် ES module ၏ private implementation နှင့် တူညီသည် — module 03 တွင် export မလုပ်ထားသည့် function သည် အပြင်မှ မသုံးနိုင်ပါ။ MCP SDK ၏ internal helper များလည်း ဤနည်းဖြင့် ဝှက်ထားသည်။

## လက်တွေ့ဥပမာ

**Project ၁ — console calculator (`code/src/calculator.js`)။** Function declaration၊ switch dispatch၊ guard clause၊ ternary၊ early return အားလုံး ပေါင်းစပ်ထားသည် —

```javascript
function calculate(op, a, b) {
  // Guard clause — validate first, exit early
  if (!isNumber(a) || !isNumber(b)) {
    return { ok: false, error: "operands must be finite numbers" };
  }
  switch (op) {
    case "add":
      return { ok: true, value: a + b };
    case "subtract":
      return { ok: true, value: a - b };
    case "multiply":
      return { ok: true, value: a * b };
    case "divide":
      if (b === 0) {
        return { ok: false, error: "division by zero" };
      }
      return { ok: true, value: a / b };
    default:
      return { ok: false, error: `unknown operator: ${op}` };
  }
}
```

Run command နှင့် တကယ် run ရလဒ် —

```bash
cd modules/02_control_flow_and_functions/code && node src/calculator.js
```

```
add(7, 5) = 12
subtract(9, 4) = 5
multiply(6, 7) = 42
divide(10, 4) = 2.5
divide(5, 0) = ERROR division by zero
add("3", 4) = ERROR operands must be finite numbers
power(2, 8) = ERROR unknown operator: power
CALCULATOR-OK
```

`add("3", 4)` သည် error ဖြစ်သည်ကို သတိပြုပါ — guard clause က string operand ကို ဖမ်းချလိုက်ခြင်း ဖြစ်သည်။ `==` သုံးထားလျှင် ဤအမှား လွတ်သွားမည် ဖြစ်သည်။

**Project ၂ — closure counter (`code/src/closure-counter.js`)။** Counter factory၊ `once`၊ `makeAdder`၊ debounce preview ပါဝင်သည်။ တကယ် run ရလဒ် —

```
a.increment() -> 11
a.increment() -> 12
b.increment() -> 1
a.value()     -> 12
a.reset()     -> 10
initialize()  -> initialized
initialize()  -> initialized
runs          -> 1
add5(3)       -> 8
debounce sent -> ["c"]
CLOSURE-OK
```

Counter `a` နှင့် `b` သည် environment သီးခြားစီ ဖြစ်၍ တစ်ခု၏ တိုးမှုသည် အခြားတစ်ခုကို မထိပါ။ `once` ဖြင့် ထုပ်ထားသော function သည် နှစ်ကြိမ် ခေါ်သော်လည်း ကိုယ်ထည် တစ်ကြိမ်သာ run သည် (`runs -> 1`)။ Debounce သည် ခေါ်ဆိုမှု သုံးခုမှ နောက်ဆုံး တစ်ခုကိုသာ ပို့သည်။

## သတိထားရမည့်အချက်များ

- **`var` loop bug** — loop ထဲတွင် `var` ဖြင့် ကြေညာပြီး callback ဖန်တီးလျှင် callback အားလုံးက binding တစ်ခုတည်း မျှသုံးသည်။ Loop ပြီးမှ ခေါ်လျှင် အားလုံး နောက်ဆုံးတန်ဖိုး ပြန်မည် (`[3,3,3]`)။ `let` သုံးလျှင် အကြိမ်တိုင်း binding အသစ် ရသည် (`[0,1,2]`)။
- **`==` ၏ coercion trap** — `0 == ""`၊ `0 == false`၊ `null == undefined` အားလုံး true ဖြစ်သည်။ Production code တွင် `===` ကိုသာ သုံးရမည်။
- **Truthy check နှင့် `0`** — `if (count)` သည် `count = 0` တွင် မrun ပါ။ တန်ဖိုး `0` ဖြစ်နိုင်လျှင် `if (count !== undefined)` ကဲ့သို့ explicit comparison သုံးရမည်။ `"0"` string သည် truthy ဖြစ်သည်ကိုလည်း မမေ့ရ။
- **`switch` fall-through** — `break` (သို့) `return` မထည့်လျှင် နောက် case သို့ ဆက်ကျသည်။ Case တိုင်းတွင် ထွက်ပေါက် ရှင်းလင်းစွာ ထားရမည်။
- **TDZ** — `let`/`const` ကို ကြေညာချက် မတိုင်မီ ဖတ်လျှင် `ReferenceError` တက်သည်။ Hoisting ရှိသည်ဟု ဆိုရုံဖြင့် အရင် သုံး၍ မရပါ။
- **NaN နှိုင်းယှဉ်ခြင်း** — `NaN === NaN` သည် false ဖြစ်သည်။ NaN စစ်ရန် `Number.isNaN` (သို့) `Object.is` သုံးရမည်။
- **Object ကို တိုက်ရိုက် နှိုင်းယှဉ်ခြင်း** — `{id:1} === {id:1}` သည် false ဖြစ်သည်။ Contents ယှဉ်လိုလျှင် field တစ်ခုချင်း (သို့) `JSON.stringify` ကဲ့သို့ နည်းလမ်း သုံးရမည်။
- **Arrow ၏ `this`** — arrow function တွင် ကိုယ်ပိုင် `this` မရှိပါ။ Object method အဖြစ် arrow သုံးလျှင် `this` သည် မျှော်လင့်သလို မဟုတ်ဘဲ အပြင် scope ၏ `this` ဖြစ်နေမည်။

## မိမိကိုယ်ကို စစ်ဆေးခြင်း — Knowledge Check

**မေးခွန်း ၁။** `NaN === NaN` နှင့် `Object.is(NaN, NaN)` ၏ ရလဒ်များ မည်သို့ ကွဲပြားသနည်း။
**အဖြေ ၁။** `NaN === NaN` သည် false ဖြစ်သည် — IEEE 754 စည်းမျဉ်းအရ NaN သည် မည်သည့်တန်ဖိုးနှင့်မျှ (မိမိကိုယ်တိုင်နှင့်ပင်) မတူပါ။ `Object.is(NaN, NaN)` သည် true ဖြစ်သည် — SameValue equality သည် NaN အချင်းချင်းကို တူညီသည်ဟု သတ်မှတ်သည်။

**မေးခွန်း ၂။** `for (var i = 0; i < 3; i++)` loop ထဲတွင် `() => i` callback သုံးခု သိမ်းပြီး loop ပြီးမှ ခေါ်လျှင် အဘယ်ကြောင့် `[3,3,3]` ရသနည်း။
**အဖြေ ၂။** `var` သည် function scope ဖြစ်၍ binding တစ်ခုတည်းသာ ရှိသည်။ Callback သုံးခုလုံးက ထို binding ကို ညွှန်းပြီး loop ပြီးချိန်တွင် `i` သည် 3 ဖြစ်နေပြီ ဖြစ်သည်။ `let` သုံးလျှင် အကြိမ်တိုင်း binding အသစ် ဖြစ်ပေါ်သဖြင့် `[0,1,2]` ရမည် ဖြစ်သည်။

**မေးခွန်း ၃။** Closure ဟူသည်မှာ အဘယ်နည်း။ Outer function ပြီးဆုံးသွားလျှင် ၎င်း၏ variable များ အဘယ်ကြောင့် ဆက်ရှိနေသနည်း။
**အဖြေ ၃။** Closure သည် မိမိ မွေးဖွားရာ lexical environment ကို မှတ်မိနေသော function ဖြစ်သည်။ Inner function က ထို environment ကို ဆက်ညွှန်းနေသမျှ garbage collector က မရှင်းလင်းနိုင်သဖြင့် variable များ memory တွင် ဆက်ရှိနေသည်။ Counter၊ once၊ debounce pattern များ၏ အခြေခံ ဖြစ်သည်။

**မေးခွန်း ၄။** `let y` ကြေညာချက် မတိုင်မီ `console.log(y)` run လျှင် မည်သို့ ဖြစ်သနည်း။ Hoisting ရှိသည်ဆိုလျှင် အဘယ်ကြောင့် error တက်သနည်း။
**အဖြေ ၄။** `ReferenceError` တက်သည်။ `let` ၏ declaration သည် scope အစတွင် မှတ်ပုံတင်ပြီး ဖြစ်သော်လည်း ကြေညာချက် စာကြောင်း မရောက်မီ TDZ ထဲတွင် ရှိနေသည်။ Hoisting သည် declaration ကိုသာ ရွှေ့ပြီး initialization ကို မရွှေ့ပါ — ဖတ်ခွင့်သည် ကြေညာချက် run ပြီးမှသာ ရသည်။

## Technical review notes

- Code ဖိုင် ၇ ခုလုံး (`comparison.js`, `conditionals.js`, `loops.js`, `functions.js`, `calculator.js`, `closure-counter.js`, `scope-hoisting.js`) ကို Node v26.10.0 ဖြင့် run စစ်ပြီး — exit code 0၊ marker (`COMPARISON-OK`, `CONDITIONALS-OK`, `LOOPS-OK`, `FUNCTIONS-OK`, `CALCULATOR-OK`, `CLOSURE-OK`, `SCOPE-OK`) အားလုံး ထွက်သည်။ ဖော်ပြထားသော output တိုင်းသည် တကယ် run ရလဒ် ဖြစ်သည်။
- `closure-counter.js` ၏ debounce demo သည် injectable fake clock ဖြင့် run သည် — real timer မသုံးသဖြင့် deterministic ဖြစ်ပြီး process သည် ချက်ချင်း ပြီးဆုံးသည် (port မဖွင့်ပါ၊ server မပါပါ)။ `setTimeout` အစစ်ဖြင့် debounce ကို module 05 တွင် လေ့လာမည်။
- `lab.py` ကို Python 3.12.14 ဖြင့် run စစ်ပြီး — `[PASS] All 4/4 exercises passed successfully.` ရသည်။ JS value model တွင် `undefined` ကို `"UNDEF"` sentinel ဖြင့် ကိုယ်စားပြုထားသည် (null နှင့် ခွဲခြားရန်)။
- သမိုင်းအချက်များ — Brendan Eich ၏ ၁၉၉၅ Netscape ရက် ၁၀ ဇာတ်ကြောင်း၊ ECMA-262 (၁၉၉၇)၊ ES2015 ၏ feature စာရင်း၊ Ryan Dahl ၏ Node.js (၂၀၀၉) — သည် ကျယ်ပြန့်စွာ မှတ်တမ်းတင်ခံထားရသည့် အချက်များ ဖြစ်သည်။ Scheme မှ first-class function ယူခဲ့သည်ဟူသော အချက်သည် Eich ကိုယ်တိုင် ပြောကြားခဲ့သည့် ဒီဇိုင်း ရင်းမြစ် ဖြစ်သည်။
- `switch` သည် `===` ဖြင့် ကိုက်ညီမှု စစ်ကြောင်းကို `calculator.js` ၏ unknown-operator case ဖြင့် သွယ်ဝိုက် စစ်ထားသည်။ Strict mode သည် ES module တွင် အလိုအလျောက် ဖြစ်သည် (`"use strict"` ထည့်စရာ မလိုပါ)။
