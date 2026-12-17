# Module 18 — Async နှင့် Promise ကို Type ပေးခြင်း

> Source lesson — https://acedevhub.com/learn/typescript/typing-async-and-promises
> ရည်ညွှန်း — TypeScript Handbook, "Generics" နှင့် MDN, "Using promises"

JavaScript ဖြင့် ရေးထားသော async code သည် run ချိန်တွင် Promise resolution နှင့်
rejection များဖြင့် အလုပ်လုပ်သည်။ TypeScript သည် ထို Promise ၏ အတွင်းတန်ဖိုးကို
`Promise<T>` ၏ type parameter အဖြစ် မှတ်တမ်းတင်သဖြင့် `await` ပြီးနောက် ရလာသော
တန်ဖိုးကို type-safe ဖြစ်စေသည်။ ဤ module တွင် `Promise<T>`၏ အဓိပ္ပာယ်၊ `await` ၏
unwrap လုပ်ပုံ၊ `Promise.all` ၏ tuple type၊ rejection ကို `unknown` အဖြစ်
ကိုင်တွယ်ခြင်းနှင့် result union ဖြင့် typed error path တည်ဆောက်ခြင်းကို
လေ့လာမည်။

## ၁။ ပြဿနာ — `await` မလုပ်သော Promise သည် အလုပ်မလုပ်သေးပါ

`async` function ကို ခေါ်လိုက်လျှင် ၎င်း၏ body သည် run သည်။ သို့သော် ရလဒ်ကို
`await` သို့မဟုတ် `.then()` ဖြင့် မဖော်မထုတ်သေးလျှင် ရရှိသည်မှာ တန်ဖိုးမဟုတ်ဘဲ
Promise object ဖြစ်သည်။ JavaScript တွင် ထို object ကို စာသားအဖြစ် သုံးလျှင်
အမှား မပေါ်ဘဲ အဓိပ္ပာယ်မရှိသော စာသား ထွက်လာသည်။

```js
// load.js — JavaScript, type မရှိ
async function loadName(id) {
  return `user-${id}`;
}

function show(id) {
  const name = loadName(id);
  return `Hello, ${name}`;
}

console.log(show(1));
// → Hello, [object Promise]
```

`show` သည် Promise ကို စာသားထဲ ထည့်လိုက်သဖြင့် `[object Promise]` ထွက်လာသည်။
ဤအမှားကို ဖမ်းရန် function ၏ return type ကို မှတ်တမ်းတင်ထားရမည်။ TypeScript
တွင် `async` function သည် အမြဲ `Promise<T>` ပြန်ကြောင်း compiler က သိသည်။
ထို့ကြောင့် Promise ကို ရိုးရိုး `number` သို့မဟုတ် `string` နေရာတွင် သုံးလျှင်
compile error ဖြစ်သည်။

`Promise<number>` ကို `number` variable ထဲ assign လုပ်လျှင် အောက်ပါ error ပေါ်သည်။

```ts
async function load(): Promise<number> {
  return 1;
}

async function bug(): Promise<number> {
  const value: number = load();
  // error TS2322: Type 'Promise<number>' is not assignable to type 'number'.
  return value;
}
```

ဒုတိယ ပြဿနာမှာ rejection ဖြစ်သည်။ `try` / `catch` ထဲတွင် catch variable ၏ type
သည် `unknown` ဖြစ်သဖြင့် `error.message` ကို တိုက်ရိုက် ဖတ်၍ မရပါ။

```ts
async function run(): Promise<void> {
  try {
    await load();
  } catch (error) {
    console.log(error.message);
    // error TS18046: 'error' is of type 'unknown'.
  }
}
```

တတိယ ပြဿနာမှာ Promise များကို စုစည်းစောင့်သည့် နေရာတွင် type ပျောက်သွားခြင်း
ဖြစ်သည်။ `Promise.all` ကို array variable ဖြင့် ခေါ်လျှင် ရလဒ်သည် tuple မဟုတ်ဘဲ
`(string | number)[]` ဖြစ်သွားသည်။ ထို အချက်ကို နောက်ပိုင်း ပိုင်းတွင် ပြမည်။

## ၂။ `Promise<T>` — type parameter သည် resolve ဖြစ်သော တန်ဖိုး၏ type

