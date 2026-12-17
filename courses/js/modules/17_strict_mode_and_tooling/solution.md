# Module 17 — အဖြေ

အောက်ပါ type များကို `lab.ts` ထဲတွင် တစ်ကြိမ် ကြေငြာသည်။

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

```ts
export function exercise_1(name: string | null | undefined): string {
  const trimmed = name?.trim() ?? "";
  return trimmed === "" ? "anonymous" : trimmed;
}
```

`name?.trim()` သည် `null` သို့မဟုတ် `undefined` ဖြစ်လျှင် `undefined` ပြန်သည်။
`?? ""` က ၎င်းကို ဗလာစာသားအဖြစ် ပြောင်းသဖြင့် နောက်ပိုင်းတွင် `string` တစ်မျိုးတည်း
ဖြင့် တွက်နိုင်သည်။ `trimmed === ""` စစ်ဆေးမှုသည် နေရာလွတ်သာ ပါသော စာသားကို
ဖမ်းသည်။ `||` ကို သုံးလျှင်လည်း ရသည် — ဤ နေရာတွင် `""` ကို `"anonymous"` ဖြင့်
အစားထိုးလိုသဖြင့် ဖြစ်သည်။

## Exercise 2 — Optional နှင့် nullable property ကို ရွေးချယ်ခြင်း

```ts
export function exercise_2(user: { name: string; nickname?: string | null; email?: string }): string {
  const nickname = user.nickname?.trim() ?? "";
  if (nickname !== "") return nickname;
  const email = user.email?.trim() ?? "";
  if (email !== "") return email;
  return user.name;
}
```

`nickname?: string | null` သည် property မရှိခြင်း (`undefined`) နှင့် တန်ဖိုး
မရှိခြင်း (`null`) နှစ်မျိုးလုံးကို ခွင့်ပြုသည်။ `?.` က နှစ်မျိုးလုံးအတွက်
`undefined` ပြန်သဖြင့် `?? ""` ဖြင့် စာသားအဖြစ် ပြောင်းပြီးမှ စစ်သည်။
`if (nickname)` ဟု ရေးလျှင် falsy ဖြစ်သော ဗလာစာသားကို ကျော်သည် — ဤ နေရာတွင်
ထို အပြုအမူ လိုသဖြင့် နှစ်မျိုးလုံး ရသည်။ သို့သော် `"0"` ကဲ့သို့သော စာသားကို
မှားမျက်စိမှိတ်မဖျောက်ရန် `=== ""` ကို တိကျစွာ ရေးထားသည်။

## Exercise 3 — Type-safe dictionary lookup

```ts
export function exercise_3(
  table: Record<string, { title: string; views: number }>,
  key: string,
): { title: string; views: number } | null {
  if (!Object.hasOwn(table, key)) return null;
  return table[key];
}
```

`Object.hasOwn` သည် object ကိုယ်ပိုင် property ကိုသာ စစ်သည်။ `"toString" in table`
သည် prototype ကြောင့် `true` ဖြစ်သွားမည်။ `strict` တွင် `table[key]` ၏ type သည်
`{ title: string; views: number }` ဖြစ်ပြီး `undefined` ပါဝင်မည် မဟုတ်ပါ — ထို
အချက်ကို `noUncheckedIndexedAccess` က ပြောင်းသည်။ ထို့ကြောင့် `Object.hasOwn`
ဖြင့် ကိုယ်တိုင် စစ်ပြီး return type တွင် `| null` ကို ရိုးသားစွာ ထည့်ထားသည်။

## Exercise 4 — Union ကို narrow လုပ်ပြီး number ထုတ်ခြင်း

```ts
export function exercise_4(value: string | number | null, fallback: number): number {
  if (value === null) return fallback;
  if (typeof value === "number") return Number.isFinite(value) ? value : fallback;
  const trimmed = value.trim();
  if (trimmed === "") return fallback;
  const parsed = Number(trimmed);
  return Number.isFinite(parsed) ? parsed : fallback;
}
```

