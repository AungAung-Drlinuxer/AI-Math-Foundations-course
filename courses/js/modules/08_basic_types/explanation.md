# Module 08 — အခြေခံ type များနှင့် annotation

> Source lesson — https://acedevhub.com/learn/typescript/basic-types-and-annotations
> ရည်ညွှန်း — TypeScript Handbook, "Everyday Types"

Module 06 တွင် TypeScript သည် type ကို compile ချိန်တွင်သာ စစ်ပြီး runtime တွင်
မရှိကြောင်း လေ့လာခဲ့သည်။ ဤ module တွင် ထို type များကို ရေးရန် သုံးသော စကားလုံး
အခြေခံများကို လေ့လာမည် — `string`, `number`, `boolean`, `null`, `undefined`,
`void`, `never`, array, tuple, `readonly`, object type နှင့် `any`/`unknown` တို့
ဖြစ်သည်။ ဤ စကားလုံးများသည် JavaScript ၏ runtime တန်ဖိုးများကို အမည်တပ်ခြင်းသာ
ဖြစ်သည် — data model အသစ် မဟုတ်ပါ။

## ၁။ ပြဿနာ — type မရှိသော variable သည် ဘာကို လက်ခံမည်ကို မသိပါ

JavaScript တွင် variable တစ်ခုသည် တစ်ချိန်တွင် `number`၊ နောက်တွင် `string`
ဖြစ်နိုင်သည်။ `tsc` မရှိလျှင် ထို ပြောင်းလဲမှုကို မည်သူမျှ မတားဆီးပါ။
Form input မှ လာသော တန်ဖိုးသည် `string` ဖြစ်ပြီး တွက်ချက်မှုတွင် `number` ဟု
ယူဆထားသောအခါ အမှားသည် တိတ်ဆိတ်စွာ ဖြစ်ပေါ်သည်။

```js
// JavaScript — type မရှိ
let price = 12;
price = "12";
console.log(price + 3);
// → 123
console.log(typeof price);
// → string
```

ရလဒ် `123` သည် ဂဏန်း ပေါင်းလဒ် `15` မဟုတ်ပါ။ String နှစ်ခု ဆက်စပ်ခြင်း
(concatenation) ဖြစ်သည်။ Program သည် error မထုတ်ဘဲ ဆက်လည်ပတ်သည်။

TypeScript တွင် ထို variable ကို `number` ဟု annotate လုပ်ထားလျှင် ဒုတိယ
လိုင်းတွင် error ပေါ်သည်။

```ts
let price: number = 12;
price = "12";
// → error TS2322: Type 'string' is not assignable to type 'number'.
```

Error သည် code ကို run မလုပ်မီ editor နှင့် `tsc` တွင် ပေါ်သည်။ ဤ module ၏
စကားလုံးများသည် ထို error များကို ဖမ်းရန် သုံးသော ဝေါဟာရ ဖြစ်သည်။

## ၂။ primitive စကားလုံးများနှင့် `null`, `undefined`

TypeScript ၏ primitive type များသည် JavaScript ၏ runtime type များနှင့် တူသည်။
နောက်ထပ် နှစ်ခု (`void`, `never`) သည် တန်ဖိုး သိမ်းရန် မဟုတ်ဘဲ function ၏
return အပြုအမူကို ဖော်ပြရန် သုံးသည်။

| Type | လက်ခံသော တန်ဖိုး | ဘယ်အခါ သုံးမည် |
|---|---|---|
| `string` | စာသား | အမည်, URL, message |
| `number` | ကိန်းဂဏန်း (integer, float, `NaN`, `Infinity`) | အရေအတွက်, ငွေကြေး, အချိန် |
| `boolean` | `true`, `false` | အခြေအနေ, flag |
| `null` | တန်ဖိုး မရှိခြင်းကို ရည်ရွယ်သော တန်ဖိုး | "မရှိ" ကို ကိုယ်တိုင် သတ်မှတ်ရာတွင် |
| `undefined` | variable မသတ်မှတ်ရသေးခြင်း | optional property, မရှိသော argument |
| `void` | function ၏ return တန်ဖိုး မရှိခြင်း | side effect အတွက် သာ run သော function |
| `never` | မည်သည့် တန်ဖိုးမျှ မရှိ | အမြဲ throw လုပ်သော function |

