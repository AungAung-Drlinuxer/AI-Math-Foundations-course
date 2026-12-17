# Module 12 — Type Narrowing နှင့် Type Guard များ

> Source lesson — https://acedevhub.com/learn/typescript/type-narrowing-and-type-guards
> ရည်ညွှန်း — TypeScript Handbook, "Narrowing"

Union type သည် "တန်ဖိုးက ဘာဖြစ်နိုင်သနည်း" ကို ဖော်ပြသည်။ **Narrowing** သည်
"ဤ branch ထဲတွင် တန်ဖိုးက ဘာဖြစ်သည်" ကို သက်သေပြသည်။ TypeScript သည် `if`,
`else`, early return နှင့် `switch` တို့ကို ဖြတ်လျှောက်ပြီး branch တစ်ခုစီတွင်
type ကို ကျဉ်းစေသည်။ Narrowing မရှိလျှင် `string | number` ပေါ်တွင် string
method များကို မခေါ်နိုင်သလို object union ၏ variant-specific field ကိုလည်း
မဖတ်နိုင်ပါ။ ဤ module တွင် `typeof`၊ truthiness၊ `in`၊ `instanceof`၊ custom type
predicate နှင့် assignment ဖြင့် narrowing လုပ်ပုံကို လေ့လာမည်။

## ၁။ ပြဿနာ — Union ရှိသော်လည်း မည်သည့် member ဖြစ်ကြောင်း မသိခြင်း

Shape နှစ်မျိုးကို object union အဖြစ် ဖော်ပြထားသော JavaScript function တစ်ခုကို
ကြည့်ပါ။

```js
// shapes.js — JavaScript, shape ၏ ပုံစံကို မစစ်ပါ
function area(shape) {
  return Math.PI * shape.radius ** 2;
}
console.log(area({ radius: 2 }));
console.log(area({ side: 3 }));
// → 12.566370614359172
// → NaN
```

`{ side: 3 }` ကို ပေးလိုက်သောအခါ `shape.radius` သည် `undefined` ဖြစ်သဖြင့်
ရလဒ်သည် `NaN` ဖြစ်သွားသည်။ Error မထွက်သဖြင့် ပြဿနာကို နောက်ပိုင်းတွင်သာ
တွေ့ရသည်။ TypeScript တွင် shape ကို union အဖြစ် ဖော်ပြထားမည်။

```ts
type Shape = { radius: number } | { side: number };

function area(shape: Shape): number {
  return Math.PI * shape.radius ** 2;
}
// error TS2339: Property 'radius' does not exist on type 'Shape'.
//   Property 'radius' does not exist on type '{ side: number; }'.
```

`Shape` ၏ member တစ်ခုဖြစ်သော `{ side: number }` တွင် `radius` မရှိသဖြင့်
`tsc` က ခွင့်မပြုပါ။ Member တစ်ခုစီတွင် ကွဲပြားသော field များ ရှိသောအခါ
မည်သည့် member ဖြစ်ကြောင်း အရင် စစ်ရမည်။ ထို စစ်ဆေးမှုကို **type guard** ဟု
ခေါ်သည်။

## ၂။ Narrowing ဆိုသည်မှာ branch တစ်ခုအတွင်း type ကို ကျဉ်းစေခြင်း

TypeScript သည် control-flow analysis ဖြင့် variable ၏ type ကို code လမ်းကြောင်း
တစ်လျှောက် ခြေရာခံသည်။ `if` branch ထဲတွင် စစ်ဆေးမှု မှန်ကြောင်း သိသဖြင့်
type ကို ကျဉ်းစေသည်။ ထို refinement သည် variable ကို ပြန်မပြောင်းမချင်း
သို့မဟုတ် scope မကုန်မချင်း ဆက်လက် ရှိသည်။

| Guard | သင့်တော်သော အခြေအနေ | ဥပမာ |
|---|---|---|
| `typeof` | primitive (`string`, `number`, `boolean`, `undefined`, `function`) | `typeof value === "string"` |
| Truthiness | `null`/`undefined` ကို ဖယ်ရန် (`""`, `0`, `false` ပါ ဖယ်သည်) | `if (value)` |
| `in` | object union ၏ member ခွဲခြားရန် | `"radius" in shape` |
| `instanceof` | class instance (custom `Error` အပါ) | `error instanceof Error` |
| `value is T` | ကိုယ်ပိုင် runtime စစ်ဆေးမှု | `isUser(value)` |

