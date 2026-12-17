# Module 11 — Function နှင့် Parameter များကို Type ပေးခြင်း

> Source lesson — https://acedevhub.com/learn/typescript/typing-functions-and-parameters
> ရည်ညွှန်း — TypeScript Handbook, "More on Functions"

Function သည် application ၏ logic ရှိရာ နေရာ ဖြစ်သဖြင့် type စာချုပ် အရေးကြီးဆုံးလည်း
ဖြစ်သည်။ Caller သည် မှန်ကန်သော argument ပေးခြင်း ရှိမရှိကို TypeScript က
စစ်ဆေးသည်။ Parameter type ကို body ထဲမှ အလိုအလျောက် ခန့်မှန်း၍ မရသဖြင့်
ကိုယ်တိုင် ရေးရသည်။ Return type ကို local function တွင် inference ဖြင့် ထားနိုင်သော်လည်း
export လုပ်သော API တွင် တိကျစွာ ရေးရမည်။ ဤ module တွင် parameter type၊ optional၊
default၊ rest parameter၊ `void`၊ `never`၊ callback type နှင့် overload တို့ကို
လေ့လာမည်။

## ၁။ ပြဿနာ — parameter type ကို body မှ ခန့်မှန်း၍ မရခြင်း

JavaScript function တွင် parameter တစ်ခုကို မည်သည့်တန်ဖိုးမဆို ပေးနိုင်သည်။

```ts
function greet(name) {
  return `Hello, ${name}!`;
}
// error TS7006: Parameter 'name' implicitly has an 'any' type.
```

TypeScript သည် `name` ၏ type ကို body ထဲမှ မခန့်မှန်းနိုင်ပါ။ body ထဲတွင်
`name` ကို string interpolation ဖြင့်သာ သုံးထားသဖြင့် callers က မည်သည့်တန်ဖိုးမဆို
ပေးလာနိုင်သည်။ `strict` mode တွင် `noImplicitAny` ဖွင့်ထားသဖြင့် `tsc` က
TS7006 error ထုတ်သည်။ Annotation မထည့်ဘဲ ကျော်လျှင် `name` သည် `any`
ဖြစ်သွားပြီး စစ်ဆေးမှု အားလုံး ပျောက်သွားမည်။

## ၂။ Function signature — parameter နှင့် return type ၏ စာချုပ်

Function ကို ကြေငြာသောအခါ parameter တစ်ခုစီတွင် type annotation ထည့်ရသည်။
Arrow function နှင့် function declaration သည် တူညီသော စည်းမျဉ်းကို လိုက်နာသည်။

```ts
function greet(name: string): string {
  return `Hello, ${name}!`;
}

const percent = (value: number, total: number): string => `${(value / total) * 100}%`;

console.log(greet("Ada"));
console.log(percent(7, 8));
// → Hello, Ada!
// → 87.5%
```

Parameter type သည် caller အတွက် စစ်ဆေးမှု တာဝန်ယူသည်။ `greet(42)` ဟု ခေါ်လျှင်
`tsc` က `number` ကို `string` သို့ မပေးနိုင်ကြောင်း error ထုတ်သည်။ Return type
သည် function က ဘာပြန်မည်ကို ကြေငြာသည်။ Body သည် ထို type နှင့် မကိုက်ညီလျှင်
error ဖြစ်သည် — `return 42` ဟု ရေးလျှင် `string` နှင့် မကိုက်ကြောင်း `tsc` က
ဖမ်းသည်။

Parameter ပုံစံ လေးမျိုး ရှိသည်။

| Syntax | အဓိပ္ပာယ် | ခေါ်ပုံ |
|---|---|---|
| `name: T` | မဖြစ်မနေ လိုသည် | argument မပေးလျှင် compile error |
| `name?: T` | optional; type သည် `T \| undefined` | argument ကို ချန်ထားနိုင်သည် |
| `name = expr` | default; argument မပါလျှင် သို့မဟုတ် `undefined` ဖြစ်လျှင် `expr` သုံးသည် | argument ကို ချန်ထားနိုင်သည် |
| `...rest: T[]` | ကျန်သော argument အားလုံးကို `T[]` အဖြစ် စုသည် | ဘယ်လောက်မဆို ပေးနိုင်သည် |

