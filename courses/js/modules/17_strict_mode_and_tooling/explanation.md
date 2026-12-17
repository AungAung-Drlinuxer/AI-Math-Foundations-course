# Module 17 — Strict Mode နှင့် Tooling

> Source lesson — https://acedevhub.com/learn/typescript/strict-mode-and-tooling
> ရည်ညွှန်း — TypeScript TSConfig Reference (`strict`), typescript-eslint

`strict: true` သည် type checker ကို အပြည့်အဝ တင်းကျပ်စေသော setting ဖြစ်သည်။
`strictNullChecks`, `noImplicitAny`, `strictFunctionTypes`,
`strictPropertyInitialization` စသည့် flag များကို တစ်ပြိုင်နက် ဖွင့်ပေးသည်။
project အသစ်တွင် `strict` ကို အစကတည်းက ဖွင့်ထားသင့်သည်။ project ကြီးကို
နောက်မှ ပြောင်းလဲသောအခါ flag တစ်ခုချင်း ဖွင့်ခြင်း သို့မဟုတ် `@ts-expect-error`
ဖြင့် တစ်နေရာချင်း ရှင်းလင်းခြင်း လိုသည်။ ဤ module တွင် strict family flag များ၊
strict-safe helper များ ရေးပုံ၊ `@ts-expect-error` နှင့် ESLint/CI gate ကို
လေ့လာမည်။

## ၁။ ပြဿနာ — `strict` မရှိသော code သည် nullable အမှားကို runtime အထိ သယ်ဆောင်သည်

`Array.prototype.find` သည် မတွေ့လျှင် `undefined` ပြန်သည်။ `strictNullChecks`
မရှိသော setting တွင် ၎င်းကို `User` ဟု မှတ်သဖြင့် `found.name` ကို error မရှိဘဲ
ရေးနိုင်သည်။ run ချိန်တွင်သာ ပျက်သည်။

```js
// find.js — compile-time စစ်ဆေးမှု မရှိ
const users = [{ id: 1, name: "Ada" }];
const found = users.find((user) => user.id === 2);
console.log(found.name);
// → TypeError: Cannot read properties of undefined (reading 'name')
```

`strict: true` တွင် `found` သည် `{ id: number; name: string } | undefined` ဖြစ်သည်။
ထို့ကြောင့် မစစ်မီ မဖတ်ရ။

`src/find.ts` —

```ts
const users = [{ id: 1, name: "Ada" }];
const found = users.find((user) => user.id === 2);
export const name = found.name;
```

```bash
npx tsc --ignoreConfig --noEmit --strict src/find.ts
# → src/find.ts(3,21): error TS18048: 'found' is possibly 'undefined'.
```

## ၂။ `strict` family — တစ်ခုတည်းသော switch အောက်ရှိ flag များ

| Flag | ဖမ်းသည့် အမှား | ဥပမာ error |
|---|---|---|
| `strictNullChecks` | `null`/`undefined` ကို မစစ်မီ ဖတ်ခြင်း | TS18047, TS18048 |
| `noImplicitAny` | type မရေးထားသော parameter နှင့် local | TS7006 |
| `strictFunctionTypes` | callback parameter ၏ contravariance မမှန်ခြင်း | TS2322 |
| `strictPropertyInitialization` | constructor တွင် မသတ်မှတ်ထားသော class field | TS2564 |
| `strictBindCallApply` | `call`/`bind`/`apply` ကို မှားသော argument ဖြင့် ခေါ်ခြင်း | — |
| `noImplicitThis` | type မရှိသော `this` | TS2683 |
| `alwaysStrict` | ဖိုင်ကို ECMAScript strict mode ဖြင့် parse လုပ်ခြင်း | — |
| `useUnknownInCatchVariables` | `catch (error)` ကို `unknown` အဖြစ် သတ်မှတ်ခြင်း | TS18046 |
| `strictBuiltinIteratorReturn` | built-in iterator ၏ return type ကို တင်းကျပ်စေခြင်း | — |

