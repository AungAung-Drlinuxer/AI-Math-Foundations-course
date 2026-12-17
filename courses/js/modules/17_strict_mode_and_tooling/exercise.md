# Module 17 — လေ့ကျင့်ခန်း

လေ့ကျင့်ခန်း တစ်ခုစီကို `modules/17_strict_mode_and_tooling/lab.ts` ထဲတွင် function
တစ်ခုအဖြစ် ရေးရမည်။ function အမည်နှင့် signature ကို သတ်မှတ်ထားသည့်အတိုင်း
အတိအကျ သုံးရမည်။ ဤ module ၏ file သည် `strict: true` အောက်တွင် error မရှိဘဲ
compile ဖြစ်ရမည် — မစစ်မီ မဖတ်ရသော စည်းမျဉ်းကို လိုက်နာရမည်။

```ts
export type StrictFlagName =
  | "alwaysStrict"
  | "strictNullChecks"
  | "strictBindCallApply"
  | "strictBuiltinIteratorReturn"
  | "strictFunctionTypes"
  | "strictPropertyInitialization"
  | "noImplicitAny"
  | "noImplicitThis"
  | "useUnknownInCatchVariables";

export type StrictConfig = {
  strict?: boolean;
  alwaysStrict?: boolean;
  strictNullChecks?: boolean;
  strictBindCallApply?: boolean;
  strictBuiltinIteratorReturn?: boolean;
  strictFunctionTypes?: boolean;
  strictPropertyInitialization?: boolean;
  noImplicitAny?: boolean;
  noImplicitThis?: boolean;
  useUnknownInCatchVariables?: boolean;
};
```

## Exercise 1 — Nullable string ကို စစ်ပြီး သန့်ရှင်းသော အမည် ထုတ်ခြင်း

`exercise_1(name: string | null | undefined): string` ဟူသည့် function ကို ရေးပါ။

- `name` သည် `null` သို့မဟုတ် `undefined` ဖြစ်လျှင် `"anonymous"` ပြန်ရမည်။
- မဟုတ်လျှင် အစနှင့် အဆုံးရှိ နေရာလွတ်များကို ဖယ်ရှားပြီး ပြန်ရမည်။
- ဖယ်ရှားပြီးနောက် ဗလာစာသား ဖြစ်လျှင်လည်း `"anonymous"` ပြန်ရမည်။
- စာလုံး အကြီးအသေး ကို မပြောင်းရ။

လိုအပ်သည့် ရလဒ် — `exercise_1(null)` နှင့် `exercise_1(undefined)` သည်
`"anonymous"`, `exercise_1("  Ada  ")` သည် `"Ada"`, `exercise_1("")` နှင့်
`exercise_1("   ")` သည် `"anonymous"`, `exercise_1("Bo")` သည် `"Bo"` ဖြစ်ရမည်။

## Exercise 2 — Optional နှင့် nullable property ကို ရွေးချယ်ခြင်း

`exercise_2(user: { name: string; nickname?: string | null; email?: string }): string`
ဟူသည့် function ကို ရေးပါ။

- `nickname` ရှိပြီး trim လုပ်ပြီးနောက် ဗလာမဟုတ်လျှင် ၎င်းကို ပြန်ရမည်။
- မဟုတ်လျှင် `email` ရှိပြီး trim လုပ်ပြီးနောက် ဗလာမဟုတ်လျှင် ၎င်းကို ပြန်ရမည်။
- နှစ်ခုလုံး မရှိလျှင် သို့မဟုတ် ဗလာဖြစ်လျှင် `user.name` ကို ပြန်ရမည်။
- ပြန်သော တန်ဖိုးသည် trim လုပ်ပြီး ဖြစ်ရမည်။

လိုအပ်သည့် ရလဒ် — `exercise_2({ name: "Ada" })` သည် `"Ada"`,
`exercise_2({ name: "Ada", nickname: "  Addy " })` သည် `"Addy"`,
`exercise_2({ name: "Ada", nickname: null, email: "ada@example.com" })` သည်
`"ada@example.com"`, `exercise_2({ name: "Ada", nickname: null })` သည် `"Ada"`,
`exercise_2({ name: "Ada", email: "   " })` သည် `"Ada"` ဖြစ်ရမည်။

## Exercise 3 — Type-safe dictionary lookup

`exercise_3(table: Record<string, { title: string; views: number }>, key: string):
{ title: string; views: number } | null` ဟူသည့် function ကို ရေးပါ။

- `key` သည် `table` ၏ ကိုယ်ပိုင် property မဟုတ်လျှင် `null` ပြန်ရမည်။
- ကိုယ်ပိုင် property ဖြစ်လျှင် ၎င်း၏ တန်ဖိုးကို ပြန်ရမည်။
- prototype မှ လာသော property (`toString` ကဲ့သို့) ကို ကိုယ်ပိုင် property အဖြစ်
  မမှတ်ရ — `Object.hasOwn` ကို သုံးရမည်။

လိုအပ်သည့် ရလဒ် — `table = { home: { title: "Home", views: 5 } }` အတွက်
`exercise_3(table, "home")` သည် `{ title: "Home", views: 5 }`,
`exercise_3(table, "missing")` သည် `null`, `exercise_3(table, "toString")` သည်
`null`, `exercise_3(table, "")` သည် `null` ဖြစ်ရမည်။

