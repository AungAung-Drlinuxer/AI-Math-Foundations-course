# Module 09 — Type Inference နှင့် Explicit Annotation

> Source lesson — https://acedevhub.com/learn/typescript/type-inference-and-annotations
> ရည်ညွှန်း — TypeScript Handbook, "Type Inference"; TypeScript 4.9 Release Notes, "satisfies"

Module 08 တွင် type စကားလုံးများကို လေ့လာခဲ့သည်။ သို့သော် TypeScript သည်
variable တိုင်းတွင် annotation ရေးရန် မလိုပါ။ Compiler သည် initializer,
return expression နှင့် control flow မှ type ကို အလိုအလျောက် ကောက်ယူသည် —
ထို လုပ်ငန်းစဉ်ကို **type inference** ဟု ခေါ်သည်။ ဤ module တွင် inference
ဘယ်အခါ ယုံကြည်နိုင်သည်၊ annotation ဘယ်အခါ ရေးရမည်၊ `as const` နှင့်
`satisfies` ဖြင့် literal type ကို ဘယ်လို ထိန်းသိမ်းသည်ကို လေ့လာမည်။

## ၁။ ပြဿနာ — annotation မရှိလျှင် contract ပျောက်၍ annotation ပိုလျှင် noise ဖြစ်သည်

ကောင်းသော TypeScript code သည် guardrail ပါသော JavaScript နှင့် တူသည်။
Variable တိုင်း၏ type ကို ထပ်ရေးရန် မလိုပါ — `const count = 3;` ဟု ရေးလျှင်
`count` သည် `number` ဖြစ်ကြောင်း compiler က သိသည်။ သို့သော်
`const count: number = 3;` ဟု ရေးလျှင် ပိုလွန်သော စာသား ဖြစ်ပြီး reviewer က
ဖတ်ရန် မလိုအပ်သော အချက်အလက် တိုးလာသည်။

အခြားတစ်ဖက်တွင်လည်း inference ကို လွန်ကဲစွာ မှီခြင်းသည် အန္တရာယ် ရှိသည်။
Export လုပ်ထားသော function ၏ return type ကို မရေးထားလျှင် implementation
ပြောင်းသည့်အခါ contract သည် တိတ်ဆိတ်စွာ ပြောင်းသွားသည်။

```ts
function parsePort(text: string) {
  const value = Number(text);
  return Number.isInteger(value) ? value : null;
}

const port = parsePort("8080");
console.log(port, parsePort("http"));
// → 8080 null
```

ဤ function ၏ return type ကို compiler က `number | null` ဟု ကောက်ယူသည်။
ခေါ်သူက မှားယွင်းစွာ ယူဆလျှင် error ပေါ်သည်။

```ts
const wrong: string = parsePort("8080");
// → error TS2322: Type 'number | null' is not assignable to type 'string'.
```

ထို error သည် ကောင်းသည် — သို့သော် function ၏ contract ကို code ဖတ်သူက
ချက်ချင်း မမြင်ရပါ။ ထို့ကြောင့် export လုပ်သော function တွင် return type ကို
explicit ရေးရမည်။ ဤ module ၏ မေးခွန်းမှာ "ဘယ်နေရာတွင် inference ကို
ယုံကြည်မည်၊ ဘယ်နေရာတွင် annotation ရေးမည်" ဖြစ်သည်။

## ၂။ `const` သည် ကျဉ်းသော type၊ `let` သည် ချဲ့သော type

`const` binding သည် ပြန်လည် assign မလုပ်နိုင်သောကြောင့် compiler သည်
အတိုဆုံး type ကို ယူသည် — `"admin"` သည် `string` မဟုတ်ဘဲ literal type
`"admin"` ဖြစ်သည်။ `let` binding သည် assign လုပ်နိုင်သောကြောင့် `string` သို့
ချဲ့သည် (widening)။