**Figure 1 — `unknown` value တစ်ခုကို guard များဖြင့် branch ခွဲထုတ်ပုံ**

```mermaid
flowchart TD
  A["value: unknown"] --> B{"value === null?"}
  B -->|"true"| C["null branch"]
  B -->|"false"| D{"typeof value"}
  D -->|"'string'"| E["string branch<br/>string method များ"]
  D -->|"'number'"| F["number branch<br/>toFixed / arithmetic"]
  D -->|"'object'"| G["object branch<br/>in / Array.isArray"]
```

ပုံရှင်းလင်းချက်။ ဤပုံသည် `unknown` type ရှိသော value တစ်ခုကို စစ်ဆေးမှုများအဆင့်ဆင့်
ဖြင့် ခွဲထုတ်သည့် လမ်းကြောင်းကို ပြသည်။ `unknown` ပေါ်တွင် property သို့မဟုတ်
method ကို တိုက်ရိုက် မခေါ်နိုင်သဖြင့် အရင် `null` ကို စစ်ပြီး ထို့နောက်
`typeof` ဖြင့် primitive အမျိုးအစားကို ခွဲသည်။ Branch တစ်ခုစီထဲတွင် TypeScript က
value ၏ type ကို ကျဉ်းစေသဖြင့် ထို branch နှင့် သက်ဆိုင်သော operation ကိုသာ
ခေါ်နိုင်သည်။

## ၃။ `typeof` နှင့် primitive narrowing

`typeof` သည် primitive type များအတွက် အဓိက guard ဖြစ်သည်။ `"string"`, `"number"`,
`"boolean"`, `"undefined"`, `"function"`, `"bigint"`, `"symbol"` ကို ပြန်သည်။

```ts
function describe(value: string | number | boolean): string {
  if (typeof value === "string") return `string(${value.length})`;
  if (typeof value === "number") return `number(${value.toFixed(1)})`;
  return `boolean(${value ? "true" : "false"})`;
}
console.log(describe("hello"));
console.log(describe(3.14159));
console.log(describe(false));
// → string(5)
// → number(3.1)
// → boolean(false)
```

နောက်ဆုံး branch တွင် `value` ၏ type သည် `boolean` သာ ကျန်သည်ကို TypeScript က
တွက်ချက်သည်။ ထို့ကြောင့် `value ? "true" : "false"` ကို ခေါ်နိုင်သည်။

သတိထားရမည့် အချက်တစ်ခု ရှိသည် — `typeof null` ၏ ရလဒ်သည် `"object"` ဖြစ်သည်။
ထို့ကြောင့် `null` ကို `typeof` ဖြင့် မခွဲနိုင်ပါ။

```ts
function kind(value: unknown): string {
  if (value === null) return "null";
  return typeof value;
}
console.log(kind(null));
console.log(typeof null);
console.log(kind({}));
// → null
// → object
// → object
```

`null` ကို အရင် သီးသန့် စစ်ရသည်။ `Array.isArray()` သည် array အတွက် ရှိပြီး
သော built-in guard ဖြစ်သည်။

## ၄။ Truthiness — `""`, `0`, `false` ကိုပါ ဖယ်သည်

`if (value)` ဟု စစ်လျှင် TypeScript က `null` နှင့် `undefined` ကို ဖယ်ပေးသည်။
သို့သော် JavaScript ၏ falsy တန်ဖိုးများ ဖြစ်သော `""`, `0`, `false`, `NaN` ကိုလည်း
ဖယ်သည်။ ထို အပြုအမူကို သိထားရမည်။

```ts
function fallback(value: string | null | undefined): string {
  return value ? value : "(empty)";
}
console.log(fallback("Ada"));
console.log(fallback(""));
console.log(fallback(null));
console.log(fallback(undefined));
// → Ada
// → (empty)
// → (empty)
// → (empty)

function countOrMinusOne(n: number | null): number {
  return n ? n : -1;
}
console.log(countOrMinusOne(0));
console.log(countOrMinusOne(null));
console.log(countOrMinusOne(5));
// → -1
// → -1
// → 5
```

