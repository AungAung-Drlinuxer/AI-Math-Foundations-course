# Module 16 — tsconfig နှင့် Compiler Options

> Source lesson — https://acedevhub.com/learn/typescript/tsconfig-and-compiler-options
> ရည်ညွှန်း — TypeScript TSConfig Reference, "What is a tsconfig.json"

`tsconfig.json` သည် codebase နှင့် `tsc` အကြား စာချုပ် ဖြစ်သည် — မည်သည့် ဖိုင်
ပါဝင်မည်၊ import များ မည်သို့ ဖြေရှာမည်၊ checker မည်မျှ တင်းကျပ်မည်ကို ဆုံးဖြတ်သည်။
config နှစ်နေရာ မကိုက်ညီလျှင် "editor တွင် မှန်၍ CI တွင် မှား" သော အခြေအနေ
ဖြစ်ပေါ်သည်။ ဤ module တွင် ဖိုင် ရွေးချယ်မှု၊ compiler option များ၏ အကျိုးသက်ရောက်မှု၊
`extends` နှင့် `paths` ကို လေ့လာမည်။

## ၁။ ပြဿနာ — `include` မရှိသော project တွင် မလိုအပ်သော ဖိုင် ပါဝင်လာသည်

`include` နှင့် `files` မရှိလျှင် `tsc` သည် tsconfig ရှိရာ folder အောက်ရှိ `.ts`
အားလုံးကို ယူသည် — `node_modules` နှင့် `outDir` မှလွဲ၍။ `outDir: "dist"` ထားသော
project တွင် `npx tsc --showConfig` က `files` ကို `./a.ts`, `./scripts/e.ts`,
`./sub/b.ts` ဟု ပြသည် — `dist/d.ts` နှင့် `node_modules/pkg/c.ts` မပါဝင်ပါ။
ထို မပါဝင်ခြင်းသည် default `exclude` (`node_modules`, `bower_components`,
`jspm_packages`, `outDir`) ၏ အကျိုးသက်ရောက်မှု ဖြစ်သည်။ သို့သော် စမ်းသပ်ရန်
ထားခဲ့သော `scripts/e.ts` ပါလာခြင်းသည် မတော်တဆမှု ဖြစ်သည်။ ဒုတိယ ပြဿနာမှာ
`paths` alias ဖြစ်သည် — `tsc` က ဖြေရှာနိုင်သော်လည်း bundler က မသိလျှင်
"compile အောင်မြင်၍ run မရ" ဖြစ်လာသည်။

## ၂။ tsconfig ၏ နှစ်အလွှာ — ဖိုင် ရွေးချယ်ခြင်း နှင့် compiler option

top-level field များမှာ `files`, `include`, `exclude` (မည်သည့် ဖိုင် ပါဝင်မည်)၊
`compilerOptions` (မည်သို့ စစ်ဆေးမည်၊ မည်သို့ ထုတ်မည်)၊ `extends` (စည်းမျဉ်း
အမွေခံခြင်း) နှင့် `references` (project reference များ) ဖြစ်သည်။

| Compiler option | အကျိုးသက်ရောက်မှု |
|---|---|
| `target` | ထုတ်မည့် JavaScript syntax အဆင့် — TS 7.0.2 တွင် `es5` ဖယ်ရှားထားသည် (TS5108) |
| `module`, `moduleResolution` | output module format နှင့် import ဖြေရှာပုံ — `NodeNext` နှစ်ခုကို တွဲသည် |
| `strict` | strict family flag အားလုံး (module 17) |
| `noEmit` | `.js` မထုတ်ဘဲ type check သာ — bundler က transpile လုပ်သော app အတွက် |
| `declaration` | `.d.ts` ထုတ်သည် — library အတွက် |
| `skipLibCheck` | `node_modules` ၏ `.d.ts` ကို မစစ် — CI အမြန်ဆုံးရန် |
| `paths` | import specifier ကို ဖိုင် path သို့ ချိတ် — bundler alias နှင့် တူရမည် |
| `baseUrl` | resolution root — TS 7.0.2 တွင် ဖယ်ရှားပြီး (TS5102) |
| `erasableSyntaxOnly` | runtime အကျိုးသက်ရောက်မှုရှိသော syntax (`enum`, `namespace`) ကို တားသည် |