| ရေးပုံ | ရရှိသော type | အကြောင်းရင်း |
|---|---|---|
| `const role = "admin"` | `"admin"` | assign မလုပ်နိုင် |
| `let status = "admin"` | `string` | နောက်တွင် အခြား string ထည့်နိုင် |
| `const count = 3` | `3` | assign မလုပ်နိုင် |
| `let total = 3` | `number` | နောက်တွင် အခြား ကိန်း ထည့်နိုင် |
| `let x;` | evolving `any` | initializer မရှိ — annotation လိုသည် |

```ts
function wantsLiteral(value: "admin"): void {
  console.log(`role=${value}`);
}

const role = "admin";
let status = "admin";

wantsLiteral(role);
status = "guest";
console.log(role, status);
console.log(role === "admin" ? "narrow kept" : "lost");
// → role=admin
// → admin guest
// → narrow kept
```

`let status = "admin"` ၏ type သည် `string` ဖြစ်သောကြောင့် literal parameter
သို့ ပေး၍ မရပါ။

```ts
let status = "admin";
wantsLiteral(status);
// → error TS2345: Argument of type 'string' is not assignable to parameter of type '"admin"'.
```

ထို ကွာခြားချက်သည် literal type ကို အသုံးပြုသော နေရာများ (config key,
union member) တွင် အရေးကြီးသည်။ Literal type ကို သိချင်လျှင် `const` ကို
သုံးရမည်။ `let` ကို သုံးရမည်ဆိုလျှင် annotation ဖြင့် type ကို ထိန်းရမည်။

## ၃။ Return type inference နှင့် contextual typing

Function ၏ return type ကို body ရှိ `return` statement များမှ ကောက်ယူသည်။
Callback parameter များ၏ type ကိုမူ ခေါ်သည့်နေရာ (calling context) မှ
ကောက်ယူသည် — ထို အပြုအမူကို **contextual typing** ဟု ခေါ်သည်။

```ts
const users = [
  { name: "Ada", age: 30 },
  { name: "Bo", age: 40 },
];
const names = users.map((user) => user.name);
console.log(names.join(","));
// → Ada,Bo
```

`users.map` ၏ callback ထဲတွင် `user` ကို annotate မလုပ်ထားသော်လည်း
compiler သည် array element ၏ type မှ `{ name: string; age: number }` ကို
သိသည်။ ထို့ကြောင့် `user.nmae` ဟု မှားရေးလျှင် error ပေါ်သည်။

```ts
const names = users.map((user) => user.nmae);
// → error TS2339: Property 'nmae' does not exist on type '{ name: string; age: number; }'.
```

Contextual typing ရှိသော နေရာများတွင် callback parameter ကို ထပ်မရေးရ။
သို့သော် function ကို standalone အဖြစ် ရေးသောအခါ parameter type ကို body မှ
မခန့်မှန်းနိုင်သဖြင့် annotate လုပ်ရမည်။

```ts
function double(x) {
  return x * 2;
}
// → error TS7006: Parameter 'x' implicitly has an 'any' type.
```

Export လုပ်သော function ၏ return type ကို explicit ရေးခြင်းသည် contract ကို
ဖြင့်ထားခြင်း ဖြစ်သည်။ Body ကို နောက်ပိုင်း ပြင်သည့်အခါ return type ပြောင်းလျှင်
error သည် function ထဲတွင် ချက်ချင်း ပေါ်မည်ဖြစ်ပြီး ခေါ်သူ ဖိုင်များသို့
မပျံ့နှံ့ပါ။ Module 06 တွင် လေ့လာခဲ့သော "type သည် စာချုပ် ဖြစ်သည်" ဆိုသည့်
အချက်ကို ဤနေရာတွင် လက်တွေ့ ကျင့်သုံးသည်။

## ၄။ explicit annotation ထည့်သင့်သော နေရာများ