`Promise<T>` သည် generic type တစ်ခု ဖြစ်သည်။ Type parameter `T` သည် Promise
resolve ဖြစ်သောအခါ ရလာမည့် တန်ဖိုး၏ type ကို ဖော်ပြသည်။ `Promise<string>` သည်
စာသားတစ်ခုဖြင့် resolve ဖြစ်မည့် Promise ဖြစ်ပြီး `Promise<void>` သည် အသုံးဝင်သော
တန်ဖိုး မပါဘဲ resolve ဖြစ်သည့် operation (ဥပမာ log ရေးခြင်း) ကို ဖော်ပြသည်။
`Promise<never>` သည် resolve မဖြစ်နိုင်ဘဲ အမြဲ reject လုပ်သော operation ကို
ဖော်ပြသည်။

`async` function တစ်ခုကို ရေးလျှင် TypeScript သည် return statement များမှ `T` ကို
အလိုအလျောက် တွက်ချက်ပြီး return type ကို `Promise<T>` ဖြစ်စေသည်။ ရိုးရိုးတန်ဖိုး
ပြန်လျှင်လည်း runtime က Promise အဖြစ် ထုပ်ပိုးသည်။

```ts
async function loadCount(): Promise<number> {
  return 3;
}

const pending = loadCount();
console.log(pending instanceof Promise, typeof pending.then);
// → true function

const value = await pending;
console.log(value);
// → 3
```

Annotation မရှိသော async function ကိုလည်း inference က `Promise<number>` ဟု
သိသည်။ ထို Promise ကို `Promise<number>` type ရှိသော variable ထဲ ထည့်နိုင်သည်။

```ts
async function inferred() {
  return 3;
}

const check: Promise<number> = inferred();
console.log(typeof check.then);
// → function
```

Export လုပ်သော function များတွင် `Promise<T>` ကို တိုက်ရိုက် ရေးထားသင့်သည်။
ထိုသို့ရေးထားခြင်းသည် "ဤ function သည် ဘာကို resolve လုပ်မည်" ဆိုသည့် စာချုပ်ကို
ဖတ်ရှုသူအား တိုက်ရိုက် ပြသသည်။ Module 11 တွင် ဖော်ပြခဲ့သည့်အတိုင်း exported
function ၏ return type ကို explicit ရေးခြင်းသည် API ကို တည်ငြိမ်စေသည်။

Error ကိုင်တွယ်သည့် နည်းလမ်းများကို နှိုင်းယှဉ်ကြည့်ပါ။

| နည်းလမ်း | error ရောက်လာပုံ | catch ထဲတွင် type | သင့်တော်သော နေရာ |
|---|---|---|---|
| `try` / `catch` | `throw` သို့မဟုတ် rejection | `unknown` — narrow လုပ်ရမည် | မမျှော်လင့်သော failure (network, IO) |
| result union | return တန်ဖိုးအဖြစ် | `{ ok: false; error: string }` | မျှော်လင့်နိုင်သော failure (validation, not found) |
| `.catch()` chain | Promise chain ၏ နောက်ဆုံး | `any` (annotation မရှိလျှင်) | ရှိပြီးသား `.then()` code |
| `Promise.allSettled` | element တစ်ခုချင်း `status` | `PromiseSettledResult<T>` | batch တွင် တစ်ခု မအောင်မြင်လျှင် ကျန်ကို ထိန်းသိမ်းရန် |

**Figure 1 — async function ၏ ရလဒ်နှင့် rejection ကို ခွဲခြားပုံ**

```mermaid
flowchart TD
  A["async function ကို ခေါ်ခြင်း"] --> B["Promise T (pending)"]
  B -->|"resolve(value)"| C["fulfilled Promise"]
  B -->|"reject(error)"| D["rejected Promise"]
  C --> E["await ပြီးနောက် T"]
  E --> F["T အပေါ် type-safe operation"]
  D --> G["try / catch ထဲတွင် unknown"]
  G --> H{"error instanceof Error ?"}
  H -->|"yes"| I["error.message"]
  H -->|"no"| J["fallback စာသား"]
```

