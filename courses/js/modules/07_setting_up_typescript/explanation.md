# Module 07 — TypeScript ကို စတင် တပ်ဆင်ခြင်း

> Source lesson — https://acedevhub.com/learn/typescript/setting-up-typescript
> ရည်ညွှန်း — TypeScript Handbook, "tsconfig.json" နှင့် "Using the Compiler"

Module 06 တွင် TypeScript သည် JavaScript ပေါ်က static analysis အလွှာတစ်ခု ဖြစ်ကြောင်း လေ့လာခဲ့သည်။ ထို အလွှာကို လည်ပတ်စေသော ကိရိယာမှာ `tsc` ဖြစ်သည်။ ၎င်းကို ဘယ်လို ထည့်သွင်းမည်၊ မည်သည့် ဖိုင်များကို စစ်ဆေးမည်၊ ရလဒ်ကို ဘယ်နေရာ ရေးမည် ဆိုသည်ကို `tsconfig.json` က ဆုံးဖြတ်သည်။ ဤ module တွင် တပ်ဆင်ခြင်း၊ configuration ဖတ်ခြင်း၊ compile loop လည်ပတ်ခြင်း၊ `sourceMap` ဖြင့် stack trace ချိတ်ဆက်ခြင်း နှင့် monorepo ၏ `extends` ကို လက်တွေ့ လေ့လာမည်။

## ၁။ ပြဿနာ — စက်တစ်လုံးတွင် မှန်၍ CI တွင် ပျက်သော build

TypeScript ကို global အဖြစ် `npm install -g typescript` ဖြင့် ထည့်သွင်းလျှင် developer တစ်ဦးစီ၏ စက်တွင် compiler version မတူနိုင်ပါ။ တစ်ဦးတွင် 5.x၊ CI server တွင် 7.x သို့မဟုတ် လုံးဝ မရှိသော အခြေအနေ ဖြစ်နိုင်သည်။ ထိုအခါ တူညီသော commit တစ်ခုကို တစ်နေရာတွင် compile လုပ်ရ၍ အခြားနေရာတွင် error ထုတ်သည်။ error message နှင့် စစ်ဆေးမှု ရလဒ်များကို အဖွဲ့ဝင်များ မျှဝေ၍ မရနိုင်ပါ။

ဒုတိယ ပြဿနာမှာ ဖိုင်တစ်ခုကို လက်ဖြင့် ခေါ်ခြင်း ဖြစ်သည်။ `npx tsc src/index.ts` ဟု ဖိုင်အမည် ပေးလျှင် `tsc` သည် project ၏ `tsconfig.json` ကို မဖတ်တော့ပါ။ TypeScript 7.0.2 တွင် ထို အခြေအနေကို error အဖြစ် တားဆီးထားသည်။

```bash
npx tsc src/index.ts
# → error TS5112: tsconfig.json is present but will not be loaded if files are specified on commandline. Use '--ignoreConfig' to skip this error.
```

`--ignoreConfig` ထည့်လျှင် အလုပ်ဆက်လုပ်သော်လည်း `outDir`, `noEmit`, `strict` စသော setting အားလုံးကို လျစ်လျူရှုပြီး `src/index.js` ကို source ဖိုင်ဘေးတွင် ရေးသည်။ ထို ရလဒ်သည် မည်သည့် နေရာတွင်မျှ သတ်မှတ်ထားသော စည်းမျဉ်းနှင့် မကိုက်ညီပါ။

ထို့ကြောင့် compiler ကို project ထဲတွင်သာ ထည့်သွင်းပြီး စည်းမျဉ်းအားလုံးကို `tsconfig.json` တစ်ခုတည်းတွင် ရေးရမည်။

## ၂။ compiler ကို local devDependency အဖြစ် ထည့်သွင်းခြင်း

```bash
npm install -D typescript
npx tsc --version
# → Version 7.0.2
```

`-D` (`--save-dev`) သည် package ကို `devDependencies` ထဲ ထည့်သည်။ binary သည် `node_modules/.bin/tsc` တွင် ရှိသည်။ `npx tsc` သည် ထို local binary ကို အရင် ရှာသည်။ `package.json` ၏ `scripts` ထဲတွင် `"typecheck": "tsc --noEmit"` ဟု ရေးထားလျှင် `npm run typecheck` သည် npm ၏ PATH အလိုက် local binary ကို ခိုင်မာစွာ သုံးသည်။ CI သည်လည်း `npm ci` ပြီးနောက် ထို command ကိုသာ ခေါ်ရသည်။

