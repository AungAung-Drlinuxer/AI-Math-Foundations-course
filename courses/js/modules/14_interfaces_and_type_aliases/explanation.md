# Module 14 — Interfaces and Type Aliases

> Source lesson — https://acedevhub.com/learn/typescript/interfaces-and-type-aliases
> ရည်ညွှန်း — TypeScript Handbook, "Interfaces" နှင့် "Type Aliases"

Object ၏ shape ကို အမည်ပေးရန် TypeScript တွင် နည်းလမ်း နှစ်ခု ရှိသည် — `interface`
နှင့် `type` alias။ နေ့စဉ် code တွင် နှစ်ခုလုံးသည် နီးပါး တူညီစွာ အလုပ်လုပ်သည်။
ကွာခြားချက်သည် union, intersection, mapped type နှင့် declaration merging စသော
နေရာများတွင် ပေါ်လာသည်။ ဤ module တွင် နှစ်ခုကို ရွေးချယ်ပုံ၊ ပေါင်းစပ်ပုံနှင့် class က
shape ကို `implements` ဖြင့် အာမခံပုံကို လေ့လာမည်။

## 1. ပြဿနာ — shape ကို ထပ်ရေးခြင်းနှင့် union ကို ဖော်ပြမရခြင်း

Order row တစ်ခုတွင် `status` ကို `"pending" | "paid" | "shipped" | "cancelled"` ကဲ့သို့
တိကျသော အစုအဖြစ် ဖော်ပြလိုသည်။ Field ကို `string` ဟု ရေးလျှင် မည်သည့် စာလုံးမဆို
လက်ခံသည်။

```ts
interface OrderRow {
  id: string;
  status: string;
  shippedAt?: string;
}

const row: OrderRow = { id: "o1", status: "delivered", shippedAt: "2024-02-01" };
const paid: OrderRow = { id: "o2", status: "paid", shippedAt: "2024-02-02" };
const draft: OrderRow = { id: "o3", status: "pending" };

console.log(row.status, paid.shippedAt, draft.shippedAt);
// → delivered 2024-02-02 undefined
```

`"delivered"` သည် အစုထဲတွင် မပါသော်လည်း type က လက်ခံသည်။ `paid` ဖြစ်နေသော်လည်း
`shippedAt` ပါလာသည်။ `pending` ဖြစ်နေသော်လည်း `shippedAt` မရှိသည်ကို ရေတွက်မရပါ။
`interface` သည် object ၏ field နှင့် method shape ကို ဖော်ပြရန် ဖြစ်ပြီး union ကို
တိုက်ရိုက် မဖော်ပြနိုင်ပါ။ Union, intersection, function type နှင့် mapped type များကို
`type` alias ဖြင့်သာ ဖော်ပြနိုင်သည်။

## 2. အယူအဆ — interface ဖြင့် object shape ကို အမည်ပေးခြင်း

`interface` သည် object shape တစ်ခုအတွက် စာချုပ် ဖြစ်သည်။ Property, optional property
(`?`), `readonly` property နှင့် method signature များကို ဖော်ပြနိုင်သည်။ `extends`
ဖြင့် အခြား interface တစ်ခု သို့မဟုတ် အများကို ဆက်ခံနိုင်သည် — field များကို
ထပ်မရေးရပါ။

```ts
interface Entity {
  id: string;
}

interface Timestamps {
  createdAt: string;
  updatedAt: string;
}

interface Product extends Entity, Timestamps {
  readonly name: string;
  price: number;
  tags?: string[];
}

const product: Product = {
  id: "p1",
  name: "Pen",
  price: 500,
  createdAt: "2024-01-05",
  updatedAt: "2024-01-06",
};

console.log(product.name, product.price, product.tags ?? "no tags");
// → Pen 500 no tags

// @ts-expect-error - readonly, cannot assign
product.name = "Pencil";

// @ts-expect-error - updatedAt is missing
const incomplete: Product = {
  id: "p2",
  name: "Book",
  price: 1200,
  createdAt: "2024-01-05",
};
```

