# Module 10 — Union နှင့် Literal Type များ

> Source lesson — https://acedevhub.com/learn/typescript/unions-and-literal-types
> ရည်ညွှန်း — TypeScript Handbook, "Union Types" နှင့် "Literal Types"

လက်တွေ့ application တွင် တန်ဖိုးတစ်ခုသည် အမျိုးအစား တစ်မျိုးတည်း ဖြစ်နေတတ်သည်မဟုတ်ပါ။
API ၏ status သည် `"pending"`, `"success"`, `"error"` အနက် တစ်ခု ဖြစ်နိုင်သည်။ Legacy
system မှ ID သည် `string` သို့မဟုတ် `number` ဖြစ်နိုင်သည်။ JavaScript တွင် ထို
အခြေအနေကို ဖော်ပြရန် type နည်းလမ်း မရှိသဖြင့် developer သည် comment နှင့် စိတ်ထဲတွင်သာ
မှတ်ထားရသည်။ TypeScript ၏ **union type** သည် "A သို့မဟုတ် B" ဟူသော အခြေအနေကို
type system ထဲတွင် တိုက်ရိုက် ဖော်ပြခွင့်ပြုသည်။ **literal type** သည် `string`
ကဲ့သို့သော ကျယ်ပြန့်သည့် type ကို တိကျသော တန်ဖိုးအစုအဖြစ် ကန့်သတ်သည်။ ဤ module တွင်
union type၊ string literal union၊ result union နှင့် `never` ဖြင့် exhaustiveness
စစ်ဆေးခြင်းတို့ကို လေ့လာမည်။

## ၁။ ပြဿနာ — စာသားတစ်လုံး လွဲနေခြင်းကို runtime အထိ မသိခြင်း

Status ကို စာသားဖြင့် ကိုယ်စားပြုသော JavaScript function တစ်ခုကို ကြည့်ပါ။

```js
// status.js — status သည် မည်သည့် စာသားမဆို လက်ခံသည်
function label(status) {
  if (status === "pending") return "Waiting";
  if (status === "succes") return "Done";
  return "Failed";
}

console.log(label("pending"));
console.log(label("success"));
// → Waiting
// → Failed
```

`"success"` ကို ပေးလိုက်သော်လည်း ရလဒ်သည် `"Failed"` ဖြစ်သည်။ အကြောင်းမှာ ဒုတိယ
`if` တွင် `"succes"` ဟု `s` တစ်လုံး လွဲနေသောကြောင့် ဖြစ်သည်။ ထို အမှားသည် syntax
error မဟုတ်သဖြင့် editor က မတားဆီးပါ။ `label("success")` ကို စစ်သော test မရှိလျှင်
အမှားသည် production အထိ ရောက်သွားမည်။

TypeScript တွင် status ၏ ဖြစ်နိုင်သော တန်ဖိုးများကို type အဖြစ် ကြေငြာထားမည်။

```ts
type Status = "pending" | "success" | "error";

function label(status: Status): string {
  if (status === "pending") return "Waiting";
  if (status === "succes") return "Done";
  return "Failed";
}
// error TS2367: This comparison appears to be unintentional because the types
// '"error" | "success"' and '"succes"' have no overlap.
```

ပထမ `if` က `"pending"` ကို ဖယ်လိုက်သဖြင့် ဒုတိယ `if` တွင် `status` ၏ ကျန်သော
type သည် `"error" | "success"` ဖြစ်သည်။ `"succes"` သည် ထို union ထဲတွင် မပါသဖြင့်
`tsc` က နှိုင်းယှဉ်မှုကို run မလုပ်မီ ဖမ်းသည်။

## ၂။ Union type ဆိုသည်မှာ "A သို့မဟုတ် B"

`|` operator ဖြင့် union ကို ဖန်တီးသည်။ အရေးကြီးသော စည်းမျဉ်းတစ်ခု ရှိသည် —
union ၏ member အားလုံးပေါ်တွင် ရှိသော property နှင့် method ကိုသာ narrowing
မလုပ်ဘဲ သုံးခွင့်ပြုသည်။ `toString()` သည် `string` နှင့် `number` နှစ်ခုလုံးတွင်
ရှိသဖြင့် ခေါ်နိုင်သည်။ `length` နှင့် `slice()` သည် `string` တွင်သာ ရှိသဖြင့်
`tsc` က ခွင့်မပြုပါ။