## Exercise 4 — Union ကို narrow လုပ်ပြီး number ထုတ်ခြင်း

`exercise_4(value: string | number | null, fallback: number): number` ဟူသည့်
function ကို ရေးပါ။

- `value` သည် `null` ဖြစ်လျှင် `fallback` ပြန်ရမည်။
- `number` ဖြစ်လျှင် `Number.isFinite` မှန်လျှင် ၎င်းကို၊ မမှန်လျှင် (`NaN`,
  `Infinity`) `fallback` ကို ပြန်ရမည်။
- `string` ဖြစ်လျှင် trim လုပ်ပြီး ဗလာဖြစ်လျှင် `fallback` ပြန်ရမည်။
- မဟုတ်လျှင် `Number(...)` ဖြင့် ပြောင်းပြီး finite ဖြစ်လျှင် ၎င်းကို၊ မဟုတ်လျှင်
  `fallback` ကို ပြန်ရမည်။

လိုအပ်သည့် ရလဒ် — `exercise_4(null, 10)` သည် `10`, `exercise_4(42, 10)` သည် `42`,
`exercise_4("42", 10)` သည် `42`, `exercise_4(" 3.5 ", 10)` သည် `3.5`,
`exercise_4("abc", 10)` သည် `10`, `exercise_4("", 10)` သည် `10`,
`exercise_4(Number.NaN, 10)` သည် `10`, `exercise_4(Number.POSITIVE_INFINITY, 10)`
သည် `10` ဖြစ်ရမည်။

## Exercise 5 — `strict` bundle ကို တွက်ချက်ခြင်း

`exercise_5(config: StrictConfig): string[]` ဟူသည့် function ကို ရေးပါ။

- flag တစ်ခုစီ၏ ထိရောက်သော တန်ဖိုးမှာ config တွင် ထို flag ကို သတ်မှတ်ထားလျှင်
  ၎င်း၏ တန်ဖိုး ဖြစ်သည်။ မသတ်မှတ်ထားလျှင် `strict` ၏ တန်ဖိုး ဖြစ်သည်။
- `strict` ကိုလည်း မသတ်မှတ်ထားလျှင် TS 7.0.2 ၏ default ဖြစ်သော `true` ကို
  သုံးရမည်။
- ထိရောက်သော တန်ဖိုး `true` ဖြစ်သော flag များကို အောက်ပါ အစဉ်အတိုင်း ပြန်ရမည် —
  `alwaysStrict`, `strictNullChecks`, `strictBindCallApply`,
  `strictBuiltinIteratorReturn`, `strictFunctionTypes`,
  `strictPropertyInitialization`, `noImplicitAny`, `noImplicitThis`,
  `useUnknownInCatchVariables`။

လိုအပ်သည့် ရလဒ် — `exercise_5({})` သည် flag ကိုးခုလုံး (အထက်ပါ အစဉ်အတိုင်း),
`exercise_5({ strict: false })` သည် `[]`,
`exercise_5({ strict: true, strictNullChecks: false })` သည် flag ရှစ်ခု
(`strictNullChecks` မပါ),
`exercise_5({ strict: false, noImplicitAny: true })` သည် `["noImplicitAny"]`,
`exercise_5({ strict: true, alwaysStrict: false, useUnknownInCatchVariables: false })`
သည် flag ခုနစ်ခု ဖြစ်ရမည်။

## Exercise 6 — `unknown` error ကို ဖော်ပြခြင်း နှင့် `@ts-expect-error`

`exercise_6(error: unknown): string` ဟူသည့် function ကို ရေးပါ။

- `error instanceof Error` ဖြစ်လျှင် `Error: <message>` ပြန်ရမည်။
- `typeof error === "string"` ဖြစ်လျှင် `Thrown: <error>` ပြန်ရမည်။
- `number` သို့မဟုတ် `boolean` ဖြစ်လျှင် `Thrown: <String(error)>` ပြန်ရမည်။
- ကျန်အားလုံးအတွက် `"Thrown: unknown value"` ပြန်ရမည်။
- function ထဲတွင် **မခေါ်သော** arrow function တစ်ခု ပါရမည်။ ၎င်းသည် `unknown`
  parameter ပေါ်မှ `.message` ကို မစစ်မီ ဖတ်ထားသည်။ ထို လိုင်းကို
  `// @ts-expect-error` comment ဖြင့် ဖိနှိပ်ထားရမည်။ `tsc --noEmit` က ထို
  ဖိနှိပ်ချက် တကယ် အသုံးဝင်ကြောင်း (TS2578 မထွက်ကြောင်း) အတည်ပြုလိမ့်မည်။

လိုအပ်သည့် ရလဒ် — `exercise_6(new Error("boom"))` သည် `"Error: boom"`,
`exercise_6("boom")` သည် `"Thrown: boom"`, `exercise_6(404)` သည် `"Thrown: 404"`,
`exercise_6(true)` သည် `"Thrown: true"`, `exercise_6({ code: 1 })` သည်
`"Thrown: unknown value"`, `exercise_6(null)` သည် `"Thrown: unknown value"`
ဖြစ်ရမည်။
