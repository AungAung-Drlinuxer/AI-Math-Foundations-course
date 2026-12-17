# Module 12 — လေ့ကျင့်ခန်း

လေ့ကျင့်ခန်း တစ်ခုစီကို `modules/12_narrowing_and_guards/lab.ts` ထဲတွင် function တစ်ခုအဖြစ်
ရေးရမည်။ function အမည်နှင့် signature ကို သတ်မှတ်ထားသည့်အတိုင်း အတိအကျ
သုံးရမည်။ Helper function လိုအပ်လျှင် `_exercise_N_<name>` ဟု အမည်ပေးရမည်။

## Exercise 1 — `typeof` ဖြင့် primitive union ကို ခွဲခြားခြင်း

`exercise_1(value: string | number): string` ဟူသည့် function ကို ရေးပါ။

- `string` ဖြစ်လျှင် `string(<value.length>)` ကို ပြန်ရမည်။
- `number` ဖြစ်လျှင် ဒသမ တစ်နေရာအထိ `number(<value.toFixed(1)>)` ကို
  ပြန်ရမည်။

လိုအပ်သည့် ရလဒ် — `exercise_1("hello")` သည် `"string(5)"`,
`exercise_1(3.14159)` သည် `"number(3.1)"`, `exercise_1("")` သည် `"string(0)"`,
`exercise_1(0)` သည် `"number(0.0)"` ဖြစ်ရမည်။

## Exercise 2 — Truthiness ဖြင့် ဗလာတန်ဖိုးကို ဖယ်ခြင်း

`exercise_2(value: string | null | undefined): string` ဟူသည့် function ကို
ရေးပါ။

- Truthiness စစ်ဆေးမှုကို သုံးရမည်။
- `value` ရှိလျှင် `value` ကို ပြန်ရမည်။
- `value` မရှိလျှင် `"(empty)"` ကို ပြန်ရမည်။

လိုအပ်သည့် ရလဒ် — `exercise_2("Ada")` သည် `"Ada"`, `exercise_2("")` သည်
`"(empty)"`, `exercise_2(null)` သည် `"(empty)"`, `exercise_2(undefined)` သည်
`"(empty)"` ဖြစ်ရမည်။

## Exercise 3 — `in` operator ဖြင့် object union ကို ခွဲခြားခြင်း

`exercise_3(shape: { radius: number } | { side: number }): number` ဟူသည့်
function ကို ရေးပါ။

- `radius` ပါလျှင် စက်ဝိုင်း၏ ဧရိယာ `π × radius²` ကို ဒသမ နှစ်နေရာအထိ
  ဖြတ်ပြီး ပြန်ရမည်။
- `radius` မပါလျှင် `side × side` ကို ပြန်ရမည်။
- `"radius" in shape` စစ်ဆေးမှုဖြင့် ခွဲခြားရမည်။

လိုအပ်သည့် ရလဒ် — `exercise_3({ radius: 2 })` သည် `12.57`,
`exercise_3({ side: 3 })` သည် `9`, `exercise_3({ radius: 1 })` သည် `3.14`,
`exercise_3({ side: 0.5 })` သည် `0.25` ဖြစ်ရမည်။

## Exercise 4 — Custom type predicate ဖြင့် user ကို စစ်ခြင်း

`lab.ts` ထဲတွင် `type User = { name: string; email: string };` ကို
ကြေငြာပြီး `_exercise_4_isUser(value: unknown): value is User` ဟူသည့်
type predicate ကို ရေးပါ။

`exercise_4(value: unknown): string` ဟူသည့် function သည် —

- `_exercise_4_isUser(value)` မှန် ဖြစ်လျှင် `Name <email>` ပုံစံဖြင့်
  `"Ada <ada@example.com>"` ကို ပြန်ရမည်။
- မမှန်လျှင် `"invalid user"` ကို ပြန်ရမည်။

လိုအပ်သည့် ရလဒ် — `exercise_4({ name: "Ada", email: "ada@example.com" })` သည်
`"Ada <ada@example.com>"`, `exercise_4({ name: "Ada" })` သည် `"invalid user"`,
`exercise_4(null)` သည် `"invalid user"`, `exercise_4("Ada")` သည်
`"invalid user"` ဖြစ်ရမည်။

## Exercise 5 — `instanceof` ဖြင့် custom Error ကို ခွဲခြားခြင်း

`lab.ts` ထဲတွင် အောက်ပါ class ကို ကြေငြာရမည်။

```ts
class ValidationError extends Error {
  readonly field: string;
  constructor(field: string, message: string);
}
```

`exercise_5(error: unknown): string` ဟူသည့် function သည် —

- `error` သည် `ValidationError` ဖြစ်လျှင် `validation: <field>: <message>` ကို
  ပြန်ရမည်။
- `error` သည် `Error` ဖြစ်လျှင် `error: <message>` ကို ပြန်ရမည်။
- အခြားအားလုံးအတွက် `"unknown error"` ကို ပြန်ရမည်။

လိုအပ်သည့် ရလဒ် — `exercise_5(new ValidationError("email", "invalid email"))` သည်
`"validation: email: invalid email"`, `exercise_5(new Error("timeout"))` သည်
`"error: timeout"`, `exercise_5("boom")` သည် `"unknown error"`,
`exercise_5(null)` သည် `"unknown error"` ဖြစ်ရမည်။

## Exercise 6 — Assignment နှင့် control-flow narrowing

`exercise_6(value: string | number | null): string` ဟူသည့် function ကို
ရေးပါ။

- `value` သည် `null` ဖြစ်လျှင် `"empty"` ကို ပြန်ရမည်။
- `number` ဖြစ်လျှင် ဒသမ နှစ်နေရာအထိ `toFixed(2)` လုပ်ရမည်။
- `string` ဖြစ်လျှင် အစနှင့် အဆုံး နေရာလွတ်များ ဖယ်ရမည်။
- ရလဒ် စာသားသည် ဗလာ ဖြစ်နေလျှင် `"empty"` ကို ပြန်ရမည်။

လိုအပ်သည့် ရလဒ် — `exercise_6(null)` သည် `"empty"`, `exercise_6(3.5)` သည်
`"3.50"`, `exercise_6("  Ada ")` သည် `"Ada"`, `exercise_6("  ")` သည်
`"empty"` ဖြစ်ရမည်။