| အခြေအနေ | အကြံပြုချက် | အကြောင်းရင်း |
|---|---|---|
| `const x = 42` | annotation မရေးရ | `42` ဟု ရှင်းလင်းစွာ သိသည် |
| `const x = []` | element type ရေးရ | ဗလာ array တွင် element type မရှိ |
| exported function | return type ရေးရ | contract ကို ဖြင့်ထားရန် |
| `.map` callback | parameter မရေးရ | contextual typing |
| function parameter | ရေးရ | body မှ မခန့်မှန်းနိုင် |
| `let x;` | ရေးရ | initializer မရှိ |

ဗလာ array သည် အထူး အာရုံစိုက်ရမည့် နေရာ ဖြစ်သည်။ Annotation ပါလျှင်
`push` လုပ်သော တန်ဖိုးကို element type နှင့် စစ်သည်။

```ts
const out: string[] = [];
out.push("a", "b");
console.log(out.length, out.join(","));
// → 2 a,b
```

Annotation မပါလျှင် compiler သည် evolving `any[]` ကို သုံးပြီး type ကို
နောက်မှ ဆုံးဖြတ်ရန် ကြိုးစားသည်။ ထို type ကို မဆုံးဖြတ်နိုင်သော နေရာတွင်
error ထွက်သည်။

```ts
const out = [];
const first = out[0];
// → error TS7034: Variable 'out' implicitly has type 'any[]' in some locations where its type cannot be determined.
// → error TS7005: Variable 'out' implicitly has an 'any[]' type.
```

`push` လုပ်ပြီးနောက် type ကို ဆုံးဖြတ်နိုင်သော်လည်း ထည့်လိုက်သော တန်ဖိုးများ
ပေါင်းစပ်သွားနိုင်သည်။

```ts
let out = [];
out.push("a");
out.push(1);
const s: string = out[0];
// → error TS2322: Type 'string | number' is not assignable to type 'string'.
```

`never[]` ဟု annotation ရေးထားလျှင် မည်သည့် တန်ဖိုးမျှ ထည့်၍ မရပါ။

```ts
const out: never[] = [];
out.push(1);
// → error TS2345: Argument of type '1' is not assignable to parameter of type 'never'.
```

**Figure 1 — inference ကို ယုံကြည်မည်လော annotation ရေးမည်လော**

```mermaid
flowchart TD
  A["တန်ဖိုး သတ်မှတ်သည်"] --> B{"initializer ရှိလား"}
  B -->|"မရှိ"| C["annotation လိုသည်<br/>let x; → any"]
  B -->|"ရှိ"| D{"const လား let လား"}
  D -->|"const"| E["ကျဉ်းသော type<br/>literal ထိန်း"]
  D -->|"let"| F["ချဲ့သော type<br/>string / number"]
  A --> G{"export လုပ်မည့် function လား"}
  G -->|"ဟုတ်"| H["return type ကို ရေးရမည်"]
  G -->|"မဟုတ်"| I["inference ကို မှီနိုင်သည်"]
  F --> J["ဗလာ array လား"]
  J -->|"ဟုတ်"| K["element type ကို ရေးရမည်"]
```

ပုံရှင်းလင်းချက်။ ဤပုံသည် annotation ရေးရန် လိုအပ်သည့် အခြေအနေများကို
ပြသည်။ Initializer မရှိသော binding တွင် type ကို ကောက်ယူရန် အချက်အလက်
မရှိသဖြင့် annotation လိုသည်။ `const` ဖြစ်လျှင် literal type ထိန်းသွားပြီး
`let` ဖြစ်လျှင် `string`/`number` သို့ ချဲ့သည်။ Export လုပ်သော function တွင်
return type ကို ရေးရမည်။ ဗလာ array တွင်လည်း element type ကို ရေးရမည်။
ကျန်သည့် local variable များတွင် inference ကို မှီနိုင်သည်။

## ၅။ `as const` — literal type ကို ထိန်းသိမ်းခြင်း

`as const` သည် literal expression တစ်ခုကို ကျဉ်းဆုံး type ဖြင့် ဖြင့်ထားသည်။
Object တွင် property များသည် `readonly` ဖြစ်ပြီး literal type ကို ထိန်းသည်။