`value === null` စစ်ပြီးမှ `value.trim()` ကို ရေးနိုင်သည် — ထို စစ်ဆေးမှုမရှိဘဲ
ရေးလျှင် `string | number` ပေါ်တွင် `trim` မရှိဟု error ဖြစ်သည်။ `typeof` က
`number` ကို ခွဲထုတ်ပြီးနောက် ကျန်သော branch တွင် `value` သည် `string` ဖြစ်သည်။
`Number("")` သည် `0` ဖြစ်သဖြင့် ဗလာစာသားကို သီးသန့် စစ်ရသည် — မစစ်လျှင်
`toNumber("", 10)` သည် `0` ပြန်မည် ဖြစ်သည်။ `Infinity` နှင့် `NaN` ကို
`Number.isFinite` က ဖယ်သည်။

## Exercise 5 — `strict` bundle ကို တွက်ချက်ခြင်း

```ts
const STRICT_FAMILY: readonly StrictFlagName[] = [
  "alwaysStrict",
  "strictNullChecks",
  "strictBindCallApply",
  "strictBuiltinIteratorReturn",
  "strictFunctionTypes",
  "strictPropertyInitialization",
  "noImplicitAny",
  "noImplicitThis",
  "useUnknownInCatchVariables",
];

export function exercise_5(config: StrictConfig): string[] {
  const base = config.strict ?? true;
  const enabled: string[] = [];
  for (const flag of STRICT_FAMILY) {
    const explicit = config[flag];
    if ((explicit ?? base) === true) enabled.push(flag);
  }
  return enabled;
}
```

`config.strict ?? true` သည် `strict` မသတ်မှတ်ထားလျှင် TS 7.0.2 ၏ default ဖြစ်သော
`true` ကို သုံးသည်။ flag တစ်ခုစီအတွက် `config[flag] ?? base` ဟု ရေးသဖြင့် explicit
တန်ဖိုးက `strict` ကို override လုပ်သည်။ `false` သည် `??` အတွက် တန်ဖိုးရှိသော
တန်ဖိုး ဖြစ်သဖြင့် `{ strict: true, strictNullChecks: false }` တွင်
`strictNullChecks` မပါဝင်တော့ပါ။ `STRICT_FAMILY` ၏ အစဉ်သည် ရလဒ်၏ အစဉ်ကို
သတ်မှတ်သဖြင့် deterministic ဖြစ်သည်။

## Exercise 6 — `unknown` error ကို ဖော်ပြခြင်း နှင့် `@ts-expect-error`

```ts
export function exercise_6(error: unknown): string {
  const _rejected = (value: unknown): string => {
    // @ts-expect-error — value is unknown: .message needs an instanceof guard
    return value.message;
  };
  void _rejected;
  if (error instanceof Error) return `Error: ${error.message}`;
  if (typeof error === "string") return `Thrown: ${error}`;
  if (typeof error === "number" || typeof error === "boolean") return `Thrown: ${String(error)}`;
  return "Thrown: unknown value";
}
```

`unknown` တန်ဖိုးပေါ်မှ `.message` ကို ဖတ်လျှင် TS18046 error ဖြစ်သည်။
`_rejected` arrow function ကို မခေါ်သဖြင့် runtime တွင် ထို လိုင်း run မည် မဟုတ်ပါ —
သို့သော် `tsc` က ဖိုင်ကို စစ်သဖြင့် `@ts-expect-error` ကို အသုံးပြုနေသည်။
ဖိနှိပ်ချက် ပျောက်သွားလျှင် TS2578 ထွက်မည် ဖြစ်သဖြင့် repo root မှ
`./shared/node_modules/.bin/tsc --noEmit --types node --typeRoots ./shared/node_modules/@types modules/17_strict_mode_and_tooling/lab.ts`
က ထို ဖိနှိပ်ချက် တိကျမှန်ကန်ကြောင်း အာမခံသည်။ `void _rejected;` သည်
`noUnusedLocals` ကို ဖွင့်ထားသော project တွင်လည်း သတိပေးချက် မထွက်စေရန် ဖြစ်သည်။

## စမ်းသပ်ခြင်း

```bash
node modules/17_strict_mode_and_tooling/lab.ts
./shared/node_modules/.bin/tsc --noEmit --types node --typeRoots ./shared/node_modules/@types modules/17_strict_mode_and_tooling/lab.ts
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