## ၃။ ဖိုင် ရွေးချယ်ခြင်း — `files`, `include`, `exclude` စည်းမျဉ်းများ

- **`files`** — path အတိအကျ စာရင်း။ ဖိုင်မရှိလျှင် error ဖြစ်သည်။ `exclude` က
  `files` ကို မသက်ရောက်ပါ။
- **`include`** — glob array။ tsconfig ရှိရာ folder မှ တွက်သည်။ `files` ရှိပြီး
  `include` မရှိလျှင် `include` သည် ဗလာဖြစ်သည်။
- **`exclude`** — glob array။ `include` ၏ ရလဒ်ကိုသာ စစ်ထုတ်သည်။
- glob တွင် `*` သည် segment တစ်ခုအတွင်း မည်သည့်စာလုံးမဆို၊ `**` သည် အဆင့်မည်မျှမဆို
  (သုည အဆင့်ပါ)၊ `?` သည် စာလုံးတစ်လုံးကို ကိုက်သည်။ wildcard မပါသော စာရင်း
  (ဥပမာ `dist`) သည် folder တစ်ခုလုံးကို ကိုယ်စားပြုသည်။

**Figure 1 — `files`, `include`, `exclude` ဖြင့် ဖိုင် ပါဝင်/မပါဝင် ဆုံးဖြတ်ခြင်း**

```mermaid
flowchart LR
  A["ဖိုင် path"] --> B{"files စာရင်းထဲ ရှိသလား"}
  B -->|"ရှိသည်"| C["program ထဲ ပါဝင်သည်<br/>exclude မသက်ရောက်"]
  B -->|"မရှိ"| D{"include နှင့် ကိုက်သလား"}
  D -->|"မကိုက်"| E["မပါဝင်"]
  D -->|"ကိုက်သည်"| F{"exclude နှင့် ကိုက်သလား"}
  F -->|"ကိုက်သည်"| E
  F -->|"မကိုက်"| G["program ထဲ ပါဝင်သည်"]
```

ပုံရှင်းလင်းချက်။ ဖိုင် တစ်ခု ပါဝင်/မပါဝင်ကို အဆင့်သုံးဆင့်ဖြင့် စစ်သည်။ `files`
စာရင်းထဲ ရှိလျှင် `exclude` ကို မစစ်ဘဲ ပါဝင်သည်။ မရှိလျှင် `include` နှင့်
ကိုက်မကိုက် စစ်ပြီး၊ ကိုက်လျှင် `exclude` နှင့် မကိုက်မှသာ ပါဝင်သည်။ `exclude`
သည် `include` ၏ ရလဒ်ကို စစ်ထုတ်သော ကိရိယာ ဖြစ်ပြီး `files` ကို မထိန်းချုပ်ပါ။

`modules/**/*.ts` glob ကို regex အဖြစ် ပြပြီး စမ်းသပ်နိုင်သည်။

```ts
// include-demo.ts
const pattern = /^modules\/(?:[^/]+\/)*[^/]*\.ts$/;

for (const file of ["modules/16_tsconfig/lab.ts", "modules/lab.ts", "modules/16_tsconfig/lab.js"]) {
  console.log(file, "→", pattern.test(file));
}
// → modules/16_tsconfig/lab.ts → true
// → modules/lab.ts → true
// → modules/16_tsconfig/lab.js → false
```

`(?:[^/]+\/)*` သည် သုည သို့မဟုတ် ပို၍ folder segment ကို ကိုက်သဖြင့် `modules/lab.ts`
နှင့် `modules/16_tsconfig/lab.ts` နှစ်ခုလုံး ကိုက်သည်။ `modules/*.ts` သည်
အဆင့်တစ်ခုတည်းသာ ကိုက်သည်။

## ၄။ `extends` — စည်းမျဉ်းကို မျှဝေခြင်း

- `extends` ၏ relative path ကို **ထို config ဖိုင် တည်ရှိရာ folder** မှ တွက်သည်။
- `compilerOptions` ကို **option တစ်ခုချင်း** merge လုပ်သည်။ object တန်ဖိုးရှိသော
  option (`paths`) ကို deep merge မလုပ်ဘဲ **အစားထိုး** သည်။
