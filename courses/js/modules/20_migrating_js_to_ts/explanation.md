# Module 20 — JavaScript မှ TypeScript သို့ ရွှေ့ခြင်း

> Source lesson — https://acedevhub.com/learn/typescript/migrating-javascript-to-typescript
> ရည်ညွှန်း — TypeScript Handbook (Migrating from JavaScript, JS Projects Utilising
> Type Checking), TypeScript TSConfig Reference

ရှိပြီးသား JavaScript codebase တွင် ဖိုင် ရာနှင့်ချီ ရှိနိုင်သည်။ ထို ဖိုင်များကို
တစ်ညတည်း `.ts` သို့ ပြောင်းခြင်းသည် feature များ ရပ်တန့်စေပြီး error များ
အပြုံအပြုံ ထွက်စေနိုင်သည်။ TypeScript သည် gradual migration ကို ပံ့ပိုးသည် —
`.js` နှင့် `.ts` ကို အတူယှဉ်ထားပြီး ဖိုင်တစ်ခုချင်း ရွှေ့နိုင်သည်။ ဤ module တွင်
`allowJs` နှင့် `checkJs`၊ JSDoc ဖြင့် အရင် type ပေးခြင်း၊ dependency အစဉ်အတိုင်း
rename လုပ်ခြင်း၊ ambient declaration (`.d.ts`) နှင့် migration အတွင်း `any` ကို
စီမံခြင်းတို့ကို လေ့လာမည်။

## ၁။ ပြဿနာ — ဖိုင်တစ်ရာကို တစ်ညတည်း မပြောင်းနိုင်ခြင်း

JSDoc ဖြင့် type ပေးထားသော JavaScript ဖိုင်တစ်ခုကို ကြည့်ပါ။

```js
// src/legacy.js — plain JavaScript, typed with JSDoc only
/**
 * @param {{ id: number, name: string }} user
 * @param {number} [discount]
 * @returns {string}
 */
export function label(user, discount) {
  return `${user.id}:${user.name.toUpperCase()}` + (discount ? ` -${discount}%` : "");
}

label({ id: 1 });
// → TypeError: Cannot read properties of undefined (reading 'toUpperCase')
```

JSDoc သည် editor တွင် autocomplete ပေးသော်လည်း default setting တွင် `tsc` က
`.js` ဖိုင်များကို မစစ်ပါ။ `name` မပါသော object ကို ပေးလိုက်လျှင် အမှားသည်
run ချိန်တွင်သာ ပေါ်လာသည်။ ထို ဖိုင်ကို `.ts` သို့ ချက်ချင်း rename လုပ်လျှင်
JSDoc များကို ဖယ်ရမည်ဖြစ်ပြီး caller များအားလုံး တစ်ပြိုင်နက် ပြင်ရမည်။
ထို အပြောင်းအလဲကို အဆင့်လိုက် လုပ်ရမည်။

## ၂။ `allowJs` နှင့် `checkJs` — `.js` နှင့် `.ts` အတူ နေခြင်း

`allowJs: true` သည် `.js` ဖိုင်များကို TypeScript program ထဲ ထည့်ခွင့်ပြုသည်။
ထိုအခါ `.ts` ဖိုင်များက ထို `.js` ဖိုင်များမှ function များကို import လုပ်နိုင်သည်။
`checkJs: true` သည် ထို `.js` ဖိုင်များကိုလည်း type စစ်ဆေးစေသည်။ နှစ်ခုလုံးကို
`tsconfig.json` တွင် ထည့်ထားလျှင် `.js` ဖိုင်များကို rename မလုပ်ဘဲ error များကို
စတင် တွေ့နိုင်သည်။

```json
{
  "compilerOptions": {
    "allowJs": true,
    "checkJs": true,
    "noEmit": true,
    "strict": false
  },
  "include": ["src/**/*"]
}
```