`Product` သည် `Entity` ၏ `id` နှင့် `Timestamps` ၏ field နှစ်ခုကို တိုက်ရိုက် ရရှိသည်။
`readonly name` ကို ပြန်ရေးလျှင် compile error ဖြစ်သည်။ `updatedAt` မပါလျှင်လည်း
error ဖြစ်သည်။ သတိထားရမည့် အချက်မှာ `readonly` သည် compile-time တွင်သာ ရှိခြင်း
ဖြစ်သည်။ ထို assignment သည် JavaScript output တွင် ရိုးရိုး assignment အတိုင်း
ပါသွားသဖြင့် runtime တွင် `name` ပြောင်းသွားသည်။ `readonly` သည် code ရေးသူကို
တားဆီးခြင်း ဖြစ်ပြီး runtime lock မဟုတ်ပါ။

`interface` နှင့် `type` ၏ ကွာခြားချက်ကို ဇယားဖြင့် နှိုင်းယှဉ်နိုင်သည်။

| လိုအပ်ချက် | interface | type alias |
|---|---|---|
| object shape | ရသည် | ရသည် |
| union (`A \| B`) | မရပါ | ရသည် |
| intersection (`A & B`) | extends ဖြင့် သွယ်ဝိုက် ရသည် | `&` ဖြင့် တိုက်ရိုက် ရသည် |
| function type | method signature ဖြင့် ရသည် | `(a: number) => string` ဖြင့် ရသည် |
| mapped / conditional type | မရပါ | ရသည် |
| declaration merging | ရသည် | မရပါ |
| `implements` | class က သုံးနိုင်သည် | class က သုံးနိုင်သည် |
| `extends` | interface များကို ဆက်ခံသည် | object type များကို ဆက်ခံသည် |

**Figure 1 — interface နှင့် type alias ကို ရွေးချယ်သည့် လမ်းကြောင်း**

```mermaid
flowchart TD
  A["Shape တစ်ခုကို အမည်ပေးရန်"] --> B{"object shape သက်သက်လော"}
  B -->|"ဟုတ်သည်"| C{"extends / declaration merging လိုသလော"}
  C -->|"လိုသည်"| D["interface"]
  C -->|"မလိုပါ"| E["interface သို့မဟုတ် type"]
  B -->|"မဟုတ်ပါ"| F["type alias — union, intersection,<br/>function type, mapped type"]
```

ပုံရှင်းလင်းချက်။ ပထမဆုံး မေးခွန်းသည် object shape သက်သက် ဟုတ်၊ မဟုတ် ဖြစ်သည်။
object shape သက်သက်ဖြစ်လျှင် `interface` နှင့် `type` နှစ်ခုလုံး အလုပ်လုပ်သည်။
ထို အခြေအနေတွင် `extends` သို့မဟုတ် declaration merging လိုလျှင် `interface` ကို
ရွေးသည်။ မလိုလျှင် နှစ်ခုလုံး ရသည် — module တစ်ခုတည်းတွင် တစ်မျိုးတည်း
သုံးရမည်။ object shape သက်သက် မဟုတ်ဘဲ union, intersection, function type သို့မဟုတ်
mapped type ဖြစ်လျှင် `type` alias ကိုသာ သုံးနိုင်သည်။

## 3. type alias — union, intersection, function type, mapped type

`type` alias သည် မည်သည့် type ကိုမဆို အမည်ပေးနိုင်သည်။ Primitive, union,
intersection, tuple, function type နှင့် mapped type အားလုံး ပါဝင်သည်။

```ts
interface Product {
  id: string;
  name: string;
  price: number;
}

interface Timestamps {
  createdAt: string;
  updatedAt: string;
}

type Id = string | number;
type OrderStatus = "pending" | "paid" | "shipped" | "cancelled";
type ProductWithTimestamps = Product & Timestamps;

const audited: ProductWithTimestamps & { auditNote: string } = {
  id: "p1",
  name: "Pen",
  price: 500,
  createdAt: "2024-01-05",
  updatedAt: "2024-01-06",
  auditNote: "checked",
};
console.log(audited.name, audited.updatedAt, audited.auditNote);
// → Pen 2024-01-06 checked

type Comparator = (a: number, b: number) => number;
const compare: Comparator = (a, b) => a - b;
console.log([3, 1, 2].sort(compare));
// → [ 1, 2, 3 ]

type Nullable<T> = { [K in keyof T]: T[K] | null };
const draft: Nullable<{ name: string; price: number }> = { name: "Pen", price: null };
console.log(draft.name, draft.price);
// → Pen null

const id: Id = 7;
const status: OrderStatus = "shipped";
console.log(id, status);
// → 7 shipped
```