```ts
const ROUTES = { home: "/", course: "/learn/typescript" } as const;

function routeOf(key: keyof typeof ROUTES): string {
  return ROUTES[key];
}

console.log(routeOf("home"), routeOf("course"));
// → / /learn/typescript

const literal: "/" = ROUTES.home;
console.log(literal);
// → /
```

`ROUTES.home` ၏ type သည် `"/"` ဖြစ်သည်။ `as const` မပါလျှင် `string` ဖြစ်သွား
မည်။

```ts
const wide = { home: "/" };
const w: "/" = wide.home;
// → error TS2322: Type 'string' is not assignable to type '"/"'.
```

`keyof typeof ROUTES` သည် `"home" | "course"` ကို ရသည်။ ထို့ကြောင့်
`routeOf` ၏ parameter သည် literal union ဖြစ်ပြီး မှားသော key ကို compile
ချိန်တွင် ဖမ်းသည်။ Array တွင် `as const` ကို သုံးလျှင် readonly tuple ရသည်။

```ts
const LEVELS = ["debug", "info", "warn"] as const;
type Level = (typeof LEVELS)[number];

function priority(level: Level): number {
  return LEVELS.indexOf(level);
}

console.log(priority("warn"), priority("debug"));
// → 2 0
```

`(typeof LEVELS)[number]` သည် `"debug" | "info" | "warn"` ဖြစ်သည်။ `as const`
သည် array ကို `readonly ["debug", "info", "warn"]` ဟု သတ်မှတ်သဖြင့်
element တစ်ခုချင်းစီ၏ literal type ကျန်သည်။ ထို့ကြောင့် `as const` ရသော
array ကို mutable `string[]` သို့ ပေး၍ မရပါ။

```ts
const a = ["a", "b"] as const;
const b: string[] = a;
// → error TS4104: The type 'readonly ["a", "b"]' is 'readonly' and cannot be assigned to the mutable type 'string[]'.
```

## ၆။ `satisfies` — shape စစ်၍ literal ကို မချဲ့ခြင်း

Annotation (`const config: ServerConfig = {...}`) သည် value ကို target type
သို့ ချဲ့သည် — `retries: 3` သည် `number` ဖြစ်သွားသည်။ `satisfies` သည် shape
ကို စစ်သော်လည်း expression ၏ type ကို ထိန်းထားသည်။

```ts
type ServerConfig = { retries: number; timeoutMs: number };
type Mode = "safe" | "fast";

const config = { retries: 3, timeoutMs: 1500 } satisfies ServerConfig;
const DEFAULT_MODE = { mode: "safe" } satisfies { mode: Mode };
const exact: "safe" = DEFAULT_MODE.mode;

console.log(config.retries, config.timeoutMs);
// → 3 1500
console.log(exact);
// → safe
```

`satisfies` သည် contextual typing ကို target မှ ရသည်။ ထို့ကြောင့် target ၏
property type သည် `number` သို့မဟုတ် `string` ဖြစ်လျှင် literal သည် ချဲ့သွား
သည်။ `Mode` ကဲ့သို့ literal union ဖြစ်လျှင်မူ literal ကျန်သည်။

```ts
const widened = { retries: 3, timeoutMs: 1500 } satisfies ServerConfig;
const retries: 3 = widened.retries;
// → error TS2322: Type 'number' is not assignable to type '3'.

const asString = { mode: "safe" } satisfies { mode: string };
const m: "safe" = asString.mode;
// → error TS2322: Type 'string' is not assignable to type '"safe"'.
```

Annotation နှင့် နှိုင်းယှဉ်လျှင် — `{ mode: "safe" } satisfies { mode: Mode }`
သည် `"safe"` ကို ထိန်းသည်၊ `const annotated: { mode: Mode } = { mode: "safe" }`
သည် `Mode` သို့ ချဲ့သည်။