`checkJs` ကို ဖွင့်ထားသော်လည်း `strict` ကို မဖွင့်ထားသေးပါ။ ဤ အခြေအနေတွင်
`.js` ဖိုင်များကို စစ်သော်လည်း `strictNullChecks` နှင့် `noImplicitAny` တို့ မပါပါ။
ထို flag များကို migration ၏ နောက်ဆုံး အဆင့်တွင် ဖွင့်သည်။

```text
$ ./node_modules/.bin/tsc --noEmit --allowJs --checkJs --strict src/legacy.js
// → error TS2741: Property 'name' is missing in type '{ id: number; }' but required in type '{ id: number; name: string; }'.
```

ထို error သည် JSDoc ထဲတွင် ရေးထားသော `@param {{ id: number, name: string }}` မှ
ဆင်းလာသည်။ Call ကို `label({ id: 1, name: "ada" })` ဟု ပြင်လိုက်လျှင် error
မရှိတော့ပါ။ ထို့ကြောင့် JSDoc ကို စစ်ဆေးမှုအဖြစ် အသုံးချနိုင်သည်။

Migration အဆင့်များကို နှိုင်းယှဉ်ကြည့်ပါ။

| အဆင့် | tsconfig | compile-time စစ်ဆေးမှု | ရည်ရွယ်ချက် |
|---|---|---|---|
| 0 | `allowJs` မပါ | `.ts` ဖိုင်များသာ | `.js` သည် program ထဲ မပါ |
| 1 | `allowJs: true` | `.ts` ဖိုင်များ | `.js` နှင့် `.ts` ကို အတူ import လုပ်နိုင်သည် |
| 2 | `allowJs` + `checkJs` | `.js` နှင့် `.ts` (loose) | JSDoc ဖြင့် `.js` ကို စစ်သည် |
| 3 | ဖိုင်တစ်ခုချင်း `.ts` သို့ | `.ts` ဖိုင်များ | dependency အစဉ်အတိုင်း rename |
| 4 | `strict: true` | အားလုံး | `strictNullChecks`, `noImplicitAny` ဖွင့် |

**Figure 1 — Migration အဆင့်များကို အစဉ်လိုက် ဖွင့်ပုံ**

```mermaid
flowchart LR
  A["baseline: .js သာ"] --> B["allowJs: .js ကို program ထဲ ထည့်"]
  B --> C["checkJs: .js ကို စစ်"]
  C --> D["JSDoc type ဖြည့်"]
  D --> E["dependency အစဉ်အတိုင်း .ts သို့ rename"]
  E --> F["strict: true"]
```

ပုံရှင်းလင်းချက်။ ဤပုံသည် migration ကို အဆင့်ခြောက်ဆင့်ဖြင့် ပြသည်။ ပထမတွင်
`.js` ဖိုင်များသာ ရှိသည်။ `allowJs` ဖွင့်လျှင် `.ts` ဖိုင်များက ထို `.js` ဖိုင်များကို
import လုပ်နိုင်လာသည်။ `checkJs` ဖွင့်လျှင် JSDoc မှ type ဖြင့် `.js` ဖိုင်များကို
စစ်သည်။ ထို နောက်တွင် JSDoc type များကို ပြည့်စုံစေပြီး dependency အစဉ်အတိုင်း
`.ts` သို့ rename လုပ်သည်။ အဆုံးတွင် `strict: true` ကို ဖွင့်သည်။ အဆင့်တစ်ခုစီသည်
အရင် အဆင့်၏ error များ ပြီးဆုံးမှသာ နောက်အဆင့်သို့ တက်သင့်သည်။

## ၃။ JSDoc ဖြင့် အရင် type ပေးခြင်း

`.js` ဖိုင်ကို `.ts` သို့ မပြောင်းမီ JSDoc ဖြင့် type ကို တိကျစေနိုင်သည်။
`@param`, `@returns`, `@typedef`, `@template` စသည့် tag များကို သုံးသည်။
ထိုအခါ `checkJs` ဖွင့်ထားသော `tsc` သည် ထို comment များကို type အဖြစ် ဖတ်သည်။