- `include`, `exclude`, `files` ကဲ့သို့ array ကိုလည်း child ရှိလျှင် အစားထိုးသည်။
  မရေးထားလျှင် base ၏ တန်ဖိုး ဆက်ရှိသည်။

**Figure 2 — `extends` chain ကို ဖြေရှာပြီး option များ ပေါင်းစည်းပုံ**

```mermaid
flowchart TD
  A["tsconfig.app.json<br/>extends: ./tsconfig.base.json"] --> C["compilerOptions ကို<br/>option တစ်ခုချင်း merge"]
  B["tsconfig.base.json<br/>target, module, strict: false"] --> C
  C --> D["include / exclude / files<br/>child ရှိလျှင် အစားထိုး"]
  D --> E["resolved config<br/>strict: true, paths မှာ child စာရင်းသာ"]
  E --> F["tsc checker နှင့် editor"]
  E --> G["tsc --showConfig ဖြင့် စစ်နိုင်သည်"]
```

ပုံရှင်းလင်းချက်။ `tsconfig.app.json` က `extends` ဖြင့် base ဖိုင်ကို ညွှန်းသည်။ `tsc`
သည် base ၏ `compilerOptions` ကို ဖတ်ပြီး child ၏ option များဖြင့် တစ်ခုချင်း
override လုပ်သည်။ ထို့နောက် top-level array များကို child ရှိလျှင် အစားထိုးပြီး
resolved config ကို checker နှင့် editor က သုံးသည်။ `--showConfig` သည် ထို resolved
ရလဒ်ကို ပြသသဖြင့် CI နှင့် editor ၏ ကွာခြားမှုကို ရှာရာတွင် အသုံးဝင်သည်။

`tsconfig.app.json` သည် `tsconfig.base.json` (target ES2022, module နှင့်
moduleResolution NodeNext, strict: false, paths `@/*` → `./src/*`, `@lib/*` → `./lib/*`)
ကို extends လုပ်ပြီး
`compilerOptions` တွင် `strict: true`, `noEmit: true`, `paths: { "@/*": ["./app/*"] }`
ကို override လုပ်သည်။ `include` ကို `["app/**/*.ts"]` ဟု ပြောင်းထားသည်။

```bash
npx tsc --showConfig -p tsconfig.app.json | sed -n '1,14p'
# → {
# →     "compilerOptions": {
# →         "module": "nodenext",
# →         "moduleResolution": "nodenext",
# →         "noEmit": true,
# →         "paths": {
# →             "@/*": [
# →                 "./app/*"
# →             ]
# →         },
# →         "strict": true,
# →         "target": "es2022",
# →         "moduleDetection": "force"
# →     },
```

`paths` ထဲတွင် `@/*` တစ်ခုသာ ရှိတော့သည် — base ၏ object တစ်ခုလုံးကို child က
အစားထိုးလိုက်ခြင်း ဖြစ်သည်။ `files` စာရင်းတွင် `./app/b.ts` တစ်ခုသာ ပါသည် —
`include` ကို child က အစားထိုးလိုက်သဖြင့် `src` အောက်ရှိ ဖိုင်များ မပါတော့ပါ။
`exclude` ကို child မရေးထားသဖြင့် base ၏ တန်ဖိုး ဆက်ရှိသည်။
`moduleDetection: "force"` သည် tsconfig တွင် မရေးထားသော်လည်း TS 7.0.2 က default
အဖြစ် ပြသသော option ဖြစ်သည်။

## ၅။ `target`, `module`, `moduleResolution` — မကိုက်ညီသော သတ်မှတ်ချက်များ

- `target` သည် ထုတ်မည့် syntax အဆင့်ဖြစ်သည်။ TS 7.0.2 တွင် `es5` ကို ဖယ်ရှားထား
  သဖြင့် `"target": "ES5"` သည် TS5108 error ဖြစ်သည်။ `es2015` အထက်နှင့် `esnext`
  ကို လက်ခံသည်။
- `module` နှင့် `moduleResolution` သည် တွဲဖက် ရမည်။ `NodeNext` နှစ်ခုကို တွဲသည်။
  `module: NodeNext` နှင့် `moduleResolution: bundler` ကို တွဲလျှင် TS5095 နှင့်
  TS5109 ထွက်သည်။ `moduleResolution: nodenext` ကို `module: commonjs` နှင့်
  တွဲလျှင် TS5110 ထွက်သည်။ `bundler` သည် `module` ကို `preserve`, `commonjs`,
  သို့မဟုတ် `es2015` အထက် ဖြစ်ရမည်။