```ts
const course: string = "TypeScript";
const lessons: number = 15;
const published: boolean = true;
const reviewedAt: null = null;
let subtitle: string | undefined = undefined;

console.log(course, lessons, published, reviewedAt, subtitle);
// → TypeScript 15 true null undefined
```

`strict` mode တွင် `strictNullChecks` ပါဝင်သည်။ ထို့ကြောင့် `null` နှင့်
`undefined` သည် အခြား type များထဲ လွတ်လပ်စွာ မဝင်နိုင်ပါ။

```ts
let subtitle: string = null;
// → error TS2322: Type 'null' is not assignable to type 'string'.
```

`null` ဖြစ်နိုင်သော တန်ဖိုးကို `string | null` ဟု ရေးရမည်။ ထို union ကို
သုံးမည့်အခါ မဖတ်မီ `null` စစ်ရမည်။

```ts
function label(name: string | null): string {
  return name ?? "anonymous";
}

console.log(label(null), label("Ada"));
// → anonymous Ada
```

`??` (nullish coalescing) သည် `null` နှင့် `undefined` ကိုသာ အစားထိုးသည်။
`||` ကို သုံးလျှင် `""` ကဲ့သို့သော စာသားလည်း အစားထိုးခံရမည်။

**Figure 1 — တန်ဖိုးတစ်ခုအတွက် type ရွေးချယ်သည့် လမ်းကြောင်း**

```mermaid
flowchart TD
  A["တန်ဖိုး သိမ်းမည်"] --> B{"တန်ဖိုး တစ်ခုတည်းလား"}
  B -->|"ဟုတ်"| C["string / number / boolean<br/>null / undefined"]
  B -->|"မဟုတ်"| D{"အရေအတွက် ပုံသေလား"}
  D -->|"ဟုတ်၊ အမျိုးအစား ကွဲသည်"| E["tuple<br/>[string, number]"]
  D -->|"မဟုတ်၊ တူညီသည်"| F["array<br/>string[]"]
  D -->|"မပြင်ရ"| G["readonly array"]
  A --> H{"ပြင်ပ data လား"}
  H -->|"ဟုတ်"| I["unknown<br/>စစ်ပြီးမှ သုံးရမည်"]
```

ပုံရှင်းလင်းချက်။ ဤပုံသည် ဤ module ၏ စကားလုံးများကို ဘယ်အခါ ရွေးမည်ကို
အကျဉ်း ပြသည်။ တန်ဖိုး တစ်ခုတည်းကို သိမ်းလျှင် primitive type များ
(`string`, `number`, `boolean`, `null`, `undefined`) ကို သုံးသည်။ စုစည်းမှုဖြစ်ပြီး
အရေအတွက် ပုံသေဖြစ်၍ အမျိုးအစား ကွဲပြားလျှင် tuple ကို သုံးသည်။ အရေအတွက်
မသေချာဘဲ အမျိုးအစား တူညီလျှင် array ကို သုံးပြီး မပြင်စေလိုလျှင် `readonly`
ထည့်သည်။ ပြင်ပ (HTTP, `JSON.parse`) မှ လာသော data အတွက်မူ `unknown` ကို
သုံးပြီး မစစ်မီ မဖတ်ရ။

## ၃။ `void` နှင့် `never` — return အပြုအမူကို ဖော်ပြခြင်း

`void` သည် တန်ဖိုး မပြန်သော function ၏ return type ဖြစ်သည်။ Function သည်
အလုပ်တစ်ခု (log ရေးခြင်း, file သိမ်းခြင်း) ကို လုပ်ပြီး ဘာမျှ မပြန်ပါ။

`never` သည် ဘယ်တော့မှ ပုံမှန်အားဖြင့် မပြန်နိုင်သော function ၏ return type ဖြစ်သည်။
အမြဲ `throw` လုပ်သော function သို့မဟုတ် အဆုံးမရှိ loop သည် `never` ဖြစ်သည်။

```ts
function log(title: string): void {
  console.log(`[log] ${title}`);
}

function fail(message: string): never {
  throw new Error(message);
}

log("start");
// → [log] start

try {
  fail("boom");
} catch (error) {
  console.log(error instanceof Error ? error.message : "unknown");
  // → boom
}
```

`never` ကို annotate ထားပြီး function က ပြန်နိုင်သော လမ်းကြောင်း ကျန်နေလျှင်
`tsc` က error ထုတ်သည်။

```ts
function fail(): never {
  console.log("no throw");
}
// → error TS2534: A function returning 'never' cannot have a reachable end point.
```