```js
// src/order.js — JSDoc types before renaming to .ts
/**
 * @typedef {{ sku: string, qty: number }} OrderLine
 */

/**
 * @param {OrderLine} line
 * @returns {number}
 */
export function lineTotal(line) {
  return line.qty * 1000;
}

console.log(lineTotal({ sku: "ABC-1", qty: 2 }));
// → 2000
```

ထို ဖိုင်ကို `checkJs: true` ဖြင့် စစ်လျှင် error မရှိပါ။ `lineTotal({ qty: 2 })` ဟု
`sku` မပါဘဲ ခေါ်လျှင် `tsc` က error ပေးမည်။ ထို အဆင့်သည် rename မလုပ်မီ
type များကို တည်ငြိမ်စေသဖြင့် နောက်အဆင့်ကို လွယ်ကူစေသည်။

`@typedef` ဖြင့် သတ်မှတ်ထားသော type ကို ဖိုင်တစ်ခုတည်းတွင်သာ သုံးနိုင်သည်။
ဖိုင်များစွာ မျှဝေလိုလျှင် `@typedef` ကို သီးသန့် `.js` ဖိုင်တစ်ခုတွင် ထားပြီး
`import("./types.js").OrderLine` ဟု ရည်ညွှန်းနိုင်သည်။ သို့သော် JSDoc ဖြင့်
overload, conditional type, mapped type ကဲ့သို့သော အဆင့်မြင့် type များကို
ဖော်ပြရန် ခက်ခဲသဖြင့် ထို အခြေအနေများတွင် `.ts` သို့ ရွှေ့ခြင်းက ပိုသင့်တော်သည်။

## ၄။ ဖိုင်တစ်ခုချင်း rename လုပ်ခြင်း — dependency အစဉ်အတိုင်း

Rename လုပ်သည့်အခါ shared module နှင့် API contract များကို အရင်ရွှေ့သည်။
ထို module များကို import လုပ်သော module များသည် type များကို
အလိုအလျောက် အမွေဆက်ခံရသဖြင့် နောက်ပိုင်းတွင် လွယ်ကူလာသည်။
Leaf module (UI component, route handler) များကို နောက်ဆုံးတွင် ရွှေ့သည်။

**Figure 2 — Dependency အစဉ်အတိုင်း rename လုပ်သည့် module graph**

```mermaid
flowchart TD
  S["1. shared/format.ts"] --> B["2. ui/button.ts"]
  S --> A["2. api/client.ts"]
  B --> U["3. ui/app.ts"]
  A --> U
```

ပုံရှင်းလင်းချက်။ `shared/format.ts` သည် မည်သည့် module ကိုမျှ မမှီခိုသဖြင့်
ပထမဆုံး rename လုပ်သည်။ `ui/button.ts` နှင့် `api/client.ts` တို့သည်
`shared/format.ts` ကိုသာ မှီခိုသဖြင့် ဒုတိယအဆင့်တွင် rename လုပ်သည်။
`ui/app.ts` သည် ထို နှစ်ခုလုံးကို မှီခိုသဖြင့် နောက်ဆုံးတွင် rename လုပ်သည်။
ထို အစဉ်အတိုင်း ရွှေ့လျှင် `shared` module ၏ type များသည် အရင် ရနိုင်ပြီး
downstream module များတွင် error နည်းစွာဖြင့် ပြောင်းနိုင်သည်။

Module များကို dependency အစဉ်အတိုင်း စီရန် graph ကို အဆင့်လိုက် စစ်သည့်
algorithm ကို သုံးနိုင်သည်။ Key များကို အက္ခရာစဉ်အတိုင်း စစ်ပြီး dependency
အားလုံး ပြီးသော module ကို ရလဒ်ထဲ ထည့်သည်။ ထို အစဉ်ကို ထပ်သည်။
Cycle ရှိလျှင် တိုးတက်မှု မရှိတော့ဘဲ loop က ရပ်သည်။

```ts
const graph: Record<string, string[]> = {
  "ui/app": ["ui/button"],
  "ui/button": ["shared/format"],
  "shared/format": [],
  "api/client": ["shared/format"],
};

function migrationOrder(deps: Record<string, string[]>): string[] {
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

console.log(migrationOrder(graph).join(" < "));
// → shared/format < ui/button < api/client < ui/app
```

