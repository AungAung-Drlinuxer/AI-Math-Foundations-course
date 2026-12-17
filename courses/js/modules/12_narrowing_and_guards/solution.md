# Module 12 — အဖြေ

## Exercise 1 — `typeof` ဖြင့် primitive union ကို ခွဲခြားခြင်း

```ts
export function exercise_1(value: string | number): string {
  if (typeof value === "string") return `string(${value.length})`;
  return `number(${value.toFixed(1)})`;
}
```

`typeof value === "string"` စစ်ဆေးမှုသည် string branch ကို ခွဲထုတ်သည်။ ကျန်သော
branch တွင် `value` ၏ type သည် `number` သာဖြစ်သဖြင့် `toFixed(1)` ကို
ခေါ်နိုင်သည်။ `""` သည် string ဖြစ်သဖြင့် `string(0)` ရသည်။ `0` သည် number
ဖြစ်သဖြင့် `number(0.0)` ရသည်။

## Exercise 2 — Truthiness ဖြင့် ဗလာတန်ဖိုးကို ဖယ်ခြင်း

```ts
export function exercise_2(value: string | null | undefined): string {
  return value ? value : "(empty)";
}
```

`value ? ... : ...` စစ်ဆေးမှုသည် `null` နှင့် `undefined` ကို ဖယ်ပေးသည်။
ထို့အပြင် `""` သည်လည်း falsy ဖြစ်သဖြင့် `"(empty)"` ဖြစ်သွားသည် — ဤ
လေ့ကျင့်ခန်း၏ ရလဒ်တွင် ထို အပြုအမူကို မျှော်လင့်ထားသည်။ `0` သို့မဟုတ် `"0"`
ကဲ့သို့သော တန်ဖိုးများကို ထိန်းသိမ်းလိုလျှင် truthiness ကို မသုံးရပါ။

## Exercise 3 — `in` operator ဖြင့် object union ကို ခွဲခြားခြင်း

```ts
export function exercise_3(shape: { radius: number } | { side: number }): number {
  if ("radius" in shape) {
    return Math.round(Math.PI * shape.radius ** 2 * 100) / 100;
  }
  return shape.side ** 2;
}
```

`"radius" in shape` စစ်ဆေးမှုသည် true branch တွင် `shape` ကို `{ radius: number }`
အဖြစ် ကျဉ်းစေသည်။ ထို့ကြောင့် `shape.radius` ကို ဖတ်နိုင်သည်။ `else` branch
တွင် `{ side: number }` သာ ကျန်သဖြင့် `shape.side` ကို ဖတ်နိုင်သည်။
`Math.round(... * 100) / 100` က ဒသမ နှစ်နေရာအထိ ဖြတ်သည်။

## Exercise 4 — Custom type predicate ဖြင့် user ကို စစ်ခြင်း

```ts
type User = { name: string; email: string };

export function exercise_4(value: unknown): string {
  if (_exercise_4_isUser(value)) {
    return `${value.name} <${value.email}>`;
  }
  return "invalid user";
}

function _exercise_4_isUser(value: unknown): value is User {
  if (typeof value !== "object" || value === null) return false;
  const record = value as Record<string, unknown>;
  return typeof record.name === "string" && typeof record.email === "string";
}
```

`_exercise_4_isUser` ၏ return type သည် `value is User` ဖြစ်သဖြင့်
`exercise_4` ထဲတွင် true branch ၌ `value` ကို `User` အဖြစ် သုံးနိုင်သည်။
Predicate ထဲတွင် `typeof value !== "object" || value === null` ကို အရင် စစ်ရသည် —
`typeof null === "object"` ဖြစ်သောကြောင့် ဖြစ်သည်။ ထို့နောက် `record.name` နှင့်
`record.email` နှစ်ခုစလုံး string ဖြစ်ကြောင်း စစ်သည်။

## Exercise 5 — `instanceof` ဖြင့် custom Error ကို ခွဲခြားခြင်း

```ts
class ValidationError extends Error {
  readonly field: string;
  constructor(field: string, message: string) {
    super(message);
    this.name = "ValidationError";
    this.field = field;
  }
}

export function exercise_5(error: unknown): string {
  if (error instanceof ValidationError) {
    return `validation: ${error.field}: ${error.message}`;
  }
  if (error instanceof Error) {
    return `error: ${error.message}`;
  }
  return "unknown error";
}
```

`error: unknown` ဖြစ်သဖြင့် `instanceof ValidationError` စစ်ပြီးမှ `field` ကို
ဖတ်နိုင်သည်။ `ValidationError` သည် `Error` ကို extends လုပ်ထားသဖြင့်
`instanceof Error` စစ်ဆေးမှုကိုမူ ယင်းအရင်ဆုံး စစ်ရမည် — အစဉ်ပြောင်းလျှင်
ValidationError များအားလုံး `error: ...` branch ထဲ ရောက်သွားမည်။

## Exercise 6 — Assignment နှင့် control-flow narrowing

```ts
export function exercise_6(value: string | number | null): string {
  if (value === null) return "empty";
  let text: string | number = value;
  if (typeof text === "number") {
    text = text.toFixed(2);
  } else {
    text = text.trim();
  }
  return text === "" ? "empty" : text;
}
```

`value === null` ကို စစ်ပြီး early return လုပ်သဖြင့် ကျန်သော code တွင် `value`
သည် `string | number` ဖြစ်သည်။ `if` နှင့် `else` branch နှစ်ခုစလုံးတွင် `text` ကို
`string` သို့ ပြောင်းလိုက်သဖြင့် ထို block ပြီးနောက်တွင် `text` ၏ type သည်
`string` ဖြစ်သည်။ ထို့ကြောင့် `text === ""` ကို စစ်နိုင်သည်။

## စမ်းသပ်ခြင်း

```bash
node modules/12_narrowing_and_guards/lab.ts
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