ပုံရှင်းလင်းချက်။ ဤပုံသည် `async` function တစ်ခု ခေါ်သည်နှင့် Promise ဖြစ်ပေါ်ပြီး
လမ်းကြောင်း နှစ်ခုသို့ ခွဲသွားသည်ကို ပြသည်။ resolve ဖြစ်လျှင် `await` သည်
`Promise<T>` ကို `T` သို့ unwrap လုပ်သဖြင့် ထို type အပေါ် type-safe operation
လုပ်နိုင်သည်။ reject ဖြစ်လျှင် ရလဒ်သည် `catch` block သို့ ရောက်ပြီး ထို နေရာတွင်
error ၏ type သည် `unknown` ဖြစ်သည်။ ထို့ကြောင့် `instanceof Error` ကဲ့သို့သော
စစ်ဆေးမှုဖြင့် narrow မလုပ်မီ `message` ကို မဖတ်ရ။

## ၃။ `await` က `Promise<T>` ကို unwrap လုပ်ခြင်း

`await` သည် `Promise<T>` ကို `T` သို့ ပြောင်းပေးသည်။ `Promise<number | null>` ကို
`await` လုပ်လျှင် ရလာသည့် တန်ဖိုးသည် `number | null` ဖြစ်သည်။ ထို့ကြောင့်
`await` ပြီးနောက်တွင်သာ union ကို narrowing လုပ်နိုင်သည်။ `await` မလုပ်ဘဲ
narrowing လုပ်ရန် ကြိုးစားလျှင် Promise object ပေါ်တွင် `=== null` စစ်ဆေးခြင်းသည်
အဓိပ္ပာယ်မရှိပါ။

```ts
async function findUser(id: number): Promise<{ name: string } | null> {
  return id === 1 ? { name: "Ada" } : null;
}

const missing = await findUser(2);
console.log(missing === null ? "not found" : missing.name);
// → not found

const found = await findUser(1);
console.log(found === null ? "not found" : found.name);
// → Ada
```

`await` သည် Promise မဟုတ်သော တန်ဖိုးပေါ်တွင်လည်း သုံးနိုင်သည်။ ထို အခြေအနေတွင်
တန်ဖိုးသည် Promise အဖြစ် ချက်ချင်း resolve ဖြစ်ပြီး `await` က ပြန်ထုတ်ပေးသည်။
Runtime နှင့် type နှစ်ခုလုံးတွင် ရလဒ်မှာ တူညီသည်။

```ts
async function wrapped(value: number): Promise<string> {
  const direct = await Promise.resolve(value);
  const extra = await Promise.resolve("x");
  return `${direct}-${extra}`;
}

console.log(await wrapped(5));
// → 5-x
```

`await` ကို `async` function ထဲတွင်သာ သုံးနိုင်သည်။ ဤ course ၏ lab များသည် ESM
module ဖြစ်ပြီး top-level `await` ကို Node က ပံ့ပိုးသဖြင့် ဥပမာများတွင် module
အဆင့်တွင် `await` ရေးထားသည်။

## ၄။ `Promise.all` နှင့် tuple type

`Promise.all` သည် Promise array ကို လက်ခံပြီး အားလုံး resolve ဖြစ်သောအခါ
ရလဒ်များ၏ array တစ်ခုကို resolve လုပ်သည်။ TypeScript သည် array literal ကို
တိုက်ရိုက် ပေးသောအခါ element တစ်ခုချင်း၏ type ကို tuple အဖြစ် ထိန်းသိမ်းသည်။
`[Promise<string>, Promise<number>]` သည် `Promise<[string, number]>` ဖြစ်လာသည်။

```ts
async function fetchName(id: number): Promise<string> {
  return `user-${id}`;
}

async function fetchScore(id: number): Promise<number> {
  return id * 10;
}

const [name, score] = await Promise.all([fetchName(2), fetchScore(2)]);
console.log(name, score);
// → user-2 20

const pair: [string, number] = await Promise.all([fetchName(2), fetchScore(2)]);
console.log(pair[0], pair[1]);
// → user-2 20
```

`name` သည် `string`, `score` သည် `number` ဖြစ်ကြောင်း compiler က သိသဖြင့်
`name.toUpperCase()` သို့မဟုတ် `score.toFixed(1)` ကို စစ်ဆေးမှုမလိုဘဲ ခေါ်နိုင်သည်။

**Figure 2 — `Promise.all` က Promise များကို တစ်ပြိုင်နက် စောင့်ပြီး tuple ပြန်ပေးပုံ**

```mermaid
sequenceDiagram
    participant C as Caller
    participant N as fetchName
    participant S as fetchScore
    participant A as Promise.all
    C->>N: fetchName(2)
    C->>S: fetchScore(2)
    C->>A: [Promise string, Promise number]
    N-->>A: "user-2"
    S-->>A: 20
    A-->>C: [string, number]
```