## ၅။ Ambient declaration နှင့် `@types`

Type မပါသော JavaScript package တစ်ခုကို import လုပ်လျှင် TypeScript က error
ပေးသည်။ ထို အခြေအနေတွင် package အတွက် type ကို ရေးပေးသူများက
`@types/<package>` ကို ထုတ်ဝေထားတတ်သည်။ `npm install -D @types/lodash` ကဲ့သို့
ထည့်ပြီး `tsc` က ထို type များကို အလိုအလျောက် ရှာသည်။ `@types/node` သည်
ဤ repo တွင် ထည့်ထားသော ဥပမာ ဖြစ်သည်။

Type မရှိသော package အတွက် ကိုယ်တိုင် ambient declaration ကို `.d.ts` ဖိုင်တွင်
ရေးနိုင်သည်။ `declare module` ဖြင့် module တစ်ခုလုံး၏ shape ကို ကြေငြာသည်။

```ts
// src/legacy-csv.d.ts
declare module "legacy-csv" {
  export function parse(input: string): string[][];
  export const version: string;
}
```

```ts
// src/use.ts
import { parse, version } from "legacy-csv";

export function rows(): number {
  return parse(version).length;
}

const bad: number = version;
// → error TS2322: Type 'string' is not assignable to type 'number'.
```

`.d.ts` ဖိုင်သည် runtime code မထုတ်ပါ။ ၎င်းသည် compiler ကို "ဤ module ကို import
လုပ်လျှင် ဤ type များ ရှိသည်" ဟု ပြောခြင်းသာ ဖြစ်သည်။ ထို့ကြောင့် `.d.ts`
ထဲတွင် ရေးထားသော type နှင့် package ၏ အမှန်တကယ် အပြုအမူ ကိုက်ညီရမည်။
`skipLibCheck: true` သည် `node_modules` ထဲရှိ `.d.ts` ဖိုင်များကို စစ်ဆေးမှ
လျှော့ချပေးသော်လည်း ကိုယ်တိုင်ရေးသော `.d.ts` ကို မှန်ကန်အောင် ထိန်းရမည်။

## ၆။ `any` ၏ debt ကို စီမံခြင်း

Migration အတွင်း အမြန်ဆုံး နည်းလမ်းမှာ မသိသော တန်ဖိုးများကို `any` ဟု
သတ်မှတ်ခြင်း ဖြစ်သည်။ သို့သော် `any` သည် ထို နေရာမှစ၍ type စစ်ဆေးမှုကို
ပိတ်လိုက်သည်။ ထို `any` သည် caller များသို့ ပျံ့နှံ့သွားပြီး ရေရှည် debt ဖြစ်လာသည်။

```ts
// ရှောင်ရန် — legacy any
function toNumberLoose(value: any): number {
  return Number(value);
}

console.log(toNumberLoose(["3"]), toNumberLoose({}));
// → 3 NaN

// သုံးရန် — unknown နှင့် narrowing
function toNumber(value: unknown): number {
  if (typeof value === "number") return value;
  if (typeof value === "string") {
    const parsed = Number(value.trim());
    return Number.isFinite(parsed) ? parsed : 0;
  }
  return 0;
}

console.log(toNumber(42), toNumber(" 17 "), toNumber("abc"), toNumber(null), toNumber(["3"]));
// → 42 17 0 0 0
```

`any` version သည် array နှင့် object ကိုပါ လက်ခံပြီး `NaN` ကို ပြန်သည်။
`unknown` version သည် လက်ခံနိုင်သော type ကို ရှင်းလင်းစွာ ဖော်ပြပြီး မမှန်သော
တန်ဖိုးများအတွက် `0` ကို ပြန်သည်။ Migration အတွင်း `any` ကို ခေတ္တသုံးလျှင်
`// TODO(migration)` ကဲ့သို့သော မှတ်စုနှင့် ပြီးဆုံးရမည့် ရက်စွဲ သို့မဟုတ်
ticket ကို ထည့်သင့်သည်။ `@typescript-eslint/no-explicit-any` rule ကဲ့သို့သော
lint rule ဖြင့် `any` အသစ် ထပ်မတိုးအောင် ကာကွယ်နိုင်သည်။