`OrderStatus` သည် type alias ဖြစ်ပြီး `interface` ဖြင့် မရေးနိုင်သော union ဖြစ်သည်။
`ProductWithTimestamps` သည် interface နှစ်ခုကို `&` ဖြင့် ပေါင်းထားသည်။
`Comparator` သည် function type ကို အမည်ပေးထားခြင်း ဖြစ်ပြီး `sort` သို့
တိုက်ရိုက် ပေးနိုင်သည်။ `Nullable<T>` သည် mapped type ဖြစ်ပြီး key တစ်ခုစီ၏ value
type ကို `| null` ဖြင့် ချဲ့သည်။ ဤနေရာများတွင် `interface` ကို သုံး၍ မရပါ။

## 4. Declaration merging — interface သာ ပေါင်းစည်းသည်

အမည်တူ `interface` နှစ်ခုကို scope တစ်ခုတည်းတွင် (ဖိုင် တစ်ခုတည်းတွင် သို့မဟုတ်
global scope ရှိသော `.d.ts` ဖိုင်များတွင်) ကြေငြာလျှင် TypeScript က ထို နှစ်ခုကို
interface တစ်ခုတည်းအဖြစ် ပေါင်းစည်းသည်။ ဤအချက်ကို **declaration merging** ဟု ခေါ်သည်။
`type` alias ကိုမူ ထပ်ကြေငြာ၍ မရပါ။

```ts
interface RequestContext {
  requestId: string;
}

interface RequestContext {
  userId: string;
}

const ctx: RequestContext = { requestId: "r1", userId: "u1" };
console.log(ctx.requestId, ctx.userId);
// → r1 u1
```

`RequestContext` နှစ်ခုသည် field အားလုံးပါသော interface တစ်ခုဖြစ်သွားသည်။
ထို နည်းကို third-party type ကို တိုးချဲ့ရန် `.d.ts` ဖိုင်များတွင် သုံးသည်။
ဥပမာ library တစ်ခု၏ `interface Config` တွင် field အသစ် ထည့်လိုလျှင် ထို အမည်ဖြင့်
interface တစ်ခု ထပ်ကြေငြာနိုင်သည်။ `type ContextA = { ... }` ကို ထပ်ရေးလျှင်မူ
`tsc` က `TS2300: Duplicate identifier 'ContextA'` error ကို နှစ်ကြောင်းလုံးတွင်
ထုတ်သည်။ ထို error ကို `@ts-expect-error` ဖြင့်ပင် မဖုံးနိုင်ပါ — ထို အချက်ကို
run ပြီး စစ်ထားသည်။

## 5. Record နှင့် index signature

Dictionary တစ်ခုအတွက် `Record<K, V>` ကို သုံးသည်။ Key အမျိုးအစားကို `string`
သို့မဟုတ် literal union ဖြစ်စေ သတ်မှတ်နိုင်သည်။ `interface` တွင် index signature
(`[key: string]: string`) ဖြင့် ထို ပုံစံကို ရေးနိုင်သည်။

```ts
type CurrencyRates = Record<string, number>;
const rates: CurrencyRates = { USD: 2100, THB: 60 };
console.log(rates["USD"]);
// → 2100

// the type says number, but the key may be absent at runtime
console.log(rates["EUR"]);
// → undefined

type Channel = "email" | "sms" | "push";
const retries: Record<Channel, number> = { email: 3, sms: 2, push: 1 };
console.log(retries.sms);
// → 2

interface Env {
  [key: string]: string;
}
const env: Env = { NODE_ENV: "production", PORT: "4000" };
console.log(env["PORT"]);
// → 4000

// @ts-expect-error - "fax" is not a key of Record<Channel, number>
console.log(retries["fax"]);
// → undefined
```

