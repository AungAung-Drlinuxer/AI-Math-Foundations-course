# Module 01 — အဖြေများ

အောက်ပါ output အားလုံးသည် Node v26.10.0 (asdf shim) နှင့် Python 3.12.14 တွင် တကယ် run ထားသည့် ရလဒ်များ ဖြစ်သည်။ Code demo များသည် `modules/01_runtime_and_syntax/code/` မှ run ခြင်း ဖြစ်သည်။

## Exercise 1 — typeof ဇယား

`types.js` ၏ အဓိက အပိုင်း —

```javascript
const primitives = ["text", 42, true, null, undefined, Symbol("id"), 10n];
for (const value of primitives) {
  const shown = typeof value === "bigint" ? `${value}n` : String(value);
  console.log(`TYPEOF: ${shown} -> ${typeof value}`);
}
console.log("TYPEOF-OBJECT:", typeof {});
console.log("TYPEOF-ARRAY:", typeof []);
console.log("TYPEOF-FUNCTION:", typeof function () {});
console.log("NULL-QUIRK:", typeof null === "object");
```

Run command —

```bash
export PATH="$HOME/.asdf/shims:$PATH"
cd modules/01_runtime_and_syntax/code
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

typeof ဇယား — string→string, number→number, boolean→boolean, null→object (quirk), undefined→undefined, symbol→symbol, bigint→bigint, object→object, array→object, function→function။ Array စစ်ရန် `Array.isArray()` သုံးရမည်။ Lab ၏ `js_typeof()` တွင် boolean ကို int မတိုင်မီ စစ်ရသည် — Python တွင် `bool` သည် `int` ၏ subclass ဖြစ်သောကြောင့် ဖြစ်သည်။ JavaScript တွင်မူ boolean နှင့် number သည် type သီးခြား ဖြစ်သည်။

Lab ၏ exercise_1 တကယ် run ရလဒ် —

```
  typeof 'text' -> string
  typeof 42 -> number
  typeof True -> boolean
  typeof None -> object
  typeof {} -> object
  typeof [] -> object
  typeof <built-in function len> -> function
[OK] exercise_1 — typeof table passed
```

## Exercise 2 — Scope simulation

`variables.js` ၏ loop အပိုင်း —

```javascript
// The classic var loop bug: every callback shares ONE binding.
const varCallbacks = [];
for (var i = 0; i < 3; i += 1) {
  varCallbacks.push(() => i);
}
console.log("VAR-LOOP:", varCallbacks.map((fn) => fn()));

// let creates a fresh binding for each iteration.
const letCallbacks = [];
for (let j = 0; j < 3; j += 1) {
  letCallbacks.push(() => j);
}
console.log("LET-LOOP:", letCallbacks.map((fn) => fn()));
```

Run command —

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

var loop တွင် callback ၃ ခုလုံး `3` ပြသည် — binding တစ်ခုတည်း မျှသုံးပြီး loop ပြီးချိန်တွင် `i` သည် 3 ဖြစ်နေသောကြောင့် ဖြစ်သည်။ let loop တွင် iteration တိုင်း binding အသစ် ဖန်တီးသဖြင့် `0, 1, 2` မှန်ကန်စွာ ရသည်။

Lab တွင် Python ဖြင့် simulate လုပ်ထားသည် — shared dict ဖြင့် var bug၊ default argument (`lambda j=j`) ဖြင့် let ၏ per-iteration capture။ တကယ် run ရလဒ် —

```
  let: outer=10, block=99 (separate bindings)
  var loop: [3, 3, 3] (one shared binding)
  let loop: [0, 1, 2] (fresh binding per iteration)
  const object mutation allowed: retries=5
[OK] exercise_2 — scope simulation passed
```

## Exercise 3 — Reference semantics

`types.js` ၏ reference အပိုင်း —

```javascript
// Primitives are immutable: methods return NEW values.
const original = "immutable";
const upper = original.toUpperCase();
console.log("PRIMITIVE:", original, upper);