TS 7.0.2 တွင် `strict` ၏ default မှာ `true` ဖြစ်သည် — `tsconfig.json` မရှိဘဲ
`npx tsc --noEmit file.ts` ကို run လျှင်လည်း parameter မရေးထားသော function အတွက်
TS7006 ထွက်သည်။ သို့သော် version အဟောင်းများတွင် default မှာ `false` ဖြစ်ခဲ့သဖြင့်
`tsconfig.json` တွင် `"strict": true` ကို တိကျစွာ ရေးထားရမည်။

## ၃။ တစ်ဆင့်ချင်း ဖွင့်ခြင်း — flag တစ်ခုချင်း နှင့် override

`strict: true` ကို ဖွင့်ထားသော်လည်း flag တစ်ခုကို သီးသန့် ပိတ်နိုင်သည်။
explicit flag သည် `strict` ထက် ဦးစားပေးသည်။ ဥပမာ `strict: true` နှင့်
`strictNullChecks: false` ကို တွဲသုံးလျှင် null check ပိတ်သွားသော်လည်း
`noImplicitAny` က ဆက်လက် စစ်ဆေးသည်။

`src/override.ts` —

```ts
export function readLength(value: string | null): number {
  return value.length;
}
export function greet(name) {
  return `Hello, ${name}`;
}
```

```bash
npx tsc --ignoreConfig --noEmit --strict src/override.ts
# → src/override.ts(2,10): error TS18047: 'value' is possibly 'null'.
# → src/override.ts(4,23): error TS7006: Parameter 'name' implicitly has an 'any' type.

npx tsc --ignoreConfig --noEmit --strict --strictNullChecks false src/override.ts
# → src/override.ts(4,23): error TS7006: Parameter 'name' implicitly has an 'any' type.
```

**Figure 1 — `strict` bundle နှင့် explicit flag ၏ override**

```mermaid
flowchart TD
  A["tsconfig.json<br/>strict = true"] --> B["strictNullChecks<br/>strictFunctionTypes<br/>strictPropertyInitialization"]
  A --> C["noImplicitAny<br/>noImplicitThis<br/>alwaysStrict"]
  A --> D["strictBindCallApply<br/>strictBuiltinIteratorReturn<br/>useUnknownInCatchVariables"]
  E["explicit flag<br/>strictNullChecks = false"] -->|"override"| B
  B --> F["checker"]
  C --> F
  D --> F
```

ပုံရှင်းလင်းချက်။ `strict: true` သည် flag ကိုးခုကို group သုံးခုအဖြစ် ဖွင့်ပေးသည်။
group တစ်ခုစီသည် checker သို့ စစ်ဆေးမှု ထည့်သည်။ သို့သော် flag တစ်ခုကို config
တွင် သီးသန့် ရေးထားလျှင် ထို တန်ဖိုးက `strict` က ပေးသော တန်ဖိုးကို အစားထိုးသည်။
ထို့ကြောင့် `strict: true` နှင့် `strictNullChecks: false` တွဲထားလျှင် null check
သာ ပိတ်သွားပြီး ကျန် flag များ ဆက်လက် အလုပ်လုပ်သည်။

လက်တွေ့ migration တွင် `noImplicitAny` ကို အရင် ဖွင့်ပြီး parameter များကို
annotate လုပ်ခြင်း၊ ထို့နောက် `strictNullChecks` ကို ဖွင့်ပြီး nullable value များကို
ကိုင်တွယ်ခြင်း အစဉ်ဖြင့် လုပ်လေ့ရှိသည်။ ဖိုင်တစ်ခုလုံးကို ယာယီ ရပ်ထားရန်
ဖိုင်ထိပ်တွင် `// @ts-nocheck` ကို သုံးနိုင်သော်လည်း migration ပြီးဆုံးသည်နှင့်
ဖယ်ရှားရမည်။ တစ်ကြောင်းတည်းအတွက် `@ts-expect-error` ကို အကြောင်းပြချက်
comment နှင့်တွဲ၍ သုံးသင့်သည်။

## ၄။ strict-safe helper များ — မစစ်မီ မဖတ်ရ

`strictNullChecks` အောက်တွင် `| null` သို့မဟုတ် `| undefined` ပါသော တန်ဖိုးကို
စစ်ဆေးမှု မပြုမီ မသုံးရ။ အောက်ပါ helper များသည် ထို စည်းမျဉ်းကို လိုက်နာပုံကို
ပြသည်။