Export လုပ်သော function တွင် return type ကို တိကျစွာ ရေးထားသင့်သည်။
အကြောင်းမှာ implementation ပြောင်းလဲသောအခါ inferred type လည်း အလိုအလျောက်
ပြောင်းသွားပြီး caller များတွင် မမြင်နိုင်သော ပျက်စီးမှု ဖြစ်နိုင်သောကြောင့်
ဖြစ်သည်။ Return type ကို ရေးထားလျှင် မတော်တဆ ပြောင်းလဲမှုကို compile ချိန်တွင်
ဖမ်းနိုင်သည်။

## ၃။ Optional, default, rest — သုံးမျိုး မတူညီခြင်း

သုံးမျိုးစလုံးသည် argument မပြည့်စုံမှုကို ကိုင်တွယ်သော်လည်း body ထဲတွင်
မြင်ရသော type နှင့် runtime အပြုအမူ ကွဲပြားသည်။

```ts
function label(name: string, role?: string): string {
  return role === undefined ? `Hello, ${name}!` : `Hello, ${name}! (${role})`;
}
function labelDefault(name: string, role = "guest"): string {
  return `Hello, ${name}! (${role})`;
}
function total(base: number, ...extras: number[]): number {
  return extras.reduce((sum, value) => sum + value, base);
}

console.log(label("Ada"));
console.log(label("Ada", "admin"));
console.log(labelDefault("Ada"));
console.log(labelDefault("Ada", "admin"));
console.log(labelDefault("Ada", undefined));
console.log(total(10));
console.log(total(10, 1, 2, 3));
// → Hello, Ada!
// → Hello, Ada! (admin)
// → Hello, Ada! (guest)
// → Hello, Ada! (admin)
// → Hello, Ada! (guest)
// → 10
// → 16
```

`role?: string` သည် body ထဲတွင် `role` ၏ type ကို `string | undefined` ဖြစ်စေသည်။
ထို့ကြောင့် `role.length` ကို တိုက်ရိုက် မခေါ်နိုင်ဘဲ `undefined` စစ်ဆေးမှု လိုသည်။
`role = "guest"` တွင် default သတ်မှတ်ထားသဖြင့် body ထဲတွင် `role` ၏ type သည်
`string` သာ ဖြစ်သည်။ `undefined` ကို တိုက်ရိုက် ပေးလျှင်လည်း default တန်ဖိုးကို
သုံးသည်ကို အထက်ပါ output တွင် တွေ့နိုင်သည်။

`...extras: number[]` သည် ကျန်သော argument အားလုံးကို array အဖြစ် စုသည်။
`extras` သည် empty array ဖြစ်နိုင်သဖြင့် `reduce` တွင် အစတန်ဖိုး `base` ကို
ပေးထားသည်။ Rest parameter သည် parameter စာရင်း၏ အဆုံးတွင်သာ ရှိနိုင်သည်။

**Figure 1 — Argument မပါလျှင် optional နှင့် default parameter ကိုင်တွယ်ပုံ**

```mermaid
flowchart TD
  A["call: label(name, arg)"] --> B{"argument ပေးထားသလား?"}
  B -->|"မပါ"| C["optional → undefined<br/>default → default တန်ဖိုး"]
  B -->|"undefined ပေး"| C
  B -->|"တန်ဖိုး ပေး"| D["parameter = ပေးလိုက်သော တန်ဖိုး"]
  C --> E["body ထဲတွင် default ပါက string<br/>optional ပါက string | undefined"]
  D --> E
```