ပုံရှင်းလင်းချက်။ Caller သည် `fetchName` နှင့် `fetchScore` ကို တစ်ခုပြီးတစ်ခု
စောင့်မနေဘဲ နှစ်ခုလုံးကို ချက်ချင်းစတင်သည်။ ထို့နောက် ထို Promise နှစ်ခုကို
`Promise.all` သို့ ပေးသည်။ `Promise.all` သည် နှစ်ခုလုံး resolve ဖြစ်သည့်အခါ
ရလဒ်များကို ခေါ်ခဲ့သော အစဉ်အတိုင်း tuple အဖြစ် ပြန်ပေးသည်။ ထို့ကြောင့်
`[name, score]` ဟု destructure လုပ်သည့်အခါ type နှင့် အစဉ် နှစ်ခုလုံး မှန်သည်။

Array ကို variable ထဲ အရင်ထည့်ပြီးမှ `Promise.all` သို့ ပေးလျှင် tuple အချက်အလက်
ပျောက်သွားသည်။ TypeScript သည် array literal ကို မမြင်တော့ဘဲ union array ဟုသာ
တွက်ချက်သည်။

```ts
const list = [fetchName(2), fetchScore(2)];   // (Promise<string> | Promise<number>)[]
const wrong: [string, number] = await Promise.all(list);
// error TS2322: Type '(string | number)[]' is not assignable to type '[string, number]'.
//   Target requires 2 element(s) but source may have fewer.
```

ထို အမှား မဖြစ်ရန် array literal ကို `Promise.all` ထဲ တိုက်ရိုက်ထည့်ခြင်း
သို့မဟုတ် `as const` ဖြင့် tuple အဖြစ် သတ်မှတ်ခြင်း ပြုလုပ်နိုင်သည်။

## ၅။ Rejection ကို ကိုင်တွယ်ခြင်း — `error` သည် `unknown`

`strict` mode တွင် `catch` variable သည် `unknown` ဖြစ်သည်။ TypeScript သည်
JavaScript တွင် မည်သည့်တန်ဖိုးမဆို `throw` လုပ်နိုင်သည်ကို လေးစားသဖြင့်
error ကို `Error` အဖြစ် မခန့်မှန်းပါ။ `instanceof Error` ဖြင့် စစ်ပြီးမှ `message`
နှင့် `stack` ကို ဖတ်ရမည်။

```ts
async function fail(): Promise<never> {
  throw new Error("boom");
}

try {
  await fail();
} catch (error) {
  console.log(error instanceof Error, error instanceof Error ? error.message : "unknown");
  // → true boom
}

async function rejectString(): Promise<never> {
  throw "plain";
}

try {
  await rejectString();
} catch (error) {
  console.log(typeof error, error instanceof Error);
  // → string false
}
```

`throw "plain"` ကဲ့သို့သော စာသားဖြင့် reject လုပ်ခြင်းသည် ဖြစ်နိုင်သည်။ ထို
အခြေအနေတွင် `instanceof Error` သည် `false` ဖြစ်သဖြင့် fallback စာသား ပြန်ရမည်။
Library များတွင် `{ code: "ENOENT" }` ကဲ့သို့သော object ဖြင့် reject လုပ်သည့်
အခြေအနေလည်း ရှိသည်။ `unknown` ကို `Error` အဖြစ် မခန့်မှန်းဘဲ property များကို
`in` operator ဖြင့် စစ်ခြင်းသည် ပိုလုံခြုံသည်။

`Promise.all` နှင့် `Promise.allSettled` ကို ခွဲခြားရမည်။ `Promise.all` သည်
Promise တစ်ခု reject ဖြစ်သည်နှင့် ချက်ချင်း reject ဖြစ်သည် (fail-fast)။
`Promise.allSettled` သည် အားလုံးပြီးဆုံးသည်အထိ စောင့်ပြီး element တစ်ခုချင်း၏
status ကို ပြန်သည်။

```ts
const settled = await Promise.allSettled([Promise.resolve(1), Promise.reject(new Error("x"))]);
console.log(settled.map((entry) => entry.status).join(","));
// → fulfilled,rejected

console.log(
  settled
    .map((entry) => (entry.status === "fulfilled" ? String(entry.value) : entry.reason.message))
    .join(","),
);
// → 1,x
```

