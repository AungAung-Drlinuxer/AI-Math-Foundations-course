# Module 16 — အဖြေ

အောက်ပါ type များကို `lab.ts` ထဲတွင် တစ်ကြိမ် ကြေငြာပြီး function များက သုံးသည်။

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

export type FileSelection = { include: string[]; exclude: string[]; files: string[] };
```

## Exercise 1 — `extends` chain ၏ compilerOptions ကို merge လုပ်ခြင်း

```ts
function _exercise_1_defined(options: CompilerOptions): CompilerOptions {
  const result: CompilerOptions = {};
  for (const [key, value] of Object.entries(options)) {
    if (value !== undefined) {
      Object.assign(result, { [key]: value });
    }
  }
  return result;
}

export function exercise_1(configs: TsConfig[]): CompilerOptions {
  const merged: CompilerOptions = {};
  for (const config of configs) {
    if (config.compilerOptions === undefined) continue;
    Object.assign(merged, _exercise_1_defined(config.compilerOptions));
  }
  return merged;
}
```

`Object.assign` သည် shallow copy ဖြစ်သည်။ ထို့ကြောင့် `paths` ကဲ့သို့ object option
ကို child က အစားထိုးလိုက်ချိန်တွင် base ၏ key များ မကျန်တော့ပါ — `tsc` ၏
`--showConfig` ရလဒ်နှင့် တူသည်။ `_exercise_1_defined` က `undefined` တန်ဖိုးရှိသော
key ကို ဖယ်ထုတ်သဖြင့် `{ strict: undefined }` ကဲ့သို့ ဖြစ်နေသော key သည် အရင်
တန်ဖိုးကို မဖျက်ပါ။

## Exercise 2 — ဖိုင် ရွေးချယ်မှု၏ ထိရောက်သော တန်ဖိုးများ

```ts
const DEFAULT_EXCLUDE: readonly string[] = ["node_modules", "bower_components", "jspm_packages"];

function _exercise_2_cleanPath(value: string): string {
  let clean = value.trim().replace(/\/+/g, "/");
  while (clean.startsWith("./")) clean = clean.slice(2);
  while (clean.endsWith("/")) clean = clean.slice(0, -1);
  return clean;
}

export function exercise_2(configs: TsConfig[]): FileSelection {
  let include: string[] | undefined;
  let exclude: string[] | undefined;
  let files: string[] | undefined;
  for (const config of configs) {
    if (config.include !== undefined) include = [...config.include];
    if (config.exclude !== undefined) exclude = [...config.exclude];
    if (config.files !== undefined) files = [...config.files];
  }

  const effectiveFiles = files ?? [];
  const effectiveInclude = include ?? (files !== undefined ? [] : ["**/*"]);

  let effectiveExclude: string[];
  if (exclude !== undefined) {
    effectiveExclude = exclude;
  } else {
    effectiveExclude = [...DEFAULT_EXCLUDE];
    const outDir = exercise_1(configs).outDir;
    if (outDir !== undefined) {
      const cleaned = _exercise_2_cleanPath(outDir);
      if (cleaned !== "") effectiveExclude.push(cleaned);
    }
  }

  return { include: effectiveInclude, exclude: effectiveExclude, files: effectiveFiles };
}
```

`array` များကို **အစားထိုး** ရခြင်းမှာ `tsc` ၏ `extends` စည်းမျဉ်း ဖြစ်သည်။
array ကို copy ကူးထားသဖြင့် မူရင်း config object ကို မပြောင်းလဲပါ။ `exclude`
ကို `undefined` နှင့် `[]` ကွဲပြားစွာ ကိုင်တွယ်ရသည် — `[]` သည် တိကျစွာ သတ်မှတ်ထားသော
တန်ဖိုး ဖြစ်သဖြင့် default ကို မသုံးရ။ `outDir` ကို `exercise_1` မှ ရပြီး
`_exercise_2_cleanPath` က `./` နှင့် အဆုံး `/` များကို ဖယ်ရှားသည်။

## Exercise 3 — Glob ကို စစ်ခြင်း

```ts
const _GLOB_SPECIAL = /[.+^${}()|[\]\\]/g;