```ts
function shorten(value: string | number): string {
  return value.length > 3 ? value.slice(0, 3) : value;
}
// error TS2339: Property 'length' does not exist on type 'string | number'.
//   Property 'length' does not exist on type 'number'.
// error TS2339: Property 'slice' does not exist on type 'string | number'.
//   Property 'slice' does not exist on type 'number'.
// error TS2322: Type 'string | number' is not assignable to type 'string'.
//   Type 'number' is not assignable to type 'string'.
```

Error က "ဘယ် member တွင် ထို property မရှိသနည်း" ကို ပြသည် — `number` တွင် မရှိပါ။
ဖြေရှင်းရန် နည်းလမ်းမှာ `typeof` ဖြင့် စစ်ပြီး string branch ကို သီးသန့်
ခွဲထုတ်ခြင်း ဖြစ်သည်။

```ts
function shorten(value: string | number): string {
  if (typeof value === "string") {
    return value.length > 3 ? value.slice(0, 3) : value;
  }
  return `#${value}`;
}

console.log(shorten("ABCDE"));
console.log(shorten("AB"));
console.log(shorten(12345));
// → ABC
// → AB
// → #12345
```

`if (typeof value === "string")` branch ထဲတွင် TypeScript က `value` ကို `string`
အဖြစ် သိသည်။ ထို branch ကို ကျော်လွန်သွားသောအခါ `value` သည် `number` သာ ကျန်သည်။
ထို လုပ်ငန်းစဉ်ကို **narrowing** ဟု ခေါ်သည်။ ၎င်း၏ အသေးစိတ် စည်းမျဉ်းများကို
module 12 တွင် လေ့လာမည်။

Union ကို အသုံးပြုပုံ အဓိက ပုံစံများမှာ အောက်ပါအတိုင်း ဖြစ်သည်။

| ပုံစံ | ဥပမာ | သင့်တော်သော အခြေအနေ |
|---|---|---|
| Primitive union | `string \| number` | တစ်ခုတည်းသော value တွင် အမျိုးအစား နှစ်မျိုး ဖြစ်နိုင်သော ID |
| Literal union | `"draft" \| "published" \| "archived"` | ဖြစ်နိုင်သော တန်ဖိုး အရေအတွက် ကန့်သတ်ထားသော state |
| Object union | `{ ok: true; data: string } \| { ok: false; error: string }` | အောင်မြင်မှု နှင့် အမှား ရလဒ် ခွဲခြားခြင်း |
| Array union | `Array<string \| number>` | ဒြပ်စင် တစ်ခုစီက အမျိုးအစား နှစ်မျိုး ဖြစ်နိုင်သော list |

`enum` ကို ဤ course တွင် မသုံးရပါ — `tsconfig.json` ၏ `erasableSyntaxOnly` က
`enum` ကို ပိတ်ထားသည်။ Union နှင့် `as const` က `enum` ၏ အခန်းကဏ္ဍကို
runtime object မပါဘဲ ဖြည့်ဆည်းပေးသည်။

**Figure 1 — `string | number` union ကို `typeof` ဖြင့် ခွဲထုတ်သော လမ်းကြောင်း**

```mermaid
flowchart TD
  A["value: string | number"] --> B{"typeof value === 'string'?"}
  B -->|"true"| C["branch အတွင်း value: string<br/>length / slice သုံးနိုင်သည်"]
  B -->|"false"| D["ကျန်သော branch တွင် value: number"]
  C --> E["string ကို ပြန်သည်"]
  D --> F["#${value} ဟု ပြောင်းသည်"]
  F --> E
```

ပုံရှင်းလင်းချက်။ ဤပုံသည် `shorten(value: string | number)` ၏ အတွင်းပိုင်း
ဆုံးဖြတ်ချက်ကို ပြသည်။ `typeof value === "string"` စစ်ဆေးမှုသည် true ဖြစ်လျှင်
string branch ထဲတွင် `value` ကို `string` အဖြစ် သုံးနိုင်သည်။ false ဖြစ်လျှင်
union ၏ ကျန်သော member ဖြစ်သည့် `number` သာ ကျန်သည်ကို TypeScript က
တွက်ချက်သည်။ branch နှစ်ခုစလုံးသည် `string` return type ကို ပြည့်မီသဖြင့်
`tsc` က လက်ခံသည်။

## ၃။ String literal union — တန်ဖိုးကို စာသားအစုအဖြစ် ကန့်သတ်ခြင်း

Literal type ဆိုသည်မှာ `string` ကဲ့သို့သော ကျယ်ပြန့်သည့် type ကို တိကျသော
တန်ဖိုးတစ်ခုသို့ ကျဉ်းစေသော type ဖြစ်သည်။ `"pending"` သည် literal type တစ်ခု
ဖြစ်သည်။ ၎င်းတို့ကို `|` ဖြင့် ပေါင်းလျှင် ဖြစ်နိုင်သော တန်ဖိုး အစုအဖြစ်
သတ်မှတ်နိုင်သည်။

```ts
type Status = "pending" | "success" | "error";