## ၇။ သတိပြုရန်

1. **`allowJs` ဖွင့်ခြင်းသည် စစ်ဆေးမှု မဟုတ်ပါ။** `allowJs` က `.js` ဖိုင်များကို
   program ထဲ ထည့်ရုံသာ ဖြစ်သည်။ စစ်ဆေးမှု လိုလျှင် `checkJs` ကို သီးသန့်
   ဖွင့်ရမည်။
2. **`strict: true` ကို ရေရှည် မပိတ်ရ။** Migration အတွင်း ခေတ္တ ဖွင့်ထားနိုင်သော်လည်း
   `strict: true` ကို ပြန်ဖွင့်ရမည့် milestone တစ်ခု သတ်မှတ်ရမည်။ အမြဲ loose
   ဖြစ်နေသော config သည် TypeScript လက်ခံရခြင်း၏ အကျိုးကျေးဇူးကို ဖျက်ဆီးသည်။
3. **Rename လုပ်သည့်အခါ import path များကို ပြန်စစ်ရမည်။** `.js` ကို `.ts` သို့
   ပြောင်းလျှင် `import "./util.js"` ဟု extension ပါသော import များသည်
   `moduleResolution: NodeNext` တွင် `.ts` ကို ရည်ညွှန်းရန် ပြင်ရနိုင်သည်။
   `allowImportingTsExtensions` ကဲ့သို့သော option ကို သုံးလျှင် `.ts` extension
   ကို တိုက်ရိုက် ရေးနိုင်သည်။
4. **`.d.ts` ကို အလွန်အကျွံ မသုံးရ။** `@types` package ရှိလျှင် ထိုကို အရင်
   သုံးသင့်သည်။ ကိုယ်တိုင်ရေးသော `.d.ts` သည် package version ပြောင်းလျှင်
   မှားသွားနိုင်သည်။
5. **`any` ကို default အဖြစ် မရွေးရ။** မသိသော တန်ဖိုးအတွက် `unknown` ကို
   သုံးပြီး စစ်ဆေးမှု ထည့်ရမည်။ `unknown` သည် ခေါ်သူကို မတားဆီးဘဲ အတွင်းတွင်
   စစ်ဆေးရန် တွန်းအားပေးသည်။
6. **JSDoc နှင့် TypeScript type ကို ရောစပ်လျှင် နှစ်နေရာ ထိန်းရသည်။**
   Rename ပြီးသည့်နောက် JSDoc type tag များကို ဖယ်ရမည်။ မဖယ်ဘဲ ထားလျှင်
   type နှစ်ခု ကွဲသွားနိုင်သည်။
7. **Test နှင့် CI ကို တစ်ပြိုင်နက် မပြောင်းရ။** Migration အတွင်း test များ
   ကျော်ဖြတ်နေခြင်းကို သေချာစေရန် `tsc --noEmit` ကို CI တွင် ထည့်ပြီး
   ဖိုင်အသစ်များကိုသာ အရင် စစ်နိုင်သည်။ ဖိုင်အားလုံးကို တစ်ပြိုင်နက် rename
   မလုပ်ဘဲ PR သေးသေးများဖြင့် လုပ်သင့်သည်။

## ၈။ ကိုယ်တိုင် စစ်ဆေးရန်

**မေးခွန်း 1** — `allowJs` နှင့် `checkJs` ၏ တာဝန် ကွာခြားချက်ကို ရှင်းပြပါ။

**အဖြေ** — `allowJs` သည် `.js` ဖိုင်များကို program ထဲ ထည့်ခွင့်ပြုသည်။
`checkJs` သည် ထို `.js` ဖိုင်များကို type စစ်ဆေးစေသည်။ `checkJs` သည်
`allowJs` နှင့် တွဲသုံးရသည်။

