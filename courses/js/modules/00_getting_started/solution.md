# Module 00 — အဖြေများ

အောက်ပါ output အားလုံးသည် Node v26.10.0 (asdf shim) နှင့် Python 3.12.14 တွင် တကယ် run ထားသည့် ရလဒ်များ ဖြစ်သည်။ Command တိုင်းသည် repo root (`~/Documents/JavaScript-Foundations-course`) မှ run ခြင်း ဖြစ်သည်။

## Exercise 1 — Course ၏ inventory

Node ဖြင့် တွက်ချက်သည့် နည်း —

```javascript
const lessons = { m00: 5, m01: 5, m02: 5, m03: 5, m04: 5, m05: 5 };
const modules = Object.keys(lessons).length;
const total = Object.values(lessons).reduce((a, b) => a + b, 0);
console.log("MODULES:", modules);
console.log("LESSONS:", total);
console.log("EXERCISES:", modules * 4);
console.log("LABS:", modules);
```

Run command —

```bash
export PATH="$HOME/.asdf/shims:$PATH"
node -e 'const lessons={m00:5,m01:5,m02:5,m03:5,m04:5,m05:5};const modules=Object.keys(lessons).length;const total=Object.values(lessons).reduce((a,b)=>a+b,0);console.log("MODULES:",modules);console.log("LESSONS:",total);console.log("EXERCISES:",modules*4);console.log("LABS:",modules);'
```

တကယ် run ရလဒ် —

```
MODULES: 6
LESSONS: 30
EXERCISES: 24
LABS: 6
```

Lesson ၃၀ သည် source syllabus ၏ ၂၅ ခုနှင့် ဤ module ၏ အဖွင့် ၅ ခု ပေါင်းလဒ် ဖြစ်သည်။

## Exercise 2 — သင်ယူမှု လမ်းကြောင်း

Prerequisite dependency ကို ဖြေရှင်းသည့် နည်း — module တစ်ခုစီသည် ၎င်းမတိုင်မီ module အားလုံး completed ဖြစ်မှ ရွေးထုတ်ခံရသည်။

```javascript
const modules = [
  "00_getting_started",
  "01_runtime_and_syntax",
  "02_control_flow_and_functions",
  "03_data_and_objects",
  "04_async_javascript",
  "05_modern_patterns",
];
const completed = [];
const remaining = [...modules];
const order = [];
while (remaining.length > 0) {
  const ready = remaining.filter((m) =>
    modules.slice(0, modules.indexOf(m)).every((p) => completed.includes(p))
  );
  const next = ready[0];
  order.push(next);
  completed.push(next);
  remaining.splice(remaining.indexOf(next), 1);
}
console.log("ORDER:", order.map((m) => m.slice(0, 2)).join(" -> "));
console.log("NEXT-COURSE: MCP Full Course (TypeScript prerequisites)");
```

တကယ် run ရလဒ် —

```
ORDER: 00 -> 01 -> 02 -> 03 -> 04 -> 05
NEXT-COURSE: MCP Full Course (TypeScript prerequisites)
```

Ready စာရင်း ဗလာ ဖြစ်လျှင် dependency cycle ရှိသည်ဟု ဆိုလိုသည်။ ဤလမ်းကြောင်းတွင် cycle မရှိပါ။ Module 05 ပြီးလျှင် MCP Full Course ၏ module 01_prerequisites (TypeScript) ဆီသို့ ဆက်သွားရမည်။

## Exercise 3 — Environment လိုအပ်ချက်များ

Version စစ်သည့် နည်း — major number ကို ထုတ်ယူပြီး 18 နှင့် နှိုင်းယှဉ်ခြင်း ဖြစ်သည်။

```bash
node --version
node modules/00_getting_started/check_environment.js
```

တကယ် run ရလဒ် —

```
v26.10.0
PASS: node-version (found 26.10.0, need 18 or newer)
PASS: fetch (global fetch is built in from Node 18)
PASS: structuredClone (global structuredClone is built in)
PASS: bigint (bigint literals are supported)
PASS: json (JSON round-trip works)
ENV-OK
```

Lab ၏ `exercise_3()` သည် version နမူနာ ၄ ခုကို Python ဖြင့် စစ်သည် —

```
  v16.20.2: TOO OLD (major 16)
  v18.20.4: OK (major 18)
  v20.11.1: OK (major 20)
  v26.10.0: OK (major 26)
  built-in APIs needed: fetch, setTimeout, structuredClone
[OK] exercise_3 — environment requirements passed
```

v16 တွင် `fetch` နှင့် `structuredClone` built-in မရှိသဖြင့် TOO OLD ဖြစ်သည်။ v18 အထက်တွင် ရှိသည်။

## Exercise 4 — Source code setup

Package.json ကို ဖတ်စစ်သည့် နည်း —

```javascript
const fs = require("node:fs");
const pkg = JSON.parse(
  fs.readFileSync("modules/01_runtime_and_syntax/code/package.json", "utf8")
);
console.log("NAME:", pkg.name);
console.log("TYPE:", pkg.type);
console.log("DEPS:", Object.keys(pkg.dependencies ?? {}).length);
console.log("SETUP-OK");
```

တကယ် run ရလဒ် —

```
NAME: js-foundations-01
TYPE: module
DEPS: 0
SETUP-OK
```

`type: module` ရှိသဖြင့် ES module (import/export) ကို သုံးနိုင်သည်။ Dependency 0 ဖြစ်သဖြင့် npm install မလိုပါ။ Lab ၏ `exercise_4()` သည် ဖိုင်စာရင်းကိုပါ စစ်သည် —

```
  package.json: name=js-foundations-01, type=module, dependencies=0
  module 01 code/src files: 8 (calculator.js, environments.js, hello.js, multi-paradigm.js, operators.js, types.js, validate.js, variables.js)
[OK] exercise_4 — source code setup passed
```

## Lab အပြည့် run ရလဒ်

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

Exit code သည် 0 ဖြစ်သည်။ Lab သည် standard library သာ သုံးပြီး network မလိုပါ။ Exercise 4 သည် module 01 ၏ code ဖိုင်များကို filesystem မှ ဖတ်စစ်သဖြင့် module 01 ရေးပြီးမှ run ရမည်။
