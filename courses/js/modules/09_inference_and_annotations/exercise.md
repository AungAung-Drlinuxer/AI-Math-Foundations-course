# Module 09 — လေ့ကျင့်ခန်း

လေ့ကျင့်ခန်း တစ်ခုစီကို `modules/09_inference_and_annotations/lab.ts` ထဲတွင်
function တစ်ခုအဖြစ် ရေးရမည်။ function အမည်ကို သတ်မှတ်ထားသည့်အတိုင်း အတိအကျ
သုံးရမည်။

လေ့ကျင့်ခန်း ၃ မှ ၅ ထိ သုံးသော constant များကို `lab.ts` ၏ module level တွင်
အောက်ပါအတိုင်း သတ်မှတ်ရမည်။

```ts
export const ROUTES = {
  home: "/",
  course: "/learn/typescript",
  lab: "/lab",
} as const;

export type RouteKey = keyof typeof ROUTES;

const MODES = {
  safe: { retries: 3, timeoutMs: 1500 },
  fast: { retries: 0, timeoutMs: 400 },
} satisfies Record<"safe" | "fast", { retries: number; timeoutMs: number }>;

export type Mode = keyof typeof MODES;

const LEVELS = ["debug", "info", "warn"] as const;

export type Level = (typeof LEVELS)[number];
```

## Exercise 1 — ဗလာ array ကို annotation ဖြင့် စတင်ခြင်း

`exercise_1(labels: readonly string[]): string[]` ဟူသည့် function ကို ရေးပါ။

- `const out: string[] = []` ဟု annotation ပါသော ဗလာ array ဖြင့် စတင်ရမည်။
- `labels` ၏ element တစ်ခုစီကို အစနှင့် အဆုံးရှိ ကွက်လပ်များ ဖြတ်ပြီး စာလုံးကြီး
  သို့ ပြောင်းကာ `out` ထဲ ထည့်ရမည်။
- `out` ကို ပြန်ရမည်။ `labels` ကို မပြင်ရ။

လိုအပ်သည့် ရလဒ် — `exercise_1(["a", " b "])` သည် `["A", "B"]`,
`exercise_1([])` သည် `[]`, `exercise_1(["  "])` သည် `[""]` ဖြစ်ရမည်။

## Exercise 2 — Contextual typing ကို မှီသော helper

`exercise_2(users: readonly { name: string; age: number }[]): string[]` ဟူသည့်
function ကို ရေးပါ။

- `users` ကို မပြင်ဘဲ copy တစ်ခု ဖန်တီးပြီး `age` ငယ်မှ ကြီးသို့ စီရမည်။
- စီပြီးနောက် `name` များကိုသာ array အဖြစ် ပြန်ရမည်။
- `sort` နှင့် `map` ၏ callback parameter များကို annotate မလုပ်ဘဲ contextual
  typing ကို မှီရမည်။
- `age` တူညီသော element များ၏ အစဉ်သည် ဝင်လာသော အစဉ်အတိုင်း ကျန်ရမည်။

လိုအပ်သည့် ရလဒ် — `[{ name: "Bo", age: 40 }, { name: "Ada", age: 30 }, { name: "Cy", age: 35 }]`
အတွက် `["Ada", "Cy", "Bo"]` ပြန်ရမည်။ `[]` အတွက် `[]` ပြန်ရမည်။

## Exercise 3 — `as const` object ၏ key ကို လက်ခံခြင်း

`exercise_3(key: RouteKey): string` ဟူသည့် function ကို ရေးပါ။

- `key` သည် `"home" | "course" | "lab"` ဖြစ်ရမည်။
- `ROUTES[key]` ကို ပြန်ရမည်။
- `ROUTES` ၏ key အစဉ်သည် `home`, `course`, `lab` ဖြစ်ရမည်။

လိုအပ်သည့် ရလဒ် — `exercise_3("home")` သည် `"/"`,
`exercise_3("course")` သည် `"/learn/typescript"`, `exercise_3("lab")` သည် `"/lab"`
ဖြစ်ရမည်။

## Exercise 4 — `satisfies` ဖြင့် စစ်ထားသော table ကို ဖတ်ခြင်း

`exercise_4(mode: Mode): string` ဟူသည့် function ကို ရေးပါ။

- `MODES[mode]` မှ `retries` နှင့် `timeoutMs` ကို ယူရမည်။
- ရလဒ်သည် `"<retries> retries, <timeoutMs> ms"` ဖြစ်ရမည်။
- `lab.ts` တွင် `const DEFAULT_MODE = { mode: "safe" } satisfies { mode: Mode };`
  ကို သတ်မှတ်ပြီး `DEFAULT_MODE.mode` ကို literal `"safe"` အဖြစ်
  သိမြင်ကြောင်း `main()` ထဲတွင် `const exact: "safe" = DEFAULT_MODE.mode;`
  ဖြင့် စမ်းရမည်။

လိုအပ်သည့် ရလဒ် — `exercise_4("safe")` သည် `"3 retries, 1500 ms"`,
`exercise_4("fast")` သည် `"0 retries, 400 ms"` ဖြစ်ရမည်။

## Exercise 5 — `as const` array ၏ member ကို လက်ခံခြင်း

`exercise_5(level: Level): number` ဟူသည့် function ကို ရေးပါ။

- `level` သည် `"debug" | "info" | "warn"` ဖြစ်ရမည်။
- `LEVELS` ထဲတွင် `level` ၏ index ကို ပြန်ရမည်။
- ရလဒ်သည် `"debug"` အတွက် `0`, `"info"` အတွက် `1`, `"warn"` အတွက် `2` ဖြစ်ရမည်။

လိုအပ်သည့် ရလဒ် — `exercise_5("debug")` သည် `0`, `exercise_5("info")` သည် `1`,
`exercise_5("warn")` သည် `2` ဖြစ်ရမည်။

## Exercise 6 — Callback parameter ကို contextual typing ပေးခြင်း

`exercise_6(values: readonly number[], combine: (acc: number, value: number) => number, initial: number): number`
ဟူသည့် function ကို ရေးပါ။

- `acc` ကို `initial` မှ စတင်ရမည်။
- `values` ၏ element တစ်ခုစီအတွက် `acc = combine(acc, value)` ဟု အစဉ်လိုက်
  တွက်ရမည်။
- နောက်ဆုံး `acc` ကို ပြန်ရမည်။ `values` ဗလာဖြစ်လျှင် `initial` ပြန်ရမည်။

လိုအပ်သည့် ရလဒ် — `exercise_6([1, 2, 3], (a, b) => a + b, 0)` သည် `6`,
`exercise_6([2, 3, 4], (a, b) => a * b, 1)` သည် `24`,
`exercise_6([], (a, b) => a + b, 9)` သည် `9` ဖြစ်ရမည်။