```ts
// nullable.ts — null နှင့် undefined ကို ?? ဖြင့် ကိုင်တွယ်ခြင်း
function label(name: string | null | undefined): string {
  return name?.trim() || "anonymous";
}

console.log(label(null));
console.log(label(undefined));
console.log(label("  Ada  "));
console.log(label(""));
// → anonymous
// → anonymous
// → Ada
// → anonymous
```

`?.` သည် `null`/`undefined` ဖြစ်လျှင် `undefined` ပြန်သည်။ `||` သည် ထို
`undefined` နှင့် `""` ကို `"anonymous"` ဖြင့် အစားထိုးသည်။ ဗလာစာသားကို တရားဝင်
တန်ဖိုးအဖြစ် သိမ်းလိုလျှင် `??` ကို သုံးပြီး ဗလာစာသားကို သီးသန့် စစ်ရမည်။

union ကို branch တစ်ခုချင်း narrow လုပ်ခြင်းသည် strict အောက်တွင် အစွမ်းထက်သော
နည်းလမ်း ဖြစ်သည်။

```ts
// narrow.ts
function toNumber(value: string | number | null, fallback: number): number {
  if (value === null) return fallback;
  if (typeof value === "number") return Number.isFinite(value) ? value : fallback;
  const trimmed = value.trim();
  if (trimmed === "") return fallback;
  const parsed = Number(trimmed);
  return Number.isFinite(parsed) ? parsed : fallback;
}

console.log(toNumber(null, 10));
console.log(toNumber("42", 10));
console.log(toNumber("abc", 10));
console.log(toNumber("", 10));
// → 10
// → 42
// → 10
// → 10
```

dictionary တွင် key မရှိလျှင် `undefined` ပြန်လာနိုင်သည်။ `strict` တွင်
index signature ၏ access ကို `T` ဟု သတ်မှတ်ထားသဖြင့် `records[key]` က
`undefined` ဖြစ်နိုင်သည်ကို checker က မသိပါ — ထို စစ်ဆေးမှုကို
`noUncheckedIndexedAccess` က ပေးသည်။ `strict` အောက်တွင်လည်း `Object.hasOwn`
ဖြင့် ကိုယ်တိုင် စစ်သောအခါ return type ကို `T | null` ဟု ရိုးသားစွာ ရေးနိုင်သည်။

```ts
// dictionary.ts
const views: Record<string, number> = { home: 5, about: 2 };

function lookup(key: string): number | null {
  if (!Object.hasOwn(views, key)) return null;
  return views[key];
}

console.log(lookup("home"));
console.log(lookup("toString"));
console.log(lookup("missing"));
// → 5
// → null
// → null
```

`toString` သည် prototype မှ လာသော property ဖြစ်သဖြင့် `"toString" in views` က
`true` ပြန်သည်။ `Object.hasOwn` သည် object ကိုယ်ပိုင် property ကိုသာ စစ်သဖြင့်
ပိုမှန်ကန်သည်။ `catch` မှ ရသော error သည် `useUnknownInCatchVariables` ကြောင့်
`unknown` ဖြစ်သည်။

```ts
// thrown.ts
function describe(error: unknown): string {
  if (error instanceof Error) return `Error: ${error.message}`;
  if (typeof error === "string") return `Thrown: ${error}`;
  return "Thrown: unknown value";
}

console.log(describe(new Error("boom")));
console.log(describe("boom"));
console.log(describe({ code: 1 }));
// → Error: boom
// → Thrown: boom
// → Thrown: unknown value
```

## ၅။ `@ts-expect-error` — ဖိနှိပ်မှုကို စစ်ဆေးနိုင်အောင် လုပ်ခြင်း