```ts
type Annotated = { mode: Mode };
const annotated: Annotated = { mode: "safe" };
const m: "safe" = annotated.mode;
// → error TS2322: Type 'Mode' is not assignable to type '"safe"'.
```

`satisfies` သည် shape ကို အမှန်တကယ် စစ်သည် — type မကိုက်ညီလျှင် သို့မဟုတ်
မသိသော property ပါလျှင် error ထွက်သည်။

```ts
const bad = { retries: "3", timeoutMs: 1500 } satisfies ServerConfig;
// → error TS2322: Type 'string' is not assignable to type 'number'.

const typo = { retries: 3, timeoutMs: 1500, retrys: 1 } satisfies ServerConfig;
// → error TS2353: Object literal may only specify known properties, and 'retrys' does not exist in type 'ServerConfig'.
```

| နည်းလမ်း | shape စစ်သလား | literal ကျန်သလား | readonly ဖြစ်သလား |
|---|---|---|---|
| `const x: Config = {...}` | ဟုတ် | မကျန် | မဟုတ် |
| `{...} as const` | မစစ် | ကျန် | ဟုတ် |
| `{...} satisfies Config` | ဟုတ် | target ပေါ် မူတည် | မဟုတ် |
| `{...} as const satisfies Config` | ဟုတ် | ကျန် | ဟုတ် |

`as const satisfies Config` သည် shape စစ်ခြင်းနှင့် literal ထိန်းခြင်း နှစ်ခုလုံးကို
ရသည်။ `as const` တစ်ခုတည်းဖြင့် shape မစစ်သဖြင့် type မကိုက်ညီမှုကို လွတ်နိုင်သည်။

**Figure 2 — literal တန်ဖိုး ချဲ့ခြင်းနှင့် ၎င်းကို ထိန်းသိမ်းသော နည်းလမ်းသုံးခု**

```mermaid
flowchart TD
  A["literal တန်ဖိုး<br/>retries: 3, mode: safe"] --> B["const obj = { retries: 3, mode: safe }"]
  B --> C["{ retries: number, mode: string }<br/>literal ချဲ့သွားသည်"]
  B --> D["as const<br/>readonly, literal ကျန်"]
  B --> E["satisfies Target"]
  E --> F["shape စစ်သည်<br/>မကိုက်လျှင် error"]
  E --> G["target က literal union ဖြစ်လျှင် literal ကျန်<br/>string/number ဖြစ်လျှင် ချဲ့သည်"]
```

ပုံရှင်းလင်းချက်။ ဤပုံသည် object literal တစ်ခု ဖန်တီးပြီးနောက် type ဖြစ်ပေါ်ပုံ
ကို ပြသည်။ ရိုးရိုး `const` ဖြင့် သိမ်းလျှင် property များ၏ literal တန်ဖိုးသည်
`string`/`number` သို့ ချဲ့သည်။ `as const` သည် literal ကို ထိန်းပြီး readonly
ဖြစ်စေသည် — shape ကို မစစ်ပါ။ `satisfies` သည် shape ကို စစ်ပြီး target သည်
literal union ဖြစ်လျှင် literal ကို ထိန်းသည်။ String/number ဖြစ်လျှင်
contextual typing ကြောင့် ချဲ့သည်။ နည်းလမ်း နှစ်ခုကို ပေါင်းလိုလျှင်
`as const satisfies` ကို သုံးသည်။

## ၇။ သတိပြုရန်

1. `as const` နှင့် `satisfies` သည် compile ချိန်တွင်သာ ရှိသည်။ Runtime တွင်
   object ကို freeze လုပ်ခြင်း မရှိပါ။
2. `as const` သည် shape ကို မစစ်ပါ။ Type မကိုက်ညီမှုကို ဖမ်းလိုလျှင်
   `satisfies` ကို တွဲသုံးရမည်။
3. `satisfies` သည် target ပေါ် မူတည်၍ literal ကို ချဲ့နိုင်သည်။ Target ၏
   property type ကို literal union ဖြစ်အောင် ရေးထားမှသာ literal ကျန်သည်။