`never` သည် type အားလုံး၏ subtype ဖြစ်သဖြင့် Module 10 တွင် exhaustiveness
စစ်ဆေးရာတွင် အသုံးဝင်သည်။ `void` နှင့် `never` ကို တန်ဖိုး သိမ်းရန် မသုံးရပါ။

## ၄။ array, tuple နှင့် `readonly` array

Array type သည် အမျိုးအစား တူညီသော တန်ဖိုးများကို စုစည်းရန် သုံးသည်။ Syntax
နှစ်မျိုး — `string[]` နှင့် `Array<string>` — ရှိပြီး စစ်ဆေးမှု တူညီသည်။
Tuple သည် အရေအတွက် ပုံသေဖြစ်ပြီး index တစ်ခုစီတွင် အမျိုးအစား ကွဲပြားသော
စုစည်းမှု ဖြစ်သည်။

| ပုံစံ | ဥပမာ | အရေအတွက် | အမျိုးအစား |
|---|---|---|---|
| array | `string[]` | မသေချာ | အားလုံး `string` |
| tuple | `[string, number]` | ပုံသေ ၂ ခု | index 0 က `string`, index 1 က `number` |
| readonly array | `readonly string[]` | မသေချာ | အားလုံး `string`, မပြင်နိုင် |
| readonly tuple | `readonly [string, number]` | ပုံသေ ၂ ခု | မပြင်နိုင် |

```ts
const lessons: string[] = ["setup", "types"];
const scores: Array<number> = [10, 20];
const pair: [string, number] = ["types", 15];

console.log(lessons.join(","), scores.length, pair[0], pair[1]);
// → setup,types 2 types 15
```

`pair` သည် tuple ဖြစ်သဖြင့် `pair[0]` သည် `string`၊ `pair[1]` သည် `number` ဖြစ်သည်။
Array သို့ `number` ထည့်လျှင် error ထွက်သည်။

```ts
const lessons: string[] = ["setup"];
lessons.push(2);
// → error TS2345: Argument of type 'number' is not assignable to parameter of type 'string'.
```

Tuple တွင် အရေအတွက် မကိုက်ညီလျှင် error ထွက်သည်။

```ts
const pair: [string, number] = ["types"];
// → error TS2322: Type '[string]' is not assignable to type '[string, number]'.
```

`readonly` array သည် `push`, `splice` ကဲ့သို့ ပြင်ဆင်သော method များကို
compile ချိန်တွင် ပိတ်ထားသည်။ ထို့ကြောင့် shared config သို့မဟုတ် constant
lookup table များကို မတော်တဆ မပြင်နိုင်ရန် ကာကွယ်ပေးသည်။

```ts
const ro: readonly string[] = ["a"];
ro.push("b");
// → error TS2339: Property 'push' does not exist on type 'readonly string[]'.
```

မပြင်ဘဲ ရလဒ်အသစ် လိုလျှင် spread ဖြင့် copy အသစ် ဖန်တီးရမည်။

```ts
const readonlyLessons: readonly string[] = ["setup", "types"];
const next = [...readonlyLessons, "inference"];

console.log(readonlyLessons.length, next.length, readonlyLessons.join("|"));
// → 2 3 setup|types
```

`next` ၏ type သည် `string[]` ဖြစ်သည် — copy အသစ် ဖြစ်သောကြောင့် ပြင်နိုင်သည်။
မူရင်း `readonlyLessons` သည် မပြောင်းလဲပါ။ `as const` ဖြင့် literal array
တစ်ခုကို readonly tuple အဖြစ် သတ်မှတ်နိုင်သည် — ထို အကြောင်းကို Module 09 တွင်
လေ့လာမည်။

## ၅။ object type, optional property နှင့် structural typing

Object type သည် property အမည်နှင့် ၎င်း၏ type ကို ဖော်ပြသည်။ Property
အမည်နောက်တွင် `?` ထည့်လျှင် optional ဖြစ်ပြီး မပါလျှင် `undefined` ဖြစ်သည်။

```ts
type Lesson = { title: string; minutes?: number };

function describe(lesson: Lesson): string {
  return lesson.minutes === undefined ? lesson.title : `${lesson.title} (${lesson.minutes} min)`;
}

const draft = { title: "Inference", minutes: 9, level: "intro" };

console.log(describe({ title: "Setup" }));
// → Setup
console.log(describe({ title: "Types", minutes: 12 }));
// → Types (12 min)
console.log(describe(draft));
// → Inference (9 min)
```