// Objects use reference semantics: two names can point to one object.
const a = { count: 1 };
const b = a;
b.count = 2;
console.log("REFERENCE:", a.count, b.count, a === b);
const c = { count: 2 };
console.log("REFERENCE-DISTINCT:", a === c);
```

တကယ် run ရလဒ် (`node src/types.js` မှ) —

```
PRIMITIVE: immutable IMMUTABLE
REFERENCE: 2 2 true
REFERENCE-DISTINCT: false
```

`b = a` သည် object ကို မကူးပါ — reference ကိုသာ ကူးသည်။ ထို့ကြောင့် `b.count = 2` လုပ်လျှင် `a.count` လည်း 2 ဖြစ်သွားပြီး `a === b` true ဖြစ်သည်။ `c` သည် content တူသော်လည်း object သီးခြား ဖြစ်သဖြင့် `a === c` false ဖြစ်သည်။ Primitive string သည် immutable ဖြစ်သဖြင့် `.toUpperCase()` သည် value အသစ် ပြန်ပေးပြီး မူရင်း မပြောင်းပါ။

Lab ၏ exercise_3 တကယ် run ရလဒ် (deep copy ဖြင့် reference ဖြတ်တောက်ခြင်းပါ) —

```
  reference: a.count=2, b.count=2, a is b -> True
  distinct objects with equal contents: a is c -> False
  primitive: original='immutable', upper='IMMUTABLE'
  deep copy isolated: a.count=2, deep.count=99
[OK] exercise_3 — reference semantics passed
```

`copy.deepcopy()` သည် JavaScript ၏ `structuredClone` နှင့် တူညီသည့် သဘောတရား ဖြစ်သည် — object အသစ် ဖန်တီးပြီး reference ဖြတ်တောက်သည်။

## Exercise 4 — Coercion ဇယားနှင့် calculator checkpoint

`operators.js` ၏ အဓိက အပိုင်း —

```javascript
console.log("PLUS-TRAP:", "3" + 4);
console.log("MINUS:", "3" - 4);
console.log("EXPLICIT:", Number("3") + 4);
console.log("LOOSE:", 1 == "1");
console.log("STRICT:", 1 === "1");
console.log("NULLISH:", 0 ?? "fallback");
console.log("OR-ZERO:", 0 || "fallback");
```

Run command —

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

Calculator checkpoint — `calculator.js` သည် `validate.js` မှ `validateNumber` ကို import လုပ်သည် —

```javascript
import { validateNumber } from "./validate.js";

function add(a, b) {
  return validateNumber(a, "a") + validateNumber(b, "b");
}

console.log("ADD:", add(3, 4));

try {
  add("3", 4); // a string must be rejected, not silently coerced
} catch (err) {
  console.log("REJECTED:", err.message);
}

const payload = JSON.parse('{"a": "3", "b": 4}');
console.log("JSON-TYPES:", typeof payload.a, typeof payload.b);
console.log("CONVERTED:", add(Number(payload.a), payload.b));
```

Run command —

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

JSON payload ထဲတွင် `"a"` သည် string `"3"` ဖြစ်နေသည် — `Number()` ဖြင့် explicit ပြောင်းပြီးမှ ပေါင်းရသည်။ ဤသည်မှာ MCP tool argument validation ၏ အသေးစား နမူနာ ဖြစ်သည်။

Lab ၏ exercise_4 တကယ် run ရလဒ် —

```
  '3' + 4 = '34'
  3 + 4 = 7
  'a' + 'b' = 'ab'
  '3' - 4 = -1.0
  1 == '1' -> True (loose), 1 === '1' -> False (strict)
  truthiness: '' -> False, '0' -> True, 0 -> False
[OK] exercise_4 — coercion table passed
```

## Lab အပြည့် run ရလဒ်

```bash
python3 modules/01_runtime_and_syntax/lab.py
```

တကယ် run ရလဒ် —

```
  typeof 'text' -> string
  typeof 42 -> number
  typeof True -> boolean
  typeof None -> object
  typeof {} -> object
  typeof [] -> object
  typeof <built-in function len> -> function