ပုံရှင်းလင်းချက်။ ဤပုံသည် function တစ်ခုကို ခေါ်သည့်အခါ argument မပါခြင်းနှင့်
`undefined` ပေးခြင်းကို optional နှင့် default parameter က မည်သို့ ကိုင်တွယ်သည်ကို
ပြသည်။ Optional parameter တွင် argument မပါလျှင် တန်ဖိုးသည် `undefined` ဖြစ်ပြီး
body ထဲတွင် `T | undefined` အဖြစ် မြင်ရသည်။ Default parameter တွင် argument မပါခြင်း
သို့မဟုတ် `undefined` ပေးခြင်း နှစ်ခုစလုံးအတွက် default တန်ဖိုးကို သုံးပြီး body ထဲတွင်
`T` သာ ဖြစ်သည်။

## ၄။ `void` နှင့် `never` — ဘယ်အချိန် ပြန်မည်၊ ဘယ်အချိန် မပြန်နိုင်

`void` သည် function က အဓိပ္ပာယ်ရှိသော return value မပေးကြောင်း caller ကို
ပြသည်။ `never` သည် function က ဘယ်တော့မှ ပုံမှန် မပြန်နိုင်ကြောင်း ပြသည်။

```ts
function logLine(line: string): void {
  console.log(`[log] ${line}`);
}
function fail(message: string): never {
  throw new Error(message);
}
function widthOrFail(raw: string | undefined): number {
  if (raw === undefined) fail("width is required");
  return Number(raw);
}

logLine("started");
console.log(widthOrFail("42"));
// → [log] started
// → 42
```

`logLine` သည် `console.log` ၏ ရလဒ်ကို မပြန်ဘဲ `void` ဟု ကြေငြာထားသည်။ Caller က
return value ကို သုံးလျှင် `tsc` က ခွင့်မပြုပါ။ `fail` သည် `never` ပြန်သည်။
`if (raw === undefined) fail(...)` ပြီးနောက်တွင် `raw` သည် `undefined` မဟုတ်နိုင်တော့သဖြင့်
`Number(raw)` ကို error မရှိဘဲ ခေါ်နိုင်သည်။ ထို narrowing သည် `fail` ၏ return type
ကို `never` ဟု တိကျစွာ ရေးထားမှသာ အလုပ်လုပ်သည်။

## ၅။ Callback နှင့် function type expression

Function ကို value အဖြစ် လက်ခံသော function များတွင် callback ၏ shape ကို
function type expression ဖြင့် ရေးသည်။

```ts
type Formatter = (value: number) => string;

function applyAll(values: number[], format: Formatter): string[] {
  return values.map((value) => format(value));
}

const asPercent: Formatter = (value) => `${value.toFixed(1)}%`;
const asHex = (value: number): string => `0x${value.toString(16)}`;

console.log(applyAll([87.5, 100], asPercent).join(", "));
console.log(applyAll([10, 255], asHex).join(", "));
// → 87.5%, 100.0%
// → 0xa, 0xff
```

`Formatter` သည် `(value: number) => string` ဟူသော callable shape ကို ဖော်ပြသည်။
`asPercent` တွင် parameter နှင့် return type ကို ရေးမထားသော်လည်း `Formatter`
annotation က contextual typing ပေးသဖြင့် `value` သည် `number` ဖြစ်ကြောင်းနှင့်
return သည် `string` ဖြစ်ရမည်ကို TypeScript က သိသည်။ `asHex` တွင် တစ်ခုစီ
ရေးထားသဖြင့် annotation မလိုပါ။

## ၆။ Overload — input အလိုက် return type ကို ပြောင်းခြင်း

Input ၏ shape ပေါ် မူတည်ပြီး return type ကွဲပြားရန် လိုအပ်သောအခါ overload
signature များကို ကြေငြာသည်။ Implementation တစ်ခုတည်းက signature အားလုံးကို
ဖြည့်ဆည်းရသည်။

