# Module 14 — လေ့ကျင့်ခန်း

လေ့ကျင့်ခန်း တစ်ခုစီကို `modules/14_interfaces_and_type_aliases/lab.ts` ထဲတွင် function
တစ်ခုအဖြစ် ရေးရမည်။ function အမည်နှင့် signature ကို သတ်မှတ်ထားသည့်အတိုင်း အတိအကျ
သုံးရမည်။ အောက်ပါ type များကို `lab.ts` အပေါ်ပိုင်းတွင် ကြေငြာထားပြီး ဖြစ်သည်။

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

interface AuditedProduct extends Product, Timestamps {
  auditNote: string;
}

type ProductWithTimestamps = Product & Timestamps;

type Comparator = (a: number, b: number) => number;

type OrderStatus = "pending" | "paid" | "shipped" | "cancelled";

interface Store {
  add(item: Product): void;
  find(id: string): Product | undefined;
  count(): number;
}
```

## Exercise 1 — Interface extends ဖြင့် ရရှိသော field များကို ဖတ်ခြင်း

`exercise_1(item: AuditedProduct): string` ဟူသည့် function ကို ရေးပါ။

- `AuditedProduct` သည် `Product` နှင့် `Timestamps` ကို extends လုပ်ထားသဖြင့်
  field အားလုံး ရှိသည်။
- ရလဒ်ကို `<id>|<name>|<price>|<createdAt>|<auditNote>` ပုံစံဖြင့် ပြန်ရမည်။

လိုအပ်သည့် ရလဒ် — `id: "p1"`, `name: "Pen"`, `price: 500`,
`createdAt: "2024-01-05"`, `updatedAt: "2024-01-06"`, `auditNote: "checked"` ပါသော
object အတွက် `"p1|Pen|500|2024-01-05|checked"` ဖြစ်ရမည်။

## Exercise 2 — Intersection type alias ဖြင့် ပေါင်းစပ်ခြင်း

`exercise_2(product: Product, timestamps: Timestamps): ProductWithTimestamps` ဟူသည့်
function ကို ရေးပါ။

- `product` နှင့် `timestamps` ၏ field အားလုံးပါသော object အသစ်ကို ပြန်ရမည်။
- ထည့်လိုက်သော `product` object ကို မပြောင်းလဲရမည် — spread ဖြင့် ကူးရမည်။

လိုအပ်သည့် ရလဒ် — `exercise_2({ id: "p2", name: "Book", price: 1200 },
{ createdAt: "2024-02-01", updatedAt: "2024-02-02" })` သည် field ငါးခုလုံးပါသော
object ဖြစ်ရမည်။ ပြန်လာသော object သည် `product` နှင့် object တစ်ခုတည်း မဖြစ်ရ။

## Exercise 3 — Record lookup နှင့် key မရှိသည့် အခြေအနေ

`exercise_3(rates: Record<string, number>, code: string): string` ဟူသည့် function ကို
ရေးပါ။

- Key ရှိလျှင် `<code>: <rate>` ကို ပြန်ရမည်။
- Key မရှိလျှင် `<code>: unknown` ကို ပြန်ရမည်။
- `rates[code] === undefined` ကို တိုက်ရိုက် စစ်ခြင်းအစား `code in rates` ကို
  သုံးရမည် — index signature ၏ ရလဒ်ကို `number` ဟု TypeScript က သတ်မှတ်ထားသဖြင့်
  ဖြစ်သည်။

လိုအပ်သည့် ရလဒ် — `rates = { USD: 2100, THB: 60 }` အတွက် `exercise_3(rates, "USD")`
သည် `"USD: 2100"`, `exercise_3(rates, "EUR")` သည် `"EUR: unknown"`,
`exercise_3({}, "MMK")` သည် `"MMK: unknown"` ဖြစ်ရမည်။

## Exercise 4 — Function type alias ကို parameter အဖြစ် လက်ခံခြင်း

`exercise_4(compare: Comparator, values: number[]): number[]` ဟူသည့် function ကို
ရေးပါ။

- `values` ကို မပြောင်းလဲဘဲ copy တစ်ခုကို `compare` ဖြင့် sort ပြီး ပြန်ရမည်။
- `values` array သည် မူလ အတိုင်း ရှိနေရမည်။
- array ဗလာဖြစ်လျှင် `[]` ပြန်ရမည်။

လိုအပ်သည့် ရလဒ် — `input = [3, 1, 2]` အတွက်
`exercise_4((a, b) => a - b, input)` သည် `[1, 2, 3]`,
`exercise_4((a, b) => b - a, input)` သည် `[3, 2, 1]` ဖြစ်ရမည်။ `input` သည်
`[3, 1, 2]` အတိုင်း ကျန်နေရမည်။

## Exercise 5 — Union type alias ကို Record key အဖြစ် သုံးခြင်း

`exercise_5(status: OrderStatus): string` ဟူသည့် function ကို ရေးပါ။

- `Record<OrderStatus, string>` ဖြင့် label ဇယား ဖန်တီးပြီး ထို ဇယားမှ ပြန်ရမည်။
- label များမှာ — `pending` → `"awaiting payment"`, `paid` → `"ready to pack"`,
  `shipped` → `"in transit"`, `cancelled` → `"closed"`။
- switch မလိုအပ်ပါ — `Record` က key အားလုံး ဖုံးလွှမ်းကြောင်း compile-time တွင်
  စစ်ပေးသည်။

လိုအပ်သည့် ရလဒ် — `exercise_5("pending")` သည် `"awaiting payment"`,
`exercise_5("paid")` သည် `"ready to pack"`, `exercise_5("shipped")` သည် `"in transit"`,
`exercise_5("cancelled")` သည် `"closed"` ဖြစ်ရမည်။

## Exercise 6 — implements ဖြင့် Store ကို ဖြည့်စွမ်းခြင်း

`exercise_6(products: Product[]): string[]` ဟူသည့် function ကို ရေးပါ။

- `Store` interface ကို `implements` လုပ်သော class တစ်ခု ရေးပါ — class အမည်ကို
  `_exercise_6_ProductStore` ဟု ပေးရမည်။
- Class တွင် `products: Product[]` ကို ထိန်းထားပြီး `add`, `find`, `count` ကို
  ဖြည့်စွမ်းရမည်။
- `exercise_6` သည် class ၏ instance ကို `Store` အဖြစ် သတ်မှတ်ပြီး `products`
  အားလုံးကို `add` လုပ်ရမည်။
- ရလဒ်သည် လိုင်း သုံးလိုင်းပါသော array ဖြစ်ရမည် —
  `count=<n>`, `p2=<name သို့မဟုတ် missing>`, `p9=<found သို့မဟုတ် missing>`။

လိုအပ်သည့် ရလဒ် — `id: "p1"` (`Pen`) နှင့် `id: "p2"` (`Book`) ပါသော array အတွက်
`["count=2", "p2=Book", "p9=missing"]`, array ဗလာအတွက်
`["count=0", "p2=missing", "p9=missing"]` ဖြစ်ရမည်။
