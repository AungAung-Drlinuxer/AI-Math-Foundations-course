# Module 15 — အဖြေ

## Exercise 1 — Identity function

```ts
export function exercise_1<T>(value: T): T {
  return value;
}
```

`T` သည် parameter ၏ type နှင့် return type နှစ်ခုလုံးတွင် ပါဝင်သဖြင့် ထို နှစ်ခုကို
ချိတ်ထားသည်။ TypeScript သည် argument ၏ type မှ `T` ကို infer လုပ်သည်။
`exercise_1("text")` တွင် `T` သည် `string` ဖြစ်ပြီး return type သည် `string` ဖြစ်သည်။
`exercise_1<string | null>(null)` ကဲ့သို့ type argument ကို ကိုယ်တိုင် ပေးလျှင်
ထို type ကို သုံးသည်။ `any` ကို သုံးလျှင် ထို ဆက်စပ်မှု ပျောက်သွားမည်။

## Exercise 2 — Pair function

```ts
export function exercise_2<A, B>(first: A, second: B): [A, B] {
  return [first, second];
}
```

Type parameter နှစ်ခုကို position တစ်ခုစီအတွက် သီးခြား သုံးထားသည်။ `A` နှင့် `B`
တူညီရန် မလိုပါ။ `exercise_2("pen", 500)` ၏ ရလဒ်သည် `[string, number]` ဖြစ်သဖြင့်
destructuring လုပ်လျှင် `name` သည် `string`, `price` သည် `number` ဖြစ်သည်ကို
TypeScript က သိသည်။ ရလဒ်ကို `[number, string]` ဟု သတ်မှတ်လျှင် compile error
ဖြစ်မည်။

## Exercise 3 — Nested generic response မှ items ကို ထုတ်ခြင်း

```ts
export function exercise_3<T>(response: ApiResponse<Paginated<T>>): T[] {
  if (response.status !== 200) {
    return [];
  }
  return response.data.items;
}
```

`ApiResponse<Paginated<T>>` တွင် generic နှစ်ခု ထပ်ထားသည်။ `response.data` ၏ type
သည် `Paginated<T>` ဖြစ်ပြီး `response.data.items` ၏ type သည် `T[]` ဖြစ်သည်။
`status` ကို စစ်ပြီးနောက် `items` ကို ပြန်ပေးရုံသာ ရှိသည်။ Function ကို
`exercise_3<string>(page)` ဟု ခေါ်လျှင် ရလဒ်သည် `string[]` ဖြစ်ကြောင်း၊
`exercise_3<number>(page)` ဟု ခေါ်လျှင် `number[]` ဖြစ်ကြောင်း `tsc` က စစ်ပေးသည်။

## Exercise 4 — `keyof` ဖြင့် type-safe getter

```ts
export function exercise_4<T, K extends keyof T>(target: T, key: K): T[K] {
  return target[key];
}
```

`K extends keyof T` က `key` ကို `target` ၏ key များအနက်မှသာ ရွေးရန် ကန့်သတ်သည်။
ထို့ကြောင့် `target[key]` ဟု ရေးလျှင် `tsc` က ခွင့်ပြုသည်။ `T[K]` သည် indexed
access type ဖြစ်ပြီး `"price"` အတွက် `number`, `"id"` အတွက် `string` ကို ပြန်သည်။
`"stock"` ကဲ့သို့ မရှိသော key ပေးလျှင် compile error ဖြစ်သည်။ ထို အချက်က
`exercise_4` ကို ခေါ်သည့် နေရာတွင်သာ မဟုတ်ဘဲ key ကို variable ဖြင့် ပေးသောအခါလည်း
အကျိုးရှိသည်။

## Exercise 5 — Constraint ဖြင့် အရှည်ဆုံးကို ရွေးခြင်း

```ts
export function exercise_5<T extends { length: number }>(first: T, second: T): T {
  return first.length >= second.length ? first : second;
}
```

Constraint ရှိသဖြင့် function body ထဲတွင် `first.length` နှင့် `second.length` ကို
ဖတ်နိုင်သည်။ Constraint မရှိလျှင် `Property 'length' does not exist on type 'T'`
error ဖြစ်မည်။ `string`, array နှင့် `{ length: number }` ပါသော object အားလုံးသည်
constraint ကို ဖြည့်စွမ်းသဖြင့် ခေါ်နိုင်သည်။ `number` တွင် `length` မရှိသဖြင့်
compile error ဖြစ်သည်။ `>=` ကို သုံးသဖြင့် တူညီသောအခါ `first` ကို ပြန်သည်။

## Exercise 6 — Default type parameter ပါသော Box

```ts
export function exercise_6(value?: string): Box {
  return { value: value ?? "(empty)", label: "box" };
}
```

`Box<T = string>` တွင် default type parameter ရှိသဖြင့် `Box` ဟု ရေးလျှင်
`Box<string>` နှင့် အတူတူ ဖြစ်သည်။ ထို့ကြောင့် return type သည် `{ value: string;
label: string }` ဖြစ်ပြီး function body ထဲတွင် `value` ကို `string` အဖြစ် သုံးနိုင်သည်။
`value` မပါလျှင် `undefined` ဖြစ်သဖြင့် `??` က `"(empty)"` ဖြင့် အစားထိုးသည်။
`||` ကို သုံးလျှင် `""` ကဲ့သို့သော string လည်း အစားထိုးခံရမည်။

## စမ်းသပ်ခြင်း

```bash
node modules/15_generics/lab.ts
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