TypeScript သည် **structural typing** ကို သုံးသည်။ Class အမည် သို့မဟုတ် type
အမည် မဟုတ်ဘဲ shape (ရှိသော property များ) ကို နှိုင်းယှဉ်သည်။ `draft` တွင်
`level` ဟူသော ပိုလွန်သော property ပါသော်လည်း `title` နှင့် `minutes` ရှိသဖြင့်
`Lesson` နှင့် ကိုက်ညီသည်။

Object literal ကို တိုက်ရိုက် ပေးသောအခါမူ **excess property checking** က
မသိသော property များကို ဖမ်းသည်။

```ts
type Lesson = { title: string };
const lesson: Lesson = { title: "Setup", naem: "typo" };
// → error TS2353: Object literal may only specify known properties, and 'naem' does not exist in type 'Lesson'.
```

တောင်းဆိုထားသော property မပါလျှင် error ထွက်သည်။

```ts
type Lesson = { title: string; minutes?: number };
const lesson: Lesson = { minutes: 3 };
// → error TS2741: Property 'title' is missing in type '{ minutes: number; }' but required in type 'Lesson'.
```

Excess property check သည် fresh object literal အတွက်သာ ဖြစ်သည်။ Variable
တစ်ခုထဲတွင် သိမ်းပြီး ပေးလျှင် property ပိုလျှင် လက်ခံသည် — ထို အပြုအမူကို
ယခုအပိုင်းရှေ့ ဥပမာတွင် `draft` ဖြင့် မြင်ခဲ့သည်။

## ၆။ `any` နှင့် `unknown` — လွတ်မြောက်ရာ လမ်းနှစ်ခု

`any` သည် type စစ်ဆေးမှုကို လုံးဝ ပိတ်လိုက်သည်။ `unknown` သည် မည်သည့်
တန်ဖိုးမဆို လက်ခံသော်လည်း မစစ်မီ မသုံးရန် တွန်းအားပေးသည်။

| Type | မစစ်မီ သုံးနိုင်သလား | ဘယ်အခါ သုံးမည် |
|---|---|---|
| `any` | ရသည် | legacy migration အတွင်းသာ |
| `unknown` | မရပါ | ပြင်ပ data — စစ်ဆေးမှု မပြီးမီ |
| `never` | မသက်ဆိုင် | exhaustiveness, throw helper |

```ts
function readLen(value: unknown): number {
  if (typeof value === "string") return value.length;
  return 0;
}

console.log(readLen("types"), readLen(42));
// → 5 0
```

`unknown` ကို စစ်ဆေးမှု မရှိဘဲ ဖတ်လျှင် error ထွက်သည်။

```ts
function readLen(value: unknown): number {
  return value.length;
}
// → error TS18046: 'value' is of type 'unknown'.
```

ထို နေရာတွင် `any` ကို သုံးလျှင် error မထွက်ပါ။

```ts
function readLen(value: any): number {
  return value.length;
}
```

ထို code သည် compile အောင်မြင်သော်လည်း `readLen(42)` သည် `undefined` ကို
ပြန်မည်ဖြစ်ပြီး `readLen(null)` သည် runtime တွင် `TypeError` ဖြစ်သည်။ `any`
သည် error ကို ဖမ်းခြင်း မဟုတ်ဘဲ ရွှေ့ဆိုင်းခြင်း ဖြစ်သည်။ ထို့ကြောင့် ပြင်ပ
data အတွက် `unknown` ကို သုံးပြီး `typeof`, `Array.isArray`, custom type guard
တို့ဖြင့် စစ်ရမည်။

**Figure 2 — `unknown` ကို စစ်ဆေးပြီးမှ ဖတ်သည့် အစီအစဉ်**

```mermaid
flowchart TD
  A["value: unknown"] --> B{"typeof value === 'string'"}
  B -->|"ဟုတ်"| C["value.length ကို ဖတ်နိုင်သည်"]
  B -->|"မဟုတ်"| D["0 ပြန်သည်"]
  E["JSON.parse / request body"] --> A
```