`countOrMinusOne(0)` သည် `0` ကို ပြန်ရမည့်အစား `-1` ကို ပြန်သည်။ `0` သည်
အဓိပ္ပာယ်ရှိသော တန်ဖိုး ဖြစ်လျှင် truthiness မသုံးရ — `n === null` ဟု
တိကျစွာ စစ်ရမည်။ Truthiness သည် "ဗလာ သို့မဟုတ် မရှိ" ဟု အဓိပ္ပာယ်ရသော
စာသားများအတွက်သာ သင့်တော်သည်။

## ၅။ `in` operator — object union ကို ခွဲခြားခြင်း

Object union ၏ member များတွင် ကွဲပြားသော property များ ရှိလျှင် `in` ဖြင့်
ခွဲခြားနိုင်သည်။ `in` သည် property ရှိမရှိကို runtime တွင် စစ်ပြီး TypeScript က
member ၏ type ကို ကျဉ်းစေသည်။

```ts
type Circle = { radius: number };
type Square = { side: number };

function area(shape: Circle | Square): number {
  if ("radius" in shape) {
    return Math.round(Math.PI * shape.radius ** 2 * 100) / 100;
  }
  return shape.side ** 2;
}
console.log(area({ radius: 2 }));
console.log(area({ side: 3 }));
// → 12.57
// → 9
```

`"radius" in shape` စစ်ပြီးနောက် true branch တွင် `shape` သည် `Circle` ဖြစ်ပြီး
`shape.radius` ကို ဖတ်နိုင်သည်။ Branch နှစ်ခုစလုံးတွင် member တစ်ခုစီသာ
ကျန်သဖြင့် `tsc` က လက်ခံသည်။ `in` သည် prototype chain ကိုပါ စစ်သဖြင့်
`toString` ကဲ့သို့သော inherited property များအတွက် မသင့်တော်ပါ။

## ၆။ `instanceof` — class instance ကို ခွဲခြားခြင်း

Class မှ ဖန်တီးထားသော object များအတွက် `instanceof` ကို သုံးသည်။ Service
layer တွင် custom `Error` subclass များကို ခွဲခြားရန် အသုံးများသည်။

```ts
class ValidationError extends Error {
  readonly field: string;
  constructor(field: string, message: string) {
    super(message);
    this.name = "ValidationError";
    this.field = field;
  }
}

function explain(error: unknown): string {
  if (error instanceof ValidationError) {
    return `validation error on ${error.field}: ${error.message}`;
  }
  if (error instanceof Error) {
    return `error: ${error.message}`;
  }
  return "unknown error";
}
console.log(explain(new ValidationError("email", "invalid email")));
console.log(explain(new Error("timeout")));
console.log(explain("boom"));
// → validation error on email: invalid email
// → error: timeout
// → unknown error
```

`unknown` ဖြစ်သော error ကို `instanceof ValidationError` ဖြင့် စစ်ပြီးမှ
`error.field` ကို ဖတ်နိုင်သည်။ `ValidationError` သည် `Error` ကို extends
လုပ်ထားသဖြင့် ပထမ စစ်ဆေးမှု မကိုက်လျှင် ဒုတိယ `instanceof Error` က
ဖမ်းသည်။ Catch block တွင် error သည် `unknown` ဖြစ်သဖြင့် ထို စစ်ဆေးမှုများ လိုသည်။

## ၇။ Custom type predicate — `value is T`

Runtime စစ်ဆေးမှုကို function တစ်ခုထဲတွင် ထည့်ပြီး return type ကို
`value is User` ဟု ရေးလျှင် TypeScript က ထို function ကို type guard အဖြစ်
အသိအမှတ်ပြုသည်။ ထို function သည် `true` ပြန်လျှင် argument ၏ type သည် `User`
ဖြစ်သည်ဟု compiler က ယုံကြည်သည်။