function message(status: Status): string {
  switch (status) {
    case "pending":
      return "Waiting";
    case "success":
      return "Done";
    case "error":
      return "Failed";
  }
}

console.log(message("pending"));
console.log(message("success"));
console.log(message("error"));
// → Waiting
// → Done
// → Failed
```

`message` တွင် `default` branch မရှိသော်လည်း `tsc` error မထုတ်ပါ။ အကြောင်းမှာ
union member အားလုံးကို case တစ်ခုစီက ဖုံးလွှမ်းထားကြောင်း compiler က
သိသောကြောင့် ဖြစ်သည်။ Union ထဲ မပါသော စာသားကို ခေါ်လျှင် —

```ts
type Status = "pending" | "success" | "error";

function message(status: Status): string {
  if (status === "success") return "Done";
  return "Waiting";
}

message("done");
// error TS2345: Argument of type '"done"' is not assignable to parameter of type 'Status'.
```

String literal union ၏ အကျိုးကျေးဇူးများမှာ typo ကို compile ချိန်တွင် ဖမ်းခြင်း၊
editor တွင် ဖြစ်နိုင်သော တန်ဖိုးများကို autocomplete ဖြင့် ပြခြင်း၊ runtime
object မလိုသဖြင့် bundle မကြီးမားခြင်းနှင့် JSON မှ လာသော စာသားများနှင့်
တိုက်ရိုက် ကိုက်ညီခြင်းတို့ ဖြစ်သည်။

`as const` array မှ literal union ကို ဆင်းသက်နိုင်သည်။ `as const` ကို module 09
တွင် လေ့လာခဲ့သည်။

```ts
const ROLES = ["admin", "editor", "viewer"] as const;
type Role = (typeof ROLES)[number];

function canEdit(role: Role): boolean {
  return role === "admin" || role === "editor";
}

console.log(canEdit("viewer"));
console.log(canEdit("admin"));
console.log(ROLES.join(" | "));
// → false
// → true
// → admin | editor | viewer
```

`(typeof ROLES)[number]` သည် array ၏ ဒြပ်စင် type များ၏ union ကို ထုတ်ပေးသည်။
ထို့ကြောင့် array ထဲသို့ တန်ဖိုးအသစ် ထည့်လျှင် `Role` type လည်း
အလိုအလျောက် ကျယ်လာသည်။

## ၄။ Result union — အောင်မြင်မှုနှင့် အမှား လမ်းကြောင်းကို ခွဲခြားခြင်း

Error ကို `throw` မလုပ်ဘဲ ရလဒ်ကို value အဖြစ် ပြန်ခြင်းသည် service layer တွင်
အသုံးများသော ပုံစံ ဖြစ်သည်။ Success နှင့် failure ကို object union နှစ်ခုအဖြစ်
ဖော်ပြသည်။

```ts
type LoadResult = { ok: true; data: string[] } | { ok: false; error: string };

function loadRows(rows: string[] | null): LoadResult {
  if (rows === null) {
    return { ok: false, error: "rows missing" };
  }
  return { ok: true, data: rows };
}

function report(result: LoadResult): string {
  if (result.ok) {
    return `loaded ${result.data.length} row(s)`;
  }
  return `error: ${result.error}`;
}

console.log(report(loadRows(["ada", "bo"])));
console.log(report(loadRows(null)));
// → loaded 2 row(s)
// → error: rows missing
```

`ok` field သည် boolean literal type ဖြစ်သည် — `true` သို့မဟုတ် `false`။
`if (result.ok)` ဟု စစ်လိုက်လျှင် TypeScript က branch တစ်ခုစီ၏ shape ကို သိသည်။
စစ်ဆေးမှု မလုပ်ဘဲ `result.data` ကို ဖတ်လျှင် —

```ts
type LoadResult = { ok: true; data: string[] } | { ok: false; error: string };