**မေးခွန်း 2** — JSDoc ဖြင့် type ပေးခြင်းသည် `.ts` သို့ ချက်ချင်း rename
လုပ်ခြင်းထက် ဘယ်အချက်တွင် ပိုကောင်းသနည်း။

**အဖြေ** — `.js` ဖိုင်များကို မပြောင်းဘဲ `tsc` က စစ်ဆေးနိုင်သဖြင့် ဖိုင် rename
မလုပ်မီ error များကို စတင် တွေ့နိုင်သည်။ ထို့ကြောင့် တစ်ကြိမ်တည်း ကြီးမားသော
ပြောင်းလဲမှု မဖြစ်စေဘဲ အဆင့်လိုက် ရွှေ့နိုင်သည်။

**မေးခွန်း 3** — `shared` module များကို leaf module များထက် အရင် rename
လုပ်သင့်ရခြင်း အကြောင်းရင်းကား။

**အဖြေ** — Leaf module များသည် `shared` module များ၏ type များကို import လုပ်သည်။
`shared` module ကို အရင် ရွှေ့လျှင် ထို type များကို downstream module များက
အလိုအလျောက် ရသဖြင့် error နည်းစွာဖြင့် ဆက်လုပ်နိုင်သည်။

**မေးခွန်း 4** — `@types/<package>` နှင့် ကိုယ်တိုင်ရေးသော `.d.ts` ၏ ကွာခြားချက်ကား။

**အဖြေ** — `@types/<package>` သည် package ပိုင်ရှင် သို့မဟုတ် community က ထုတ်ဝေသော
type ဖြစ်ပြီး `npm install -D` ဖြင့် ထည့်သည်။ ကိုယ်တိုင်ရေးသော `.d.ts` သည်
type မရှိသော package အတွက် မိမိကိုယ်တိုင် `declare module` ဖြင့် ရေးသော
ကြေငြာချက် ဖြစ်ပြီး package version ပြောင်းလျှင် ပြန်စစ်ရမည်။

**မေးခွန်း 5** — Migration အတွင်း `any` ကို ခေတ္တသုံးလျှင် မည်သို့ စီမံရမည်နည်း။

**အဖြေ** — ထို `any` ကို TODO မှတ်စုနှင့် ticket တွဲထားရမည်။ `unknown` နှင့်
narrowing ကို သုံးနိုင်သည့် နေရာတွင် ပြောင်းရမည်။ `strict: true` ကို ပြန်ဖွင့်ရမည့်
milestone သတ်မှတ်ပြီး `any` အသစ် မတိုးအောင် lint rule ဖြင့် ကာကွယ်ရမည်။

## ၉။ AI နှင့် ဆက်စပ်မှု (AI Connection)

ဤ course ၏ Part 1 (modules 00–05) တွင် ရေးခဲ့သော JavaScript demo များကို TypeScript သို့ ရွှေ့ခြင်းသည် MCP Full Course သို့ ဝင်ရောက်မည့် လက်တွေ့ တံတား ဖြစ်သည်။ `allowJs` ဖွင့်ပြီး demo ဖိုင်များကို project ထဲ ထည့်ကာ JSDoc ဖြင့် အရင် type ပေးရမည်။ ထို့နောက် dependency အစဉ်အတိုင်း `.js` မှ `.ts` သို့ rename လုပ်ပြီး `any` နေရာများတွင် `unknown` နှင့် narrowing ကို အစားထိုးရမည်။ MCP server သည် TypeScript ဖြင့် ရေးသားရမည် ဖြစ်သဖြင့် ဤ migration အဆင့်များသည် MCP course ၏ module 01 တွင် server project စတင် တည်ဆောက်ရာ၌ တိုက်ရိုက် အသုံးဝင်မည် ဖြစ်သည်။

## Technical review notes

- Source lesson ၏ အဓိက အချက်များ — `allowJs`/`checkJs`၊ JSDoc ဖြင့် `.js` ကို type
  ပေးခြင်း၊ shared module မှ leaf module သို့ အစဉ်လိုက် rename လုပ်ခြင်း၊
  ambient declaration နှင့် `@types`၊ migration အတွင်း `any` ကို ကန့်သတ်ထားခြင်း —
  ကို TypeScript 7.0.2 နှင့် Node 26.10.0 တွင် စမ်းသပ်အတည်ပြုထားသည်။