```ts
type User = { name: string; email: string };

function isUser(value: unknown): value is User {
  if (typeof value !== "object" || value === null) return false;
  const record = value as Record<string, unknown>;
  return typeof record.name === "string" && typeof record.email === "string";
}

function format(value: unknown): string {
  if (isUser(value)) return `${value.name} <${value.email}>`;
  return "not a user";
}
console.log(format({ name: "Ada", email: "ada@example.com" }));
console.log(format({ name: "Ada" }));
console.log(format(null));
// → Ada <ada@example.com>
// → not a user
// → not a user

const raw: Array<string | null> = ["ada", null, "bo"];
const names: string[] = raw.filter((item): item is string => item !== null);
console.log(names.join(","));
// → ada,bo
```

Type predicate သည် **မှန်ကန်ရမည်**။ စစ်ဆေးမှု မှားယွင်းစွာ ရေးထားလျှင်
TypeScript သည် ထို မှားသော အချက်ကို ယုံကြည်ပြီး runtime တွင် error ဖြစ်ပေါ်နိုင်သည်။
ဥပမာ — `isUser` က `record.email` ကို မစစ်ဘဲ `true` ပြန်လျှင် `format` ထဲတွင်
`value.email` သည် `undefined` ဖြစ်နေနိုင်သည်။ Type predicate သည် compiler ကို
ပေးသော ကတိစကား ဖြစ်သဖြင့် runtime စစ်ဆေးမှုနှင့် တိကျစွာ ကိုက်ညီရမည်။

**Figure 2 — Type predicate သည် true နှင့် false branch တွင် type ကို မတူစွာ သတ်မှတ်ပုံ**

```mermaid
flowchart TD
  A["isUser(value): value is User"] --> B{"predicate true?"}
  B -->|"true"| C["true branch တွင် value: User<br/>value.email ဖတ်နိုင်သည်"]
  B -->|"false"| D["false branch တွင် value: unknown<br/>property မဖတ်ရ"]
  C --> E["runtime စစ်ဆေးမှုကို တစ်ကြိမ်သာ ရေးရသည်"]
  D --> E
```

ပုံရှင်းလင်းချက်။ `isUser` သည် `value is User` ဟု return type ရေးထားသဖြင့်
`if (isUser(value))` စစ်ဆေးမှု၏ true branch တွင် TypeScript က `value` ကို `User`
အဖြစ် သတ်မှတ်သည်။ False branch တွင် `unknown` အတိုင်း ကျန်သဖြင့် property ကို
မဖတ်ရသေးပါ။ ထို နည်းလမ်းသည် စစ်ဆေးမှု logic ကို function တစ်ခုတည်းတွင်
စုစည်းသဖြင့် module အနှံ့ ပြန်သုံးနိုင်သည်။

## ၈။ Assignment နှင့် control-flow narrowing

Early return နှင့် assignment တို့သည်လည်း type ကို ကျဉ်းစေသည်။ `null` ကို
အရင် ဖယ်လိုက်လျှင် ကျန်သော code တွင် `value` သည် `string | number` ဖြစ်သည်။
နောက်တွင် အလုပ်လုပ်ပြီး type ကို ကျဉ်းစေနိုင်သည်။

```ts
function normalize(value: string | number | null): string {
  if (value === null) return "empty";
  let text: string | number = value;
  if (typeof text === "number") {
    text = text.toFixed(2);
  } else {
    text = text.trim();
  }
  return text === "" ? "empty" : text;
}
console.log(normalize(null));
console.log(normalize(3.5));
console.log(normalize("  Ada "));
console.log(normalize("  "));
// → empty
// → 3.50
// → Ada
// → empty
```

`if` နှင့် `else` branch နှစ်ခုစလုံးတွင် `text` ကို `string` သို့ ပြောင်းလိုက်သဖြင့်
ထို block ပြီးနောက်တွင် `text` ၏ type သည် `string` ဖြစ်သည်။ ထို့ကြောင့်
`text === ""` ကို စစ်နိုင်သည်။ Narrowing သည် `let` variable တွင် assignment ကို
ခြေရာခံသဖြင့် ထို ပုံစံ အလုပ်လုပ်သည်။

## ၉။ သတိပြုရန်