```ts
function normalize(value: string): string;
function normalize(value: number): number;
function normalize(value: string | number): string | number {
  return typeof value === "string" ? value.trim().toUpperCase() : Math.round(value * 100) / 100;
}

const labelOut: string = normalize("  ada ");
const amountOut: number = normalize(2.345);
console.log(labelOut);
console.log(amountOut);
console.log(normalize("bo").toLowerCase());
console.log(normalize(2.345).toFixed(1));
// → ADA
// → 2.35
// → bo
// → 2.4
```

`normalize("  ada ")` ၏ return type သည် `string` ဖြစ်သဖြင့် `.toLowerCase()` ကို
ခေါ်နိုင်သည်။ `normalize(2.345)` ၏ return type သည် `number` ဖြစ်သဖြင့်
`.toFixed(1)` ကို ခေါ်နိုင်သည်။ Overload နှစ်ခုလုံးနှင့် မကိုက်ညီသော argument ကို
ပေးလျှင် —

```ts
function normalize(value: string): string;
function normalize(value: number): number;
function normalize(value: string | number): string | number {
  return typeof value === "string" ? value.trim().toUpperCase() : Math.round(value * 100) / 100;
}

console.log(normalize(true));
// error TS2769: No overload matches this call.
//   The last overload gave the following error.
//     Argument of type 'boolean' is not assignable to parameter of type 'number'.
```

Overload သည် signature နှစ်ခု သို့မဟုတ် သုံးခုအထိ ရှိမှ သင့်တော်သည်။ ထိုထက်များလာလျှင်
union parameter နှင့် generic ကို သုံးခြင်းက ပိုရှင်းလင်းသည် (module 15)။

**Figure 2 — Overload သည် argument ၏ type အလိုက် return type ကို ရွေးချယ်ပုံ**

```mermaid
flowchart LR
  A["normalize(value)"] --> B{"argument ၏ type?"}
  B -->|"string"| C["string overload<br/>→ string"]
  B -->|"number"| D["number overload<br/>→ number"]
  B -->|"အခြား"| E["TS2769 no overload matches"]
```

ပုံရှင်းလင်းချက်။ Caller က argument ပေးလိုက်သောအခါ TypeScript သည် overload
signature စာရင်းကို အစဉ်လိုက် စစ်ပြီး ကိုက်ညီသော signature ကို ရွေးသည်။
String argument ဖြစ်လျှင် `string` ပြန်သော signature ၊ number argument ဖြစ်လျှင်
`number` ပြန်သော signature ကို ရွေးသဖြင့် caller က return type ကို တိကျစွာ
သိသည်။ မည်သည့် signature နှင့်မျှ မကိုက်ညီလျှင် TS2769 error ဖြစ်ပေါ်သည်။
Implementation signature ကို caller က မမြင်ပါ။

## ၇။ Higher-order function နှင့် `void` callback

Callback ကို `void` return type ဖြင့် ကြေငြာလျှင် callback က တန်ဖိုးတစ်ခု ပြန်သော်လည်း
လက်ခံသည်။ ထို စည်းမျဉ်းသည် `array.push` ကဲ့သို့သော expression ကို callback
အဖြစ် ပေးသည့်အခါ အသုံးဝင်သည်။

```ts
function eachLine(messages: string[], visit: (line: string) => void): number {
  let count = 0;
  for (const message of messages) {
    const trimmed = message.trim();
    if (trimmed === "") continue;
    count += 1;
    visit(`${count}. ${trimmed}`);
  }
  return count;
}

const seen: string[] = [];
const total = eachLine(["  first ", "", "second"], (line) => seen.push(line));
console.log(total);
console.log(seen.join(" / "));
// → 2
// → 1. first / 2. second
```

`(line) => seen.push(line)` ၏ return type သည် `number` ဖြစ်သော်လည်း `visit` ၏
type သည် `(line: string) => void` ဖြစ်သဖြင့် လက်ခံသည်။ `eachLine` သည်
`visit` ၏ return value ကို မသုံးသဖြင့် ထို ကွာခြားချက်သည် အရေးမကြီးပါ။ Function
သည် ဒုတိယ argument ၏ parameter type ကို context အဖြစ် ပေးသဖြင့် `line` ကို
annotation မလိုဘဲ `string` အဖြစ် သုံးနိုင်သည်။

