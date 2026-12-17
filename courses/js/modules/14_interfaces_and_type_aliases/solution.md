# Module 14 — အဖြေ

## Exercise 1 — Interface extends ဖြင့် ရရှိသော field များကို ဖတ်ခြင်း

```ts
export function exercise_1(item: AuditedProduct): string {
  return `${item.id}|${item.name}|${item.price}|${item.createdAt}|${item.auditNote}`;
}
```

`AuditedProduct` သည် `Product` နှင့် `Timestamps` ကို extends လုပ်ထားသဖြင့် `id`,
`name`, `price`, `createdAt`, `updatedAt` နှင့် `auditNote` အားလုံး ရှိသည်။
Function ထဲတွင် ထို field များကို ကန့်သတ်ချက် မလိုဘဲ ဖတ်နိုင်သည် — field များကို
`Product` နှင့် `Timestamps` ထဲတွင် တစ်ကြိမ်သာ ရေးထားပြီး နှစ်နေရာတွင် ထပ်မရေးရပါ။

## Exercise 2 — Intersection type alias ဖြင့် ပေါင်းစပ်ခြင်း

```ts
export function exercise_2(product: Product, timestamps: Timestamps): ProductWithTimestamps {
  return { ...product, ...timestamps };
}
```

`ProductWithTimestamps` သည် `Product & Timestamps` ဖြစ်သဖြင့် field ငါးခုလုံး လိုအပ်သည်။
Spread နှစ်ခုက object အသစ်တစ်ခု ဖန်တီးသဖြင့် ထည့်လိုက်သော `product` သည် မပြောင်းလဲပါ။
Field အမည် မထပ်လျှင် နောက်ဆုံး spread က ရှေ့က တန်ဖိုးကို မထိပါ။ Field အမည် ထပ်လျှင်
နောက်က တန်ဖိုးက ရှေ့က တန်ဖိုးကို အစားထိုးမည် — ထို အခြေအနေကို ရှောင်ရန် field အမည်
များ မထပ်စေရပါ။

## Exercise 3 — Record lookup နှင့် key မရှိသည့် အခြေအနေ

```ts
export function exercise_3(rates: Record<string, number>, code: string): string {
  if (!(code in rates)) {
    return `${code}: unknown`;
  }
  return `${code}: ${rates[code]}`;
}
```

`noUncheckedIndexedAccess` မဖွင့်ထားသဖြင့် `rates[code]` ၏ type သည် `number` ဖြစ်သည်။
ထို့ကြောင့် `rates[code] === undefined` ဟု ရေးလျှင် `tsc` က "type နှစ်ခု မထပ်ပါ" ဟု error
ထုတ်မည်။ `code in rates` သည် key ရှိ၊ မရှိကို စစ်ပြီး TypeScript က ထို branch ကို
ခွဲပေးသည်။ Key မရှိလျှင် `undefined` ကို string ထဲ မထည့်ဘဲ `unknown` ဟု ပြသသည်။

## Exercise 4 — Function type alias ကို parameter အဖြစ် လက်ခံခြင်း

```ts
export function exercise_4(compare: Comparator, values: number[]): number[] {
  return [...values].sort(compare);
}
```

`Comparator` သည် `(a: number, b: number) => number` ဟူသော function type alias ဖြစ်သည်။
Parameter ကို ထို alias ဖြင့် ကြေငြာသဖြင့် caller ပေးသော function ၏ parameter နှစ်ခုနှင့်
return type ကို `tsc` က စစ်ပေးသည် — `(a, b) => a - b` တွင် `a` နှင့် `b` ကို context
မှ `number` ဟု inference လုပ်သည်။ `[...values]` က copy တစ်ခု ဖန်တီးသဖြင့် `sort` က
မူလ array ကို မပြောင်းပါ။

## Exercise 5 — Union type alias ကို Record key အဖြစ် သုံးခြင်း

```ts
export function exercise_5(status: OrderStatus): string {
  const labels: Record<OrderStatus, string> = {
    pending: "awaiting payment",
    paid: "ready to pack",
    shipped: "in transit",
    cancelled: "closed",
  };
  return labels[status];
}
```

`OrderStatus` သည် literal union ဖြစ်သဖြင့် `Record<OrderStatus, string>` တွင် key လေးခုလုံး
မဖြစ်မနေ လိုအပ်သည်။ တစ်ခု လွတ်နေလျှင် compile error ဖြစ်သည်။ နောက်ထပ် variant တစ်ခု
ထည့်လျှင်လည်း label ဇယားကို update လုပ်ရန် `tsc` က တွန်းအားပေးသည်။ `labels[status]`
သည် `string` ဖြစ်ပြီး `undefined` မဖြစ်နိုင်ပါ — key လေးခုလုံး ရှိကြောင်း type က
အာမခံသည်။

## Exercise 6 — implements ဖြင့် Store ကို ဖြည့်စွမ်းခြင်း

```ts
class _exercise_6_ProductStore implements Store {
  private items: Product[] = [];

  add(item: Product): void {
    this.items.push(item);
  }

  find(id: string): Product | undefined {
    return this.items.find((item) => item.id === id);
  }

  count(): number {
    return this.items.length;
  }
}

export function exercise_6(products: Product[]): string[] {
  const store: Store = new _exercise_6_ProductStore();
  for (const product of products) {
    store.add(product);
  }
  const found = store.find("p2");
  return [
    `count=${store.count()}`,
    `p2=${found === undefined ? "missing" : found.name}`,
    `p9=${store.find("p9") === undefined ? "missing" : "found"}`,
  ];
}
```

Class သည် `Store` ၏ method သုံးခုလုံးကို ဖြည့်စွမ်းထားသဖြင့် `implements` စစ်ဆေးမှု
အောင်မြင်သည်။ `items` သည် `private` ဖြစ်သဖြင့် interface ၏ shape တွင် မပါဝင်ပါ။
`exercise_6` ထဲတွင် instance ကို `Store` type ဖြင့်သာ သတ်မှတ်သဖြင့် function သည်
interface ကိုသာ မှီခိုသည်။ `find` သည် `Product | undefined` ပြန်သဖြင့် `undefined`
ဟုတ် မဟုတ် စစ်ပြီးမှ `name` ကို ဖတ်ရသည်။

## စမ်းသပ်ခြင်း

```bash
node modules/14_interfaces_and_type_aliases/lab.ts
```

လိုအပ်သည့် ရလဒ် —

```
[PASS] Exercise 1
[PASS] Exercise 2
[PASS] Exercise 3
[PASS] Exercise 4
[PASS] Exercise 5
[PASS] Exercise 6
[PASS] All 6/6 exercises passed successfully.
```
