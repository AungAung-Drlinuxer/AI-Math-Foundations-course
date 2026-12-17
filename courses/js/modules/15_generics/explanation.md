# Module 15 — Generics Fundamentals

> Source lesson — https://acedevhub.com/learn/typescript/generics-fundamentals
> ရည်ညွှန်း — TypeScript Handbook, "Generics"

`Array<T>`, `Promise<T>`, `Map<K, V>` တို့ကို နေ့စဉ် သုံးနေကြသည်။ ထို type များသည်
**generic** ဖြစ်သည် — type တစ်ခုတည်းက အခြား type များကို parameter အဖြစ် လက်ခံသည်။
ဤ module တွင် ကိုယ်ပိုင် generic function နှင့် generic interface ရေးပုံ၊ constraint ဖြင့်
type parameter ကို ကန့်သတ်ပုံ၊ default type parameter နှင့် `keyof` ဖြင့် type-safe
property access ကို လေ့လာမည်။

## 1. ပြဿနာ — type အလိုက် function ထပ်ရေးခြင်းနှင့် `any` သို့ ရွှေ့ခြင်း

Array တစ်ခု၏ ပထမဆုံး element ကို ပြန်သော function ကို ရေးမည်ဆိုပါ။ `string[]` နှင့်
`number[]` အတွက် function နှစ်ခု ထပ်ရေးလျှင် type တစ်ခုတိုင်း function တစ်ခု လိုလာမည်။
`any` ဖြင့် ရေးလျှင် ထပ်နေမှု ပျောက်သော်လည်း type စစ်ဆေးမှုလည်း ပျောက်သွားသည်။

```ts
function firstString(values: string[]): string | undefined {
  return values[0];
}

function firstNumber(values: number[]): number | undefined {
  return values[0];
}

function firstAny(values: any[]): any {
  return values[0];
}

console.log(firstString(["a", "b"]), firstNumber([1, 2]));
// → a 1
const lost = firstAny([1, 2]);
console.log(lost);
// → 1
```

`firstString` နှင့် `firstNumber` သည် အလုပ်လုပ်ပုံ တစ်ထပ်တည်း ဖြစ်ပြီး type သာ
ကွာသည်။ `firstAny` ၏ ရလဒ် `lost` သည် `any` ဖြစ်သဖြင့် မည်သည့် operation မဆို
error မတားဘဲ ခွင့်ပြုသည်။ `lost.toUpperCase()` ဟု ရေးလျှင်လည်း `tsc` မတားပါ —
number ဖြစ်နေသော်လည်း ဖြစ်သည်။ လိုအပ်သည်မှာ "type တစ်ခုတည်းအတွက် ရေးပြီး
input ၏ type နှင့် output ၏ type ကို ချိတ်ထားသော" function ဖြစ်သည်။

## 2. အယူအဆ — type parameter ဖြင့် input/output ဆက်စပ်မှုကို ထိန်းသိမ်းခြင်း

Generic function တွင် `<T>` ဟူသော **type parameter** ကို function အမည်နောက်တွင်
ရေးသည်။ `T` သည် parameter type နှင့် return type နှစ်နေရာလုံးတွင် ပါဝင်သဖြင့် ထို
နှစ်ခုကို ချိတ်ထားသည်။ TypeScript သည် ခေါ်သော နေရာတွင် argument ၏ type မှ `T`
ကို **infer** လုပ်သည်။

```ts
function identity<T>(value: T): T {
  return value;
}

console.log(identity("text"), identity(42), identity(true));
// → text 42 true

function first<T>(values: T[]): T | undefined {
  return values[0];
}

console.log(first([1, 2, 3]), first(["a"]), first([]));
// → 1 a undefined
console.log(first<string>([]), identity<number | null>(null));
// → undefined null
```

`identity("text")` တွင် `T` သည် `string` ဖြစ်သည်ဟု TypeScript က ကောက်ယူသဖြင့်
return type သည် `string` ဖြစ်သည်။ `identity(42)` တွင် `number` ဖြစ်သည်။
`first([])` တွင် array ဗလာမှ `T` ကို ကောက်ယူနိုင်သည့် အချက်အလက် မရှိသဖြင့်
TypeScript က `T` ကို `never` အဖြစ် သတ်မှတ်သည်။ ထို့ကြောင့် ရလဒ်၏ type သည်
`undefined` ဖြစ်သွားပြီး `T` ၏ type ကို မသိရပါ။ ထို အခြေအနေတွင်
`first<string>([])` ကဲ့သို့ **explicit type argument** ကို ပေးရသည်။
Type argument ကို ကိုယ်တိုင် ပေးလျှင် inference ကို အစားထိုးသည်။