ပုံရှင်းလင်းချက်။ ဤပုံသည် ပြင်ပ data ကို `unknown` အဖြစ် လက်ခံပြီး မည်သို့
ဖတ်သည်ကို ပြသည်။ `JSON.parse` သို့မဟုတ် request body မှ ရလာသော တန်ဖိုးကို
`unknown` အဖြစ် သတ်မှတ်သည်။ ထို့နောက် `typeof` စစ်ဆေးမှုဖြင့် string ဟုတ်
မဟုတ် ခွဲသည်။ ဟုတ်လျှင် ထို branch ထဲတွင် `value` ကို `string` အဖြစ် သတ်မှတ်၍
`length` ကို ဖတ်နိုင်သည်။ မဟုတ်လျှင် `0` ပြန်သည်။ စစ်ဆေးမှု မရှိဘဲ ဖတ်လျှင်
`tsc` က TS18046 ဖြင့် တားဆီးသည်။

## ၇။ သတိပြုရန်

1. `typeof null === "object"` ဖြစ်သည်။ `unknown` ကို စစ်ရာတွင် `null` ကို
   `typeof` မတိုင်မီ သီးသန့် စစ်ရမည်။
2. `number` သည် `NaN` နှင့် `Infinity` ကိုပါ လက်ခံသည်။ ပြင်ပ data အတွက်
   `Number.isFinite` ကို ထပ်စစ်ရန် လိုနိုင်သည်။
3. `readonly` array ကို `readonly string[]` ဟု ရေးသော်လည်း runtime တွင်
   `Object.freeze` မလုပ်ပါ။ စစ်ဆေးမှုသည် compile ချိန်တွင်သာ ဖြစ်သည်။
4. Tuple သည် index တစ်ခုစီတွင် type ကွဲပြားသော်လည်း `push` ဖြင့် member
   type များထဲမှ တစ်ခုကို ထည့်နိုင်သည်။ တင်းကြပ်စွာ ပိတ်လိုလျှင်
   `readonly` tuple ကို သုံးရမည်။
5. `any` ကို သုံးလျှင် ထို တန်ဖိုးမှ ဆင်းသက်သော နေရာအားလုံးတွင် စစ်ဆေးမှု
   ပျောက်သွားသည်။ ပြင်ပ data အတွက် `unknown` ကိုသာ သုံးရမည်။
6. Excess property check သည် object literal ကို တိုက်ရိုက် ပေးသောအခါသာ
   အလုပ်လုပ်သည်။ Variable မှတစ်ဆင့် ပေးလျှင် မစစ်ပါ။

## ၈။ ကိုယ်တိုင် စစ်ဆေးရန်

**မေးခွန်း 1** — `string[]` နှင့် `[string, string]` ကွာခြားချက်မှာ အဘယ်နည်း။

**အဖြေ** — `string[]` သည် အရေအတွက် မသေချာသော string စုစည်းမှု ဖြစ်သည်။
`[string, string]` သည် အတိအကျ နှစ်ခု ရှိရမည့် tuple ဖြစ်သည်။

**မေးခွန်း 2** — `void` နှင့် `never` ကို မည်သို့ ခွဲခြားမည်။

**အဖြေ** — `void` သည် ပြန်သော်လည်း တန်ဖိုး မပါသော function ဖြစ်သည်။ `never`
သည် ပုံမှန်အားဖြင့် မပြန်နိုင်သော (အမြဲ throw သော) function ဖြစ်သည်။

**မေးခွန်း 3** — `const ro: readonly string[] = ["a"]; ro.push("b");` သည် အဘယ်ကြောင့်
error ဖြစ်သနည်း။

**အဖြေ** — `readonly string[]` တွင် `push` method မရှိပါ (TS2339)။ ပြင်လိုလျှင်
`[...ro, "b"]` ဖြင့် array အသစ် ဖန်တီးရမည်။

**မေးခွန်း 4** — `unknown` နှင့် `any` မှ မည်သည့်အရာကို ပြင်ပ data အတွက်
ရွေးမည်၊ အဘယ်ကြောင့်နည်း။

**အဖြေ** — `unknown`။ `any` သည် စစ်ဆေးမှုကို ပိတ်သည်။ `unknown` သည် လက်ခံသော်လည်း
ဖတ်မီ စစ်ဆေးရန် ဖိအားပေးသည်။

**မေးခွန်း 5** — `{ title: "Setup", naem: "typo" }` ကို `Lesson` ဟု သတ်မှတ်ထားသော
variable သို့ ပေးလျှင် error ထွက်သည်။ အဘယ်ကြောင့်နည်း။

