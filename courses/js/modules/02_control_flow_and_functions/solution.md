# Module 02 — Solutions

အဖြေ ၄ ခုစလုံးသည် `lab.py` (Python simulate) နှင့် `code/src/` (တကယ့် JavaScript) တွင် run စစ်ပြီး ဖြစ်သည်။ ဖော်ပြထားသော output တိုင်းသည် Node v26.10.0 နှင့် Python 3.12.14 ၏ တကယ် run ရလဒ် ဖြစ်သည်။ မိမိ အဖြေနှင့် နှိုင်းယှဉ်ပြီးမှ ဤဖိုင်ကို ကြည့်ရန် အကြံပြုသည်။

## Exercise 1 — equality and comparison rules

JavaScript ၏ equality စည်းမျဉ်းများကို Python ဖြင့် simulate သည့် အဓိက အစိတ်အပိုင်း (`lab.py` မှ) —

```python
# JS value model for this lab:
#   None       -> null
#   "UNDEF"    -> undefined (sentinel, so it differs from null)
#   float nan  -> NaN
#   dict/list  -> objects (identity matters)
UNDEF = "UNDEF"


def js_typeof(v):
    if v is UNDEF:
        return "undefined"
    if v is None:
        return "object"  # JS quirk: typeof null === "object"
    if isinstance(v, bool):
        return "boolean"
    if isinstance(v, (int, float)):
        return "number"
    if isinstance(v, str):
        return "string"
    if callable(v):
        return "function"
    return "object"


def js_strict_eq(a, b):
    """=== : no coercion. NaN never equals anything; -0 === 0 is True."""
    if isinstance(a, float) and math.isnan(a):
        return False
    if isinstance(b, float) and math.isnan(b):
        return False
    if js_typeof(a) != js_typeof(b):
        return False
    if js_typeof(a) == "object" or js_typeof(a) == "function":
        return a is b  # reference identity
    if a is UNDEF or b is UNDEF:
        return a is b
    return a == b


def js_object_is(a, b):
    """Object.is : SameValue. NaN equals NaN; -0 differs from 0."""
    a_nan = isinstance(a, float) and math.isnan(a)
    b_nan = isinstance(b, float) and math.isnan(b)
    if a_nan or b_nan:
        return a_nan and b_nan
    if isinstance(a, (int, float)) and isinstance(b, (int, float)) and a == 0 and b == 0:
        return math.copysign(1, a) == math.copysign(1, b)
    return js_strict_eq(a, b)
```

JavaScript ဖက်တွင် `code/src/comparison.js` သည် ဤစည်းမျဉ်းများကို တိုက်ရိုက် ပြသည် —

```javascript
function line(label, value) {
  console.log(`${label.padEnd(30)} -> ${value}`);
}
```

Strict equality၊ Object.is၊ reference equality အပိုင်းများ —

```javascript
// 1. Strict equality — type must match, no coercion
line('1 === "1"', 1 === "1");
line("0 === false", 0 === false);
line("null === undefined", null === undefined);
line('"" === 0', "" === 0);
```

```javascript
// 3. Object.is — SameValue: NaN equals NaN, -0 differs from 0
line("Object.is(NaN, NaN)", Object.is(NaN, NaN));
line("NaN === NaN", NaN === NaN);
line("Object.is(0, -0)", Object.is(0, -0));
line("0 === -0", 0 === -0);
```

```javascript
// 4. Reference equality — objects compare by identity, not contents
const a = { id: 1 };
const b = { id: 1 };
const c = a;
line("{id:1} === {id:1}", a === b);
line("a === c (same reference)", a === c);
```

Run command —

```bash
export PATH="$HOME/.asdf/shims:$PATH"
cd modules/02_control_flow_and_functions/code
node src/comparison.js
```

တကယ် run ရလဒ် —

```text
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

Python lab ၏ တကယ် run ရလဒ် —

```text
  strict: 1 === '1' False, 0 === false False, null === undefined False
  strict: NaN === NaN False, 0 === -0 True
  loose: 1 == '1' True, null == undefined True, 0 == false True
  Object.is: NaN/NaN True, 0/-0 False
  references: {id:1} === {id:1} False, a === c True