`// @ts-expect-error` သည် နောက်လိုင်းတွင် error ရှိမည်ဟု ကြေငြာခြင်း ဖြစ်သည်။
error ရှိလျှင် ဖိနှိပ်ပြီး၊ error မရှိလျှင် TS2578 ("Unused '@ts-expect-error'
directive") ကို ထုတ်သည်။ ထို့ကြောင့် code ပြောင်းလဲပြီး error ပျောက်သွားသောအခါ
ဖိနှိပ်ချက် အဟောင်းကို checker က ပြန်သတိပေးသည်။ `@ts-ignore` က ထို စစ်ဆေးမှုကို
မလုပ်သဖြင့် ရေရှည် မသုံးသင့်ပါ။

```ts
// expect-ok.ts — ဖိနှိပ်ချက်သည် တကယ် အသုံးဝင်သည်
export function describe(value: string): string {
  return `value: ${value}`;
}
// @ts-expect-error — a string is not assignable to a number
export const count: number = describe("42");
```

```bash
npx tsc --ignoreConfig --noEmit --strict src/expect-ok.ts
# → error မရှိပါ (exit 0)
```

`src/expect-unused.ts` —

```ts
export function double(value: number): number {
  return value * 2;
}
// @ts-expect-error — nothing is wrong on the next line
export const ten: number = double(5);
```

```bash
npx tsc --ignoreConfig --noEmit --strict src/expect-unused.ts
# → src/expect-unused.ts(4,1): error TS2578: Unused '@ts-expect-error' directive.
```

## ၆။ ESLint နှင့် typescript-eslint — `tsc` မဖမ်းသော rules

`tsc` သည် type နှင့် null စသည့် စစ်ဆေးမှုကို လုပ်သည်။ သို့သော်
await မလုပ်ဘဲ ထားခဲ့သော Promise, `async` function ကို callback အဖြစ် ပေးခြင်း,
type-only import ကို value import အဖြစ် ရေးခြင်း ကဲ့သို့သော pattern များကို
`tsc` က error မပေးပါ။ `typescript-eslint` သည် tsconfig ကို ဖတ်သော type-aware
rules များဖြင့် ထို pattern များကို ဖမ်းသည်။

| Rule | ဖမ်းသည့် ပြဿနာ |
|---|---|
| `no-floating-promises` | `await` မလုပ်ထားသော Promise |
| `no-misused-promises` | Promise ပြန်သော function ကို boolean context တွင် သုံးခြင်း |
| `consistent-type-imports` | `import type` နှင့် value import ရောနှောခြင်း |

type-aware linting သည် checker ကို အသုံးပြုသဖြင့် နှေးသည်။ ထို့ကြောင့် monorepo
တစ်ခုလုံးထက် `src/` ကို scope ကန့်သတ်သင့်သည်။ ESLint သည် `tsc` ၏ အစားထိုး
မဟုတ်ဘဲ ဖြည့်စွက်သူ ဖြစ်သဖြင့် နှစ်ခုလုံးကို CI တွင် run ရသည်။

**Figure 2 — commit တစ်ခု merge ဖြစ်မီ ဖြတ်သွားသော quality gate**

```mermaid
sequenceDiagram
    participant Dev as Developer
    participant Editor as Editor
    participant TSC as tsc --noEmit
    participant Lint as ESLint
    participant CI as CI gate
    Dev->>Editor: code ရေးသည်
    Editor-->>Dev: inline error ပြသည်
    Dev->>CI: pull request ဖွင့်သည်
    CI->>TSC: npm run typecheck
    TSC-->>CI: error သို့မဟုတ် ok
    CI->>Lint: npm run lint
    Lint-->>CI: error သို့မဟုတ် ok
    CI-->>Dev: merge ခွင့်ပြု သို့မဟုတ် ငြင်း
```

ပုံရှင်းလင်းချက်။ Developer သည် editor ထဲတွင် ရေးနေစဉ် type error ကို ချက်ချင်း
မြင်ရသည်။ pull request ဖွင့်သောအခါ CI သည် `tsc --noEmit` ကို အရင် run ပြီး
error မရှိမှ နောက်အဆင့် lint သို့ ဆက်သည်။ နှစ်ဆင့်လုံး အောင်မြင်မှသာ merge
ခွင့်ပြုသည်။ editor က မြင်ရသော error နှင့် CI က မြင်ရသော error သည် တူညီသော
checker မှ လာသဖြင့် "editor တွင် မှန်၍ CI တွင် မှား" မဖြစ်ရန် workspace version
ကို သုံးရမည်။

## ၇။ CI gate — `tsc --noEmit` ကို merge gate အဖြစ်

- `package.json` ၏ script များတွင် `"typecheck": "tsc --noEmit"` ထားပြီး CI က
  PR တိုင်းတွင် `npm run typecheck` ကို run ရမည်။ ဤ course repo တွင် root
  `package.json` မရှိသဖြင့် shared workspace ၏ `tsc` ကို တိုက်ရိုက် ခေါ်ရမည် —
  `./shared/node_modules/.bin/tsc --noEmit --types node --typeRoots ./shared/node_modules/@types modules/<folder>/lab.ts`။
- editor သည် global `tsc` မဟုတ်ဘဲ workspace ၏ TypeScript version ကို သုံးရမည် —
  VS Code တွင် "TypeScript: Select TypeScript Version" မှ Workspace Version ကို
  ရွေးသည်။ version မတူလျှင် editor နှင့် CI ၏ error ကွာနိုင်သည်။
- pre-commit hook သည် အဆင်ပြေသော်လည်း မလိုအပ်ပါ။ CI ၏ type check ကို
  မဖြစ်မနေ ထားရမည်။
- format-on-save နှင့် lint ကို editor တွင် ဖွင့်ထားခြင်းဖြင့် merge မတိုင်မီ
  ပြဿနာ အများစုကို ကြိုတင် ဖယ်ရှားနိုင်သည်။

## ၈။ သတိပြုရန်

1. **`strict` default ကို မမှီပါနှင့်။** TS 7.0.2 တွင် default `true` ဖြစ်သော်လည်း
   version အလိုက် ကွဲသည်။ `tsconfig.json` တွင် `"strict": true` ကို တိကျစွာ ရေးပါ။
2. **`strictPropertyInitialization` သည် `strictNullChecks` လိုသည်။** နှစ်ခုကို
   ကွဲပြားစွာ သတ်မှတ်လျှင် `--strict false --strictNullChecks false
   --strictPropertyInitialization true` ဟု ပေးလျှင် TS5052 error ထွက်သည်။
3. **`!` (non-null assertion) သည် ဖိနှိပ်ချက် ဖြစ်သည်။** `value!.length` ဟု ရေးလျှင်
   checker ကို နားမထောင်ဘဲ ဖြတ်သွားခြင်း ဖြစ်သည်။ guard သို့မဟုတ် `??` ကို
   သုံးသင့်သည်။
4. **index access ကို `strict` က မစစ်ပါ။** `Record<string, T>` ၏ `table[key]` က
   `T` ဟု သတ်မှတ်ထားသဖြင့် `Object.hasOwn` သို့မဟုတ် `noUncheckedIndexedAccess`
   လိုသည်။
5. **`@ts-ignore` ကို ရေရှည် မသုံးပါနှင့်။** `@ts-expect-error` သည် error ပျောက်သွား
   လျှင် အနှောင့်အယှက် ဖြစ်စေသဖြင့် ဖိနှိပ်ချက် အဟောင်းကို ရှာနိုင်သည်။

## ၉။ ကိုယ်တိုင် စစ်ဆေးရန်

**မေးခွန်း 1** — `strict: true` က flag မည်မျှ ဖွင့်သနည်း။ နှစ်ခုကို ဖော်ပြပါ။

**အဖြေ** — flag ကိုးခု ဖွင့်သည် — `strictNullChecks`, `noImplicitAny`,
`strictFunctionTypes`, `strictPropertyInitialization`, `strictBindCallApply`,
`noImplicitThis`, `alwaysStrict`, `useUnknownInCatchVariables`,
`strictBuiltinIteratorReturn` တို့ ဖြစ်သည်။

**မေးခွန်း 2** — `strict: true` နှင့် `strictNullChecks: false` ကို တွဲသုံးလျှင်
ဘာဖြစ်မည်နည်း။

**အဖြေ** — null check သာ ပိတ်သွားသည်။ `noImplicitAny` ကဲ့သို့သော ကျန် flag များက
`strict` ကြောင့် ဆက်လက် ဖွင့်နေသည်။ explicit flag က `strict` ကို override လုပ်သည်။

**မေးခွန်း 3** — `@ts-expect-error` နှင့် `@ts-ignore` ကွာခြားချက်ကို ဖော်ပြပါ။

**အဖြေ** — `@ts-expect-error` သည် error မရှိလျှင် TS2578 error ထုတ်သဖြင့်
ဖိနှိပ်ချက် အဟောင်းကို ဖမ်းနိုင်သည်။ `@ts-ignore` သည် error မရှိလျှင်လည်း
ဘာမျှ မပြောသဖြင့် ဖိနှိပ်ချက် များလာတတ်သည်။

**မေးခွန်း 4** — `tsc` က မဖမ်းသော ပြဿနာ တစ်ခုကို ESLint က မည်သို့ ဖမ်းသနည်း။

**အဖြေ** — `await` မလုပ်ထားသော Promise ကို `tsc` က error မပေးပါ။
`typescript-eslint` ၏ `no-floating-promises` rule သည် tsconfig ကို ဖတ်သော
type-aware rule ဖြင့် ဖမ်းသည်။

## ၁၀။ AI နှင့် ဆက်စပ်မှု (AI Connection)

MCP server repository တစ်ခုတွင် `tsc --noEmit` ကို CI merge gate အဖြစ် ထားခြင်းသည် အရေးကြီးသည်။ Tool handler များသည် client ပို့သော nullable arguments ကို ကိုင်တွယ်ရသဖြင့် `strictNullChecks` ပိတ်ထားလျှင် field တစ်ခု မရှိသောအခါ runtime တွင်သာ ပျက်မည်။ `noImplicitAny` သည် SDK callback များ၏ parameter များကို type ပေးရန် တွန်းအားပေးပြီး `useUnknownInCatchVariables` သည် tool error များကို narrow လုပ်စေသည်။ Pull request တိုင်းတွင် typecheck နှင့် ESLint run ပြီးမှ merge ခွင့်ပြုသည့် pipeline သည် ဤ module ၏ gate pattern အတိုင်း ဖြစ်သည်။ MCP Full Course တွင် server code ကို ထို gate များအောက်တွင် ရေးသားမည် ဖြစ်သည်။

## Technical review notes

- ဤ module ၏ error code နှင့် message များကို TypeScript 7.0.2 နှင့် Node 26.10.0 တွင်
  run ပြီး စစ်ထားသည်။ TS18047, TS18048, TS7006, TS2322, TS2564, TS18046, TS2578,
  TS5052 တို့ ပါဝင်သည်။
- TS 7.0.2 တွင် `strict` ၏ default မှာ `true` ဖြစ်သည် (tsconfig မရှိဘဲ run ပြီး
  စမ်းသပ်သည်)။ TS 5.x ၏ default မှာ `false` ဖြစ်ခဲ့သဖြင့် version အလိုက်
  ကွာခြားမှုကို "needs verification" အဖြစ် မှတ်ထားရမည်။
- AceDevHub သင်ခန်းစာတွင် ဖော်ပြထားသော `noUncheckedIndexedAccess` နှင့်
  `exactOptionalPropertyTypes` သည် `strict` bundle တွင် မပါဝင်ပါ — ၎င်းတို့ကို
  သီးသန့် ဖွင့်ရမည်။ ထို အချက်ကို tsconfig reference တွင် အတည်ပြုသည်။
- `strictPropertyInitialization` ကို `strictNullChecks` မပါဘဲ ဖွင့်လျှင် TS5052
  config error ထွက်သည် (စမ်းသပ်ပြီး)။
- ESLint configuration ကို ဤ course ၏ lab တွင် မထည့်ထားသဖြင့် ESLint rule များ၏
  အမည်ကို typescript-eslint documentation မှ ကိုးကားထားသည် — rule behaviour ကို
  run ပြီး မစမ်းရသေးပါ။

## References & Further Reading

- AceDevHub — Strict Mode and Tooling —
  https://acedevhub.com/learn/typescript/strict-mode-and-tooling
- TypeScript TSConfig Reference — `strict` — https://www.typescriptlang.org/tsconfig/#strict
- TSConfig Reference — `strictNullChecks` —
  https://www.typescriptlang.org/tsconfig/#strictNullChecks
- typescript-eslint — https://typescript-eslint.io/
- Node.js — Modules: TypeScript (type stripping) — https://nodejs.org/api/typescript.html
