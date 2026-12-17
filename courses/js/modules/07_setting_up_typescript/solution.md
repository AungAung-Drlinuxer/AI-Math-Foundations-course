# Module 07 — အဖြေ

## Exercise 1 — tsconfig glob ကို စစ်ခြင်း

```ts
export function exercise_1(path: string, pattern: string): boolean {
  return _exercise_1_match(path.split("/"), pattern.split("/"));
}

function _exercise_1_match(parts: readonly string[], pattern: readonly string[]): boolean {
  if (pattern.length === 0) return parts.length === 0;
  const head = pattern[0];
  const rest = pattern.slice(1);
  if (head === "**") {
    if (_exercise_1_match(parts, rest)) return true;
    if (parts.length === 0) return false;
    return _exercise_1_match(parts.slice(1), pattern);
  }
  if (parts.length === 0) return false;
  if (!_exercise_1_segment(parts[0], head)) return false;
  return _exercise_1_match(parts.slice(1), rest);
}

function _exercise_1_segment(name: string, pattern: string): boolean {
  if (!pattern.includes("*")) return name === pattern;
  const pieces = pattern.split("*").map((piece) => piece.replace(/[.*+?^${}()|[\]\\]/g, "\\$&"));
  return new RegExp(`^${pieces.join("[^/]*")}$`).test(name);
}
```

Glob ကို segment အလိုက် ခွဲပြီး နှိုင်းယှဉ်သည်။ `**` သည် segment သုညခု သို့မဟုတ်
ပိုများသော အရေအတွက်ကို လွှမ်းနိုင်သောကြောင့် နှစ်မျိုး စမ်းရသည် — `**` ကို
ကျော်လွှားကြည့်ခြင်း နှင့် path segment တစ်ခုကို စားသုံးကြည့်ခြင်း ဖြစ်သည်။
`*` ပါသော segment ကို `[^/]*` အဖြစ် ပြောင်းပြီး regex ဖြင့် စစ်သည်။ regex အထူး
အက္ခရာများကို `\\$&` ဖြင့် escape လုပ်ထားသဖြင့် `src/index.ts` ကဲ့သို့ အမည်များတွင်
`.` ပါလျှင်လည်း မှန်ကန်စွာ ကိုက်ညီသည်။ Helper များကို `_exercise_1_` ဖြင့်
စတင်ထားသဖြင့် လေ့ကျင့်ခန်း အရေအတွက် မတိုးပါ။

## Exercise 2 — `include` နှင့် `exclude` ကို ကျင့်သုံးခြင်း

```ts
export function exercise_2(config: ProjectConfig, files: readonly string[]): string[] {
  const include = config.include;
  const exclude = config.exclude ?? [];
  return files
    .filter((file) => include.some((pattern) => exercise_1(file, pattern)))
    .filter((file) => !exclude.some((pattern) => exercise_1(file, pattern)))
    .slice()
    .sort();
}
```

`include` pattern တစ်ခုခုနှင့် ကိုက်ညီသော ဖိုင်ကိုသာ ကျန်စေပြီး `exclude` pattern
တစ်ခုခုနှင့် ကိုက်ညီသော ဖိုင်ကို ဖယ်သည်။ `exclude` optional ဖြစ်သောကြောင့်
`?? []` ဖြင့် ဗလာ array ကို အစားထိုးသည်။ `filter` သည် array အသစ် ပြန်သော်လည်း
`.slice()` ဖြင့် ရလဒ်ကို ကိုယ်ပိုင် array အဖြစ် အတိအကျ သတ်မှတ်သည်။ `sort()`
သည် default အားဖြင့် စာလုံးစဉ်အတိုင်း စီသည်။ `src/lib/parse.test.ts` နှင့်
`src/lib/parse.ts` ကဲ့သို့ အမည်များတွင် `.` သည် `t` ထက် ရှေ့ ဖြစ်သောကြောင့်
`.test.ts` ဖိုင် ရှေ့ရောက်သည်။

## Exercise 3 — emit လုပ်မည့် လမ်းကြောင်း တွက်ချက်ခြင်း

```ts
export function exercise_3(config: ProjectConfig, file: string): string {
  const options = config.compilerOptions ?? {};
  if (options.noEmit === true) return NOT_EMITTED;
  const rootDir = options.rootDir ?? ".";
  const outDir = (options.outDir ?? "dist").replace(/\/+$/, "");
  const relative =
    rootDir === "." || rootDir === "" || !file.startsWith(`${rootDir}/`)
      ? file
      : file.slice(rootDir.length + 1);
  return `${outDir}/${relative.replace(/\.ts$/, ".js")}`;
}
```

