# Module 06 — အဖြေ

## Exercise 1 — Optional argument ပါသော greeting

```ts
export function exercise_1(name: string, age?: number): string {
  return age === undefined ? `Hello, ${name}!` : `Hello, ${name}! (${age})`;
}
```

`age === undefined` ကို စစ်ရခြင်း အကြောင်းမှာ `age` သည် `0` ဖြစ်နိုင်သောကြောင့်
ဖြစ်သည်။ `if (age)` ဟု ရေးလျှင် `0` သည် falsy ဖြစ်သောကြောင့် `"(0)"` ပျောက်သွားမည်။
TypeScript က `age` ကို `number | undefined` အဖြစ် သတ်မှတ်ထားသဖြင့်
`age === undefined` စစ်ပြီးမှ သုံးခွင့်ပြုသည်။

## Exercise 2 — Type ပါသော area function

```ts
export function exercise_2(width: number, height: number): number {
  return Math.round(width * height * 100) / 100;
}
```

Parameter နှစ်ခုလုံးကို `number` ဟု ကြေငြာထားသဖြင့် `exercise_2("3", 4)` ဟု ခေါ်လျှင်
`tsc` က error ထုတ်မည် — run မလုပ်မီ သိရသည်။

## Exercise 3 — Typed array ကို ပေါင်းခြင်း

```ts
export function exercise_3(prices: number[]): number {
  const total = prices.reduce((sum, price) => sum + price, 0);
  return Math.round(total * 100) / 100;
}
```

`prices` သည် `number[]` ဖြစ်သဖြင့် `reduce` callback ထဲတွင် `sum` နှင့် `price`
နှစ်ခုစလုံးကို `number` အဖြစ် TypeScript က အလိုအလျောက် သိသည်။
`reduce` ၏ ဒုတိယ argument `0` သည် accumulator ၏ အစတန်ဖိုး ဖြစ်သည်။

## Exercise 4 — Object shape ကို လက်ခံခြင်း

```ts
export function exercise_4(user: { name: string; joined?: string }): string {
  return user.joined === undefined ? user.name : `${user.name} (${user.joined})`;
}
```

`joined?` သည် optional property ဖြစ်သည်။ TypeScript က `user.joined` ကို
`string | undefined` အဖြစ် သိသည်။ ထို့ကြောင့် template string ထဲ မထည့်မီ
`undefined` ဟုတ် မဟုတ် စစ်ရသည်။ `exercise_4({ name: "Bo" })` ကို ခေါ်ခြင်းသည်
မှန်ကန်သည် — `joined` optional ဖြစ်သည်။ `exercise_4({ joined: "x" })` ကိုမူ
"`name` မရှိ" ဟု compile error ဖြစ်မည်။

## Exercise 5 — `unknown` ကို ခွဲခြားခြင်း

```ts
export function exercise_5(value: unknown): string {
  if (value === null) return "null";
  if (Array.isArray(value)) return "array";
  return typeof value;
}
```

`unknown` သည် မည်သည့်တန်ဖိုးမဆို လက်ခံသည်၊ သို့သော် မစစ်မီ မသုံးရ။
`typeof null` သည် `"object"` ဖြစ်သောကြောင့် `null` ကို အရင် သီးသန့် စစ်ရသည်။
`Array.isArray` သည် `unknown` ကို လက်ခံသော built-in guard ဖြစ်သည်။

## Exercise 6 — Optional nesting ကို ဖတ်ခြင်း

```ts
export function exercise_6(input: { profile?: { name?: string } }): string {
  return input.profile?.name ?? "anonymous";
}
```

`input.profile?.name` သည် `profile` သို့မဟုတ် `name` မရှိလျှင် `undefined` ကို
ပြန်သည်။ `??` (nullish coalescing) က `null` နှင့် `undefined` ကိုသာ
`"anonymous"` ဖြင့် အစားထိုးသည်။ `||` ကို သုံးလျှင် `""` ကဲ့သို့သော စာသားလည်း
ပြောင်းသွားမည်။

## စမ်းသပ်ခြင်း

```bash
node modules/06_why_typescript/lab.ts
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