function bad(result: LoadResult): number {
  return result.data.length;
}
// error TS2339: Property 'data' does not exist on type 'LoadResult'.
//   Property 'data' does not exist on type '{ ok: false; error: string; }'.
```

Result union သည် module 13 တွင် လေ့လာမည့် discriminated union ၏ အခြေခံ ဖြစ်သည် —
`ok` ကို discriminant field အဖြစ် သုံးထားသည်။ Generic version ဖြစ်သော `Result<T>`
ကို module 15 တွင် တည်ဆောက်မည်။

## ၅။ `never` နှင့် exhaustiveness — variant အသစ်ကို မမေ့စေရန်

`never` သည် တန်ဖိုး လုံးဝ မရှိသော type ဖြစ်သည်။ `never` ပြန်သော function သည်
ဘယ်တော့မှ ပုံမှန် ပြန်မည်မဟုတ်ပါ — error ကို `throw` လုပ်သည် သို့မဟုတ်
မပြီးဆုံးနိုင်သော loop ထဲတွင် ရှိနေသည်။ Switch ၏ `default` branch တွင် `never`
ကို လက်ခံသော helper ကို ခေါ်ခြင်းဖြင့် union member အသစ် ထည့်သည့်အခါ
မကိုင်တွယ်ဘဲ ကျန်နေမှုကို compile error ဖြစ်စေနိုင်သည်။

```ts
function assertNever(value: never): never {
  throw new Error(`Unexpected value: ${JSON.stringify(value)}`);
}

type Status = "pending" | "success" | "error";

function retryDelay(status: Status): number {
  switch (status) {
    case "pending":
      return 5;
    case "success":
      return 0;
    case "error":
      return 30;
    default:
      return assertNever(status);
  }
}

console.log(retryDelay("pending"));
console.log(retryDelay("success"));
console.log(retryDelay("error"));
// → 5
// → 0
// → 30
```

Status ၏ member အားလုံးကို case များက ကိုင်တွယ်ပြီးနောက် `default` သို့ ရောက်လာသော
`status` ၏ type သည် `never` ဖြစ်နေသည်။ ထို့ကြောင့် `assertNever(status)` ကို
ခေါ်နိုင်သည်။ ယခု union ထဲသို့ `"cancelled"` ထည့်လိုက်ပြီး `retryDelay` ကို
မပြင်ဘဲ ထားလျှင် case အသစ် မထည့်သေးမီတွင် error ပေါ်လာသည်။

```ts
function assertNever(value: never): never {
  throw new Error(`Unexpected value: ${JSON.stringify(value)}`);
}

type Status = "pending" | "success" | "error" | "cancelled";

function retryDelay(status: Status): number {
  switch (status) {
    case "pending":
      return 5;
    case "success":
      return 0;
    case "error":
      return 30;
    default:
      return assertNever(status);
  }
}
// error TS2345: Argument of type '"cancelled"' is not assignable to parameter of type 'never'.
```

Error သည် `assertNever` ခေါ်သည့် နေရာတွင် ပေါ်လာသဖြင့် variant အသစ် အတွက်
case တစ်ခု ထည့်ရမည်ကို ချက်ချင်း သိသည်။

**Figure 2 — exhaustiveness စစ်ဆေးမှုနှင့် variant အသစ် ထည့်သောအခါ ဖြစ်ပေါ်သော error**

```mermaid
flowchart LR
  A["Status union"] --> B["switch (status)"]
  B --> C["case pending → 5"]
  B --> D["case success → 0"]
  B --> E["case error → 30"]
  B --> F["default → assertNever(status)"]
  F --> G["status ၏ type သည် never"]
  G -->|"variant အသစ် ထည့်လျှင်"| H["TS2345 compile error"]
```

ပုံရှင်းလင်းချက်။ Switch သည် union ၏ member တစ်ခုစီကို case တစ်ခုစီဖြင့်
ကိုင်တွယ်သည်။ Member အားလုံး ဖုံးလွှမ်းပြီးသောအခါ `default` သို့ ရောက်လာနိုင်သော
တန်ဖိုး မရှိတော့သဖြင့် TypeScript က ထို နေရာတွင် `status` ၏ type ကို `never`
အဖြစ် သတ်မှတ်သည်။ `assertNever` သည် `never` ကိုသာ လက်ခံသဖြင့် ဖုံးလွှမ်းမှု
မပြည့်စုံသောအခါ `never` မဟုတ်တော့ဘဲ compile error ဖြစ်ပေါ်သည်။

## ၆။ Union array ကို လှည့်ပတ်ခြင်း

API payload များတွင် ဒြပ်စင် တစ်ခုစီက အမျိုးအစား နှစ်မျိုး ဖြစ်နိုင်သော list
ရှိတတ်သည်။ ဒြပ်စင် တစ်ခုစီကို `typeof` ဖြင့် ခွဲပြီးမှ member-specific
operation ကို ခေါ်နိုင်သည်။

```ts
function summarize(values: Array<string | number>): string {
  let strings = 0;
  let numbers = 0;
  for (const value of values) {
    if (typeof value === "string") strings += 1;
    else numbers += 1;
  }
  return `strings=${strings} numbers=${numbers}`;
}