4. Export လုပ်သော function ၏ return type ကို explicit ရေးရမည်။
   `tsc --declaration` ဖြင့် `.d.ts` ထုတ်သောအခါ inference ပေါ် မူတည်နေသော
   type သည် public API တွင် တိတ်ဆိတ်စွာ ပြောင်းနိုင်သည်။
5. Contextual typing ရှိသော နေရာတွင် callback parameter ကို ထပ်မရေးရ။
   ထပ်ရေးလျှင် annotation နှင့် context မကိုက်ညီမှုကို ဖုံးကွယ်နိုင်သည်။
6. `JSON.parse` ၏ ရလဒ်သည် `any` ဖြစ်သည်။ Annotation ဖြင့် `User` ဟု
   ရေးလျှင် type စစ်ဆေးမှု ရသည် — runtime validation မဟုတ်ပါ။ ထို အကြောင်းကို
   Module 19 တွင် လေ့လာမည်။

## ၈။ ကိုယ်တိုင် စစ်ဆေးရန်

**မေးခွန်း 1** — `const role = "admin"` နှင့် `let status = "admin"` ၏ type ကွာခြားချက်မှာ
အဘယ်နည်း။

**အဖြေ** — `role` သည် literal `"admin"` ဖြစ်သည်။ `status` သည် `string` ဖြစ်သည်။
`let` သည် ပြန်လည် assign လုပ်နိုင်သောကြောင့် ချဲ့သည်။

**မေးခွန်း 2** — `const out = [];` သည် အဘယ်ကြောင့် annotation လိုသနည်း။

**အဖြေ** — ဗလာ array တွင် element type မရှိသဖြင့် compiler သည် evolving
`any[]` ကို သုံးသည်။ ဖတ်သော နေရာတွင် TS7034/TS7005 ထွက်သည်။ `const out: string[] = []`
ဟု ရေးရမည်။

**မေးခွန်း 3** — `users.map((user) => user.name)` တွင် `user` ကို annotate မလုပ်ရသော
အကြောင်းရင်းမှာ အဘယ်နည်း။

**အဖြေ** — `map` ၏ callback signature က parameter type ကို ပေးထားသဖြင့်
contextual typing က type ကို သိသည်။

**မေးခွန်း 4** — `{ retries: 3 } satisfies { retries: number }` တွင် `retries` ၏ type မှာ
`3` လော `number` လော။

**အဖြေ** — `number`။ Target ၏ property type သည် `number` ဖြစ်သဖြင့် contextual
typing က literal ကို ချဲ့သည်။ `{ retries: "3" } satisfies { retries: number }` ကဲ့သို့
မကိုက်ညီလျှင် error ထွက်သည်။

**မေးခွန်း 5** — literal type ကို ထိန်းသိမ်းပြီး shape ကိုပါ စစ်လိုလျှင် မည်သို့
ရေးမည်။

**အဖြေ** — `{ ... } as const satisfies Config` ဟု ရေးသည်။ `as const` က literal
ကို ထိန်းပြီး `satisfies` က shape ကို စစ်သည်။

## AI နှင့် ဆက်စပ်မှု (AI Connection)

MCP SDK ၏ `registerTool` handler သည် `{ content: [{ type: "text", text: "..." }] }` ပုံစံဖြင့် ပြန်ရမည်။ SDK ၏ type များက handler ၏ return shape ကို သတ်မှတ်ထားသဖြင့် contextual typing အရ `type: "text"` ကဲ့သို့သော literal များကို မှန်ကန်စွာ ကောက်ယူပေးသည်။ Shape လွဲပါက compile ချိန်တွင် error ထွက်သည်။ Tool အမည်များကို constant map အဖြစ် ထားရာတွင် `as const` သည် literal type ကို ထိန်းသိမ်းပေးပြီး `keyof typeof` ဖြင့် tool name union ကို ဆင်းသက်နိုင်သည်။ Config object များကို `satisfies` ဖြင့် စစ်ဆေးလျှင် shape မှားက ဖမ်းမိပြီး literal တန်ဖိုးများကိုပါ မဆုံးရှုံးစေပါ။ Exported function များ၏ return type ကို explicit ရေးခြင်းသည် SDK boundary တွင် contract ကို ရှင်းလင်းစေသောကြောင့် ဤ module ၏ annotation စည်းမျဉ်းများသည် MCP server code တွင် တိုက်ရိုက် အသုံးဝင်သည်။

