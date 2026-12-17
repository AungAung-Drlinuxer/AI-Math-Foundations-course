# Module 13 — လေ့ကျင့်ခန်း

လေ့ကျင့်ခန်း တစ်ခုစီကို `modules/13_discriminated_unions/lab.ts` ထဲတွင် function တစ်ခုအဖြစ်
ရေးရမည်။ function အမည်နှင့် signature ကို သတ်မှတ်ထားသည့်အတိုင်း အတိအကျ သုံးရမည်။
အောက်ပါ type များကို `lab.ts` အပေါ်ပိုင်းတွင် ကြေငြာထားပြီး ဖြစ်သည်။

```ts
type AsyncState<T> =
  | { status: "loading" }
  | { status: "success"; data: T }
  | { status: "error"; message: string };

type CounterAction =
  | { type: "increment"; by: number }
  | { type: "decrement"; by: number }
  | { type: "reset" };

type Notification =
  | { channel: "email"; to: string; subject: string }
  | { channel: "sms"; to: string; text: string }
  | { channel: "push"; deviceId: string };

type Shape =
  | { kind: "circle"; radius: number }
  | { kind: "rect"; width: number; height: number }
  | { kind: "square"; side: number };

type Result<T> = { ok: true; data: T } | { ok: false; error: string };

type LegacyState = { status: string; data?: number };
```

## Exercise 1 — AsyncState ကို စာသားအဖြစ် ပြခြင်း

`exercise_1(state: AsyncState<number>): string` ဟူသည့် function ကို ရေးပါ။

- `status: "loading"` ဖြစ်လျှင် `"loading"` ကို ပြန်ရမည်။
- `status: "success"` ဖြစ်လျှင် `success: <data>` ကို ပြန်ရမည်။
- `status: "error"` ဖြစ်လျှင် `error: <message>` ကို ပြန်ရမည်။
- discriminant ကို `switch` ဖြင့် စစ်ပြီး branch တစ်ခုစီတွင် သက်ဆိုင်သော field ကိုသာ
  ဖတ်ရမည်။

လိုအပ်သည့် ရလဒ် — `exercise_1({ status: "loading" })` သည် `"loading"`,
`exercise_1({ status: "success", data: 42 })` သည် `"success: 42"`,
`exercise_1({ status: "error", message: "timeout" })` သည် `"error: timeout"` ဖြစ်ရမည်။

## Exercise 2 — CounterAction reducer

`exercise_2(count: number, action: CounterAction): number` ဟူသည့် function ကို ရေးပါ။

- `type: "increment"` ဖြစ်လျှင် `count + action.by` ကို ပြန်ရမည်။
- `type: "decrement"` ဖြစ်လျှင် `count - action.by` ကို ပြန်ရမည်။
- `type: "reset"` ဖြစ်လျှင် `0` ကို ပြန်ရမည်။
- switch ၏ default branch တွင် `assertNever` helper ကို ခေါ်ရမည်။

လိုအပ်သည့် ရလဒ် — `exercise_2(0, { type: "increment", by: 5 })` သည် `5`,
`exercise_2(5, { type: "decrement", by: 2 })` သည် `3`,
`exercise_2(9, { type: "reset" })` သည် `0` ဖြစ်ရမည်။

## Exercise 3 — Notification channel handler

`exercise_3(notification: Notification): string` ဟူသည့် function ကို ရေးပါ။

- `channel: "email"` ဖြစ်လျှင် `email -> <to>: <subject>` ကို ပြန်ရမည်။
- `channel: "sms"` ဖြစ်လျှင် `sms -> <to>: <text>` ကို ပြန်ရမည်။
- `channel: "push"` ဖြစ်လျှင် `push -> <deviceId>` ကို ပြန်ရမည်။
- switch ၏ default branch တွင် `assertNever` helper ကို ခေါ်ရမည်။

လိုအပ်သည့် ရလဒ် —
`exercise_3({ channel: "email", to: "ada@example.com", subject: "Lesson 8" })` သည်
`"email -> ada@example.com: Lesson 8"`,
`exercise_3({ channel: "sms", to: "+950000", text: "code 1234" })` သည်
`"sms -> +950000: code 1234"`,
`exercise_3({ channel: "push", deviceId: "d-7" })` သည် `"push -> d-7"` ဖြစ်ရမည်။

## Exercise 4 — Shape ၏ ဧရိယာကို exhaustive switch ဖြင့် တွက်ခြင်း

`exercise_4(shape: Shape): number` ဟူသည့် function ကို ရေးပါ။

- `kind: "circle"` ဖြစ်လျှင် `Math.PI * radius ** 2` ကို တွက်ရမည်။
- `kind: "rect"` ဖြစ်လျှင် `width * height` ကို တွက်ရမည်။
- `kind: "square"` ဖြစ်လျှင် `side ** 2` ကို တွက်ရမည်။
- ရလဒ်ကို ဒသမ နှစ်နေရာအထိ ဖြတ်ပြီး ပြန်ရမည် — `Math.round(area * 100) / 100`။
- default branch တွင် `assertNever(shape)` ကို ခေါ်ရမည်။

လိုအပ်သည့် ရလဒ် — `exercise_4({ kind: "circle", radius: 2 })` သည် `12.57`,
`exercise_4({ kind: "rect", width: 3, height: 4 })` သည် `12`,
`exercise_4({ kind: "square", side: 2.5 })` သည် `6.25`,
`exercise_4({ kind: "rect", width: 0.1, height: 0.2 })` သည် `0.02` ဖြစ်ရမည်။

## Exercise 5 — Result type ကို စာသားအဖြစ် ပြခြင်း

`exercise_5(result: Result<number>): string` ဟူသည့် function ကို ရေးပါ။

- `ok: true` ဖြစ်လျှင် `ok: <data>` ကို ပြန်ရမည်။
- `ok: false` ဖြစ်လျှင် `error: <error>` ကို ပြန်ရမည်။
- discriminant ဖြစ်သော `ok` ကို စစ်ပြီးမှ သက်ဆိုင်သော field ကို ဖတ်ရမည်။

လိုအပ်သည့် ရလဒ် — `exercise_5({ ok: true, data: 42 })` သည် `"ok: 42"`,
`exercise_5({ ok: false, error: "not found" })` သည် `"error: not found"` ဖြစ်ရမည်။

## Exercise 6 — Loose object ကို AsyncState သို့ ပြောင်းခြင်း

`exercise_6(legacy: LegacyState): AsyncState<number>` ဟူသည့် function ကို ရေးပါ။

- `status: "loading"` ဖြစ်လျှင် `{ status: "loading" }` ကို ပြန်ရမည်။
- `status: "success"` နှင့် `data !== undefined` ဖြစ်လျှင်
  `{ status: "success", data }` ကို ပြန်ရမည်။
- ကျန်အားလုံးအတွက် `{ status: "error", message: "invalid legacy status: <status>" }`
  ကို ပြန်ရမည်။
- ရလဒ်သည် variant တစ်ခုတည်းနှင့်သာ ကိုက်ညီရမည် — `data` နှင့် `message` ကို
  တစ်ခါတည်း မထည့်ရ။

လိုအပ်သည့် ရလဒ် — `exercise_6({ status: "loading" })` သည် `{ status: "loading" }`,
`exercise_6({ status: "success", data: 42 })` သည် `{ status: "success", data: 42 }`,
`exercise_6({ status: "success" })` သည်
`{ status: "error", message: "invalid legacy status: success" }`,
`exercise_6({ status: "paused", data: 1 })` သည်
`{ status: "error", message: "invalid legacy status: paused" }` ဖြစ်ရမည်။