1. **`typeof null === "object"` ဖြစ်သည်။** `null` ကို `typeof` ဖြင့်
   မခွဲနိုင်ပါ။ `value === null` ဟု သီးသန့် စစ်ရမည်။
2. **Truthiness သည် `""`, `0`, `false` ကို ဖယ်သည်။** အဓိပ္ပာယ်ရှိသော `0` သို့မဟုတ်
   `""` ပါဝင်နိုင်လျှင် `=== undefined` သို့မဟုတ် `=== null` ဟု တိကျစွာ စစ်ရမည်။
3. **Type predicate ကို မှန်ကန်စွာ ရေးရမည်။** `value is T` သည် compiler ကို
   ပေးသော ကတိစကား ဖြစ်သည်။ မှားသော predicate သည် type စစ်ဆေးမှုကို
   တိတ်ဆိတ်စွာ ချိုးဖျက်သည်။
4. **`as` ဖြင့် narrow မလုပ်ရ။** `value as User` ဟု ရေးလျှင် runtime စစ်ဆေးမှု
   မရှိဘဲ compiler က ယုံကြည်သွားသည်။ Type predicate သို့မဟုတ် `in` ကို
   သုံးရမည်။
5. **`in` သည် prototype chain ကိုပါ စစ်သည်။** `toString` ကဲ့သို့သော
   inherited property များသည် `in` အတွက် true ဖြစ်နိုင်သဖြင့် object ၏
   ကိုယ်ပိုင် field များအတွက်သာ သုံးသင့်သည်။
6. **Guard များသည် branch အတွင်းသာ သက်ရောက်သည်။** Branch ကို ကျော်လွန်လျှင်
   သို့မဟုတ် variable ကို ပြန်ပြောင်းလျှင် type သည် မူလ union သို့
   ပြန်ကျယ်နိုင်သည်။

## ၁၀။ ကိုယ်တိုင် စစ်ဆေးရန်

**မေးခွန်း 1** — `typeof null` သည် ဘာကို ပြန်သနည်း။

**အဖြေ** — `"object"` ကို ပြန်သည်။ ထို့ကြောင့် `null` ကို `typeof` ဖြင့် မခွဲနိုင်ဘဲ
`value === null` ဟု သီးသန့် စစ်ရသည်။

**မေးခွန်း 2** — `if (value)` ဟု စစ်လျှင် မည်သည့် တန်ဖိုးများ ဖယ်ခံရသနည်း။

**အဖြေ** — `null`, `undefined` အပြင် `""`, `0`, `false`, `NaN` တို့လည်း ဖယ်ခံရသည်။
`0` သို့မဟုတ် `""` ကို ထိန်းသိမ်းလိုလျှင် `=== null` သို့မဟုတ် `=== undefined`
ဟု စစ်ရမည်။

**မေးခွန်း 3** — Object union ၏ member နှစ်ခုကို `in` ဖြင့် မည်သို့ ခွဲသနည်း။

**အဖြေ** — Member တစ်ခုတွင်သာ ရှိသော property အမည်ကို `"radius" in shape` ဟု
စစ်သည်။ True branch တွင် ထို member သာ ကျန်သဖြင့် ၎င်း၏ field ကို ဖတ်နိုင်သည်။

**မေးခွန်း 4** — Type predicate ၏ return type ကို `boolean` ဟု ရေးလျှင် ဘာကွာသနည်း။

**အဖြေ** — `boolean` ဟု ရေးလျှင် TypeScript က `true` ပြန်လျှင် argument ၏ type ကို
ကျဉ်းပေးမည်မဟုတ်ပါ။ `value is User` ဟု ရေးမှသာ true branch တွင် `User` အဖြစ်
သတ်မှတ်သည်။

**မေးခွန်း 5** — Custom `Error` subclass ကို ခွဲခြားရန် မည်သည့် guard သုံးသနည်း။

**အဖြေ** — `instanceof` ကို သုံးသည်။ Catch block ရှိ error သည် `unknown` ဖြစ်သဖြင့်
`instanceof ValidationError` နှင့် `instanceof Error` ကို အစဉ်လိုက် စစ်ပြီးမှ
`field` နှင့် `message` ကို ဖတ်နိုင်သည်။