## ၈။ သတိပြုရန်

1. **Parameter type ကို အမြဲ ရေးရမည်။** Body မှ ခန့်မှန်း၍ မရပါ။
   ချန်ထားလျှင် `strict` mode တွင် TS7006 error ဖြစ်သည်။
2. **Optional နှင့် default ကို မရောထွေးရ။** Optional parameter သည် body ထဲတွင်
   `T | undefined` ဖြစ်သည်။ Default parameter သည် `T` သာ ဖြစ်သည်။
3. **Optional value ကို truthiness ဖြင့် မစစ်ရ။** `0`, `""` ကဲ့သို့သော တန်ဖိုးများသည်
   falsy ဖြစ်သဖြင့် `if (discount)` ဟု စစ်လျှင် `0` ကို လွတ်သွားမည်။
   `discount === undefined` ဟု စစ်ရမည်။
4. **`void` သည် "ဘာမှ မပြန်ရ" ဟု မဆိုလိုပါ။** `void` callback တွင် return value ပါသော
   function ကို ပေးနိုင်သည်။ Caller က return value ကို မသုံးရ ဟု သတ်မှတ်ခြင်း
   ဖြစ်သည်။
5. **Overload ကို အလွန်အကျွံ မသုံးရ။** Signature သုံးခုထက် များလာလျှင် union
   parameter သို့မဟုတ် generic ကို စဉ်းစားရမည်။
6. **Exported API တွင် return type ကို ရေးရမည်။** Inference ကို local helper
   များတွင်သာ သုံးသင့်သည်။

## ၉။ ကိုယ်တိုင် စစ်ဆေးရန်

**မေးခွန်း 1** — `(value: number) => string` ဟူသော type သည် ဘာကို ဖော်ပြသနည်း။

**အဖြေ** — number တစ်ခုကို လက်ခံပြီး string ပြန်သော function များ၏ shape ကို
ဖော်ပြသည်။ ထို shape နှင့် ကိုက်ညီသော function မည်သည့်ဟာမဆို ထို type တွင်
ထည့်နိုင်သည်။

**မေးခွန်း 2** — `role?: string` နှင့် `role = "guest"` ကွာခြားချက်ကို ပြောပါ။

**အဖြေ** — Optional parameter ၏ body type သည် `string | undefined` ဖြစ်သဖြင့်
သုံးမီ စစ်ရသည်။ Default parameter ၏ body type သည် `string` ဖြစ်သဖြင့်
အပိုစစ်ဆေးမှု မလိုပါ။ Argument မပါလျှင် နှစ်ခုစလုံး အလုပ်လုပ်သည်။

**မေးခွန်း 3** — `never` ပြန်သော function ကို ခေါ်ပြီးနောက် TypeScript က
ဘာကြောင့် narrowing လုပ်နိုင်သနည်း။

**အဖြေ** — `never` ပြန်သော function သည် ပုံမှန် ပြန်မလာသဖြင့် ထို နေရာတွင်
program ဆက်မလည်ပတ်နိုင်ပါ။ ထို့ကြောင့် ထို branch ကို ဖယ်ထားသလို ဖြစ်ပြီး
ကျန်သော branch တွင် type က ကျဉ်းသွားသည်။ Return type ကို `never` ဟု
ရေးထားမှသာ ထို အကျိုးသက်ရောက်မှု ရသည်။

**မေးခွန်း 4** — Overload သည် ဘယ်အခြေအနေတွင် အသင့်တော်ဆုံးနည်း။