[OK] exercise_1 — typeof table passed
  let: outer=10, block=99 (separate bindings)
  var loop: [3, 3, 3] (one shared binding)
  let loop: [0, 1, 2] (fresh binding per iteration)
  const object mutation allowed: retries=5
[OK] exercise_2 — scope simulation passed
  reference: a.count=2, b.count=2, a is b -> True
  distinct objects with equal contents: a is c -> False
  primitive: original='immutable', upper='IMMUTABLE'
  deep copy isolated: a.count=2, deep.count=99
[OK] exercise_3 — reference semantics passed
  '3' + 4 = '34'
  3 + 4 = 7
  'a' + 'b' = 'ab'
  '3' - 4 = -1.0
  1 == '1' -> True (loose), 1 === '1' -> False (strict)
  truthiness: '' -> False, '0' -> True, 0 -> False
[OK] exercise_4 — coercion table passed
[PASS] All 4/4 exercises passed successfully.
```

Exit code သည် 0 ဖြစ်သည်။ Lab သည် standard library သာ သုံးပြီး network မလိုပါ။

## ဖြည့်စွက် run ရလဒ်များ — run နည်းများနှင့် error များ

Node REPL (`node -i`) တွင် expression များ ရိုက်ထည့်သည့် တကယ် run ရလဒ် —

```
Welcome to Node.js v26.10.0.
Type ".help" for more information.
> 5
> undefined
> 20
```

(`2 + 3` → 5, `const x = 10` → undefined, `x * 2` → 20)

`node -e` one-liner —

```bash
node -e 'console.log("REPL-STYLE: 2 + 3 =", 2 + 3);'
```

```
REPL-STYLE: 2 + 3 = 5
```

Syntax error — parse အဆင့်တွင် ရပ်သည် (code တစ်ကြောင်းမှ မ run) —

```bash
node -e 'const broken = ;'
```

```
[eval]:1
const broken = ;
               ^
Expression expected

SyntaxError: Unexpected token ';'
    at makeContextifyScript (node:internal/vm:194:14)
    at compileScript (node:internal/process/execution:422:10)
    at evalTypeScript (node:internal/process/execution:294:22)
    at node:internal/main/eval_string:71:3

Node.js v26.10.0
```

(exit code 1 — parse အဆင့်တွင် ရပ်သဖြင့် code တစ်ကြောင်းမှ မ run ပါ)

Strict mode — ကြေညာမထားသည့် variable assign လုပ်လျှင် ReferenceError —

```bash
node -e '"use strict"; undeclared = 5;'
```

```
[eval]:1
"use strict"; undeclared = 5;
                         ^

ReferenceError: undeclared is not defined
    at [eval]:1:26
    at runScriptInThisContext (node:internal/vm:219:10)
    at node:internal/process/execution:485:12
    at [eval]-wrapper:6:24
    at runScriptInContext (node:internal/process/execution:483:60)
    at evalFunction (node:internal/process/execution:317:30)
    at evalTypeScript (node:internal/process/execution:329:3)
    at node:internal/main/eval_string:71:3

Node.js v26.10.0
```

(exit code 1)

Sloppy mode — တူညီသည့် code ဖြစ်သော်လည်း global variable အဖြစ် လက်ခံသည် —

```bash
node -e 'undeclared = 5; console.log("SLOPPY-GLOBAL:", undeclared);'
```

```
SLOPPY-GLOBAL: 5
```

(exit code 0 — ဤအပြုအမူသည် bug ၏ အရင်းအမြစ် ဖြစ်သဖြင့် strict mode/ESM ကို သုံးရမည်)

Multi-paradigm demo —

```bash
node src/multi-paradigm.js
```

```
PROCEDURAL: Hello, MCP
FUNCTIONAL: [ 20, 40 ]
OOP: 2
MULTI-PARADIGM-OK
```