## ၁၁။ AI နှင့် ဆက်စပ်မှု (AI Connection)

MCP client နှင့် server ချိတ်ဆက်ရာတွင် initialize handshake ၌ ပြန်လာသော capabilities သည် optional field များပါသည့် object ဖြစ်သည်။ Server က `tools`, `resources`, `prompts` မည်သည့် capability ကို ထောက်ပံ့သည်ကို `in` operator နှင့် truthiness narrowing ဖြင့် စစ်ဆေးပြီးမှ သက်ဆိုင်ရာ method များကို ခေါ်ဆိုရမည်။ ထို့အပြင် JSON-RPC result သည် runtime တွင် `unknown` သဘောရှိသဖြင့် `typeof` နှင့် custom type predicate များဖြင့် shape ကို အရင် စစ်ဆေးရသည်။ Zod ၏ `safeParse` ရလဒ်ကို `success` discriminant ဖြင့် ခွဲခြားခြင်းသည် ဤ module ၏ narrowing နည်းလမ်းများကို လက်တွေ့ အသုံးချခြင်း ဖြစ်သည်။ ဤသို့ စစ်ဆေးမှုများက မထောက်ပံ့သော capability ကို ခေါ်မိခြင်းမှ ကာကွယ်ပေးသည်။

## Technical review notes

- Error code TS2339 နှင့် စာသားကို TypeScript 7.0.2 တွင် run ပြီး ရေးထားသည်။
  Version အလိုက် စာသား အနည်းငယ် ကွဲနိုင်သည်။
- `typeof null === "object"` သည် JavaScript ၏ ရှေးကတည်းက ရှိသော အပြုအမူ ဖြစ်ပြီး
  TypeScript ၏ type system တွင် `null` သည် သီးသန့် type ဖြစ်သည်။ ထို့ကြောင့်
  `typeof` ဖြင့် `null` ကို မခွဲနိုင်ပါ။
- `raw.filter((item): item is string => item !== null)` ကဲ့သို့သော inline type
  predicate ကို TypeScript 7.0.2 တွင် စမ်းသပ်ပြီး `string[]` ရရှိကြောင်း
  အတည်ပြုထားသည်။
- Class field declaration (`readonly field: string;`) ပါသော custom `Error`
  subclass ကို Node 26.10.0 ၏ type stripping က run နိုင်ကြောင်း စမ်းသပ်ထားသည်။
  `erasableSyntaxOnly` နှင့် ကိုက်ညီသည်။
- Source lesson ၏ "Assignment and control-flow narrowing" အပိုင်းတွင်
  `array.includes` ဖြင့် literal union ကို narrowing လုပ်ခြင်းကို ဖော်ပြထားသည်။
  ထို အပြုအမူသည် `Array.includes` ၏ signature အပေါ် မူတည်သဖြင့် version
  အလိုက် ကွာနိုင်သည် — needs verification။ ဤ module ၏ lab တွင် ထို အပိုင်းကို
  အသုံးမပြုပါ။
- `ValidationError` ကို `extends Error` ဖြင့် ရေးသောအခါ `instanceof` အလုပ်လုပ်ရန်
  `target` သည် ES2015 အထက် ဖြစ်ရမည်။ ဤ course ၏ `tsconfig.json` တွင်
  `target: ES2022` ဖြစ်သည်။

## References & Further Reading

- AceDevHub — Type Narrowing and Type Guards — https://acedevhub.com/learn/typescript/type-narrowing-and-type-guards
- TypeScript Handbook — Narrowing — https://www.typescriptlang.org/docs/handbook/2/narrowing.html
- TypeScript Handbook — `typeof` Type Guards — https://www.typescriptlang.org/docs/handbook/2/narrowing.html#typeof-type-guards
- TypeScript Handbook — The `in` Operator — https://www.typescriptlang.org/docs/handbook/2/narrowing.html#the-in-operator-narrowing
- TypeScript Handbook — `instanceof` Narrowing — https://www.typescriptlang.org/docs/handbook/2/narrowing.html#instanceof-narrowing
- TypeScript Handbook — Type Predicates — https://www.typescriptlang.org/docs/handbook/2/narrowing.html#using-type-predicates