[OK] exercise_1 — equality and comparison rules passed
```

အဓိက အချက် — `===` သည် type မတူလျှင် ချက်ချင်း false ဖြစ်သည်။ `Object.is` သည် NaN နှစ်ခုကို တူညီသည်ဟု သတ်မှတ်ပြီး `0`/`-0` ကို ခွဲခြားသည်။ Object နှစ်ခုသည် contents တူသော်လည်း reference မတူလျှင် false ဖြစ်သည်။

## Exercise 2 — calculator dispatch and guards

`code/src/calculator.js` ၏ အဓိက function —

```javascript
// Function declaration — hoisted, so it is callable before its definition
assert.equal(calculate("add", 2, 3).value, 5);
```

Guard clause နှင့် switch dispatch —

```javascript
function isNumber(value) {
  return typeof value === "number" && Number.isFinite(value);
}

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

ဖိုင်၏ အစတွင် `assert.equal(calculate("add", 2, 3).value, 5);` ကို ကြေညာချက် မတိုင်မီ ခေါ်ထားသည် — function declaration သည် hoisted ဖြစ်ကြောင်း သက်သေပြခြင်း ဖြစ်သည်။

```bash
cd modules/02_control_flow_and_functions/code && node src/calculator.js
```

တကယ် run ရလဒ် —

```text
add(7, 5) = 12
subtract(9, 4) = 5
multiply(6, 7) = 42
divide(10, 4) = 2.5
divide(5, 0) = ERROR division by zero
add("3", 4) = ERROR operands must be finite numbers
power(2, 8) = ERROR unknown operator: power
CALCULATOR-OK
```

Python lab ၏ တကယ် run ရလဒ် —

```text
  add(7, 5) = 12
  subtract(9, 4) = 5
  multiply(6, 7) = 42
  divide(10, 4) = 2.5
  divide(5, 0) = ERROR division by zero
  add('3', 4) = ERROR operands must be finite numbers
  power(2, 8) = ERROR unknown operator: power
[OK] exercise_2 — calculator dispatch and guards passed
```

အဓိက အချက် — guard clause သည် function အစတွင် input စစ်ပြီး early return လုပ်သည်။ Case တိုင်းတွင် `return` ရှိသဖြင့် fall-through မဖြစ်ပါ။ `add("3", 4)` သည် error ဖြစ်သည် — `typeof "3" === "number"` သည် false ဖြစ်သောကြောင့် ဖြစ်သည်။

## Exercise 3 — closures: counter and once

`code/src/closure-counter.js` ၏ counter factory နှင့် once —

```javascript
function createCounter(start = 0) {
  let count = start; // private state — only the returned functions can see it
  return {
    increment: () => {
      count += 1;
      return count;
    },
    decrement: () => {
      count -= 1;
      return count;
    },
    value: () => count,
    reset: () => {
      count = start;
      return count;
    },
  };
}
```

`once` — closure က wrapped function run ပြီးမပြေး စောင့်မှတ်သည် —

```javascript
// once — the closure remembers whether the wrapped function already ran
function once(fn) {
  let called = false;
  let result;
  return (...args) => {
    if (!called) {
      called = true;
      result = fn(...args);
    }
    return result;
  };
}
```

```bash
cd modules/02_control_flow_and_functions/code && node src/closure-counter.js
```

တကယ် run ရလဒ် —

```text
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

Python lab သည် `nonlocal` ဖြင့် ဤပုံစံကို simulate လုပ်သည် —

```python
    def create_counter(start=0):
        count = start  # captured by the inner functions (nonlocal = JS let)

        def increment():
            nonlocal count
            count += 1
            return count

        def value():
            return count

        def reset():
            nonlocal count
            count = start
            return count

        return {"increment": increment, "value": value, "reset": reset}
```

Python lab ၏ တကယ် run ရလဒ် —

```text
  counter a: 10 -> 11 -> 12, reset -> 10
  counter b: independent, first increment -> 1
  once: two calls, body ran 1 time
  makeAdder(5)(3) -> 8 (closure remembers x)
[OK] exercise_3 — closures passed
```

အဓိက အချက် — factory ခေါ်ဆိုမှုတိုင်းတွင် environment အသစ် ဖြစ်ပေါ်သဖြင့် counter `a` နှင့် `b` လွတ်လပ်စွာ ရေတွက်သည်။ `once` သည် `called`/`result` ကို closure ထဲ မှတ်ထားသဖြင့် ကိုယ်ထည် တစ်ကြိမ်သာ run သည်။ Debounce preview သည် injectable fake clock ဖြင့် run သဖြင့် `["c"]` တစ်ခုသာ ထွက်သည် — ခေါ်ဆိုမှု သုံးခုမှ နောက်ဆုံးတစ်ခုကိုသာ ပို့ခြင်း ဖြစ်သည်။

## Exercise 4 — hoisting, TDZ, scope chain, loop bindings

`code/src/scope-hoisting.js` ၏ အဓိက အစိတ်အပိုင်း —

```javascript
// 1. Function declarations are hoisted — callable before the definition
console.log(`hoisted() before definition -> ${hoisted()}`);
function hoisted() {
  return "function declaration";
}