- `emitDeclarationOnly` သည် `declaration` (သို့မဟုတ် `composite`) နှင့် တွဲရမည် —
  မတွဲလျှင် TS5069 ထွက်သည်။ `allowImportingTsExtensions` သည် `noEmit`,
  `emitDeclarationOnly`, သို့မဟုတ် `rewriteRelativeImportExtensions` တစ်ခုခုနှင့်
  တွဲရမည် — မတွဲလျှင် TS5096 ထွက်သည်။

`src/app.ts` (`export const answer: number = 42;`) ရှိသော project တွင် run ကြည့်သည်။
`tsconfig.json` ရှိသော folder တွင် ဖိုင် path ကို command line မှ ပေးလျှင် TS 7.0.2 က
TS5112 ထုတ်သဖြင့် `--ignoreConfig` ကို ထည့်ထားသည်။

```bash
npx tsc --noEmit src/app.ts
# → error TS5112: tsconfig.json is present but will not be loaded if files are specified on commandline. Use '--ignoreConfig' to skip this error.

npx tsc --ignoreConfig --noEmit --emitDeclarationOnly src/app.ts
# → error TS5069: Option 'emitDeclarationOnly' cannot be specified without specifying option 'declaration' or option 'composite'.
```

## ၆။ `paths` နှင့် `baseUrl` — import specifier ကို ဖိုင် path သို့ ချိတ်ခြင်း

`paths` သည် `@/components/Button` ကဲ့သို့သော alias ကို ဖိုင် path သို့ ချိတ်သည်။ `*`
ပါသော pattern တွင် specifier ၏ ကိုက်ညီသော အပိုင်းကို target ထဲရှိ `*` နေရာတွင်
အစားထိုးသည်။ TS 7.0.2 တွင် target များသည် **relative** (`./` သို့မဟုတ် `../` ဖြင့်
စ) ဖြစ်ရမည် — `"src/*"` ဟု ရေးလျှင် TS5090 ထွက်သည်။ `baseUrl` ကို TS 7.0.2 တွင်
ဖယ်ရှားပြီး (TS5102) ဖြစ်သည်။ tsc ကိုယ်တိုင် `"paths": { "*": ["./src/*"] }` ဖြင့်
အစားထိုးရန် အကြံပြုသည်။ TS 5.x ကာလက `baseUrl` သည် resolution root ဖြစ်ခဲ့သဖြင့်
version ကွဲလျှင် ဤ အပိုင်း ကွဲနိုင်သည်။

`"paths": { "@/*": ["./src/lib/*"] }` နှင့် `app/main.ts` ၏ `import { add } from "@/math"`
(`src/lib/math.ts` တွင် `add` ရှိသည်) ကို `npx tsc --noEmit -p tsconfig.json` ဖြင့်
စစ်လျှင် error မရှိဘဲ exit 0 ဖြစ်သည်။ alias ဖြေရှာပုံကို function အနေဖြင့်
ရေးပြီး run ကြည့်နိုင်သည်။

```ts
// paths-demo.ts — `*` ပါသော pattern များအတွက်
const paths: Record<string, string[]> = { "@/*": ["./src/*"], "@lib/*": ["./lib/*"] };

function resolve(specifier: string): string | null {
  for (const [pattern, targets] of Object.entries(paths)) {
    const prefix = pattern.slice(0, -1);
    if (!pattern.endsWith("*") || !specifier.startsWith(prefix)) continue;
    return targets[0].replace("*", specifier.slice(prefix.length)).replace(/^\.\//, "");
  }
  return null;
}

console.log(resolve("@/components/Button"));
console.log(resolve("@lib/math"));
console.log(resolve("react"));
// → src/components/Button
// → lib/math
// → null
```