## ၆။ Result union ဖြင့် typed error path

မျှော်လင့်နိုင်သော failure များအတွက် `throw` မလုပ်ဘဲ result union ကို ပြန်ခြင်း
သည် ပိုရှင်းလင်းသည်။ Module 10 တွင် လေ့လာခဲ့သော
`{ ok: true; data: T } | { ok: false; error: string }` ပုံစံကို async function ၏
return type အဖြစ် သုံးနိုင်သည်။ ခေါ်သော နေရာတွင် `result.ok` ကို စစ်ပြီး
branch တစ်ခုစီ၏ type ကို narrow လုပ်သည်။

```ts
type Result<T> = { ok: true; value: T } | { ok: false; error: string };

async function safeLoad(id: number): Promise<Result<string>> {
  try {
    if (id <= 0) throw new Error("invalid id");
    return { ok: true, value: `item-${id}` };
  } catch (error) {
    return { ok: false, error: error instanceof Error ? error.message : "unknown" };
  }
}

const bad = await safeLoad(0);
console.log(bad.ok, bad.ok ? bad.value : bad.error);
// → false invalid id

const good = await safeLoad(7);
console.log(good.ok, good.ok ? good.value : good.error);
// → true item-7
```

ဤ ပုံစံတွင် `try` / `catch` ကို function အတွင်းတွင်သာ ထားသဖြင့် rejection သည်
boundary ကို မကျော်ပါ။ Function ကို ခေါ်သော နေရာသည် `throw` ဖြစ်နိုင်သည့်
နေရာကို မစဉ်းစားရဘဲ `ok` field ကို စစ်ရုံသာ လိုသည်။ သို့သော် failure အားလုံးကို
result union ဖြင့် မကိုင်တွယ်သင့်ပါ — network ပြတ်တောက်ခြင်းကဲ့သို့သော
မမျှော်လင့်သော failure များသည် `throw` ဖြင့်သာ သင့်တော်သည်။

## ၇။ သတိပြုရန်

1. **`await` မလုပ်သော Promise သည် rejection ကို ပျောက်စေသည်။** ခေါ်ထားပြီး
   မစောင့်သော Promise တစ်ခု reject ဖြစ်လျှင် Node သည် unhandled rejection
   အဖြစ် သတိပေးသည် သို့မဟုတ် process ကို ရပ်တန့်သည်။ `void` ဖြင့်
   ရှင်းလင်းစွာ စွန့်လွှတ်ခြင်း သို့မဟုတ် `await` လုပ်ခြင်း ရွေးရမည်။
2. **`forEach` ထဲတွင် `async` callback မသုံးရ။** `array.forEach(async (item) => {
   await work(item); })` သည် အားလုံးကို တစ်ပြိုင်နက် စတင်ပြီး ဘယ်တစ်ခုမှ
   စောင့်မထားသဖြင့် `await` သည် ဘာမှ မစောင့်ပါ။ အစဉ်လိုက်လုပ်ရန် `for...of`
   ကို၊ တစ်ပြိုင်နက်လုပ်ရန် `Promise.all(items.map(...))` ကို သုံးရမည်။
3. **အစဉ်လိုက် `await` သည် နှေးသည်။** `await a(); await b();` သည် `b` ကို
   `a` ပြီးမှ စတင်သည်။ နှစ်ခု မမှီခိုလျှင် `Promise.all` ဖြင့် တစ်ပြိုင်နက်
   စတင်သင့်သည်။ သို့သော် `b` သည် `a` ၏ ရလဒ်ကို လိုလျှင် အစဉ်လိုက်သာ မှန်သည်။
4. **`Promise.all` သည် fail-fast ဖြစ်သည်။** Element တစ်ခု reject ဖြစ်လျှင်
   ကျန်ရလဒ်များကို မရတော့ပါ။ Batch တွင် တစ်ခု မအောင်မြင်လျှင် ကျန်ကို
   ဆက်လုပ်လိုလျှင် `Promise.allSettled` ကို သုံးရမည်။
5. **`catch` ထဲတွင် `error` ကို `any` ဟု မရေးရ။** `catch (error: any)` သည်
   စစ်ဆေးမှုကို ပိတ်လိုက်ပြီး `error.message` တွင် အမှားငုပ်သွားနိုင်သည်။
   `unknown` ကို ခံယူပြီး narrow လုပ်ခြင်းသည် ရေရှည်တွင် ပိုလုံခြုံသည်။