`Record<Channel, number>` တွင် key များကို union ဖြင့် သတ်မှတ်ထားသဖြင့် `"fax"` သည်
compile error ဖြစ်သည်။ `Record<string, number>` တွင်မူ မည်သည့် string key မဆို
ခွင့်ပြုသဖြင့် `rates["EUR"]` သည် compile error မဟုတ်ပါ။ သို့သော် runtime တွင်
`undefined` ဖြစ်သည်။ `noUncheckedIndexedAccess` setting မဖွင့်ထားလျှင် TypeScript က
index signature ၏ ရလဒ်ကို `number` ဟု သတ်မှတ်သည် — `number | undefined` မဟုတ်ပါ။
ထို့ကြောင့် key မရှိနိုင်သည့် နေရာတွင် `key in rates` သို့မဟုတ် `Object.hasOwn` ဖြင့်
ကိုယ်တိုင် စစ်ရသည်။

| နည်းလမ်း | key အမျိုးအစား | သင့်တော်သည့် နေရာ |
|---|---|---|
| `Record<Union, V>` | literal union အားလုံး လိုအပ်သည် | variant အစု ပိတ်ဖြစ်လျှင် |
| `Record<string, V>` | string မည်သည့်ခု မဆို | ပြင်ပမှ လာသော dictionary |
| index signature | string / number | interface ဖြင့် ရေးလိုလျှင် |
| `Map<K, V>` | key type တိကျသည် | `.get`/`.set` method လိုလျှင် |

## 6. implements — class က shape ကို အာမခံခြင်း

Class တစ်ခုသည် interface သို့မဟုတ် type alias ကို `implements` ဖြင့် ဖြည့်စွမ်းကြောင်း
ကြေငြာနိုင်သည်။ TypeScript က structural check ကို class ကြေငြာသည့် နေရာတွင်
ချက်ချင်း စစ်သည် — method တစ်ခု လွတ်နေလျှင် ထို class ကို ပထမဆုံး အသုံးပြုသည့်
နေရာတွင် မဟုတ်ဘဲ class ကြေငြာသည့် နေရာတွင် error ထုတ်သည်။

```ts
interface Store {
  add(item: string): void;
  find(name: string): string | undefined;
  count(): number;
}

class MemoryStore implements Store {
  private items: string[] = [];

  add(item: string): void {
    this.items.push(item);
  }

  find(name: string): string | undefined {
    return this.items.find((item) => item === name);
  }

  count(): number {
    return this.items.length;
  }
}

const store: Store = new MemoryStore();
store.add("Pen");
store.add("Book");
console.log(store.count(), store.find("Book"), store.find("Pen"), store.find("Pencil"));
// → 2 Book Pen undefined

// @ts-expect-error - count() is missing, so the class cannot implement Store
class BrokenStore implements Store {
  add(item: string): void {}
  find(name: string): string | undefined {
    return name;
  }
}
```

`MemoryStore` တွင် `count()` မရှိလျှင် `BrokenStore` ကဲ့သို့ error ဖြစ်မည်။
`store` ကို `Store` အဖြစ် သတ်မှတ်ထားသဖြင့် caller သည် `MemoryStore` ၏ အပို method
များကို မမြင်ပါ — interface က ဖော်ပြထားသော shape ကိုသာ သိသည်။ `private items` ကဲ့သို့သော
private member သည် interface စစ်ဆေးမှုတွင် မပါဝင်ပါ။ `implements` သည် compile-time
စစ်ဆေးမှုသာ ဖြစ်ပြီး runtime တွင် class ၏ prototype ကို မပြောင်းလဲပါ။
`implements` မရေးဘဲ shape တူညီသော class ကိုလည်း `Store` အဖြစ် သုံးနိုင်သည် —
TypeScript သည် structural typing ကို သုံးသဖြင့် ဖြစ်သည်။

**Figure 2 — implements စစ်ဆေးမှုသည် class ကြေငြာသည့် နေရာတွင် ဖြစ်ပေါ်ပုံ**

```mermaid
flowchart LR
  A["interface Store<br/>add / find / count"] --> B["class MemoryStore<br/>implements Store"]
  B --> C["tsc structural check<br/>class ကြေငြာသည့်နေရာ"]
  C -->|"method လွတ်နေသည်"| D["compile error"]
  C -->|"အားလုံး ရှိသည်"| E["new MemoryStore() ကို<br/>Store အဖြစ် သုံးနိုင်"]
```