| နည်းလမ်း | input/output ဆက်စပ်မှု | Function အရေအတွက် | သင့်တော်သည့် နေရာ |
|---|---|---|---|
| type တစ်ခုစီအတွက် function သီးသန့် | ထိန်းသိမ်းသည် | type တစ်ခုစီ ထပ်ရသည် | type နှစ်ခုသာ ရှိလျှင် |
| union parameter (`string[] \| number[]`) | ရလဒ် ကျယ်သွားသည် | တစ်ခုတည်း | input/output မချိတ်လိုလျှင် |
| `any` | လုံးဝ ပျောက်သည် | တစ်ခုတည်း | မသုံးသင့်ပါ |
| generic `<T>` | ထိန်းသိမ်းသည် | တစ်ခုတည်း | input/output ဆက်စပ်မှု ရှိလျှင် |

**Figure 1 — Generic function ၏ type parameter ကို infer လုပ်ပုံ**

```mermaid
flowchart LR
  A["identity('text')"] --> B["argument မှ T = string<br/>infer"]
  B --> C["parameter: T<br/>return: T"]
  C --> D["ရလဒ်: string"]
  E["identity&lt;string&gt;('')"] --> F["explicit type argument<br/>T = string"]
  F --> C
```

ပုံရှင်းလင်းချက်။ ပထမ လမ်းကြောင်းတွင် `identity("text")` ကို ခေါ်လိုက်သောအခါ
TypeScript သည် argument ၏ type ဖြစ်သော `string` ကို `T` အဖြစ် infer လုပ်သည်။
ထို့နောက် parameter ၏ type နှင့် return type နှစ်ခုလုံးသည် `T` ဖြစ်သဖြင့် `string`
ဖြစ်သွားသည်။ ဒုတိယ လမ်းကြောင်းတွင် caller က `identity<string>("")` ဟု type argument
ကို တိုက်ရိုက် ပေးထားသဖြင့် inference မလိုပါ။ နှစ်ခုစလုံးတွင် ရလဒ်၏ type သည်
argument ၏ type အတိုင်း ဖြစ်သည် — ထို ဆက်စပ်မှုကို ထိန်းသိမ်းထားခြင်းသည် generic
၏ အဓိကအကျိုးရလဒ် ဖြစ်သည်။

## 3. Generic interface နှင့် default type parameter

Interface နှင့် type alias ကိုလည်း type parameter ဖြင့် ရေးနိုင်သည်။ API envelope
တစ်ခုတည်းကို payload type မတူသော endpoint များတွင် ပြန်သုံးနိုင်သည်။

```ts
interface ApiResponse<T> {
  status: number;
  data: T;
}

interface Paginated<T> {
  items: T[];
  page: number;
  pageSize: number;
}

interface Box<T = string> {
  value: T;
}

const response: ApiResponse<Paginated<string>> = {
  status: 200,
  data: { items: ["pen", "book"], page: 1, pageSize: 20 },
};

console.log(response.status, response.data.items.length, response.data.page);
// → 200 2 1

const label: Box = { value: "default type parameter" };
const count: Box<number> = { value: 3 };
console.log(label.value, typeof count.value);
// → default type parameter number
```

`ApiResponse<Paginated<string>>` တွင် generic နှစ်ခု ထပ်ထားသည်။ `response.data.items`
သည် `string[]` ဖြစ်ကြောင်း TypeScript က အဆင့်ဆင့် ဖြေရှင်းပေးသည်။ `Box<T = string>`
တွင် `= string` သည် **default type parameter** ဖြစ်သည်။ `Box` ဟု type argument
မပေးဘဲ ရေးလျှင် `Box<string>` နှင့် အတူတူ ဖြစ်သည်။ `Box<number>` ဟု ပေးလျှင်
value သည် `number` ဖြစ်သည်။ Default သည် အသုံးများသော case ကို ရိုးရှင်းစေပြီး
ထူးခြားသော case အတွက် override လုပ်ခွင့် ပေးသည်။

## 4. Constraint — `T extends { length: number }`