6. **`async` function ထဲတွင် `throw` လုပ်ခြင်းသည် sync throw မဟုတ်ပါ။**
   ၎င်းသည် Promise rejection ဖြစ်လာသဖြင့် ခေါ်သော နေရာက `await` သို့မဟုတ်
   `.catch()` ဖြင့် မဖမ်းလျှင် မသိရပါ။
7. **Template literal ထဲ Promise ထည့်ခြင်းကို `tsc` မဖမ်းပါ။** `Promise` object
   ကို စာသားအဖြစ် ပြောင်းခြင်းသည် TypeScript တွင် error မဟုတ်သဖြင့်
   `[object Promise]` ဖြစ်နေသည့် အမှားကို type စစ်ဆေးမှုတစ်ခုတည်းဖြင့်
   မကာကွယ်နိုင်ပါ။ `@typescript-eslint/no-floating-promises` ကဲ့သို့သော
   lint rule များနှင့် code review က ကူညီသည်။

## ၈။ ကိုယ်တိုင် စစ်ဆေးရန်

**မေးခွန်း 1** — `async function f(): Promise<number>` ထဲတွင် `return 3;` ဟု
ရေးလျှင် runtime က မည်သည့်တန်ဖိုးကို ပြန်သနည်း။

**အဖြေ** — `3` ဖြင့် resolve ဖြစ်သော `Promise<number>` ကို ပြန်သည်။ `async`
function သည် ရိုးရိုးတန်ဖိုးကို Promise အဖြစ် အလိုအလျောက် ထုပ်ပိုးသည်။

**မေးခွန်း 2** — `await findUser(2)` သည် `null` ပြန်လျှင် `findUser` ၏ return type
သည် ဘာဖြစ်နိုင်သနည်း။

**အဖြေ** — `Promise<{ name: string } | null>` ကဲ့သို့သော union ပါသည့် Promise ဖြစ်ရမည်။
`await` ပြီးနောက် ရလာသော တန်ဖိုးသည် `{ name: string } | null` ဖြစ်သဖြင့်
`=== null` စစ်ဆေးပြီးမှ `name` ကို ဖတ်နိုင်သည်။

**မေးခွန်း 3** — `Promise.all([fetchName(2), fetchScore(2)])` သည် ဘာကြောင့်
`[string, number]` tuple ကို ထိန်းသိမ်းနိုင်သနည်း။

**အဖြေ** — Argument သည် array literal ဖြစ်သဖြင့် TypeScript က element တစ်ခုချင်းကို
tuple position အလိုက် တွက်ချက်သည်။ Array ကို variable ထဲ ထည့်ပြီးမှ ပေးလျှင်
tuple အချက်အလက် ပျောက်ပြီး `(string | number)[]` ဖြစ်သွားသည်။

**မေးခွန်း 4** — `catch (error)` ထဲတွင် `error.message` ကို တိုက်ရိုက် ဖတ်မရခြင်း
အကြောင်းရင်းကို ရှင်းပြပါ။

**အဖြေ** — `strict` mode တွင် catch variable ၏ type သည် `unknown` ဖြစ်သည်။
JavaScript တွင် မည်သည့်တန်ဖိုးမဆို `throw` လုပ်နိုင်သဖြင့် TypeScript က
`Error` အဖြစ် မခန့်မှန်းပါ။ `error instanceof Error` စစ်ဆေးပြီးမှ `message` ကို
ဖတ်ရမည်။

**မေးခွန်း 5** — `Promise.all` နှင့် `Promise.allSettled` ကို မည်သည့်အခြေအနေတွင်
ရွေးရမည်နည်း။

**အဖြေ** — အားလုံး အောင်မြင်ရမည်ဟု ဆုံးဖြတ်ထားလျှင် `Promise.all` ကို သုံးသည်
(fail-fast)။ တစ်ခု မအောင်မြင်လျှင်လည်း ကျန် ရလဒ်များကို လိုလျှင်
`Promise.allSettled` ကို သုံးပြီး element တစ်ခုချင်း၏ `status` ကို စစ်သည်။

## ၉။ AI နှင့် ဆက်စပ်မှု (AI Connection)