function _exercise_3_toRegExp(pattern: string): RegExp {
  let source = "^";
  for (let i = 0; i < pattern.length; i++) {
    const ch = pattern[i];
    if (ch === "*") {
      if (pattern[i + 1] === "*") {
        i++;
        if (pattern[i + 1] === "/") {
          i++;
          source += "(?:[^/]+/)*";
        } else {
          source += ".*";
        }
      } else {
        source += "[^/]*";
      }
    } else if (ch === "?") {
      source += "[^/]";
    } else {
      source += ch.replace(_GLOB_SPECIAL, "\\$&");
    }
  }
  return new RegExp(source + "$");
}

export function exercise_3(pattern: string, filePath: string): boolean {
  const cleanPattern = _exercise_2_cleanPath(pattern);
  const cleanPath = _exercise_2_cleanPath(filePath);
  if (!/[*?]/.test(cleanPattern)) {
    return cleanPath === cleanPattern || cleanPath.startsWith(cleanPattern + "/");
  }
  return _exercise_3_toRegExp(cleanPattern).test(cleanPath);
}
```

glob ကို regex သို့ ပြောင်းရာတွင် `**/` ကို `(?:[^/]+/)*` ဖြစ်စေသဖြင့် folder
သုည ခု သို့မဟုတ် ပို၍ ကိုက်သည်။ `*` ကို `[^/]*` ဖြစ်စေသဖြင့် segment တစ်ခုတည်းသာ
ကိုက်သည်။ Wildcard မပါသော pattern ကို သီးသန့် ကိုင်တွယ်ရခြင်းမှာ `tsc` တွင်
`dist` ကဲ့သို့သော စာရင်းသည် folder တစ်ခုလုံးကို ကိုယ်စားပြုသဖြင့် ဖြစ်သည်။
`ch.replace(_GLOB_SPECIAL, "\\$&")` က `.` ကဲ့သို့သော စာလုံးကို regex အထူး မဖြစ်စေရန်
escape လုပ်သည်။

## Exercise 4 — ဖိုင် တစ်ခု program ထဲ ပါဝင်မလား ဆုံးဖြတ်ခြင်း

```ts
export function exercise_4(config: TsConfig, filePath: string): boolean {
  const path = _exercise_2_cleanPath(filePath);
  const selection = exercise_2([config]);
  const explicit = selection.files.some((entry) => _exercise_2_cleanPath(entry) === path);
  if (explicit) return true;
  if (selection.include.length === 0) return false;
  const included = selection.include.some((pattern) => exercise_3(pattern, path));
  if (!included) return false;
  return !selection.exclude.some((pattern) => exercise_3(pattern, path));
}
```

`files` ကို အရင် စစ်ရခြင်းမှာ `exclude` သည် `files` ကို မသက်ရောက်သောကြောင့်
ဖြစ်သည်။ ထို့နောက် `include` ဗလာဖြစ်လျှင် ပါဝင်နိုင်သော ဖိုင် မရှိဟု မှတ်သည်။
`include` ကို ကျော်ပြီးမှ `exclude` ကို စစ်သည်။ ဤ အစဉ်သည် Figure 1 ၏ အဆင့်
သုံးဆင့်နှင့် တူသည်။

## Exercise 5 — မကိုက်ညီသော option များကို ရှာခြင်း

```ts
function _exercise_5_hasNonRelativeTarget(paths: Record<string, string[]>): boolean {
  for (const targets of Object.values(paths)) {
    for (const target of targets) {
      if (!target.startsWith("./") && !target.startsWith("../")) return true;
    }
  }
  return false;
}

function _exercise_5_acceptsBundler(moduleName: string): boolean {
  if (moduleName === "preserve" || moduleName === "commonjs" || moduleName === "es6") return true;
  return /^es(201[5-9]|202\d|next)$/.test(moduleName);
}

