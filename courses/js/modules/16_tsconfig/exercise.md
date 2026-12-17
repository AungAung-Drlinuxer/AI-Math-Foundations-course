# Module 16 — လေ့ကျင့်ခန်း

လေ့ကျင့်ခန်း တစ်ခုစီကို `modules/16_tsconfig/lab.ts` ထဲတွင် function တစ်ခုအဖြစ်
ရေးရမည်။ function အမည်နှင့် signature ကို သတ်မှတ်ထားသည့်အတိုင်း အတိအကျ
သုံးရမည်။ အောက်ပါ type များကို `lab.ts` ထဲတွင် ကိုယ်တိုင် ကြေငြာရမည်။

```ts
export type CompilerOptions = {
  target?: string;
  module?: string;
  moduleResolution?: string;
  strict?: boolean;
  noEmit?: boolean;
  declaration?: boolean;
  emitDeclarationOnly?: boolean;
  skipLibCheck?: boolean;
  allowImportingTsExtensions?: boolean;
  outDir?: string;
  rootDir?: string;
  baseUrl?: string;
  paths?: Record<string, string[]>;
};

export type TsConfig = {
  extends?: string;
  compilerOptions?: CompilerOptions;
  include?: string[];
  exclude?: string[];
  files?: string[];
};

export type FileSelection = {
  include: string[];
  exclude: string[];
  files: string[];
};
```

## Exercise 1 — `extends` chain ၏ compilerOptions ကို merge လုပ်ခြင်း

`exercise_1(configs: TsConfig[]): CompilerOptions` ဟူသည့် function ကို ရေးပါ။

- `configs` သည် base မှ child သို့ အစဉ်လိုက် စီထားသော `extends` chain ဖြစ်သည်။
- `compilerOptions` ကို option တစ်ခုချင်း **shallow merge** လုပ်ရမည် — နောက်မှ
  လာသော config က အရင် တန်ဖိုးကို override လုပ်သည်။
- `paths` ကဲ့သို့ object တန်ဖိုးကို deep merge မလုပ်ရ — object တစ်ခုလုံး
  အစားထိုးရမည်။
- တန်ဖိုးက `undefined` ဖြစ်နေသော key သည် အရင် တန်ဖိုးကို မဖျက်ရ။
- `compilerOptions` မပါသော config ကို ကျော်ရမည်။

လိုအပ်သည့် ရလဒ် — `exercise_1([{ compilerOptions: { strict: false, target: "ES2022" } },
{ compilerOptions: { strict: true } }])` သည် `{ strict: true, target: "ES2022" }` ဖြစ်ရမည်။
`paths` နှစ်ခုလုံး ပါသော ကိစ္စတွင် child ၏ `paths` object သာ ကျန်ရမည်။

## Exercise 2 — ဖိုင် ရွေးချယ်မှု၏ ထိရောက်သော တန်ဖိုးများ

`exercise_2(configs: TsConfig[]): FileSelection` ဟူသည့် function ကို ရေးပါ။

- `include`, `exclude`, `files` တစ်ခုစီအတွက် child တွင် သတ်မှတ်ထားလျှင်
  **အစားထိုး** ရမည်။ မသတ်မှတ်ထားလျှင် base ၏ တန်ဖိုး ဆက်ရှိရမည်။
- `include` နှင့် `files` နှစ်ခုလုံး မသတ်မှတ်ထားလျှင် `include` သည် `["**/*"]`
  ဖြစ်ရမည်။ `files` သတ်မှတ်ထားပြီး `include` မရှိလျှင် `include` သည် `[]`
  ဖြစ်ရမည်။
- `exclude` မသတ်မှတ်ထားလျှင် default မှာ `["node_modules", "bower_components",
  "jspm_packages"]` ဖြစ်ပြီး merged `compilerOptions` ၏ `outDir` ရှိလျှင် ၎င်းကိုပါ
  ထည့်ရမည်။ `outDir` ကို `./` နှင့် အဆုံးသတ် `/` များ ဖယ်ပြီး ထည့်ရမည်။
- `exclude: []` ဟု တိကျစွာ သတ်မှတ်ထားလျှင် default ကို မသုံးရ — ဗလာ array ဖြစ်ရမည်။
- `files` မသတ်မှတ်ထားလျှင် `[]` ဖြစ်ရမည်။