| နည်းလမ်း | version ထိန်းချုပ်မှု | CI နှင့် ကိုက်ညီမှု | အကြံပြုချက် |
|---|---|---|---|
| global `npm install -g typescript` | မရနိုင် — စက်တစ်လုံးစီ ကွဲသည် | CI image ပေါ် မူတည်သည် | မသုံးရ |
| local devDependency နှင့် `npx tsc` | `package.json` က သတ်မှတ်သည် | repo နှင့် တူညီသည် | ဤ course သုံးသော နည်းလမ်း |
| `tsc` ကို PATH မှ တိုက်ရိုက် ခေါ်ခြင်း | PATH ပေါ် မူတည်သည် | မသေချာ | မသုံးရ |

version ကို `package.json` တွင် lock လုပ်ထားရမည်။ `package-lock.json` နှင့် တွဲဖက်၍ CI သည် developer စက်နှင့် တူညီသော compiler ကို သုံးနိုင်သည်။ TypeScript ၏ patch release များသည် စစ်ဆေးမှုကို ပိုမို တင်းကြပ်နိုင်သောကြောင့် version အသစ်ကို ရည်ရွယ်ချက်ရှိရှိ မြှင့်ရမည်။

## ၃။ tsconfig.json ၏ အစိတ်အပိုင်းများ

`tsc` ကို argument မပါဘဲ run လျှင် current directory ရှိ `tsconfig.json` ကို ဖတ်သည်။ အခြား ဖိုင်ကို သတ်မှတ်လိုလျှင် `tsc -p apps/api/tsconfig.json` ဟု ပေးသည်။ ဖိုင်တွင် အဓိက အပိုင်း လေးခု ရှိသည်။

| အပိုင်း | တာဝန် | ဥပမာ |
|---|---|---|
| `compilerOptions` | type checking နှင့် emit ပုံစံကို သတ်မှတ်သည် | `strict`, `outDir`, `noEmit`, `sourceMap` |
| `include` | ပါဝင်သော `.ts` ဖိုင်များကို glob ဖြင့် ရွေးသည် | `["src/**/*.ts"]` |
| `exclude` | `include` က ရွေးထားသော ဖိုင်များထဲမှ ဖယ်ရှားသည် | `["**/*.test.ts"]` |
| `extends` | အခြား config ဖိုင်မှ ဆက်ခံသည် | `"../../tsconfig.base.json"` |

```json
{
  "compilerOptions": {
    "target": "ES2022",
    "module": "NodeNext",
    "moduleResolution": "NodeNext",
    "strict": true,
    "rootDir": "src",
    "outDir": "dist",
    "sourceMap": true
  },
  "include": ["src/**/*.ts"],
  "exclude": ["**/*.test.ts"]
}
```

`include` နှင့် `exclude` သည် glob ပုံစံများ ဖြစ်သည်။ `**` သည် folder မည်မျှ နက်သည်ဖြစ်စေ ကိုက်ညီသည်။ `*` သည် folder တစ်ခုအတွင်းရှိ အမည်များနှင့်သာ ကိုက်ညီသည်။ `exclude` ကို မရေးလျှင် `outDir` နှင့် `node_modules` တို့ကို default အနေဖြင့် ဖယ်ထားသည်။

`exclude` သည် import graph ကို ဖြတ်တောက်ခြင်း မဟုတ်ပါ။ `exclude` ထဲ ထည့်ထားသော ဖိုင်ကို အခြား ပါဝင်သော ဖိုင်က `import` လုပ်ထားလျှင် `tsc` သည် ထို ဖိုင်ကို ဆက်စစ်ဆေးသည်။

```ts
// src/index.ts — src/lib/parse.ts ကို import လုပ်သည်
import { bad } from "./lib/parse.js";
console.log(bad);
// src/lib/parse.ts — exclude ထဲ ပါသော်လည်း import ခံထားရသည်
export const bad: number = "oops";
// → error TS2322: Type 'string' is not assignable to type 'number'.
```