Unconstrained `T` သည် မည်သည့် type မဆို ဖြစ်နိုင်သဖြင့် function body ထဲတွင် `T`
၏ property ကို ဖတ်၍ မရပါ။ `extends` ဖြင့် **constraint** ပေးလျှင် ထို property ရှိကြောင်း
TypeScript က အာမခံသည်။

```ts
function longest<T extends { length: number }>(a: T, b: T): T {
  return a.length >= b.length ? a : b;
}

console.log(longest("short", "longer"));
// → longer
console.log(longest([1, 2], [1, 2, 3]));
// → [ 1, 2, 3 ]
console.log(longest({ length: 2 }, { length: 9 }));
// → { length: 9 }

// @ts-expect-error - number has no length property
const bad = longest(1, 2);

function getProperty<T, K extends keyof T>(target: T, key: K): T[K] {
  return target[key];
}

const product = { id: "p1", price: 1200, active: true };
const price = getProperty(product, "price");
console.log(price, typeof price);
// → 1200 number
console.log(getProperty(product, "id").toUpperCase());
// → P1

// @ts-expect-error - "stock" is not a key of product
const missing = getProperty(product, "stock");
```

`longest` တွင် `T` သည် `{ length: number }` ကို ဖြည့်စွမ်းသော မည်သည့် type မဆို
ဖြစ်နိုင်သည် — `string`, array, `{ length: number }` ပါသော object။ `number` တွင်
`length` မရှိသဖြင့် `longest(1, 2)` သည် compile error ဖြစ်သည်။ `getProperty` တွင်
`K extends keyof T` က key ကို `target` ၏ key များအနက်မှ ရွေးရန် ကန့်သတ်သည်။
`T[K]` သည် indexed access type ဖြစ်ပြီး ထို key ၏ တိကျသော value type ကို ပြန်သည် —
`"price"` အတွက် `number`, `"id"` အတွက် `string`။ `"stock"` သည် `product` ၏ key
မဟုတ်သဖြင့် error ဖြစ်သည်။

**Figure 2 — Constraint က type parameter ကို ခွင့်ပြု၊ ငြင်းပယ်ပုံ**

```mermaid
flowchart TD
  A["longest&lt;T extends { length: number }&gt;"] --> B{"T တွင် length: number ရှိသလော"}
  B -->|"string"| C["ခွင့်ပြု"]
  B -->|"array"| C
  B -->|"number"| D["compile error"]
  B -->|"boolean"| D
```

ပုံရှင်းလင်းချက်။ `longest` ၏ type parameter တွင် `{ length: number }` constraint
ရှိသည်။ `tsc` သည် ခေါ်သော နေရာတွင် argument ၏ type ကို ထို constraint နှင့်
နှိုင်းယှဉ်သည်။ `string` နှင့် array နှစ်ခုလုံးတွင် `length: number` ရှိသဖြင့်
ခွင့်ပြုသည်။ `number` နှင့် `boolean` တွင် `length` မရှိသဖြင့် compile error ဖြစ်သည်။
ခွင့်ပြုထားသော type များအတွက်သာ function body ထဲတွင် `a.length` ကို ဖတ်ခွင့်ပြုသည်။
Constraint သည် runtime စစ်ဆေးမှု မဟုတ်ဘဲ compile-time ကန့်သတ်ချက် ဖြစ်သည်။

## 5. Type parameter များစွာ — `pair<A, B>`

Type parameter နှစ်ခုကို သုံးလျှင် position တစ်ခုစီ၏ type ကို သီးခြား ထိန်းသိမ်းနိုင်သည်။
Tuple return type နှင့် တွဲသုံးလျှင် function သည် type နှစ်ခုကို ဆက်စပ်ပေးသည်။

```ts
function pair<A, B>(first: A, second: B): [A, B] {
  return [first, second];
}

const [name, price] = pair("pen", 500);
console.log(name.toUpperCase(), price + 1);
// → PEN 501
console.log(pair(true, { id: 1 }));
// → [ true, { id: 1 } ]

// @ts-expect-error - the pair is [string, number], not [number, string]
const wrong: [number, string] = pair("pen", 500);
```

`pair("pen", 500)` ၏ ရလဒ်သည် `[string, number]` ဖြစ်သည်။ Destructuring လုပ်လျှင်
`name` သည် `string`, `price` သည် `number` ဖြစ်သည်ကို TypeScript က သိသည်။
`wrong` ကဲ့သို့ အနေအထား မှားယွင်းစွာ သတ်မှတ်လျှင် error ဖြစ်သည်။ Type parameter
နှစ်ခုကို `pair<A, A>` ကဲ့သို့ တူညီသော အမည်ဖြင့် ရေးလျှင် နှစ်ခုလုံး တူညီရမည်ဖြစ်သွားသည် —
ထို နည်းဖြင့် ဆက်စပ်မှုကို ပိုတင်းကျပ်နိုင်သည်။