## Technical review notes

- AceDevHub သင်ခန်းစာတွင် "Without an initializer, `let status;` triggers
  noImplicitAny under strict settings" ဟု ဖော်ပြထားသည်။ TypeScript 7.0.2 တွင်
  စမ်းသပ်ရာ `let status;` သည် evolving `any` ဖြစ်ပြီး ဖတ်ရုံဖြင့် error
  မထွက်ပါ။ Type ကို မဆုံးဖြတ်နိုင်သော နေရာတွင် TS7034/TS7005 ထွက်သည်။
  ထို ဖော်ပြချက်ကို version အလိုက် "needs verification" အဖြစ် မှတ်ရမည်။
- "`[]` alone infers `never[]`" ဟု ဖော်ပြထားသည်ကိုလည်း စမ်းသပ်ခဲ့သည်။
  TypeScript 7.0.2 တွင် `const out = []` သည် evolving `any[]` ဖြစ်သည်။
  `never[]` သည် `const out: never[] = []` ဟု ကိုယ်တိုင် annotation ရေးမှ
  ရသည်။ ဗလာ array အတွက် annotation လိုသည် ဆိုသည့် အကြံပြုချက်မှာ မှန်ကန်သည်။
- "`satisfies` validates shape while preserving narrow literals" ဟု ဖော်ပြထားသည်။
  စမ်းသပ်ရာတွင် literal သည် target ၏ property type ပေါ် မူတည်သည် —
  `{ mode: "safe" } satisfies { mode: "safe" | "fast" }` တွင် `"safe"` ကျန်သည်၊
  `{ retries: 3 } satisfies { retries: number }` တွင် `number` သို့ ချဲ့သည်။
  ထို ကွာခြားချက်ကို အပိုင်း ၆ တွင် ဖော်ပြထားသည်။
- Error code များ (TS2322, TS2345, TS2339, TS2353, TS4104, TS7005, TS7006, TS7034)
  ကို TypeScript 7.0.2 တွင် run ပြီး အတည်ပြုထားသည်။
- `as const satisfies Config` သည် shape စစ်ခြင်းနှင့် literal ထိန်းခြင်း
  နှစ်ခုလုံးကို ပေးကြောင်း `tsc --noEmit` ဖြင့် စစ်ထားသည်။
- ဤ module ၏ `lab.ts` တွင် `MODES` ကို `satisfies Record<Mode, ServerConfig>` ဖြင့်
  သတ်မှတ်ထားသည်။ `Record` ကြောင့် property type များသည် `number` ဖြစ်ပြီး
  literal မကျန်ပါ။ Literal ထိန်းချင်သော နေရာတွင် `satisfies { mode: Mode }`
  ကဲ့သို့ target ကို literal union ဖြစ်အောင် ရေးရမည်။

## References & Further Reading

- AceDevHub — Type Inference vs Explicit Annotations — https://acedevhub.com/learn/typescript/type-inference-and-annotations
- TypeScript Handbook — Type Inference — https://www.typescriptlang.org/docs/handbook/type-inference.html
- TypeScript 4.9 Release Notes — `satisfies` — https://www.typescriptlang.org/docs/handbook/release-notes/typescript-4-9.html
- TypeScript 3.4 Release Notes — `const` assertions — https://www.typescriptlang.org/docs/handbook/release-notes/typescript-3-4.html
- TypeScript Playground — https://www.typescriptlang.org/play