`@components/Button` သည် `@/*` pattern နှင့် မကိုက်ပါ — pattern ၏ prefix မှာ `@/`
ဖြစ်သဖြင့် slash မပါသော specifier ကို မကိုက်သည်။ `paths` သည် `tsc` ၏ import
resolution ကိုသာ သက်ရောက်သည် — emit လုပ်သော `.js` ထဲတွင် specifier ကို
မပြောင်းပါ။ ထို့ကြောင့် Vite သို့မဟုတ် webpack ၏ alias setting ကို `paths` နှင့်
တူညီအောင် ထားရမည်။ နှစ်နေရာ ကွဲလျှင် editor တွင် error မရှိဘဲ build တွင်
မအောင်မြင်ခြင်း ဖြစ်နိုင်သည်။

## ၇။ application config နှင့် library config

**Application** — bundler က transpile လုပ်ပြီး `tsc` က type check သာ လုပ်သဖြင့်
`noEmit: true` ထားသည်။ ဤ course ၏ root `tsconfig.json` တွင် `noEmit`, `strict`,
`module: NodeNext`, `moduleResolution: NodeNext`, `target: ES2022`,
`erasableSyntaxOnly` တို့ ပါသည်။ `erasableSyntaxOnly` သည် `enum`, `namespace`,
parameter property ကဲ့သို့ runtime အကျိုးသက်ရောက်မှုရှိသော syntax ကို တားသဖြင့် Node
၏ type stripping ဖြင့် ဖိုင် ကို တိုက်ရိုက် run နိုင်သည်။

**Library** — consumer များအတွက် `.d.ts` ထုတ်ရမည်ဖြစ်သဖြင့် `declaration: true`
နှင့် `noEmit: false` ကို သုံးပြီး `outDir` ကို `dist` စသည်ဖြင့် သတ်မှတ်သည်။
package များစွာ ရှိသော monorepo တွင် `composite: true` နှင့် project reference များဖြင့်
build အစဉ်ကို သတ်မှတ်နိုင်သည်။ `skipLibCheck: true` သည် CI ကို မြန်စေသော်လည်း
dependency ၏ type အမှားများကို မမြင်ရပါ။

## ၈။ သတိပြုရန်

1. **`paths` ကို bundler နှင့် တွဲစစ်ပါ။** `tsc` က ဖြေရှာနိုင်ခြင်းသည် runtime တွင်
   ဖြေရှာနိုင်ခြင်းကို မဆိုလိုပါ။
2. **`extends` သည် shallow merge ဖြစ်သည်။** object option နှင့် array ကို child က
   အစားထိုးသည်။ base ၏ အစိတ်အပိုင်းကို ဆက်လိုလျှင် child တွင် အပြည့်အစုံ
   ပြန်ရေးရမည်။
3. **`exclude` သည် အာမခံချက် မဟုတ်ပါ။** ပါဝင်သော ဖိုင်တစ်ခုက import လုပ်ထားသော
   ဖိုင်ကို `exclude` လုပ်ထားလျှင်လည်း program ထဲ ပါလာသည်။
4. **CI တွင် error ဖြစ်လျှင် `--showConfig` ကို အရင် run ပါ။** editor နှင့် CI က
   သုံးသော resolved config ကွာခြင်းကို တစ်ကြောင်းတည်း မြင်နိုင်သည်။
5. **version ကွဲလျှင် option ကွဲသည်။** `baseUrl` နှင့် `target: es5` သည် TS 7.0.2
   တွင် error ဖြစ်သည်။ upgrade လုပ်လျှင် `tsc --noEmit` ကို CI တွင် အရင် run ကြည့်ရမည်။

## ၉။ ကိုယ်တိုင် စစ်ဆေးရန်

**မေးခွန်း 1** — `files` နှင့် `include` ကွာခြားချက်ကို ဖော်ပြပါ။

**အဖြေ** — `files` သည် path အတိအကျ စာရင်းဖြစ်ပြီး ဖိုင်မရှိလျှင် error ဖြစ်သည်။
`exclude` က ၎င်းကို မသက်ရောက်ပါ။ `include` သည် glob ဖြစ်ပြီး `exclude` က
ရလဒ်ကို စစ်ထုတ်သည်။

**မေးခွန်း 2** — base ၏ `paths` ထဲတွင် pattern နှစ်ခု ရှိပြီး child က pattern
တစ်ခုသာ ရေးထားလျှင် ရလဒ်တွင် pattern မည်မျှ ရှိမည်နည်း။

**အဖြေ** — တစ်ခုတည်း ရှိမည်။ `paths` object တစ်ခုလုံးကို child က အစားထိုးသည်။
deep merge မလုပ်ပါ။