## 6. သတိပြုရန်

1. **Generic သည် runtime တွင် မရှိ။** Type parameter ကို value အဖြစ် မသုံးရ။
   `value instanceof T` သို့မဟုတ် `new T()` ဟု ရေး၍ မရပါ။ Type ကို ဖျက်ပြီးနောက်
   JavaScript တွင် `T` ဟူသော အရာ မရှိတော့ပါ။

   ```ts
   function label<T>(value: T): string {
     return `${typeof value}: ${String(value)}`;
   }

   console.log(label<number>(7));
   // → number: 7
   console.log(label("7"));
   // → string: 7

   function typeAsValue<T>(): string {
     // @ts-expect-error - T is a type, not a runtime value
     return String(T);
   }
   ```

   `label<number>(7)` တွင် `typeof value` သည် runtime တန်ဖိုး 7 ကို ဖတ်သဖြင့်
   `"number"` ရသည်။ `T` ကို ဖတ်သည်မဟုတ်ပါ။ `typeAsValue` ထဲတွင် `T` ကို value
   အဖြစ် သုံးရန် ကြိုးစားသဖြင့် compile error ဖြစ်သည်။ runtime တွင် အသုံးမပြုသဖြင့်
   ထို function ကို မခေါ်ပါ။

2. **Constraint မရှိလျှင် property မဖတ်ရ။** `T` ပေါ်တွင် `.length`, `.id` စသည်
   ဖတ်လိုလျှင် `extends` ဖြင့် ထို shape ကို ကြေငြာရမည်။
3. **`any` ကို generic ၏ အစားထိုးအဖြစ် မသုံးရ။** `function f<T>(x: T): T` နှင့်
   `function f(x: any): any` သည် ရေးရာတွင် တူသည်၊ သို့သော် ဒုတိယသည် ဆက်စပ်မှုကို
   မထိန်းသိမ်းပါ။
4. **Over-genericizing မလုပ်ရ။** `string` နှင့် `number` နှစ်မျိုးသာ လက်ခံလျှင်
   generic အစား union က ပိုရှင်းလင်းနိုင်သည်။ Generic သည် type ဆက်စပ်မှုကို
   ထိန်းသိမ်းရန် လိုသောအခါသာ အကျိုးရှိသည်။
5. **Default type parameter သည် inference ကို မကူပါ။** `Box<T = string>` သည်
   type argument မပေးလျှင် `string` ကို သုံးသည်။ သို့သော် `function f<T = string>(x: T)`
   တွင် `T` ကို argument မှ infer လုပ်နိုင်သေးသဖြင့် default ကို အသုံးမချပါ။
6. **Constraint သည် runtime စစ်ဆေးမှု မဟုတ်။** `T extends { length: number }` သည်
   type ပေါ်တွင်သာ စစ်သည်။ ပြင်ပမှ လာသော data ကို runtime တွင် validate လုပ်ရန်
   Zod စသည့် validation လိုသည် (module 19)။

## 7. ကိုယ်တိုင်စစ်ဆေးရန်

**မေးခွန်း 1** — `identity<T>(value: T): T` တွင် `T` ကို မည်သည့်နေရာမှ ရသနည်း။

**အဖြေ** — ခေါ်သော နေရာတွင် argument ၏ type မှ infer လုပ်သည်။ `identity<string>("a")`
ကဲ့သို့ explicit type argument ပေးလျှင် ထို တန်ဖိုးကို သုံးသည်။

**မေးခွန်း 2** — `function first<T>(values: T[]): T | undefined` ကို `first([])` ဟု
ခေါ်လျှင် ဘာဖြစ်မည်။

**အဖြေ** — array ဗလာမှ `T` ကို ကောက်ယူရန် အချက်အလက် မရှိသဖြင့် `T` သည် `never`
ဖြစ်သွားပြီး ရလဒ်၏ type သည် `undefined` ဖြစ်သည်။ ရလဒ်ကို သုံးလိုလျှင်
`first<string>([])` ဟု type argument ပေးရမည်။

