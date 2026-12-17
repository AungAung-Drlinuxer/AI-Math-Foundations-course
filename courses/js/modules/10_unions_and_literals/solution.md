# Module 10 — အဖြေ

## Exercise 1 — Primitive union ကို format လုပ်ခြင်း

```ts
export function exercise_1(value: string | number): string {
  if (typeof value === "string") {
    return `text:${value.trim()}`;
  }
  return `number:${value.toFixed(2)}`;
}
```

`string | number` union ပေါ်တွင် `trim()` နှင့် `toFixed()` ကို တိုက်ရိုက်
မခေါ်နိုင်ပါ။ `typeof` စစ်ဆေးမှုဖြင့် string branch ကို ခွဲထုတ်ပြီးမှ `trim()` ကို
ခေါ်သည်။ ကျန်သော branch တွင် TypeScript က `value` ကို `number` အဖြစ်
သိသဖြင့် `toFixed(2)` ကို ခေါ်နိုင်သည်။

## Exercise 2 — Literal union ကို switch ဖြင့် ခွဲခြားခြင်း

```ts
export function exercise_2(status: Status): string {
  switch (status) {
    case "pending":
      return "queued";
    case "success":
      return "completed";
    case "error":
      return "failed";
  }
}
```

`Status` သည် `"pending" | "success" | "error"` literal union ဖြစ်သည်။ Member
အားလုံးကို case တစ်ခုစီက ဖုံးလွှမ်းသဖြင့် `default` branch မလိုပါ။ Union ထဲ မပါသော
စာသားဖြင့် ခေါ်လျှင် `tsc` က TS2345 error ထုတ်မည်။

## Exercise 3 — Result union ပြန်သော function

```ts
export function exercise_3(rows: string[] | null): LoadResult {
  if (rows === null) {
    return { ok: false, error: "no rows" };
  }
  return { ok: true, data: rows };
}
```

Return type ကို `{ ok: true; data: string[] } | { ok: false; error: string }`
အဖြစ် သတ်မှတ်ထားသည်။ `ok` သည် boolean literal type ဖြစ်သဖြင့် မည်သည့် branch
ဖြစ်ကြောင်း နောက်ပိုင်းတွင် ခွဲခြားနိုင်သည်။ Array ဗလာကို `null` နှင့်
မတူပါ — `[]` သည် success ဖြစ်သည်။

## Exercise 4 — Result union ကို ဖတ်ခြင်း

```ts
export function exercise_4(result: LoadResult): string {
  if (result.ok) {
    return `ok: ${result.data.length} row(s)`;
  }
  return `error: ${result.error}`;
}
```

`if (result.ok)` စစ်ဆေးမှုသည် discriminant ဖြစ်သော `ok` field ကို သုံးသည်။
True branch တွင် `{ ok: true; data: string[] }` သာ ကျန်သဖြင့် `data` ကို
ဖတ်နိုင်သည်။ Else branch တွင် `{ ok: false; error: string }` သာ ကျန်သဖြင့်
`error` ကိုသာ ဖတ်နိုင်သည်။

## Exercise 5 — `never` ဖြင့် exhaustiveness စစ်ခြင်း

```ts
export function exercise_5(level: "debug" | "info" | "warn"): number {
  switch (level) {
    case "debug":
      return 10;
    case "info":
      return 20;
    case "warn":
      return 30;
    default:
      return _exercise_5_assertNever(level);
  }
}

function _exercise_5_assertNever(value: never): never {
  throw new Error(`Unexpected level: ${JSON.stringify(value)}`);
}
```

Case များက member အားလုံးကို ကိုင်တွယ်ပြီးနောက် `default` တွင် `level` ၏ type သည်
`never` ဖြစ်နေသည်။ `_exercise_5_assertNever` သည် `never` ကိုသာ လက်ခံသဖြင့်
union ထဲသို့ member အသစ် ထည့်ပြီး case မထည့်သေးလျှင် TS2345 compile error
ဖြစ်ပေါ်မည်။ Helper အမည်ကို `_exercise_5_` ဖြင့် စတင်ထားသဖြင့် လေ့ကျင့်ခန်း
အရေအတွက် မရောက်ယှက်ပါ။

## Exercise 6 — Union array ကို ရေတွက်ခြင်း

```ts
export function exercise_6(values: Array<string | number>): string {
  let strings = 0;
  let numbers = 0;
  for (const value of values) {
    if (typeof value === "string") {
      strings += 1;
    } else {
      numbers += 1;
    }
  }
  return `strings=${strings} numbers=${numbers}`;
}
```

`for...of` loop ထဲတွင် ဒြပ်စင် တစ်ခုစီ၏ type သည် `string | number` ဖြစ်သည်။
`typeof value === "string"` စစ်ဆေးမှုသည် string ကို ခွဲထုတ်ပြီး `else` branch
တွင် `number` သာ ကျန်စေသည်။ Array ဗလာအတွက် ရလဒ်သည် `strings=0 numbers=0`
ဖြစ်သည်။

## စမ်းသပ်ခြင်း

```bash
node modules/10_unions_and_literals/lab.ts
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
