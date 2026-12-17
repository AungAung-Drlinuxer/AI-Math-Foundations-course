# Module 07 — လေ့ကျင့်ခန်း

လေ့ကျင့်ခန်း တစ်ခုစီကို `modules/07_setting_up_typescript/lab.ts` ထဲတွင် function တစ်ခုအဖြစ်
ရေးရမည်။ function အမည်ကို သတ်မှတ်ထားသည့်အတိုင်း အတိအကျ သုံးရမည်။

လေ့ကျင့်ခန်း အားလုံးသည် အောက်ပါ type နှစ်ခုကို သုံးသည်။ `lab.ts` တွင် တူညီသော
type များကို export လုပ်ထားရမည်။

```ts
export type CompilerOptions = {
  target?: string;
  module?: string;
  strict?: boolean;
  noEmit?: boolean;
  sourceMap?: boolean;
  outDir?: string;
  rootDir?: string;
};

export type ProjectConfig = {
  include: string[];
  exclude?: string[];
  compilerOptions?: CompilerOptions;
};
```

## Exercise 1 — tsconfig glob ကို စစ်ခြင်း

`exercise_1(path: string, pattern: string): boolean` ဟူသည့် function ကို ရေးပါ။

- `path` နှင့် `pattern` ကို `/` ဖြင့် ပိုင်းပြီး segment တစ်ခုချင်း နှိုင်းယှဉ်ရမည်။
- `**` segment သည် segment သုညခု သို့မဟုတ် ပိုများသော အရေအတွက်နှင့် ကိုက်ညီသည်။
- `*` သည် `/` မပါသော စာလုံးများနှင့်သာ ကိုက်ညီသည်။ `*` မပါသော segment သည်
  အတိအကျ တူရမည်။
- pattern နှင့် path နှစ်ခုစလုံး အဆုံးထိ ကုန်လျှင် `true` ပြန်ရမည်။

လိုအပ်သည့် ရလဒ် — `exercise_1("src/index.ts", "src/**/*.ts")` သည် `true`,
`exercise_1("src/lib/parse.ts", "src/**/*.ts")` သည် `true`,
`exercise_1("src/index.js", "src/**/*.ts")` သည် `false`,
`exercise_1("index.ts", "*.ts")` သည် `true`,
`exercise_1("src/index.ts", "*.ts")` သည် `false` ဖြစ်ရမည်။

## Exercise 2 — `include` နှင့် `exclude` ကို ကျင့်သုံးခြင်း

`exercise_2(config: ProjectConfig, files: readonly string[]): string[]` ဟူသည့်
function ကို ရေးပါ။

- `include` pattern တစ်ခုခုနှင့် ကိုက်ညီသော ဖိုင်ကို ထည့်ရမည်။
- `exclude` pattern တစ်ခုခုနှင့် ကိုက်ညီသော ဖိုင်ကို ဖယ်ရှားရမည်။
- `exclude` မပါလျှင် ဘာမျှ မဖယ်ရှားရ။
- ရလဒ်ကို စာလုံးစဉ် (lexicographic) အတိုင်း စီပြီး array အသစ်အဖြစ် ပြန်ရမည်။
  ဝင်လာသော `files` array ကို မပြင်ရ။

လိုအပ်သည့် ရလဒ် — `include: ["src/**/*.ts"]`, `exclude: ["**/*.test.ts"]` နှင့်
`files: ["src/index.ts", "src/main.ts", "src/util.test.ts", "src/lib/parse.ts", "dist/index.js", "README.md"]`
အတွက် `["src/index.ts", "src/lib/parse.ts", "src/main.ts"]` ပြန်ရမည်။

## Exercise 3 — emit လုပ်မည့် လမ်းကြောင်း တွက်ချက်ခြင်း

`exercise_3(config: ProjectConfig, file: string): string` ဟူသည့် function ကို ရေးပါ။

- `compilerOptions.noEmit === true` ဖြစ်လျှင် `"(not emitted)"` ကို ပြန်ရမည်။
- `rootDir` မပါလျှင် `"."` ဟု ယူရမည်။ `rootDir` သည် `file` ၏ အစတွင်
  `<rootDir>/` ဖြင့် ပါလျှင် ထို အပိုင်းကို ဖြတ်ရမည်။
- `outDir` မပါလျှင် `"dist"` ဟု ယူရမည်။ အဆုံးရှိ `/` များကို ဖြတ်ရမည်။
- `file` ၏ အဆုံးရှိ `.ts` ကို `.js` ဖြင့် အစားထိုးပြီး `<outDir>/<relative>`
  ကို ပြန်ရမည်။