ဤ behavior ကို စမ်းသပ်ရန် `src/lib/parse.ts` ကို `exclude` ထဲ ထည့်ပြီး `src/index.ts` မှ import လုပ်ကြည့်ခဲ့သည်။ error သည် `src/lib/parse.ts` တွင် ပေါ်လာသည်။ ဆိုလိုသည်မှာ import ခံရသော ဖိုင်များသည် `include` စာရင်းထဲ မပါသော်လည်း type checking ခံရသည်။

## ၄။ compile loop — `.ts` မှ `dist/*.js` ထိ

```ts
// src/index.ts
type Order = { id: string; total: number };

export function receipt(order: Order): string {
  return `${order.id}: ${order.total}`;
}

console.log(receipt({ id: "A-1", total: 25 }));
// → A-1: 25
```

`npx tsc` ကို run လျှင် `outDir` အောက်တွင် ဖိုင် နှစ်ခု ရသည် — `dist/index.js` နှင့် `dist/index.js.map`။ emit လုပ်ထားသော ဖိုင်တွင် type ကြေငြာချက် လုံးဝ မပါတော့ပါ။

```js
// dist/index.js
export function receipt(order) {
    return `${order.id}: ${order.total}`;
}
console.log(receipt({ id: "A-1", total: 25 }));
// → A-1: 25
```

`node dist/index.js` ဖြင့် run ကြည့်လျှင် `A-1: 25` ထွက်သည်။ emit လုပ်ထားသော ဖိုင်သည် ရိုးရိုး JavaScript ဖြစ်သည် — TypeScript runtime မလိုပါ။

App များတွင် bundler (Vite, Next.js) က ဖိုင်များကို ပြောင်းပေးပြီး `tsc` ကို type check အတွက်သာ သုံးသည်။ ထို အခါ `noEmit: true` ကို သုံးသည်။ `npx tsc --noEmit` သည် ဖိုင်များ မရေးဘဲ စစ်ဆေးပြီး error မရှိလျှင် exit code 0 ဖြင့် ပြီးဆုံးသည်။

```bash
npx tsc --noEmit
# → (output မရှိ, exit code 0)
```

**Figure 1 — `.ts` ဖိုင်မှ `dist/*.js` ထိ compile loop**

```mermaid
flowchart LR
  A["src/**/*.ts"] --> B["tsconfig.json ဖတ်ခြင်း"]
  B --> C["tsc type check"]
  C -->|"error"| D["compile error<br/>emit မလုပ်ရ"]
  C -->|"ok"| E["type erasure"]
  E --> F["dist/*.js + *.js.map"]
  F --> G["node dist/index.js"]
```

ပုံရှင်းလင်းချက်။ ဤပုံသည် ဖိုင်တစ်ခု ရေးပြီး run နိုင်သည့် အထိ ဖြတ်သော အဆင့်များကို ပြသည်။ `src/**/*.ts` နှင့် ကိုက်ညီသော ဖိုင်များကို `tsconfig.json` က ရွေးသည်။ `tsc` သည် type ကို စစ်ပြီး error ရှိလျှင် ဘယ်ဘက်လမ်းကြောင်းဖြင့် ရပ်သွားသည် — JavaScript ဖိုင် မထုတ်ပါ။ error မရှိလျှင် type များကို ဖျက်လိုက်ပြီး `.js` နှင့် ၎င်း၏ map ဖိုင်ကို `outDir` အောက်တွင် ရေးသည်။ နောက်ဆုံးအဆင့်တွင်သာ Node က ထို JavaScript ကို run သည်။

## ၅။ sourceMap နှင့် stack trace ကို `.ts` လိုင်းသို့ ပြန်ချိတ်ခြင်း

`sourceMap: true` သည် `dist/index.js.map` ကို ထုတ်ပြီး ထို map ထဲတွင် `../src/index.ts` ကဲ့သို့ မူရင်း ဖိုင် လမ်းကြောင်း ပါသည်။ map မရှိလျှင် error stack သည် emit လုပ်ထားသော JavaScript လိုင်းနံပါတ်ကိုသာ ပြသည်။

```ts
// src/fail.ts
type Order = { id: string; total: number };

function totalOf(order: Order): number {
  return order.total;
}

export function run(): number {
  const order: Order = { id: "A-1", total: 25 };
  throw new Error(`order ${order.id} failed: ${totalOf(order)}`);
}

run();
```