လိုအပ်သည့် ရလဒ် — `exercise_2([{ compilerOptions: { outDir: "dist" } }]).exclude` သည်
`["node_modules", "bower_components", "jspm_packages", "dist"]` ဖြစ်ရမည်။
`exercise_2([{ files: ["main.ts"] }]).include` သည် `[]` ဖြစ်ရမည်။

## Exercise 3 — Glob ကို စစ်ခြင်း

`exercise_3(pattern: string, filePath: string): boolean` ဟူသည့် function ကို ရေးပါ။

- path နှစ်ခုလုံးကို normalize လုပ်ရမည် — `\\` များ၊ `//` များ၊ အစ `./` နှင့်
  အဆုံး `/` များ ဖယ်ရှားခြင်း။
- `*` သည် `/` မပါသော စာလုံးအားလုံးကို ကိုက်သည်။ `?` သည် `/` မဟုတ်သော စာလုံး
  တစ်လုံးကို ကိုက်သည်။ `**/` သည် သုည သို့မဟုတ် ပို၍ folder segment ကို ကိုက်သည်။
  `**` သည် အခြားနေရာတွင် `/` အပါအဝင် စာလုံးအားလုံးကို ကိုက်သည်။
- wildcard (`*` သို့မဟုတ် `?`) မပါသော pattern သည် folder/ဖိုင် အမည်တစ်ခုအတွက်
  ဖြစ်သည် — path နှင့် တိတိကျကျ တူလျှင် သို့မဟုတ် path သည် `pattern + "/"` ဖြင့်
  စလျှင် ကိုက်သည်ဟု မှတ်ရမည်။
- `.` ကဲ့သို့သော regex အထူး စာလုံးများကို literal အတိုင်း ကိုက်ရမည်။

လိုအပ်သည့် ရလဒ် — `exercise_3("modules/**/*.ts", "modules/lab.ts")` သည် `true`,
`exercise_3("modules/**/*.ts", "modules/16_tsconfig/lab.js")` သည် `false`,
`exercise_3("src/*.ts", "src/sub/a.ts")` သည် `false`,
`exercise_3("dist", "dist/a.ts")` သည် `true`,
`exercise_3("dist", "distance/a.ts")` သည် `false` ဖြစ်ရမည်။

## Exercise 4 — ဖိုင် တစ်ခု program ထဲ ပါဝင်မလား ဆုံးဖြတ်ခြင်း

`exercise_4(config: TsConfig, filePath: string): boolean` ဟူသည့် function ကို ရေးပါ။

- `exercise_2([config])` ၏ ထိရောက်သော တန်ဖိုးများကို သုံးရမည်။
- ဖိုင် သည် `files` စာရင်းတွင် (normalize လုပ်ပြီး) ပါလျှင် `true` ပြန်ရမည် —
  `exclude` ကို မစစ်ရ။
- `include` ဗလာဖြစ်လျှင် `false` ပြန်ရမည်။
- `include` pattern တစ်ခုခုနှင့် ကိုက်ပြီး `exclude` pattern တစ်ခုနှင့်မျှ မကိုက်လျှင်
  `true` ပြန်ရမည်။

လိုအပ်သည့် ရလဒ် — `exercise_4({}, "src/a.ts")` သည် `true`,
`exercise_4({}, "node_modules/pkg/a.ts")` သည် `false`,
`exercise_4({ files: ["main.ts"], exclude: ["main.ts"] }, "main.ts")` သည် `true`,
`exercise_4({ include: ["src/**/*.ts"], exclude: ["src/**/*.test.ts"] }, "src/a.test.ts")`
သည် `false` ဖြစ်ရမည်။

## Exercise 5 — မကိုက်ညီသော option များကို ရှာခြင်း

`exercise_5(options: CompilerOptions): string[]` ဟူသည့် function ကို ရေးပါ။
အောက်ပါ စည်းမျဉ်းများကို အောက်ပါ အစဉ်အတိုင်း စစ်ပြီး ကိုက်သည့် code များကို
ရှာရမည်။ String တန်ဖိုးများကို case-insensitive နှိုင်းယှဉ်ရမည်။

