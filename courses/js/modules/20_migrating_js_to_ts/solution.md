# Module 20 — အဖြေ

## Exercise 1 — Untyped row ကို typed boundary ဖြင့် ဖုံးအုပ်ခြင်း

```ts
export function exercise_1(row: Record<string, unknown>): string {
  const name = row["name"];
  return typeof name === "string" && name.length > 0 ? `User: ${name}` : "User: unknown";
}
```

`Record<string, unknown>` သည် index signature ပါသော object ဖြစ်သဖြင့်
`row["name"]` ၏ type သည် `unknown` ဖြစ်သည်။ `unknown` ကို မစစ်မီ မသုံးရသဖြင့်
`typeof name === "string"` စစ်ဆေးခြင်းသည် narrow လုပ်ပေးသည်။ ထို စစ်ဆေးမှုပြီးမှ
`name.length` နှင့် template string ကို သုံးနိုင်သည်။ ထို function သည် untyped
data ကို typed boundary ဖြင့် ဖုံးအုပ်ထားသည့် အလွှာငယ်တစ်ခု ဖြစ်သည်။

## Exercise 2 — JSDoc shape ကို type နှင့် guard သို့ ပြောင်းခြင်း

```ts
export type LegacyItem = { id: unknown; tags?: unknown };
export type Item = { id: number; tags: string[] };

function _exercise_2_normalize(input: LegacyItem): Item {
  const id = typeof input.id === "number" ? input.id : 0;
  const tags = Array.isArray(input.tags)
    ? input.tags.filter((tag): tag is string => typeof tag === "string")
    : [];
  return { id, tags };
}

export function exercise_2(input: { id: unknown; tags?: unknown }): string {
  const item = _exercise_2_normalize(input);
  const base = `#${item.id} tags=${item.tags.length}`;
  return item.tags.length > 0 ? `${base} ${item.tags.join("+")}` : base;
}
```

JSDoc ၏ `{{ id: number, tags?: string[] }}` သည် comment ထဲတွင် ရှိသော ကြေငြာချက်
ဖြစ်ပြီး runtime တွင် မည်သည့် စစ်ဆေးမှုမှ မလုပ်ပါ။ ထို့ကြောင့် ထို shape ကို
`{ id: unknown; tags?: unknown }` ဟု လက်ခံပြီး `_exercise_2_normalize` ထဲတွင်
စစ်ဆေးသည်။ `Array.isArray` သည် `unknown` အတွက် type predicate ဖြစ်သဖြင့်
`input.tags` ကို array အဖြစ် narrow လုပ်သည်။ `filter((tag): tag is string => ...)`
သည် `unknown[]` မှ `string[]` ကို ရစေသည်။ ထို နှစ်ဆင့်စစ်ဆေးမှုပြီးမှ `Item` type
ရှိသော object ကို ပြန်သည်။

## Exercise 3 — Rename အစဉ်ကို dependency ဖြင့် ဆုံးဖြတ်ခြင်း

```ts
export function exercise_3(deps: Record<string, string[]>): string[] {
  const names = Object.keys(deps).sort();
  const done: string[] = [];
  while (done.length < names.length) {
    let progressed = false;
    for (const name of names) {
      if (done.includes(name)) continue;
      const needs = deps[name] ?? [];
      if (needs.every((need) => done.includes(need))) {
        done.push(name);
        progressed = true;
      }
    }
    if (!progressed) break;
  }
  return done;
}
```

Shared module များကို အရင်ရွှေ့ပြီး ထိုကို import လုပ်သော module များကို နောက်မှ
ရွှေ့သည်။ `names` ကို `sort()` လုပ်ထားသဖြင့် တစ်ဆင့်တွင် ရွေးနိုင်သော module
များ ရှိလျှင် အက္ခရာစဉ်အရ ဆုံးဖြတ်မှု တည်ငြိမ်သည်။ `done.includes(name)`
သည် ထပ်မထည့်စေရန် တားသည်။ Loop တစ်ခုတွင် module တစ်ခုမှ မရွေးနိုင်တော့လျှင်
dependency cycle ရှိသည်ဟု သိပြီး `break` လုပ်သည် — ထိုအခါ ရလာသည့် ရလဒ်ကို
ပြန်ပေးသည်။

## Exercise 4 — `any` ကို `unknown` ဖြင့် အစားထိုးခြင်း

```ts
export function exercise_4(value: unknown): number {
  if (typeof value === "number") return value;
  if (typeof value === "string") {
    const parsed = Number(value.trim());
    return Number.isFinite(parsed) ? parsed : 0;
  }
  return 0;
}
```

`any` လက်ခံသော function သည် ခေါ်သူ မည်သည့်တန်ဖိုးမဆို ပေးနိုင်သဖြင့် အတွင်းတွင်
မည်သည့် property မဆို ဖတ်နိုင်သည် — ထို နေရာတွင် အမှားငုပ်သွားနိုင်သည်။
`unknown` သည် တန်ဖိုးကို လက်ခံသော်လည်း မစစ်မီ မသုံးရ။ `typeof` စစ်ဆေးမှုနှစ်ခုက
number နှင့် string ကို ခွဲထုတ်သည်။ `Number("abc")` သည် `NaN` ဖြစ်သဖြင့်
`Number.isFinite` ဖြင့် စစ်သည်။ Array, boolean, null စသည်တို့သည် default
`0` ကို ရသည်။

## Exercise 5 — Legacy row များကို typed summary အဖြစ်

```ts
export function exercise_5(rows: unknown[]): string {
  const names: string[] = [];
  for (const row of rows) {
    if (typeof row !== "object" || row === null) continue;
    const value = (row as Record<string, unknown>)["name"];
    if (typeof value === "string" && value.length > 0) names.push(value);
  }
  return `${names.join(", ")} (${names.length}/${rows.length})`.trim();
}
```

`rows: unknown[]` သည် database row သို့မဟုတ် CSV မှ လာသော မစစ်ရသေးသည့် data
ကို ကိုယ်စားပြုသည်။ `typeof row !== "object" || row === null` စစ်ဆေးမှုသည်
`typeof null === "object"` ဖြစ်သော ထောက်ချက်ကို ဖုံးလွှမ်းသည်။ ထို့နောက်
`name` ကို `unknown` အဖြစ် ရယူပြီး `typeof` ဖြင့် စစ်သည်။ `trim()` သည်
valid name မရှိသော အခြေအနေတွင် ထွက်လာမည့် ရှေ့နေရာလွတ်ကို ဖယ်သည်။

## Exercise 6 — tsconfig migration အဆင့်ကို ခွဲခြားခြင်း

```ts
export type CompilerFlags = { allowJs?: boolean; checkJs?: boolean; strict?: boolean };

export function exercise_6(flags: { allowJs?: boolean; checkJs?: boolean; strict?: boolean }): string {
  if (flags.allowJs !== true) return "stage 0: js excluded";
  if (flags.checkJs !== true) return "stage 1: allowJs";
  if (flags.strict !== true) return "stage 2: checkJs";
  return "stage 3: strict";
}
```

`allowJs` သည် `.js` ဖိုင်များကို program ထဲ ထည့်ခွင့်ပြုသည်။ `checkJs` သည် ထို
`.js` ဖိုင်များကို `tsc` စစ်ဆေးစေသည်။ `strict` သည် အားလုံးသော strict flag များကို
ဖွင့်သည်။ `!== true` စစ်ဆေးမှုသည် optional boolean ကို တိကျစွာ ကိုင်တွယ်သည် —
`flags.allowJs` သည် `undefined` ဖြစ်နိုင်သဖြင့် `if (!flags.allowJs)` ဟု ရေးလျှင်လည်း
အလုပ်လုပ်သော်လည်း `!== true` သည် ရည်ရွယ်ချက်ကို ပိုရှင်းလင်းစေသည်။

## စမ်းသပ်ခြင်း

```bash
node modules/20_migrating_js_to_ts/lab.ts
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