```bash
node dist/fail.js
# → at run (file:///.../dist/fail.js:6:11)

node --enable-source-maps dist/fail.js
# → at run (file:///.../src/fail.ts:9:9)
```

`sourceMap` ဖိုင်ကို ထုတ်ထားရုံဖြင့် Node သည် stack trace ကို အလိုအလျောက် မပြောင်းပေးပါ။ `--enable-source-maps` (သို့မဟုတ် `NODE_OPTIONS=--enable-source-maps`) ကို ပေးရမည်။ ထိုအခါ error ဖြစ်သော လိုင်းနံပါတ်သည် မူရင်း `.ts` ဖိုင်နှင့် ကိုက်ညီသည် — ဖွံ့ဖြိုးရေး အတွင်း debug လုပ်ရန် များစွာ လွယ်ကူသည်။

## ၆။ monorepo — `extends` ဖြင့် စည်းမျဉ်း မျှဝေခြင်း

repo တွင် app နှစ်ခု ရှိလျှင် tsconfig နှစ်ခုစလုံးတွင် `strict`, `target`, `moduleResolution` တို့ကို ထပ်ရေးရမည်။ တစ်ခုတွင် ပြောင်းလျှင် အခြားတစ်ခု လွတ်သွားနိုင်သည်။ `extends` က root ရှိ base config ကို ဆက်ခံခွင့်ပြုသည်။

```json
// tsconfig.base.json
{
  "compilerOptions": {
    "target": "ES2022",
    "module": "NodeNext",
    "moduleResolution": "NodeNext",
    "strict": true,
    "noEmit": true,
    "skipLibCheck": true
  }
}
```

```json
// apps/api/tsconfig.json
{
  "extends": "../../tsconfig.base.json",
  "compilerOptions": {
    "rootDir": "src",
    "outDir": "dist",
    "noEmit": false
  },
  "include": ["src/**/*.ts"]
}
```

`extends` ၏ စည်းမျဉ်းမှာ `compilerOptions` ကို key တစ်ခုချင်း ပေါင်းခြင်း ဖြစ်ပြီး child ၏ တန်ဖိုးက base ကို override လုပ်သည်။ `include`, `exclude` ကဲ့သို့ top-level array များကို child က အစားထိုးသည်။ ရလဒ်ကို `--showConfig` ဖြင့် စစ်နိုင်သည်။

```bash
npx tsc -p apps/api/tsconfig.json --showConfig
# → {
#     "compilerOptions": {
#       "module": "nodenext",
#       "moduleResolution": "nodenext",
#       "noEmit": false,
#       "outDir": "./dist",
#       "rootDir": "./src",
#       "skipLibCheck": true,
#       "strict": true,
#       "target": "es2022",
#       "moduleDetection": "force"
#     },
#     "files": ["./src/index.ts"],
#     "include": ["src/**/*.ts"],
#     "exclude": ["…/apps/api/dist"]
#   }
```

ရလဒ်တွင် `noEmit` သည် `false` ဖြစ်နေသည် — child ၏ တန်ဖိုး ဖြစ်သည်။ `strict` နှင့် `skipLibCheck` သည် base မှ ဆက်ခံလာသည်။ `exclude` ထဲတွင် outDir ၏ လမ်းကြောင်းကို `tsc` က အလိုအလျောက် ထည့်ထားသည်။

**Figure 2 — `extends` ဖြင့် base config ကို ဆက်ခံပြီး ရလဒ် ဖိုင်ထုတ်သည့် အစီအစဉ်**

```mermaid
flowchart TD
  A["tsconfig.base.json<br/>strict, target, moduleResolution"] --> B["apps/api/tsconfig.json<br/>extends ../../tsconfig.base.json"]
  B --> C["compilerOptions ကို key အလိုက် ပေါင်းသည်"]
  C --> D["child ၏ တန်ဖိုးက base ကို override"]
  B --> E["include / exclude ကို child က အစားထိုးသည်"]
  D --> F["tsc -p apps/api/tsconfig.json"]
  E --> F
  F --> G["apps/api/dist"]
```