export function exercise_5(options: CompilerOptions): string[] {
  const issues: string[] = [];
  const target = options.target?.toLowerCase();
  const moduleName = options.module?.toLowerCase();
  const resolution = options.moduleResolution?.toLowerCase();

  if (target === "es5") {
    issues.push("target-removed");
  }
  if (options.baseUrl !== undefined) {
    issues.push("base-url-removed");
  }
  if (options.paths !== undefined && _exercise_5_hasNonRelativeTarget(options.paths)) {
    issues.push("paths-target-not-relative");
  }
  if (options.emitDeclarationOnly === true && options.declaration !== true) {
    issues.push("emit-declaration-only-requires-declaration");
  }
  if (
    options.allowImportingTsExtensions === true &&
    options.noEmit !== true &&
    options.emitDeclarationOnly !== true
  ) {
    issues.push("allow-importing-ts-extensions-requires-noemit");
  }
  if (resolution === "bundler" && moduleName !== undefined && !_exercise_5_acceptsBundler(moduleName)) {
    issues.push("bundler-requires-compatible-module");
  }
  if (moduleName === "nodenext" && resolution !== undefined && resolution !== "nodenext") {
    issues.push("nodenext-module-requires-nodenext-resolution");
  }
  if (resolution === "nodenext" && moduleName !== undefined && moduleName !== "nodenext") {
    issues.push("nodenext-resolution-requires-nodenext-module");
  }
  return issues;
}
```

`_exercise_5_hasNonRelativeTarget` သည် `paths` ၏ target အားလုံးကို စစ်ပြီး `./`
သို့မဟုတ် `../` ဖြင့် မစသော target ရှိလျှင် `true` ပြန်သည်။ `module` သို့မဟုတ်
`moduleResolution` မသတ်မှတ်ထားသော ကိစ္စများတွင် အချင်းချင်း ဆန့်ကျင်မှု မရှိဟု
မှတ်သဖြင့် `undefined` ကို စစ်ရသည်။ code များကို သတ်မှတ်ထားသော အစဉ်အတိုင်း
`push` လုပ်သဖြင့် ရလဒ်သည် အမြဲ တူညီသည်။

## Exercise 6 — `paths` alias ကို ဖိုင် path သို့ ဖြေရှာခြင်း

```ts
function _exercise_6_match(pattern: string, specifier: string): string | null {
  const star = pattern.indexOf("*");
  if (star === -1) return specifier === pattern ? "" : null;
  const prefix = pattern.slice(0, star);
  const suffix = pattern.slice(star + 1);
  if (!specifier.startsWith(prefix) || !specifier.endsWith(suffix)) return null;
  if (specifier.length < prefix.length + suffix.length) return null;
  return specifier.slice(prefix.length, specifier.length - suffix.length);
}

export function exercise_6(options: CompilerOptions, specifier: string): string | null {
  if (options.paths === undefined) return null;
  for (const [pattern, targets] of Object.entries(options.paths)) {
    const captured = _exercise_6_match(pattern, specifier);
    if (captured === null) continue;
    const target = targets[0];
    if (target === undefined) continue;
    const replaced = target.includes("*") ? target.replace("*", captured) : target;
    return _exercise_2_cleanPath(replaced);
  }
  return null;
}
```

`_exercise_6_match` သည် pattern ၏ `*` ကို အခြေခံပြီး specifier မှ ကိုက်ညီသော
အပိုင်းကို ထုတ်ပေးသည်။ `*` မပါသော pattern အတွက် တိတိကျကျ တူမှ `""` ပြန်ပြီး
မတူလျှင် `null` ပြန်သည် — `""` နှင့် `null` ကို ခွဲခြားရန် လိုသည်။ ထို့ကြောင့်
`captured === null` ဟု တိကျစွာ စစ်ရသည်။ `target.replace("*", captured)` သည် ပထမ
`*` တစ်ခုကိုသာ အစားထိုးသည်။ ရလဒ်ကို `_exercise_2_cleanPath` ဖြင့် ရှင်းလိုက်သဖြင့်
`./src/components/Button` သည် `src/components/Button` ဖြစ်သွားသည်။ `baseUrl` ကို
မသုံးပါ — TS 7.0.2 တွင် ၎င်းကို ဖယ်ရှားထားသည်။

## စမ်းသပ်ခြင်း

```bash
node modules/16_tsconfig/lab.ts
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