`noEmit` ဖြစ်လျှင် `tsc` သည် ဖိုင် မရေးသဖြင့် `"(not emitted)"` ပြန်သည်။
`rootDir` ကို ဖြတ်ပြီး `outDir` အောက်တွင် တူညီသော folder ဖွဲ့စည်းမှုဖြင့်
ရေးသည် — `src/lib/parse.ts` သည် `dist/lib/parse.js` ဖြစ်သည်။ Extension ကို
`.ts` မှ `.js` သို့ ပြောင်းရာတွင် regex ၏ `$` ဖြင့် အဆုံးတွင်သာ ကိုက်ညီအောင်
ကန့်သတ်ထားသည်။ `compile loop` တွင် `tsc` သည် type များကို ဖျက်ပြီး path
ဖွဲ့စည်းမှုကို ထိန်းသိမ်းကြောင်း ဤ function က ပြသည်။

## Exercise 4 — sourceMap ဖိုင်၏ လမ်းကြောင်း

```ts
export function exercise_4(config: ProjectConfig, file: string): string | null {
  const options = config.compilerOptions ?? {};
  if (options.sourceMap !== true) return null;
  if (options.noEmit === true) return null;
  return `${exercise_3(config, file)}.map`;
}
```

`sourceMap` သည် `true` ဖြစ်ပြီး emit လုပ်လျှင်သာ `.js.map` ဖိုင် ထွက်သည်။
`noEmit: true` တွင် `.js` ဖိုင်ပင် မရှိသဖြင့် map ဖိုင်လည်း မရှိပါ။ ထို့ကြောင့်
အခြေအနေ နှစ်ခုစလုံးတွင် `null` ပြန်သည်။ ရလဒ်သည် `string | null` ဖြစ်သဖြင့်
ခေါ်သည့်နေရာတွင် `null` စစ်ရန် TypeScript က တွန်းအားပေးသည် — `strictNullChecks`
၏ အကျိုးသက်ရောက်မှု ဖြစ်သည်။

## Exercise 5 — `extends` ဖြင့် config နှစ်ခု ပေါင်းခြင်း

```ts
export function exercise_5(base: ProjectConfig, child: ProjectConfig): ProjectConfig {
  const merged: CompilerOptions = {
    ...(base.compilerOptions ?? {}),
    ...(child.compilerOptions ?? {}),
  };
  const exclude = child.exclude ?? base.exclude;
  return {
    include: child.include.length > 0 ? [...child.include] : [...base.include],
    ...(exclude === undefined ? {} : { exclude: [...exclude] }),
    compilerOptions: merged,
  };
}
```

Object spread သည် key တစ်ခုချင်း ပေါင်းပြီး ညာဘက်ရှိ တန်ဖိုးက ဘယ်ဘက်ကို
override လုပ်သည်။ ထို့ကြောင့် `{ ...base, ...child }` ဖြင့် `compilerOptions` ကို
တစ်ဆင့်တည်း ပေါင်းနိုင်သည်။ `include` နှင့် `exclude` ကဲ့သို့ array များကို
spread မလုပ်ဘဲ အစားထိုးသည် — `tsconfig` ၏ `extends` စည်းမျဉ်းနှင့် တူသည်။
`exclude` မရှိလျှင် key ကို လုံးဝ မထည့်ရန် conditional spread ကို သုံးထားသည်။
ဝင်လာသော object များကို မပြင်ဘဲ array များကို copy လုပ်ထားသဖြင့် ရလဒ်သည်
လွတ်လပ်သော object အသစ် ဖြစ်သည်။

## Exercise 6 — config ကို စစ်ဆေးခြင်း

```ts
export function exercise_6(config: ProjectConfig): string[] {
  const problems: string[] = [];
  const options = config.compilerOptions ?? {};
  if (config.include.length === 0) problems.push("missing-include");
  if (options.outDir !== undefined && options.outDir === options.rootDir) {
    problems.push("outDir-equals-rootDir");
  }
  if (options.sourceMap === true && options.noEmit === true) {
    problems.push("sourceMap-with-noEmit");
  }
  if (options.strict !== true) problems.push("strict-disabled");
  return problems;
}
```

စစ်ဆေးမှု အစဉ်သည် function ထဲတွင် ရေးထားသည့် အစဉ်အတိုင်း ဖြစ်သဖြင့် ရလဒ်
array ၏ အစဉ်လည်း တိကျသည်။ `outDir === rootDir` စစ်ရာတွင် `outDir` မရှိလျှင်
`undefined === undefined` ဖြစ်နိုင်သောကြောင့် `outDir !== undefined` ကို အရင်
စစ်ရသည်။ `strict-disabled` ကို နောက်ဆုံးတွင် ထည့်သဖြင့် ပြဿနာ နှစ်ခု ရှိသော
config တွင် code များ၏ အစဉ်ကို လိုက်နာသည်။

## စမ်းသပ်ခြင်း

```bash
node modules/07_setting_up_typescript/lab.ts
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