ပုံရှင်းလင်းချက်။ ဤပုံသည် monorepo တွင် config နှစ်ခု ပေါင်းစည်းပုံကို ပြသည်။ `apps/api/tsconfig.json` သည် `tsconfig.base.json` ကို `extends` ဖြင့် ခေါ်သည်။ `compilerOptions` ထဲရှိ key တစ်ခုချင်းကို ပေါင်းပြီး child ၏ တန်ဖိုးက base ကို override လုပ်သည်။ `include` နှင့် `exclude` ကဲ့သို့ array များကိုမူ child က အစားထိုးသည်။ ရလဒ် config ဖြင့် `tsc -p` ကို run သောအခါ `apps/api/dist` ထဲတွင် JavaScript ဖိုင်များ ရသည်။

## ၇။ သတိပြုရန်

1. TypeScript 7.0.2 တွင် `outDir` နှင့် `include` ကို ရေးထားလျှင် `rootDir` ကို explicit သတ်မှတ်ရမည်။ မသတ်မှတ်လျှင် error ထွက်သည် —

   ```bash
   npx tsc
   # → error TS5011: The common source directory of 'tsconfig.json' is './src'. The 'rootDir' setting must be explicitly set to this or another path to adjust your output's file layout.
   ```

2. `tsc` ကို ဖိုင်အမည်နှင့် ခေါ်လျှင် `tsconfig.json` ကို မဖတ်တော့ပါ (TS5112)။ Project အတွင်း `npx tsc` သို့မဟုတ် `npx tsc -p <path>` ကိုသာ သုံးရမည်။
3. `noEmit: true` သည် စစ်ဆေးမှုကို မရပ်စေပါ။ error ရှိလျှင် exit code သည် 0 မဟုတ်သောကြောင့် CI gate အဖြစ် သုံးနိုင်သည်။
4. `exclude` ထဲ ထည့်ထားသော်လည်း အခြား ဖိုင်က import လုပ်ထားသော ဖိုင်သည် စစ်ဆေးခံရသည်။
5. `sourceMap` ကို ထုတ်ထားရုံဖြင့် stack trace မပြောင်းပါ — Node တွင် `--enable-source-maps` လိုသည်။ production တွင် map ဖိုင်များကို public မဖြစ်စေရန် သတိထားရမည်။
6. `skipLibCheck: true` သည် `node_modules` ရှိ `.d.ts` ဖိုင်များကို မစစ်ဘဲ ချန်သည်။ CI ကို မြန်စေသော်လည်း library type အမှားများကို ဖုံးကွယ်နိုင်သည်။

## ၈။ ကိုယ်တိုင် စစ်ဆေးရန်

**မေးခွန်း 1** — `npm install -g typescript` ကို မသုံးသင့်သော အကြောင်းရင်းမှာ အဘယ်နည်း။

**အဖြေ** — version ကို repo က မထိန်းချုပ်နိုင်သောကြောင့် developer စက်နှင့် CI တွင် compiler မတူနိုင်ပါ။ error message နှင့် စစ်ဆေးမှု ရလဒ်များ ကွဲသွားသည်။

**မေးခွန်း 2** — `include` နှင့် `exclude` ၏ ကွာခြားချက်မှာ အဘယ်နည်း။

**အဖြေ** — `include` က စစ်ဆေးမည့် ဖိုင်များကို ရွေးသည်။ `exclude` က ထို စာရင်းထဲမှ ဖယ်ရှားသည်။ import ခံရသော ဖိုင်ကို `exclude` ဖြင့် မဖယ်နိုင်ပါ။

**မေးခွန်း 3** — `noEmit: true` နှင့် `tsc --noEmit` သည် ဘာလုပ်သနည်း။

**အဖြေ** — ဖိုင် မရေးဘဲ type ကို စစ်ဆေးသည်။ error ရှိလျှင် exit code သည် 0 မဟုတ်သောကြောင့် CI တွင် merge gate အဖြစ် သုံးနိုင်သည်။

**မေးခွန်း 4** — `sourceMap: true` ထုတ်ထားသော်လည်း stack trace တွင် `.ts` လိုင်း မပြလျှင် ဘာလုပ်ရမည်။

**အဖြေ** — Node ကို `--enable-source-maps` ဖြင့် run ရမည်။ map ဖိုင်သည် `.js` ဖိုင်ဘေးတွင် ရှိရမည်။

**မေးခွန်း 5** — child config သည် base ၏ `compilerOptions.strict` ကို မထပ်ရေးဘဲ `target` ကိုသာ ပြောင်းလျှင် ရလဒ်မှာ အဘယ်နည်း။