**အဖြေ** — Excess property checking က object literal တွင် မသိသော property ကို
ဖမ်းသည် (TS2353)။ `naem` သည် `Lesson` ၏ property မဟုတ်ပါ။

## AI နှင့် ဆက်စပ်မှု (AI Connection)

MCP ၏ အခြေခံ သယ်ဆောင်ရေး ပုံစံမှာ JSON-RPC message ဖြစ်သည်။ Message တစ်ခုသည် object type ဖြင့် ဖော်ပြနိုင်သော shape ရှိသည် — `jsonrpc: "2.0"`၊ `method: string`၊ `params` နှင့် `id` ကဲ့သို့သော field များ ဖြစ်သည်။ `id` သည် string သို့မဟုတ် number ဖြစ်နိုင်သဖြင့် union ဖြင့် ဖော်ပြပြီး optional field များကို `?` ဖြင့် သတ်မှတ်သည်။ Client ထံမှ ဝင်လာသော `params` သည် မည်သည့် shape ရှိမည်ကို မသိရသဖြင့် `unknown` အဖြစ် လက်ခံပြီး zod schema ဖြင့် စစ်ဆေးမှသာ typed object အဖြစ် သုံးရသည် — ဤသည်မှာ ဤ module ၏ `unknown` ကို မစစ်မီ မဖတ်ရဟူသော စည်းမျဉ်း ဖြစ်သည်။ Tool handler ၏ `content` array တွင် ပါသော text block များသည်လည်း object type နှင့် array type တို့ဖြင့် ဖော်ပြထားသောကြောင့် ဤ module ၏ စကားလုံးများသည် MCP code ဖတ်ရာတွင် နေ့စဉ် တွေ့ရမည် ဖြစ်သည်။

## Technical review notes

- AceDevHub သင်ခန်းစာတွင် "`string[]` နှင့် `Array` သည် identical checking
  behavior" ဟု ဖော်ပြထားသည်မှာ မှန်ကန်သည် — နှစ်ခုစလုံးသည် `string[]` အဖြစ်
  ပြသည်။
- "`array` inference often picks `readonly string[]` when you use `as const`"
  ဟု ဖော်ပြထားသည်။ စမ်းသပ်ရာတွင် `as const` သည် `readonly ["a", "b"]` tuple
  အဖြစ် ရသည် — `readonly string[]` မဟုတ်ပါ။ ထို အချက်ကို Module 09 တွင်
  ပြန်လည် ရှင်းပြထားသည်။
- error code များ (TS2322, TS2345, TS2339, TS2353, TS2741, TS18046, TS2534) ကို
  TypeScript 7.0.2 တွင် run ပြီး အတည်ပြုထားသည်။ message စာသားသည် version
  အလိုက် အနည်းငယ် ကွဲနိုင်သည်။
- `any` ဖြင့် `value.length` ဖတ်သော ဥပမာသည် error မထုတ်ကြောင်း `tsc --noEmit`
  ဖြင့် စစ်ထားသည်။ runtime တွင် `readLen(42)` သည် `undefined` ပြန်သည် —
  Node 26.10.0 တွင် စမ်းသပ်ထားသည်။
- `strict` mode တွင် `strictNullChecks` ပါဝင်သောကြောင့် `null` နှင့် `undefined`
  ကို သီးသန့် type အဖြစ် ကိုင်တွယ်ရသည်။ ထို flag များ၏ အသေးစိတ်ကို
  Module 17 တွင် လေ့လာမည်။
- ဤ module ၏ `lab.ts` သည် `unknown` ကို `as Record<string, unknown>` ဖြင့်
  စစ်ဆေးသည်။ `as` သည် type assertion ဖြစ်ပြီး runtime စစ်ဆေးမှု မရှိသောကြောင့်
  property တစ်ခုချင်းစီကို `typeof` ဖြင့် စစ်ရသည်။

## References & Further Reading

- AceDevHub — Basic Types and Annotations — https://acedevhub.com/learn/typescript/basic-types-and-annotations
- TypeScript Handbook — Everyday Types — https://www.typescriptlang.org/docs/handbook/2/everyday-types.html
- TypeScript Handbook — More on Functions (void, never) — https://www.typescriptlang.org/docs/handbook/2/functions.html
- TypeScript Handbook — Objects (optional properties, excess property checks) — https://www.typescriptlang.org/docs/handbook/2/objects.html
- TypeScript Playground — https://www.typescriptlang.org/play