- `checkJs` ဖြင့် `.js` ဖိုင်ကို စစ်သောအခါ error code TS2741 ထွက်ကြောင်း
  `tsc --noEmit --allowJs --checkJs --strict` ဖြင့် စမ်းသပ်ထားသည်။ Error message
  စာသားသည် version အလိုက် ကွဲနိုင်သဖြင့် code နံပါတ်ကိုသာ အတည်ယူရန်။
- Source lesson ၏ အကျဉ်းချုပ် စာရင်းတွင် "Migrate leaves then shared core" ဟု
  ရေးထားသော်လည်း သင်ခန်းစာ ကိုယ်ထည်တွင် "Migrate `packages/shared` and API
  contract types before UI leaf components" ဟု ရေးထားသည်။ နှစ်ခု ဆန့်ကျင်နေသည်။
  ဤ module သည် ကိုယ်ထည်၏ အကြံပြုချက်ကို လိုက်နာသည် — dependency ကို အရင်
  ရွှေ့ခြင်းသည် downstream ဖိုင်များကို type ရစေသဖြင့် ပိုကိုက်ညီသည်။
- `declare module "legacy-csv"` ဖြင့် `.d.ts` ရေးပြီး `moduleResolution: NodeNext`
  တွင် import လုပ်နိုင်ကြောင်း စမ်းသပ်ထားသည်။ Package ကို `node_modules` တွင်
  မထည့်ဘဲ ambient declaration ဖြင့် သာ resolve ဖြစ်သည်။
- `checkJs` ကို `allowJs` မပါဘဲ CLI တွင် ဖိုင်ကို တိုက်ရိုက်ပေးလျှင် `tsc` က
  ထို `.js` ဖိုင်ကို စစ်ဆေးကြောင်း တွေ့ရသည်။ သို့သော် tsconfig ၏ `include` ဖြင့်
  `.js` ဖိုင်များကို ထည့်လိုလျှင် `allowJs` လိုသည်။ ထို့ကြောင့် lab ၏
  `exercise_6` တွင် `allowJs` ကို အဆင့်၏ အခြေခံ အခြေအနေအဖြစ် သတ်မှတ်ထားသည်။
- `strict` flag များကို တစ်ခုချင်း ဖွင့်ခြင်းနှင့် `@ts-expect-error` တို့ကို
  module 17 တွင် လေ့လာခဲ့သည်။ ဤ module တွင် migration အဆင့်နှင့် ချိတ်ဆက်ထားသည်။
- Node ၏ type stripping သည် `.ts` ဖိုင်များကိုသာ run သည်။ `.js` ဖိုင်များကို
  `node` က ပုံမှန်အတိုင်း run သည်။ `node modules/20_migrating_js_to_ts/lab.ts` သည်
  Node 26.10.0 တွင် စမ်းသပ်ထားသည်။

## References & Further Reading

- AceDevHub — Migrating JavaScript to TypeScript —
  https://acedevhub.com/learn/typescript/migrating-javascript-to-typescript
- TypeScript Handbook — Migrating from JavaScript —
  https://www.typescriptlang.org/docs/handbook/migrating-from-javascript.html
- TypeScript — JS Projects Utilising Type Checking (JSDoc) —
  https://www.typescriptlang.org/docs/handbook/jsdoc-supported-types.html
- TypeScript TSConfig Reference — `allowJs`, `checkJs`, `strict` —
  https://www.typescriptlang.org/tsconfig/
- TypeScript — Ambient Declarations / Declaration Files —
  https://www.typescriptlang.org/docs/handbook/declaration-files/introduction.html
- DefinitelyTyped (`@types`) — https://github.com/DefinitelyTyped/DefinitelyTyped
- Node.js — Modules: TypeScript (type stripping) — https://nodejs.org/api/typescript.html