**မေးခွန်း 3** — `noEmit: true` နှင့် `declaration: true` ကို တွဲသုံးလျှင် ဘာဖြစ်မည်နည်း။

**အဖြေ** — TS 7.0.2 တွင် error မဖြစ်ပါ။ သို့သော် emit မလုပ်သဖြင့် `.d.ts` ဖိုင်
ထွက်မည် မဟုတ်ပါ။ library အတွက် `noEmit` ကို ဖယ်ရှားရမည်။

## ၁၀။ AI နှင့် ဆက်စပ်မှု (AI Connection)

MCP server project တစ်ခု စတင်တိုင်း `tsconfig.json` သည် ပထမဆုံး ရေးရမည့် ဖိုင် ဖြစ်သည်။ TypeScript MCP SDK သည် Node.js ပေါ်တွင် run သဖြင့် `module` နှင့် `moduleResolution` ကို `NodeNext` အဖြစ် သတ်မှတ်ပြီး `strict: true` ကို ဖွင့်ထားရမည် — SDK ၏ type များသည် strict mode အတွက် ရည်ရွယ် တည်ဆောက်ထားသောကြောင့် ဖြစ်သည်။ `target` ကို ES2022 အထက် ထားလျှင် Node ၏ native feature များနှင့် ကိုက်ညီသည်။ `include` တွင် server source folder ကိုသာ ထည့်ပြီး fixture များကို `exclude` လုပ်ခြင်းသည် ဤ module ၏ ဖိုင် ရွေးချယ်ခြင်း စည်းမျဉ်း အတိုင်း ဖြစ်သည်။ MCP Full Course ၏ module 01 တွင် ဤ config ပုံစံကို တိုက်ရိုက် အသုံးပြုမည် ဖြစ်သည်။

## Technical review notes

- run နိုင်သော နမူနာ အားလုံးကို TypeScript 7.0.2 နှင့် Node 26.10.0 တွင် run ပြီး
  ရလဒ်ကို စစ်ထားသည်။ `--showConfig` output များသည် ထို version ၏ အမှန်တကယ် output
  ဖြစ်သည်။
- AceDevHub သင်ခန်းစာတွင် ဖော်ပြထားသော `baseUrl` သည် TS 7.0.2 တွင် ဖယ်ရှားပြီး
  ဖြစ်သည် (TS5102)။ သင်ခန်းစာသည် TS 5.x အတွက် ရေးထားခြင်း ဖြစ်နိုင်သည် —
  version အလိုက် ကွာခြားမှုကို "needs verification" အဖြစ် မှတ်ထားရမည်။
- TS 5.x ၏ TS5095 message တွင် `preserve` နှင့် `es2015` အထက်သာ ပါသည်။ TS 7.0.2 ၏
  message တွင် `commonjs` ပါလာသည် — ထို version တွင် `moduleResolution: bundler`
  နှင့် `module: commonjs` ကို တွဲသုံးနိုင်သည် (စမ်းသပ်ပြီး)။ `target: es5` ကိုလည်း
  TS 7.0.2 တွင် ဖယ်ရှားထားသည် (TS5108)။
- `tsc --showConfig` output တွင် tsconfig ၌ မရေးထားသော `moduleDetection: "force"`
  ပါလာသည် — ၎င်းသည် TS 7.0.2 ၏ default ဖြစ်သည်။ `tsc --noEmit file.ts` ကို
  `tsconfig.json` ရှိသော folder တွင် run လျှင် TS5112 ထွက်သည် — ထို behaviour သည်
  TS 5.x တွင် မရှိခဲ့သဖြင့် needs verification အဖြစ် မှတ်ထားရမည်။

## References & Further Reading

- AceDevHub — tsconfig and Compiler Options —
  https://acedevhub.com/learn/typescript/tsconfig-and-compiler-options
- TypeScript TSConfig Reference — https://www.typescriptlang.org/tsconfig/
- What is a tsconfig.json —
  https://www.typescriptlang.org/docs/handbook/tsconfig-json.html
- Project References —
  https://www.typescriptlang.org/docs/handbook/project-references.html
- Node.js — Modules: TypeScript (type stripping) — https://nodejs.org/api/typescript.html
