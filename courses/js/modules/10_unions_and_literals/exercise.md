# Module 10 — လေ့ကျင့်ခန်း

လေ့ကျင့်ခန်း တစ်ခုစီကို `modules/10_unions_and_literals/lab.ts` ထဲတွင် function တစ်ခုအဖြစ်
ရေးရမည်။ function အမည်နှင့် signature ကို သတ်မှတ်ထားသည့်အတိုင်း အတိအကျ
သုံးရမည်။ Helper function လိုအပ်လျှင် `_exercise_N_<name>` ဟု အမည်ပေးရမည်။

## Exercise 1 — Primitive union ကို format လုပ်ခြင်း

`exercise_1(value: string | number): string` ဟူသည့် function ကို ရေးပါ။

- `typeof value === "string"` စစ်ဆေးမှုဖြင့် ခွဲခြားရမည်။
- `string` ဖြစ်လျှင် အစနှင့် အဆုံး နေရာလွတ်များ ဖယ်ပြီး `text:<trimmed>` ကို
  ပြန်ရမည်။
- `number` ဖြစ်လျှင် ဒသမ နှစ်နေရာအထိ `number:<value.toFixed(2)>` ကို ပြန်ရမည်။

လိုအပ်သည့် ရလဒ် — `exercise_1("  hello ")` သည် `"text:hello"`, `exercise_1(7)` သည်
`"number:7.00"`, `exercise_1(-1.5)` သည် `"number:-1.50"` ဖြစ်ရမည်။

## Exercise 2 — Literal union ကို switch ဖြင့် ခွဲခြားခြင်း

`exercise_2(status: "pending" | "success" | "error"): string` ဟူသည့် function ကို
ရေးပါ။

- `"pending"` အတွက် `"queued"` ကို ပြန်ရမည်။
- `"success"` အတွက် `"completed"` ကို ပြန်ရမည်။
- `"error"` အတွက် `"failed"` ကို ပြန်ရမည်။
- `switch` ကို သုံးပြီး union member အားလုံးကို `case` တစ်ခုစီဖြင့်
  ဖုံးလွှမ်းရမည်။

လိုအပ်သည့် ရလဒ် — `exercise_2("pending")` သည် `"queued"`, `exercise_2("success")` သည်
`"completed"`, `exercise_2("error")` သည် `"failed"` ဖြစ်ရမည်။

## Exercise 3 — Result union ပြန်သော function

`exercise_3(rows: string[] | null): { ok: true; data: string[] } | { ok: false; error: string }`
ဟူသည့် function ကို ရေးပါ။

- `rows` သည် `null` ဖြစ်လျှင် `{ ok: false, error: "no rows" }` ကို ပြန်ရမည်။
- `rows` သည် array ဖြစ်လျှင် (array ဗလာ ဖြစ်လျှင်လည်း) `{ ok: true, data: rows }` ကို
  ပြန်ရမည်။

လိုအပ်သည့် ရလဒ် — `exercise_3(["ada"])` သည် `{ ok: true, data: ["ada"] }`,
`exercise_3(null)` သည် `{ ok: false, error: "no rows" }`, `exercise_3([])` သည်
`{ ok: true, data: [] }` ဖြစ်ရမည်။

## Exercise 4 — Result union ကို ဖတ်ခြင်း

`exercise_4(result: { ok: true; data: string[] } | { ok: false; error: string }): string`
ဟူသည့် function ကို ရေးပါ။

- `result.ok` ကို စစ်ဆေးပြီးမှ `data` သို့မဟုတ် `error` ကို ဖတ်ရမည်။
- `ok` ဖြစ်လျှင် `ok: <data.length> row(s)` ကို ပြန်ရမည်။
- `ok` မဟုတ်လျှင် `error: <error>` ကို ပြန်ရမည်။

လိုအပ်သည့် ရလဒ် — `exercise_4({ ok: true, data: ["a", "b"] })` သည် `"ok: 2 row(s)"`,
`exercise_4({ ok: false, error: "x" })` သည် `"error: x"` ဖြစ်ရမည်။

## Exercise 5 — `never` ဖြင့် exhaustiveness စစ်ခြင်း

`exercise_5(level: "debug" | "info" | "warn"): number` ဟူသည့် function ကို ရေးပါ။

- `"debug"` အတွက် `10`, `"info"` အတွက် `20`, `"warn"` အတွက် `30` ကို ပြန်ရမည်။
- `switch` တွင် `default` branch ထည့်ပြီး `_exercise_5_assertNever` helper ကို
  ခေါ်ရမည်။
- Helper သည် `value: never` ကို လက်ခံပြီး `never` ပြန်ရမည်; ခေါ်ခံရလျှင် `Error`
  ကို `throw` လုပ်ရမည်။

လိုအပ်သည့် ရလဒ် — `exercise_5("debug")` သည် `10`, `exercise_5("info")` သည် `20`,
`exercise_5("warn")` သည် `30` ဖြစ်ရမည်။

## Exercise 6 — Union array ကို ရေတွက်ခြင်း

`exercise_6(values: Array<string | number>): string` ဟူသည့် function ကို ရေးပါ။

- Array ထဲရှိ `string` နှင့် `number` ဒြပ်စင် အရေအတွက်ကို ရေတွက်ရမည်။
- ရလဒ်ကို `strings=<n> numbers=<n>` ပုံစံဖြင့် ပြန်ရမည်။

လိုအပ်သည့် ရလဒ် — `exercise_6(["a", 1, "b", 2, 3])` သည် `"strings=2 numbers=3"`,
`exercise_6([])` သည် `"strings=0 numbers=0"`, `exercise_6(["x"])` သည်
`"strings=1 numbers=0"` ဖြစ်ရမည်။