MCP client ၏ အဓိက API ဖြစ်သော `client.callTool(...)` သည် Promise ပြန်သဖြင့် ဤ module ၏ typing စည်းမျဉ်းများ တိုက်ရိုက် အကျုံးဝင်သည်။ `await client.callTool({ name, arguments })` ဟု ရေးလျှင် result ၏ type သည် SDK က ကြေညာထားသော `Promise<T>` မှ unwrap ဖြစ်လာပြီး `content` field ကို type-safe ဖတ်နိုင်သည်။ Tool များစွာကို တစ်ပြိုင်နက် ခေါ်လိုလျှင် `Promise.all` fan-out သည် သင့်တော်ပြီး result အသီးသီး၏ type ကို tuple အဖြစ် ထိန်းသိမ်းသည်။ Rejection သည် `unknown` ဖြစ်သဖြင့် `instanceof Error` ဖြင့် narrow ပြီးမှ message ဖတ်ရမည်။ Expected failure အတွက် result union ပြန်သည့် wrapper သည် agent loop အတွက် သန့်ရှင်းသော error path ဖန်တီးပေးသည်။

## Technical review notes

- Source lesson ၏ အဓိက အချက်လေးခု — async function သည် အမြဲ Promise ပြန်ခြင်း၊
  `await` ကို async body ထဲတွင်သာ သုံးခြင်း၊ `Promise.all` က tuple type ကို
  ထိန်းသိမ်းခြင်း၊ မျှော်လင့်နိုင်သော failure အတွက် result pattern — ကို
  TypeScript 7.0.2 နှင့် Node 26.10.0 တွင် run ပြီး အတည်ပြုထားသည်။
- Error code များ — TS2322 (`Promise<number>` ကို `number` ထဲ ထည့်ခြင်း) နှင့်
  TS18046 (`catch` variable ပေါ်တွင် `message` ဖတ်ခြင်း) — ကို run ပြီး
  ရေးထားသည်။ Error message စာသားသည် version အလိုက် အနည်းငယ် ကွဲနိုင်သဖြင့်
  code နံပါတ်ကိုသာ အတည်ယူရန်။
- `async` function ထဲတွင် `return Promise.resolve(x)` ရေးလျှင် Promise နှစ်ထပ်
  မဖြစ်ဘဲ flatten ဖြစ်သွားသည်။ ထို အပြုအမူသည် JavaScript ၏ async function
  သတ်မှတ်ချက်ဖြစ်ပြီး TypeScript ၏ ပြောင်းလဲမှုမဟုတ်ပါ။
- Template literal ထဲ Promise ထည့်ခြင်းကို `tsc` မဖမ်းကြောင်း စမ်းသပ်အတည်ပြုထားသည်
  (`value ${pending}` သည် error မပေးဘဲ run ချိန် `[object Promise]` ဖြစ်သည်)။
  ထို့ကြောင့် lint rule နှင့် review လိုအပ်ချက်ကို သတိပြုရန် အပိုင်းတွင်
  ထည့်ထားသည်။
- `Promise.allSettled` ၏ ရလဒ်တွင် `reason` သည် `any` ဖြစ်သည်။ ထို့ကြောင့်
  `entry.reason.message` ကို ဖတ်ရာ၌ narrow လုပ်ရန် လိုသေးသည် — ဤ အချက်ကို
  "needs verification" မဟုတ်ဘဲ Zod / runtime validation နယ်စပ်တွင် ကိုင်တွယ်သင့်သည်။
- Node ၏ unhandled rejection behaviour သည် version အလိုက် ပြောင်းလဲခဲ့သည်။
  Node 15 မှစ၍ default သည် `throw` ဖြစ်သည်။ ဤ course ၏ lab များတွင်
  unhandled rejection မဖြစ်အောင် Promise အားလုံးကို `await` လုပ်ထားသည်။

## References & Further Reading

- AceDevHub — Typing Async and Promises —
  https://acedevhub.com/learn/typescript/typing-async-and-promises
- TypeScript Handbook — Generics (`Promise<T>` type parameter) —
  https://www.typescriptlang.org/docs/handbook/2/generics.html
- TypeScript Handbook — Utility Types (`Awaited<T>`) —
  https://www.typescriptlang.org/docs/handbook/utility-types.html
- MDN — Using promises —
  https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide/Using_promises
- MDN — `Promise.all` —
  https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Promise/all
- MDN — `Promise.allSettled` —
  https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Promise/allSettled
- Node.js — Modules: TypeScript (type stripping) — https://nodejs.org/api/typescript.html