ပုံရှင်းလင်းချက်။ `Store` interface သည် method သုံးခု၏ shape ကို ဖော်ပြသည်။
`MemoryStore` သည် ထို shape ကို `implements` ဖြင့် ကြေငြာသည်။ `tsc` သည် class
ကြေငြာသည့် နေရာတွင် method များ အားလုံး ရှိ၊ မရှိ စစ်သည်။ တစ်ခု လွတ်နေလျှင်
ထို နေရာတွင် compile error ဖြစ်သည်။ အားလုံး ရှိလျှင် ထို instance ကို `Store`
အဖြစ် သုံးနိုင်သည်။ စစ်ဆေးမှုသည် class ကြေငြာချက်တွင် ပြီးဆုံးသဖြင့် method
လွတ်နေသော class သည် အသုံးပြုသည့် နေရာသို့ မရောက်မီ error ပေါ်လာသည်။

## 7. သတိပြုရန်

1. **File တစ်ခုတွင် စည်းစနစ် တစ်မျိုးတည်း သုံးရမည်။** Object shape တစ်ခုအတွက်
   `interface` နှင့် `type` ကို ရောမသုံးရ။ အမည် တစ်ခုတည်းကို အဓိကထားပြီး
   လိုအပ်လျှင် alias ဖြင့် ချိတ်ရမည်။
2. **Declaration merging ကို မတော်တဆ မဖြစ်စေရ။** အမည်တူ interface နှစ်ခု ရှိလျှင်
   error မပေါ်ဘဲ field များ ပေါင်းစည်းသွားသည်။ File တစ်ခုတည်းတွင် အမည် ထပ်မနေစေရန်
   စစ်ရမည်။
3. **Index signature သည် key အားလုံးကို ဖုံးလွှမ်းသည်။** `[key: string]: string`
   ရှိသော interface တွင် number သို့မဟုတ် boolean value ကို မထည့်ရ။ Key သိပြီးသား
   ဖြစ်လျှင် optional property များကို တိုက်ရိုက် ရေးသင့်သည်။
4. **Index signature ၏ ရလဒ်ကို ယုံမသုံးရ။** `noUncheckedIndexedAccess` မဖွင့်ထားလျှင်
   `rates[code]` သည် `number` ဟု ပြသော်လည်း runtime တွင် `undefined` ဖြစ်နိုင်သည်။
5. **Intersection သည် override မဟုတ်။** `A & B` တွင် property တစ်ခုတည်းကို type
   နှစ်မျိုးဖြင့် သတ်မှတ်လျှင် ထို property ၏ type သည် `string & number` ဖြစ်၍
   `never` ဖြစ်သွားသည်။ ထို object ကို ဖန်တီး၍ မရပါ။
6. **`readonly` နှင့် `implements` သည် compile-time သာ။** Runtime တွင် type အားလုံး
   ပျောက်သဖြင့် property ကို ပြောင်းလဲခြင်းကို JavaScript က မတားပါ။

## 8. ကိုယ်တိုင်စစ်ဆေးရန်

**မေးခွန်း 1** — Union type ကို `interface` ဖြင့် ဖော်ပြနိုင်သလော။

**အဖြေ** — မရပါ။ `interface` သည် object shape အတွက် ဖြစ်သည်။ Union ကို `type`
alias ဖြင့်သာ ဖော်ပြနိုင်သည်။

**မေးခွန်း 2** — `interface A` ကို နှစ်ကြိမ် ကြေငြာလျှင် ဘာဖြစ်မည်။ `type B` ကို
နှစ်ကြိမ် ကြေငြာလျှင်ရော။

**အဖြေ** — `interface A` နှစ်ခုသည် declaration merging ဖြင့် field အားလုံးပါသော
interface တစ်ခု ဖြစ်သွားသည်။ `type B` ကို ထပ်ကြေငြာလျှင်
`TS2300: Duplicate identifier` error ဖြစ်သည်။

**မေးခွန်း 3** — Class တစ်ခုက `implements Store` ရေးထားသော်လည်း `count()` မရှိလျှင်
error သည် မည်သည့်အချိန်တွင် ပေါ်မည်နည်း။