// 2. var is hoisted and initialized with undefined
console.log(`typeof x before var x       -> ${typeof x}`);
var x = 1;
assert.equal(x, 1);

// 3. let stays in the Temporal Dead Zone until its declaration runs
let tdzName = "";
try {
  console.log(y);
  let y = 2;
} catch (err) {
  tdzName = err.constructor.name;
}
console.log(`let access in TDZ           -> ${tdzName}`);
assert.equal(tdzName, "ReferenceError");
```

Classic loop bug အပိုင်း —

```javascript
// 6. The classic loop bug — var shares one binding, let creates one per turn
const varCallbacks = [];
for (var i = 0; i < 3; i += 1) {
  varCallbacks.push(() => i);
}
const letCallbacks = [];
for (let j = 0; j < 3; j += 1) {
  letCallbacks.push(() => j);
}
const varResults = varCallbacks.map((fn) => fn());
const letResults = letCallbacks.map((fn) => fn());
console.log(`var loop callbacks          -> ${JSON.stringify(varResults)}`);
console.log(`let loop callbacks          -> ${JSON.stringify(letResults)}`);
```

```bash
cd modules/02_control_flow_and_functions/code && node src/scope-hoisting.js
```

တကယ် run ရလဒ် —

```text
hoisted() before definition -> function declaration
typeof x before var x       -> undefined
let access in TDZ           -> ReferenceError
const expression in TDZ     -> ReferenceError
scope chain lookup          -> outer
var loop callbacks          -> [3,3,3]
let loop callbacks          -> [0,1,2]
SCOPE-OK
```

Python lab သည် scope chain ကို dict list ဖြင့်၊ var loop bug ကို shared dict ဖြင့် simulate လုပ်သည် —

```python
    # Scope chain: list of dicts, innermost first. Lookup walks outward.
    def lookup(chain, name):
        for scope in chain:
            if name in scope:
                return scope[name]
        raise KeyError(f"{name} is not defined")
```

Var loop bug နှင့် let loop ကို shared dict ဖြင့် simulate လုပ်သည် —

```python
    # var loop bug: ONE shared binding; callbacks read it after the loop ends.
    shared = {"i": 0}
    var_callbacks = [lambda: shared["i"] for _ in range(3)]
    for i in range(3):
        shared["i"] = i
    shared["i"] = 3  # loop exit value
    var_results = [fn() for fn in var_callbacks]
    assert var_results == [3, 3, 3]

    # let loop: a FRESH binding per iteration — each closure captures its own.
    let_results = [(lambda j=j: j)() for j in range(3)]
    assert let_results == [0, 1, 2]
```

Python lab ၏ တကယ် run ရလဒ် —

```text
  scope chain: nearest binding wins (inner over outer over global)
  hoisting: var -> undefined, function -> callable, let -> TDZ until line runs
  var loop callbacks -> [3, 3, 3] (shared binding)
  let loop callbacks -> [0, 1, 2] (fresh binding per turn)
[OK] exercise_4 — hoisting, TDZ, scope chain, loop bindings passed
```

Lab နှစ်ခုလုံး၏ နောက်ဆုံးလိုင်း —

```bash
python3 modules/02_control_flow_and_functions/lab.py
```

```text
[PASS] All 4/4 exercises passed successfully.
```

အဓိက အချက် — hoisting သည် declaration ကိုသာ ရွှေ့ပြီး initialization ကို မရွှေ့ပါ။ `var` သည် `undefined` ဖြင့် ရရှိသည်၊ function declaration သည် ကိုယ်ထည်အပြည့် ရရှိသည်၊ `let`/`const` သည် TDZ ထဲတွင် ရှိနေ၍ ဖတ်လျှင် `ReferenceError` တက်သည်။ Var loop ၏ `[3,3,3]` သည် binding တစ်ခုတည်း မျှသုံးခြင်း၏ ရလဒ် ဖြစ်ပြီး `let` loop ၏ `[0,1,2]` သည် အကြိမ်တိုင်း binding အသစ် ရခြင်း၏ ရလဒ် ဖြစ်သည်။