လိုအပ်သည့် ရလဒ် — `rootDir: "src"`, `outDir: "dist"` ဖြင့် `"src/index.ts"` သည်
`"dist/index.js"`, `"src/lib/parse.ts"` သည် `"dist/lib/parse.js"` ဖြစ်ရမည်။
`noEmit: true` ဖြစ်လျှင် `"(not emitted)"` ဖြစ်ရမည်။

## Exercise 4 — sourceMap ဖိုင်၏ လမ်းကြောင်း

`exercise_4(config: ProjectConfig, file: string): string | null` ဟူသည့် function ကို
ရေးပါ။

- `sourceMap !== true` ဖြစ်လျှင် `null` ပြန်ရမည်။
- `noEmit === true` ဖြစ်လျှင်လည်း `null` ပြန်ရမည်။
- ကျန်အခြေအနေတွင် `exercise_3` ၏ ရလဒ်နောက်တွင် `.map` ကို ဆက်၍ ပြန်ရမည်။

လိုအပ်သည့် ရလဒ် — `sourceMap: true`, `rootDir: "src"`, `outDir: "dist"` ဖြင့်
`"src/index.ts"` သည် `"dist/index.js.map"` ဖြစ်ရမည်။ `sourceMap: true` နှင့်
`noEmit: true` တွဲထားလျှင် `null` ဖြစ်ရမည်။

## Exercise 5 — `extends` ဖြင့် config နှစ်ခု ပေါင်းခြင်း

`exercise_5(base: ProjectConfig, child: ProjectConfig): ProjectConfig` ဟူသည့်
function ကို ရေးပါ။

- `compilerOptions` ကို key တစ်ခုချင်း ပေါင်းရမည်။ child ၏ တန်ဖိုးက base ကို
  override လုပ်ရမည်။
- `include` သည် child ၏ array မဟုတ်လျှင် (ဗလာ ဖြစ်လျှင်) base ၏ array ကို
  ယူရမည်။
- `exclude` သည် child တွင် ရှိလျှင် child ၏ array ကို ယူရမည်။ မရှိလျှင် base ၏
  array ကို ယူရမည်။
- ဝင်လာသော object နှစ်ခုကို မပြင်ရ။ ရလဒ်သည် object အသစ် ဖြစ်ရမည်။

လိုအပ်သည့် ရလဒ် — `base` တွင် `include: ["src/**/*.ts"]`,
`exclude: ["**/*.test.ts"]`, `compilerOptions: { strict: true, target: "ES2022", noEmit: true }`
ဖြစ်ပြီး `child` တွင် `include: ["app/**/*.ts"]`,
`compilerOptions: { noEmit: false, outDir: "dist" }` ဖြစ်လျှင် ရလဒ်သည်
`{ include: ["app/**/*.ts"], exclude: ["**/*.test.ts"], compilerOptions: { strict: true, target: "ES2022", noEmit: false, outDir: "dist" } }`
ဖြစ်ရမည်။

## Exercise 6 — config ကို စစ်ဆေးခြင်း

`exercise_6(config: ProjectConfig): string[]` ဟူသည့် function ကို ရေးပါ။

အောက်ပါ ပြဿနာ code များကို ဤ အစဉ်အတိုင်း စုဆောင်းပြီး ပြန်ရမည်။

1. `"missing-include"` — `include` array ဗလာဖြစ်လျှင်။
2. `"outDir-equals-rootDir"` — `outDir` နှင့် `rootDir` နှစ်ခုစလုံး ရှိပြီး တူညီလျှင်။
3. `"sourceMap-with-noEmit"` — `sourceMap: true` နှင့် `noEmit: true` တွဲထားလျှင်။
4. `"strict-disabled"` — `compilerOptions.strict` သည် `true` မဟုတ်လျှင်။

လိုအပ်သည့် ရလဒ် — `include: ["src/**/*.ts"]`, `strict: true` ဖြင့် `[]`;
`include: []` ဖြင့် `["missing-include", "strict-disabled"]`;
`include: ["src/**/*.ts"]`, `rootDir: "src"`, `outDir: "src"`, `strict: true`,
`sourceMap: true`, `noEmit: true` ဖြင့်
`["outDir-equals-rootDir", "sourceMap-with-noEmit"]` ဖြစ်ရမည်။
