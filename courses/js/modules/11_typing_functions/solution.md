# Module 11 — အဖြေ

## Exercise 1 — Default parameter ပါသော greeting

```ts
export function exercise_1(name: string, role: string = "guest"): string {
  return `Hello, ${name} (${role})`;
}
```

`role` တွင် default တန်ဖိုး သတ်မှတ်ထားသဖြင့် argument မပါခြင်းနှင့် `undefined`
ပေးခြင်း နှစ်ခုစလုံးအတွက် `"guest"` ကို သုံးသည်။ Body ထဲတွင် `role` ၏ type သည်
`string` သာဖြစ်သဖြင့် အပိုစစ်ဆေးမှု မလိုပါ။ `null` ပေးလျှင် default မသက်ရောက်ပါ။

## Exercise 2 — Rest parameter ဖြင့် ပေါင်းခြင်း

```ts
export function exercise_2(base: number, ...extras: number[]): number {
  const total = extras.reduce((sum, value) => sum + value, base);
  return Math.round(total * 100) / 100;
}
```

`extras` သည် `number[]` ဖြစ်သဖြင့် `reduce` callback ထဲတွင် `sum` နှင့် `value`
နှစ်ခုစလုံးကို TypeScript က `number` အဖြစ် သိသည်။ အစတန်ဖိုးကို `base` ပေးထားသဖြင့်
argument တစ်ခုတည်းဖြင့် ခေါ်လျှင်လည်း `base` ကို ပြန်သည်။ ဒသမ ဂဏန်း ကိစ္စတွင်
floating point အမှားကို ရှင်းရန် `Math.round` ကို သုံးသည်။

## Exercise 3 — Optional discount parameter

```ts
export function exercise_3(price: number, discount?: number): number {
  if (discount === undefined) return price;
  return Math.round((price - discount) * 100) / 100;
}
```

`discount?: number` ၏ type သည် `number | undefined` ဖြစ်သည်။ ထို့ကြောင့် မသုံးမီ
စစ်ရသည်။ `if (discount)` ဟု စစ်လျှင် `0` သည် falsy ဖြစ်သောကြောင့် `discount`
ပါသော်လည်း မပါသကဲ့သို့ ဆက်ဆံခံရမည်။ `discount === undefined` စစ်ဆေးမှုသည်
`0` ကို မှန်ကန်စွာ ပါဝင်စေသည်။

## Exercise 4 — Callback parameter လက်ခံသော function

```ts
export function exercise_4(values: number[], format: (value: number) => string): string {
  return values.map((value) => format(value)).join(", ");
}
```

`format` ၏ type ကို function type expression `(value: number) => string` ဖြင့်
ရေးထားသည်။ Caller က ပေးသော arrow function ၏ parameter သည် contextual typing ဖြင့်
`number` ဖြစ်ကြောင်း သိသည်။ `values.map(...)` ၏ ရလဒ်သည် `string[]` ဖြစ်သဖြင့်
`join(", ")` ကို ခေါ်နိုင်သည်။

## Exercise 5 — Overload ရှိသော normalize helper

```ts
function _exercise_5_normalize(value: string): string;
function _exercise_5_normalize(value: number): number;
function _exercise_5_normalize(value: string | number): string | number {
  return typeof value === "string" ? value.trim().toUpperCase() : Math.round(value * 100) / 100;
}

export function exercise_5(value: string | number): string | number {
  if (typeof value === "string") {
    return _exercise_5_normalize(value);
  }
  return _exercise_5_normalize(value);
}
```

`_exercise_5_normalize` ၏ overload signature နှစ်ခုသည် caller က မြင်ရသော စာချုပ်
ဖြစ်သည်။ `string` ပေးလျှင် `string` ပြန်ပြီး `number` ပေးလျှင် `number` ပြန်သည်။
`exercise_5` တွင် `typeof` ဖြင့် ခွဲထားသဖြင့် branch တစ်ခုစီ၌ `value` ၏ type သည်
`string` သို့မဟုတ် `number` တစ်ခုတည်း ဖြစ်ပြီး ကိုက်ညီသော overload ကို
ခေါ်နိုင်သည်။ Overload signature နှစ်ခုစလုံးနှင့် မကိုက်ညီသော argument ကို
ပေးလျှင် TS2769 error ဖြစ်ပေါ်သည်။

## Exercise 6 — `void` callback ပါသော higher-order function

```ts
export function exercise_6(messages: string[], visit: (line: string) => void): number {
  let count = 0;
  for (const message of messages) {
    const trimmed = message.trim();
    if (trimmed === "") continue;
    count += 1;
    visit(`${count}. ${trimmed}`);
  }
  return count;
}
```

`visit` ၏ return type သည် `void` ဖြစ်သဖြင့် caller က `seen.push(line)` ကဲ့သို့
တန်ဖိုးပြန်သော expression ကို ပေးနိုင်သည်။ Function သည် `visit` ၏ return value ကို
မသုံးပါ။ `count` ကို `visit` မခေါ်မီ တိုးသဖြင့် ပထမ စာသားသည် `"1. first"`
ဖြစ်သည်။ `continue` ကြောင့် ဗလာစာသားများသည် အရေအတွက်ထဲ မပါဝင်ပါ။

## စမ်းသပ်ခြင်း

```bash
node modules/11_typing_functions/lab.ts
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