**အဖြေ** — Return type က argument ၏ shape ပေါ် မူတည်ပြီး ကွဲပြားသောအခါ ဖြစ်သည်။
Signature နှစ်ခု သို့မဟုတ် သုံးခုအတွင်း သုံးသင့်သည်။ ထိုထက်များလျှင် union
parameter သို့မဟုတ် generic က ပိုကောင်းသည်။

**မေးခွန်း 5** — `function log(line: string): void` ကို `const n: number = log("x")`
ဟု ရေးနိုင်သလော။

**အဖြေ** — မရပါ။ `void` သည် သုံးနိုင်သော return value မရှိကြောင်း ဖော်ပြသဖြင့်
`tsc` က error ထုတ်သည်။

## ၁၀။ AI နှင့် ဆက်စပ်မှု (AI Connection)

MCP TypeScript SDK တွင် server ၏ tool များကို `registerTool` ဖြင့် မှတ်ပုံတင်ရာ၌ handler ၏ signature သည် ဤ module တွင် လေ့လာခဲ့သော စာချုပ်မျိုး ဖြစ်သည်။ Input schema မှ zod ဖြင့် ထုတ်ယူထားသော parameter type ကို handler က လက်ခံပြီး၊ tool တစ်ခု၏ ရလဒ်အဖြစ် `content` block များပါသော object ကို ပြန်ရန် return type က သတ်မှတ်ထားသည်။ Callback အနေဖြင့် ပေးသော handler သည် SDK က ခေါ်ယူမည့် function ဖြစ်သဖြင့် ၎င်း၏ parameter နှင့် return type များကို မှန်ကန်စွာ ကြေငြာထားခြင်းက runtime error များကို compile-time တွင် ဖမ်းမိစေသည်။ Tool handler အတွင်း `await` ဖြင့် ခေါ်ဆိုသော asynchronous လုပ်ငန်းများ၏ `Promise` return type သည်လည်း ဤ module ၏ function typing စည်းကမ်းများအတိုင်း ဖြစ်သည်။

## Technical review notes

- Error code များ (TS7006, TS2769) နှင့် စာသားများကို TypeScript 7.0.2 တွင် run
  ပြီး ရေးထားသည်။ Version အလိုက် စာသား အနည်းငယ် ကွဲနိုင်သည်။
- Overload signature များကို Node 26.10.0 ၏ type stripping က ဖယ်ထုတ်ပြီး run
  နိုင်ကြောင်း စမ်းသပ်ထားသည်။ Overload သည် `erasableSyntaxOnly` နှင့်
  ကိုက်ညီသည်။
- `never` ပြန်သော function ခေါ်ပြီးနောက် narrowing ရရန် function ကို explicit
  `never` return type ဖြင့် ကြေငြာရမည်ဖြစ်ကြောင်း TypeScript Handbook ၏
  "Never-returning functions" ပိုင်းနှင့် တိုက်စစ်ထားသည်။
- Source lesson ၏ output နမူနာ (`Hello, Ada!`, `87.5%`, `10`) သည် ဤ module ၏
  code နမူနာများနှင့် ကိုက်ညီသည်။
- `void` callback တွင် return value ပါသော function ကို လက်ခံကြောင်းကို
  TypeScript Handbook ၏ "Return type void" ပိုင်းတွင် ဖော်ပြထားသည်။

## References & Further Reading

- AceDevHub — Typing Functions and Parameters — https://acedevhub.com/learn/typescript/typing-functions-and-parameters
- TypeScript Handbook — More on Functions — https://www.typescriptlang.org/docs/handbook/2/functions.html
- TypeScript Handbook — Function Type Expressions — https://www.typescriptlang.org/docs/handbook/2/functions.html#function-type-expressions
- TypeScript Handbook — Optional Parameters — https://www.typescriptlang.org/docs/handbook/2/functions.html#optional-parameters
- TypeScript Handbook — Rest Parameters — https://www.typescriptlang.org/docs/handbook/2/functions.html#rest-parameters-and-arguments
- TypeScript Handbook — Overloads — https://www.typescriptlang.org/docs/handbook/2/functions.html#function-overloads
