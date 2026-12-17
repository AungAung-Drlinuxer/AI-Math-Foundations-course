# Module 09 — အဖြေ

## Exercise 1 — ဗလာ array ကို annotation ဖြင့် စတင်ခြင်း

```ts
export function exercise_1(labels: readonly string[]): string[] {
  const out: string[] = [];
  for (const label of labels) out.push(label.trim().toUpperCase());
  return out;
}
```

`const out: string[] = []` တွင် `string[]` ကို ရေးထားသဖြင့် `push` လုပ်သော
တန်ဖိုးကို `string` နှင့် စစ်သည်။ Annotation မပါလျှင် `[]` သည် evolving
`any[]` ဖြစ်ပြီး type ကို နောက်မှ ဆုံးဖြတ်ရန် ကြိုးစားသည် — ထို အခြေအနေကို
ရှောင်ရန် annotation လိုသည်။ `labels` ကို `readonly string[]` ဟု လက်ခံသဖြင့်
ဝင်လာသော array ကို မပြင်ကြောင်း type က အာမခံသည်။ `trim()` နှင့်
`toUpperCase()` သည် စာသား အသစ် ပြန်သဖြင့် `out` ထဲ ထည့်သော တန်ဖိုးများသည်
ကိုယ်ပိုင် စာသားများ ဖြစ်သည်။

## Exercise 2 — Contextual typing ကို မှီသော helper

```ts
export function exercise_2(users: readonly { name: string; age: number }[]): string[] {
  return [...users].sort((a, b) => a.age - b.age).map((user) => user.name);
}
```

`[...users]` သည် copy အသစ် ဖန်တီးသဖြင့် `sort` သည် ဝင်လာသော array ကို
မပြင်ပါ။ `sort` ၏ callback `(a, b) => a.age - b.age` တွင် `a` နှင့် `b` ကို
annotate မလုပ်ထားသော်လည်း array element ၏ type မှ contextual typing ဖြင့်
`{ name: string; age: number }` ဖြစ်ကြောင်း compiler က သိသည်။ ထို့ကြောင့်
`a.age` ကို ဖတ်နိုင်ပြီး `a.nmae` ဟု မှားရေးလျှင် error ထွက်သည်။

ECMAScript 2019 မှ စ၍ `Array.prototype.sort` သည် stable ဖြစ်သည်။ ထို့ကြောင့်
`age` တူညီသော element များ၏ အစဉ်သည် ဝင်လာသော အစဉ်အတိုင်း ကျန်သည်။
`.map((user) => user.name)` သည်လည်း contextual typing ကို မှီပြီး
`string[]` ပြန်သည်။ Return type ကို `string[]` ဟု explicit ရေးထားသဖြင့်
implementation ပြောင်းလျှင် contract မပြောင်းပါ။

## Exercise 3 — `as const` object ၏ key ကို လက်ခံခြင်း

```ts
export const ROUTES = {
  home: "/",
  course: "/learn/typescript",
  lab: "/lab",
} as const;

export type RouteKey = keyof typeof ROUTES;

export function exercise_3(key: RouteKey): string {
  return ROUTES[key];
}
```

`as const` မပါလျှင် `ROUTES` ၏ property များသည် `string` ဖြစ်ပြီး
`keyof typeof ROUTES` သည် `string` ဖြစ်သွားမည်။ `as const` ပါလျှင် property
များသည် readonly literal ဖြစ်သဖြင့် `keyof typeof ROUTES` သည်
`"home" | "course" | "lab"` ဖြစ်သည်။ ထို့ကြောင့် `exercise_3("about")` ဟု
ခေါ်လျှင် compile error ဖြစ်သည် — run မလုပ်မီ ဖမ်းသည်။ `ROUTES[key]` ၏
type သည် `"/" | "/learn/typescript" | "/lab"` ဖြစ်ပြီး `string` သို့
assign လုပ်နိုင်သည်။