console.log(summarize(["a", 1, "b", 2, 3]));
console.log(summarize([]));
// → strings=2 numbers=3
// → strings=0 numbers=0
```

`Array<string | number>` သည် `(string | number)[]` နှင့် တူညီသည်။ ထို ပုံစံသည်
`string[] | number[]` နှင့် မတူပါ — ပထမသည် ဒြပ်စင် တစ်ခုစီက နှစ်မျိုးလုံး
ဖြစ်နိုင်သည်။ ဒုတိယသည် array တစ်ခုလုံးက မျိုးတူဖြစ်ရမည်။

## ၇။ သတိပြုရန်

1. **Narrowing မလုပ်ဘဲ member-specific operation ကို မခေါ်ရ။** `length`,
   `slice()`, `toUpperCase()` တို့သည် `string` တွင်သာ ရှိသဖြင့် union ပေါ်တွင်
   တိုက်ရိုက် မခေါ်နိုင်ပါ။
2. **`as` cast ဖြင့် error ကို မဖုံးရ။** `status as Status` ဟု ရေးလျှင်
   စစ်ဆေးမှုကို ကျော်သွားစေပြီး runtime အမှားကို ပြန်ဖန်တီးသည်။
3. **`as const` မပါသော array မှ literal union မရနိုင်ပါ။** `const ROLES =
   ["admin", "editor"]` ၏ type သည် `string[]` ဖြစ်သည်။
4. **Discriminant ကို literal type အဖြစ် ထားရမည်။** `{ ok: boolean }` ဟု
   ချဲ့လိုက်လျှင် branch နှစ်ခုကို ခွဲခြားနိုင်စွမ်း ပျောက်သွားသည်။
5. **`default` မပါသော switch ၏ exhaustiveness ကို `assertNever` ဖြင့်
   ခိုင်မာစေရမည်။** Compiler ၏ စစ်ဆေးမှုသည် return type နှင့် option များအပေါ်
   မူတည်သဖြင့် အမြဲ လုံလောက်သည်မဟုတ်ပါ။

## ၈။ ကိုယ်တိုင် စစ်ဆေးရန်

**မေးခွန်း 1** — `string | number` ပေါ်တွင် `toUpperCase()` ကို တိုက်ရိုက်
ခေါ်နိုင်သလော။

**အဖြေ** — မရပါ။ `number` တွင် `toUpperCase()` မရှိသောကြောင့် `tsc` က error
ထုတ်သည်။ `typeof` စစ်ဆေးမှုဖြင့် string branch ကို ခွဲပြီးမှ ခေါ်နိုင်သည်။

**မေးခွန်း 2** — `{ ok: true; data: string } | { ok: false; error: string }`
တွင် `if (result.ok)` စစ်ပြီးနောက် `result.data` ကို ဘယ်လို ရသနည်း။

**အဖြေ** — `result.ok` true branch တွင် `{ ok: true; data: string }` သာ ကျန်သဖြင့်
`result.data` ရှိသည်။ Else branch တွင် `result.error` ကိုသာ ဖတ်နိုင်သည်။

**မေးခွန်း 3** — `assertNever` သည် ဘာကြောင့် `never` return type ဖြစ်ရသနည်း။

**အဖြေ** — Member အားလုံးကို ဖုံးလွှမ်းပြီးနောက် `default` သို့ ရောက်လာသော
တန်ဖိုး မရှိအပ်သဖြင့် ၎င်း၏ type သည် `never` ဖြစ်သည်။ `never` ကို လက်ခံသော
helper ဖြင့် မကိုင်တွယ်ဘဲ ကျန်နေမှုကို compile error ဖြစ်စေသည်။

**မေးခွန်း 4** — `as const` မပါသော `const ROLES = ["admin", "editor"]` ၏ type
သည် ဘာနည်း။

**အဖြေ** — `string[]` ဖြစ်သည်။ Literal union ဆင်းသက်ရန် `as const` လိုသည်။

**မေးခွန်း 5** — String literal union ကို `enum` အစား ဘာကြောင့် သုံးသနည်း။

**အဖြေ** — Union သည် runtime object မဖန်တီးသဖြင့် bundle ပိုသေးသည်။ JSON မှ လာသော
စာသားများနှင့် တိုက်ရိုက် ကိုက်ညီသည်။ `erasableSyntaxOnly` setting နှင့်လည်း
ကိုက်ညီသည်။

## AI နှင့် ဆက်စပ်မှု (AI Connection)

MCP server တစ်ခုတွင် tool အမည်များသည် string literal union ဖြစ်သင့်သည် — ဥပမာ `"add_numbers" | "subtract_numbers"` ကဲ့သို့ ဖြစ်သည်။ Union တွင် မပါသော အမည်ကို dispatch လုပ်လျှင် compile ချိန်တွင်ပင် error ထွက်သဖြင့် စာလုံးပေါင်း လွဲမှုကို runtime အထိ မစောင့်ရပါ။ Tool call ၏ ရလဒ်သည်လည်း result union ပုံစံ ဖြစ်သည် — အောင်မြင်လျှင် `content` array ပါပြီး business error ဖြစ်လျှင် `isError: true` ပါသော variant ဖြစ်သည်။ Discriminant ကို စစ်ပြီးမှ သက်ဆိုင်ရာ field ကို ဖတ်ရမည်။ Variant အသစ် ထပ်ထည့်သောအခါ `never` နှင့် exhaustiveness စစ်ဆေးမှုက ကိုင်တွယ်ရန် ကျန်နေသော branch ကို compile error ဖြင့် သတိပေးသည်။ ဤ module ၏ union နှင့် literal သဘောတရားများသည် JSON-RPC message အမျိုးအစားများကို module 13 တွင် ဖော်ပြရာ၌ အခြေခံ ဖြစ်လာမည်။

## Technical review notes

- AceDevHub သင်ခန်းစာ၏ "Prefer unions plus as const over enum when values must
  match JSON strings from APIs" ဆိုသည့် အကြံပြုချက်ကို အတည်ပြုသည်။ ဤ course ၏
  `tsconfig.json` တွင် `erasableSyntaxOnly: true` ပါသဖြင့် `enum` ကို
  အသုံးပြု၍ မရပါ။
- Error code များ (TS2339, TS2345, TS2367) နှင့် စာသားများကို TypeScript 7.0.2
  တွင် run ပြီး ရေးထားသည်။ Version အလိုက် စာသား အနည်းငယ် ကွဲနိုင်သဖြင့်
  code နံပါတ်ကိုသာ အတည်ယူရန်။
- `message` function တွင် `default` မပါဘဲ exhaustive switch ကို `tsc` က
  လက်ခံကြောင်း TypeScript 7.0.2 တွင် စမ်းသပ်ထားသည်။ `noImplicitReturns`
  ဖွင့်ထားသော project တွင် ထို အပြုအမူကို ပြန်စစ်ရန် လိုသည် — needs
  verification။
- Source lesson ၏ code နမူနာ ဖိုင်များ (unions.ts, literal-unions.ts,
  result-union.ts, exhaustive.ts) သည် page တွင် ပါဝင်သော်လည်း extract
  လုပ်ရာတွင် code စာသား မထွက်လာသဖြင့် ဤ module ၏ code နမူနာများကို ကိုယ်တိုင်
  ရေး၍ run စမ်းထားသည်။
- `Array<string | number>` နှင့် `string[] | number[]` ကွာခြားချက်ကို
  TypeScript Handbook ၏ union array ရှင်းလင်းချက်နှင့် တိုက်စစ်ထားသည်။

## References & Further Reading

- AceDevHub — Unions and Literal Types — https://acedevhub.com/learn/typescript/unions-and-literal-types
- TypeScript Handbook — Union Types — https://www.typescriptlang.org/docs/handbook/2/everyday-types.html#union-types
- TypeScript Handbook — Literal Types — https://www.typescriptlang.org/docs/handbook/2/everyday-types.html#literal-types
- TypeScript Handbook — Narrowing — https://www.typescriptlang.org/docs/handbook/2/narrowing.html
- TypeScript Handbook — Exhaustiveness Checking — https://www.typescriptlang.org/docs/handbook/2/narrowing.html#exhaustiveness-checking