**မေးခွန်း 3** — `K extends keyof T` သည် အဘယ်အကျိုးအတွက် လိုသနည်း။

**အဖြေ** — `key` parameter သည် `target` ၏ key များအနက်မှသာ ဖြစ်ရမည်ဟု ကန့်သတ်ရန်
ဖြစ်သည်။ ထို့ကြောင့် `T[K]` သည် တိကျသော value type ကို ပြန်နိုင်ပြီး မရှိသော key ကို
ပေးလျှင် compile error ဖြစ်သည်။

**မေးခွန်း 4** — Generic function ထဲတွင် `value instanceof T` ကို သုံး၍ ရသလော။

**အဖြေ** — မရပါ။ `T` သည် type သာ ဖြစ်ပြီး runtime တွင် မရှိပါ။ Runtime စစ်ဆေးမှု
လိုလျှင် `typeof`, `instanceof` တို့ကို တိကျသော class သို့မဟုတ် value နှင့်သာ သုံးရမည်။

## 8. AI နှင့် ဆက်စပ်မှု (AI Connection)

MCP TypeScript SDK တွင် `callTool` ကဲ့သို့သော method များသည် generic ဖြင့် ရေးထားသဖြင့် result ၏ type ကို မိမိ သတ်မှတ်နိုင်သည်။ Tool တစ်ခု၏ output schema ကို zod ဖြင့် ရေးထားလျှင် `z.infer<typeof schema>` ဖြင့် ထို schema နှင့် ကိုက်ညီသော TypeScript type ကို အလိုအလျောက် ထုတ်ယူနိုင်သည်။ ဤ type ကို generic parameter အဖြစ် ပေးလိုက်သောအခါ tool result သည် `unknown` မဟုတ်တော့ဘဲ field များကို type-safe ဖြင့် ဖတ်နိုင်သည်။ Zod schema မှ type ထုတ်ခြင်းနှင့် generic ဖြင့် ချိတ်ဆက်ခြင်း ပေါင်းစပ်မှုသည် input validation နှင့် output typing ကို တစ်သားတည်း ဖြစ်စေသည်။ Constraint များက မကိုက်ညီသော type ပေးမိခြင်းကို compile-time တွင် တားဆီးပေးသဖြင့် runtime တွင် field မရှိသော error များ လျော့နည်းသည်။

## Technical review notes

- AceDevHub သင်ခန်းစာ၏ ဇယားတွင် type parameter နှင့် default type parameter အတွက်
  syntax ကော်လံ ဗလာဖြစ်နေသည်။ ဤ module တွင် `<T>` နှင့် `<T = string>` ဟု
  ဖြည့်စွက်ထားပြီး TypeScript 7.0.2 ဖြင့် စစ်ထားသည်။
- သင်ခန်းစာတွင် ဖော်ပြထားသော `identity`, `pair`, `ApiResponse<T>`, `Paginated<T>`,
  `getProperty<T, K extends keyof T>` နှင့် `longest<T extends { length: number }>`
  ဥပမာများကို ဤ module တွင် run နိုင်သော code အဖြစ် တိုးချဲ့ထားသည်။
- `first([])` ၏ `T` သည် `never` ဖြစ်သွားကြောင်းကို `tsc --noEmit` ဖြင့် စစ်ထားသည်။
  TypeScript version အလိုက် inference စည်းမျဉ်း အသေးအဖွဲ ကွဲနိုင်သဖြင့် ထို အချက်ကို
  "needs verification" အဖြစ် မှတ်ထားရမည်။
- `Box<T = string>` ၏ default type argument ကို type argument မပေးဘဲ သုံးသည့်အခါသာ
  အသုံးချကြောင်း စမ်းသပ်တွေ့ရှိသည်။ Function type parameter တွင် default ထည့်ခြင်းသည်
  argument မှ inference ကို မတားဆီးပါ။

## References & Further Reading

- AceDevHub — Generics Fundamentals —
  https://acedevhub.com/learn/typescript/generics-fundamentals
- TypeScript Handbook — Generics —
  https://www.typescriptlang.org/docs/handbook/2/generics.html
- TypeScript Handbook — `keyof` Type Operator —
  https://www.typescriptlang.org/docs/handbook/2/keyof-types.html
- TypeScript Handbook — Indexed Access Types —
  https://www.typescriptlang.org/docs/handbook/2/indexed-access-types.html
- TypeScript Playground — https://www.typescriptlang.org/play