## Exercise 4 — `satisfies` ဖြင့် စစ်ထားသော table ကို ဖတ်ခြင်း

```ts
const MODES = {
  safe: { retries: 3, timeoutMs: 1500 },
  fast: { retries: 0, timeoutMs: 400 },
} satisfies Record<"safe" | "fast", { retries: number; timeoutMs: number }>;

export type Mode = keyof typeof MODES;

const DEFAULT_MODE = { mode: "safe" } satisfies { mode: Mode };

export function exercise_4(mode: Mode): string {
  const config = MODES[mode];
  return `${config.retries} retries, ${config.timeoutMs} ms`;
}
```

`MODES` တွင် `satisfies` ကို သုံးသဖြင့် key နှစ်ခုစလုံး ရှိကြောင်းနှင့်
တန်ဖိုးများ၏ shape မှန်ကန်ကြောင်း စစ်သည်။ `Record` က target ဖြစ်သဖြင့်
`retries` ၏ type သည် `number` ဖြစ်သည် — literal `3` မကျန်ပါ။ ထို ကွာခြားချက်ကို
`DEFAULT_MODE` တွင် မြင်နိုင်သည် — target သည် `{ mode: Mode }` ဖြစ်ပြီး
`Mode` သည် literal union ဖြစ်သောကြောင့် `DEFAULT_MODE.mode` ၏ type သည်
`"safe"` ဖြစ်သည်။ `const exact: "safe" = DEFAULT_MODE.mode;` ဟု ရေးနိုင်သည်။
`main()` ထဲတွင် ထို literal type ကို compile ချိန်တွင် စမ်းသပ်ထားသည်။

## Exercise 5 — `as const` array ၏ member ကို လက်ခံခြင်း

```ts
const LEVELS = ["debug", "info", "warn"] as const;

export type Level = (typeof LEVELS)[number];

export function exercise_5(level: Level): number {
  return LEVELS.indexOf(level);
}
```

`as const` သည် array ကို `readonly ["debug", "info", "warn"]` tuple ဖြစ်စေသည်။
`(typeof LEVELS)[number]` သည် tuple ၏ element အားလုံး၏ union —
`"debug" | "info" | "warn"` — ကို ရသည်။ ထို type ကို `Level` ဟု အမည်ပေးထားသည်။
`LEVELS.indexOf(level)` သည် readonly tuple ပေါ်တွင် ရနိုင်သော method ဖြစ်ပြီး
`number` ပြန်သည်။ `"warn"` အတွက် `2`၊ `"debug"` အတွက် `0` ရသည်။ `as const`
မပါလျှင် `Level` သည် `string` ဖြစ်သွားမည်ဖြစ်ပြီး မှားသော level ကို
compile ချိန်တွင် ဖမ်းနိုင်မည် မဟုတ်ပါ။

## Exercise 6 — Callback parameter ကို contextual typing ပေးခြင်း

```ts
export function exercise_6(
  values: readonly number[],
  combine: (acc: number, value: number) => number,
  initial: number,
): number {
  let acc = initial;
  for (const value of values) acc = combine(acc, value);
  return acc;
}
```

`combine` ၏ type ကို `(acc: number, value: number) => number` ဟု ရေးထားသဖြင့်
ခေါ်သူက `(a, b) => a + b` ဟု parameter type မပါဘဲ ရေးနိုင်သည် — contextual
typing က `a` နှင့် `b` ကို `number` ဟု သိသည်။ `acc` ကို `let` ဖြင့်
သတ်မှတ်ပြီး loop ထဲတွင် ပြန်လည် assign လုပ်သည်။ Function ၏ return type ကို
`number` ဟု explicit ရေးထားသဖြင့် `combine` က အခြား type ပြန်လျှင် error
ပေါ်မည်။ `values` ဗလာဖြစ်လျှင် loop မလည်ပတ်ဘဲ `initial` ပြန်သည်။

## စမ်းသပ်ခြင်း

```bash
node modules/09_inference_and_annotations/lab.ts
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