| Code | ဖြစ်ပေါ်သည့် အခြေအနေ |
|---|---|
| `target-removed` | `target` သည် `"es5"` |
| `base-url-removed` | `baseUrl` သတ်မှတ်ထားသည် |
| `paths-target-not-relative` | `paths` တွင် `./` သို့မဟုတ် `../` ဖြင့် မစသော target တစ်ခုခု ရှိသည် |
| `emit-declaration-only-requires-declaration` | `emitDeclarationOnly: true` ဖြစ်ပြီး `declaration` သည် `true` မဟုတ် |
| `allow-importing-ts-extensions-requires-noemit` | `allowImportingTsExtensions: true` ဖြစ်ပြီး `noEmit` နှင့် `emitDeclarationOnly` နှစ်ခုလုံး `true` မဟုတ် |
| `bundler-requires-compatible-module` | `moduleResolution: "bundler"` ဖြစ်ပြီး `module` သတ်မှတ်ထားကာ ၎င်းသည် `preserve`, `commonjs`, `es6`, သို့မဟုတ် `es2015`–`es2029` / `esnext` မဟုတ် |
| `nodenext-module-requires-nodenext-resolution` | `module: "nodenext"` ဖြစ်ပြီး `moduleResolution` သတ်မှတ်ထားကာ ၎င်းသည် `"nodenext"` မဟုတ် |
| `nodenext-resolution-requires-nodenext-module` | `moduleResolution: "nodenext"` ဖြစ်ပြီး `module` သတ်မှတ်ထားကာ ၎င်းသည် `"nodenext"` မဟုတ် |

လိုအပ်သည့် ရလဒ် — `exercise_5({})` သည် `[]`, `exercise_5({ target: "ES5" })` သည်
`["target-removed"]`, `exercise_5({ baseUrl: "src" })` သည် `["base-url-removed"]`,
`exercise_5({ paths: { "@/*": ["src/*"] } })` သည် `["paths-target-not-relative"]`,
`exercise_5({ paths: { "@/*": ["./src/*"] } })` သည် `[]`,
`exercise_5({ module: "NodeNext", moduleResolution: "bundler" })` သည်
`["bundler-requires-compatible-module", "nodenext-module-requires-nodenext-resolution"]`
ဖြစ်ရမည်။

## Exercise 6 — `paths` alias ကို ဖိုင် path သို့ ဖြေရှာခြင်း

`exercise_6(options: CompilerOptions, specifier: string): string | null` ဟူသည့်
function ကို ရေးပါ။

- `paths` မရှိလျှင် `null` ပြန်ရမည်။
- `paths` ၏ entry များကို ရေးထားသော အစဉ်အတိုင်း စစ်ရမည်။ ပထမ ကိုက်သော entry ကို
  သုံးရမည်။
- pattern တွင် `*` မပါလျှင် specifier နှင့် တိတိကျကျ တူမှ ကိုက်သည်ဟု မှတ်ရမည်။
  `*` ပါလျှင် `*` ၏ ရှေ့ပိုင်း နှင့် နောက်ပိုင်းကို အစွန်းနှစ်ဖက်မှ ကိုက်စေပြီး
  အလယ်ရှိ စာသားကို target ထဲရှိ `*` နေရာတွင် အစားထိုးရမည်။
- target တွင် `*` မပါလျှင် target ကို အတိုင်း သုံးရမည်။ target မရှိသော entry ကို
  ကျော်ရမည်။
- ရလဒ်ကို normalize လုပ်ရမည် — အစ `./` နှင့် အဆုံး `/` များ ဖယ်ရှားခြင်း။
- `baseUrl` ကို မသုံးရ — TS 7.0.2 တွင် ၎င်းကို ဖယ်ရှားထားသည်။

လိုအပ်သည့် ရလဒ် — `exercise_6({ paths: { "@/*": ["./src/*"] } }, "@/components/Button")`
သည် `"src/components/Button"`,
`exercise_6({ paths: { "@/*": ["./src/*"] } }, "@components/Button")` သည် `null`,
`exercise_6({ paths: { "@shared/*": ["../shared/*"] } }, "@shared/math")` သည်
`"../shared/math"`, `exercise_6({ baseUrl: "src" }, "utils/date")` သည် `null`
ဖြစ်ရမည်။