**အဖြေ** — Class ကြေငြာသည့် နေရာတွင် ချက်ချင်း ပေါ်သည်။ Interface ကို ပထမဆုံး
အသုံးပြုသည့် နေရာအထိ စောင့်ရန် မလိုပါ။

## 9. AI နှင့် ဆက်စပ်မှု (AI Connection)

MCP TypeScript SDK ၏ `Client` နှင့် `Server` constructor များသည် option object များကို interface ဖြင့် သတ်မှတ်ထားသည်။ ဥပမာ — server info အတွက် `name` နှင့် `version` field များပါသော `Implementation` interface၊ ထောက်ပံ့မည့် capability များကို ကြေငြာသော options interface များ ဖြစ်သည်။ ဤ interface များကြောင့် မိမိ ရေးသော config object တွင် field အမည် မှားခြင်း၊ လိုအပ်သော field ကျန်ခြင်းတို့ကို compile-time တွင် သိနိုင်သည်။ SDK အတွင်း tool result ကဲ့သို့သော union များကို type alias ဖြင့် ဖော်ပြထားပြီး၊ `Record` ဖြင့် tool အမည်မှ handler သို့ mapping များကို သတ်မှတ်ရာတွင် key အားလုံး ဖုံးလွှမ်းကြောင်း စစ်ဆေးပေးသည်။ Interface နှင့် type alias ၏ ကွာခြားချက်များကို နားလည်ထားခြင်းက SDK ၏ type များကို မိမိ application ၏ type များနှင့် ပေါင်းစပ်ရာတွင် အထောက်အကူ ဖြစ်သည်။

## Technical review notes

- AceDevHub သင်ခန်းစာတွင် `interface` ကို extendable object contract အတွက်၊ `type`
  ကို union, intersection နှင့် utility composition အတွက် သုံးရန် အကြံပြုထားသည်။
  ဤ module ၏ ဇယားနှင့် ဥပမာများသည် ထို အကြံပြုချက်ကို လိုက်နာထားသည်။
- `type` alias ကို ထပ်ကြေငြာလျှင် ရသော `TS2300` error ကို `@ts-expect-error` ဖြင့်
  မဖုံးနိုင်ကြောင်း TypeScript 7.0.2 တွင် စမ်းသပ်တွေ့ရှိသည်။ ထို့ကြောင့် ထို အချက်ကို
  run နိုင်သော code နမူနာအဖြစ် မထည့်ဘဲ စာသားဖြင့်သာ ဖော်ပြထားသည်။
- `Record<string, V>` ၏ index access သည် `noUncheckedIndexedAccess` မဖွင့်ထားလျှင်
  `V` ကို ပြန်သည်။ ဤ course ၏ `tsconfig.json` တွင် ထို setting မပါပါ။ Setting
  အလိုက် ရလဒ် type ကွဲပြားခြင်းကို module 16 နှင့် 17 တွင် ဆက်လက်လေ့လာမည်။
- သင်ခန်းစာတွင် ဖော်ပြထားသော `Window` interface ကို တိုးချဲ့သည့် ဥပမာကို ဤ module
  တွင် `RequestContext` ဖြင့် အစားထိုးထားသည်။ `Window` သည် DOM lib တွင် ရှိပြီးသား
  interface ဖြစ်သဖြင့် ထို အမည်ကို ကြေငြာလျှင် DOM ၏ property အားလုံး လိုအပ်လာသည်။

## References & Further Reading

- AceDevHub — Interfaces and Type Aliases —
  https://acedevhub.com/learn/typescript/interfaces-and-type-aliases
- TypeScript Handbook — Interfaces —
  https://www.typescriptlang.org/docs/handbook/2/objects.html
- TypeScript Handbook — Type Aliases —
  https://www.typescriptlang.org/docs/handbook/2/everyday-types.html#type-aliases
- TypeScript Handbook — Declaration Merging —
  https://www.typescriptlang.org/docs/handbook/declaration-merging.html
- TypeScript Handbook — Utility Types (`Record`) —
  https://www.typescriptlang.org/docs/handbook/utility-types.html#recordkeys-type
- TypeScript Handbook — Classes, `implements` —
  https://www.typescriptlang.org/docs/handbook/2/classes.html#implements-clauses