**အဖြေ** — key တစ်ခုချင်း ပေါင်းသောကြောင့် `strict` သည် base မှ ဆက်ခံပြီး `target` သည် child ၏ တန်ဖိုး ဖြစ်သည်။

## AI နှင့် ဆက်စပ်မှု (AI Connection)

MCP server project များသည် ဤ module တွင် လေ့လာသော `tsconfig.json` ပုံစံကိုပင် သုံးသည်။ Node.js ပေါ်တွင် run သော server ဖြစ်သဖြင့် `"module": "NodeNext"` နှင့် `"moduleResolution": "NodeNext"` သည် ပုံမှန် ရွေးချယ်မှု ဖြစ်သည် — import လမ်းကြောင်းနှင့် extension စည်းမျဉ်းကို Node ၏ အပြုအမူနှင့် ကိုက်ညီစေသည်။ `"strict": true` သည် tool handler များ၏ parameter နှင့် return type များကို တင်းကျပ်စွာ စစ်ဆေးပေးသည်။ CI တွင် `tsc --noEmit` ကို merge gate အဖြစ် သုံးပြီး ဖိုင် မထုတ်ဘဲ type error ကို တားဆီးသည်။ `sourceMap` ဖွင့်ထားလျှင် `--enable-source-maps` ဖြင့် stack trace ကို `.ts` လိုင်းသို့ ပြန်ချိတ်နိုင်သဖြင့် transport error များကို debug လုပ်ရာတွင် အထောက်အကူ ဖြစ်သည်။ Monorepo အတွင်း server နှင့် client package များသည် `extends` ဖြင့် အခြေခံ စည်းမျဉ်းကို မျှဝေနိုင်သည်။

## Technical review notes

- AceDevHub သင်ခန်းစာတွင် "Running tsc with no filename argument reads tsconfig.json from the current directory (or -p path/to/tsconfig)" ဟု ဖော်ပြထားသည်မှာ မှန်ကန်သည်။
- TypeScript 7.0.2 တွင် ဖိုင်အမည်ပေး၍ run လျှင် TS5112 error ထွက်သည်။ TypeScript 5.x တွင် ထို error မရှိဘဲ tsconfig ကို တိတ်ဆိတ်စွာ လျစ်လျူရှုခဲ့သည်။ version အလိုက် ကွာခြားနိုင်သောကြောင့် "needs verification" အဖြစ် မှတ်ထားရမည်။
- `--showConfig` ၏ ရလဒ်ကို ဤ စက်တွင် run ပြီး ရေးထားသည်။ `exclude` ထဲတွင် `outDir` ၏ absolute path ပါဝင်သည်ကို တွေ့ရသည်။
- TypeScript 7.0.2 တွင် `outDir` နှင့်အတူ `rootDir` ကို explicit သတ်မှတ်ရမည်ဖြစ်ပြီး မသတ်မှတ်လျှင် TS5011 ထွက်သည်။ ဤ course ၏ root `tsconfig.json` တွင် `noEmit: true` ဖြစ်သောကြောင့် `rootDir` မလိုပါ။
- `tsc --version` ၏ ရလဒ် (Version 7.0.2) နှင့် error code များ (TS5112, TS5011, TS2322) ကို run ပြီး အတည်ပြုထားသည်။ error message စာသားသည် version အလိုက် အနည်းငယ် ကွဲနိုင်သည်။
- ဤ repo ၏ `tsconfig.json` တွင် `erasableSyntaxOnly: true` ပါသည်။ ထို့ကြောင့် `enum`, `namespace`, constructor parameter property များ မသုံးရပါ။ Node ၏ type stripping ဖြင့် `lab.ts` ကို တိုက်ရိုက် run နိုင်ရန် လိုအပ်သော ကန့်သတ်ချက် ဖြစ်သည်။

## References & Further Reading

- AceDevHub — Setting Up TypeScript — https://acedevhub.com/learn/typescript/setting-up-typescript
- TypeScript Handbook — tsconfig.json — https://www.typescriptlang.org/docs/handbook/tsconfig-json.html
- TypeScript Reference — Compiler Options — https://www.typescriptlang.org/tsconfig
- TypeScript Handbook — Using the Compiler (tsc CLI) — https://www.typescriptlang.org/docs/handbook/using-the-compiler.html
- Node.js — CLI `--enable-source-maps` — https://nodejs.org/api/cli.html#--enable-source-maps
