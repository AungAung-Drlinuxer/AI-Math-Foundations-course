# Module 15 — လေ့ကျင့်ခန်း

လေ့ကျင့်ခန်း တစ်ခုစီကို `modules/15_generics/lab.ts` ထဲတွင် function တစ်ခုအဖြစ်
ရေးရမည်။ function အမည်နှင့် signature ကို သတ်မှတ်ထားသည့်အတိုင်း အတိအကျ သုံးရမည်။
အောက်ပါ generic interface များကို `lab.ts` အပေါ်ပိုင်းတွင် ကြေငြာထားပြီး ဖြစ်သည်။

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
  label: string;
}
```

## Exercise 1 — Identity function

`exercise_1<T>(value: T): T` ဟူသည့် generic function ကို ရေးပါ။

- လက်ခံသော တန်ဖိုးကို အတိုင်း ပြန်ရမည်။
- Type parameter `T` ကို parameter နှင့် return type နှစ်နေရာလုံးတွင် သုံးရမည်။
- `any` ကို မသုံးရ။

လိုအပ်သည့် ရလဒ် — `exercise_1("text")` သည် `"text"`, `exercise_1(42)` သည် `42`,
`exercise_1(true)` သည် `true`, `exercise_1([1, 2])` သည် `[1, 2]`,
`exercise_1<string | null>(null)` သည် `null` ဖြစ်ရမည်။

## Exercise 2 — Pair function

`exercise_2<A, B>(first: A, second: B): [A, B]` ဟူသည့် generic function ကို ရေးပါ။

- Type parameter နှစ်ခု လက်ခံပြီး tuple `[A, B]` ကို ပြန်ရမည်။
- ပထမနှင့် ဒုတိယ ၏ type ကို ရောထွေးလျှင် compile error ဖြစ်ရမည်။

လိုအပ်သည့် ရလဒ် — `exercise_2("pen", 500)` သည် `["pen", 500]`,
`exercise_2(1, true)` သည် `[1, true]`,
`exercise_2([1], { id: "p1" })` သည် `[[1], { id: "p1" }]` ဖြစ်ရမည်။

## Exercise 3 — Nested generic response မှ items ကို ထုတ်ခြင်း

`exercise_3<T>(response: ApiResponse<Paginated<T>>): T[]` ဟူသည့် generic function ကို
ရေးပါ။

- `response.status === 200` ဖြစ်လျှင် `response.data.items` ကို ပြန်ရမည်။
- `status` အခြားတန်ဖိုးဖြစ်လျှင် array ဗလာ `[]` ကို ပြန်ရမည်။
- `items` ၏ element type သည် `T` ဖြစ်ကြောင်း ထိန်းသိမ်းရမည် — `any[]` မဖြစ်ရ။

လိုအပ်သည့် ရလဒ် — `status: 200` နှင့် `items: ["Pen", "Book"]` အတွက်
`["Pen", "Book"]`; `status: 500` အတွက် `[]`; `status: 200` နှင့် `items: [1, 2, 3]`
အတွက် `[1, 2, 3]` ဖြစ်ရမည်။

## Exercise 4 — `keyof` ဖြင့် type-safe getter

`exercise_4<T, K extends keyof T>(target: T, key: K): T[K]` ဟူသည့် generic function ကို
ရေးပါ။

- `target[key]` ကို ပြန်ရမည်။
- `key` သည် `target` ၏ key မဟုတ်လျှင် compile error ဖြစ်ရမည်။
- ရလဒ်၏ type သည် ထို key ၏ တိကျသော value type ဖြစ်ရမည် — `"price"` အတွက်
  `number`, `"id"` အတွက် `string`။

လိုအပ်သည့် ရလဒ် — `{ id: "p1", price: 1200, active: true }` အတွက်
`exercise_4(product, "price")` သည် `1200`, `exercise_4(product, "id")` သည် `"p1"`,
`exercise_4(product, "active")` သည် `true`,
`exercise_4({ tags: ["a", "b"] }, "tags")` သည် `["a", "b"]` ဖြစ်ရမည်။

## Exercise 5 — Constraint ဖြင့် အရှည်ဆုံးကို ရွေးခြင်း

`exercise_5<T extends { length: number }>(first: T, second: T): T` ဟူသည့် generic
function ကို ရေးပါ။

- `length` ပိုကြီးသော argument ကို ပြန်ရမည်။
- `length` တူညီလျှင် `first` ကို ပြန်ရမည်။
- `number` သို့မဟုတ် `boolean` ကဲ့သို့ `length` မရှိသော type ပေးလျှင် compile
  error ဖြစ်ရမည်။

လိုအပ်သည့် ရလဒ် — `exercise_5("short", "longer")` သည် `"longer"`,
`exercise_5("same", "size")` သည် `"same"`, `exercise_5([1, 2], [1, 2, 3])` သည်
`[1, 2, 3]`, `exercise_5([1], [2])` သည် `[1]`,
`exercise_5({ length: 2 }, { length: 9 })` သည် `{ length: 9 }` ဖြစ်ရမည်။

## Exercise 6 — Default type parameter ပါသော Box

`exercise_6(value?: string): Box` ဟူသည့် function ကို ရေးပါ။

- `Box` ကို type argument မပေးဘဲ သုံးရမည် — ထိုအခါ `Box<string>` ဖြစ်သည်။
- `value` ပါလျှင် `{ value, label: "box" }` ကို ပြန်ရမည်။
- `value` မပါလျှင် `value` ကို `"(empty)"` ထားရမည်။

လိုအပ်သည့် ရလဒ် — `exercise_6("Pen")` သည် `{ value: "Pen", label: "box" }`,
`exercise_6()` သည် `{ value: "(empty)", label: "box" }` ဖြစ်ရမည်။
