# Module 20 — လေ့ကျင့်ခန်း

လေ့ကျင့်ခန်း တစ်ခုစီကို `modules/20_migrating_js_to_ts/lab.ts` ထဲတွင် function
တစ်ခုအဖြစ် ရေးရမည်။ function အမည်ကို သတ်မှတ်ထားသည့်အတိုင်း အတိအကျ သုံးရမည်။
Helper function များကို `_exercise_N_<name>` ပုံစံဖြင့် အမည်ပေးရမည်။ ဤ module ၏
လေ့ကျင့်ခန်းများသည် migration အဆင့်တစ်ခုစီကို သေးငယ်သော function အဖြစ်
ပုံစံပြထားသည်။

## Exercise 1 — Untyped row ကို typed boundary ဖြင့် ဖုံးအုပ်ခြင်း

`export function exercise_1(row: Record<string, unknown>): string` ကို ရေးပါ။

- `row["name"]` ကို `unknown` အဖြစ် ရယူရမည်။
- ထို တန်ဖိုးသည် `string` ဖြစ်ပြီး ဗလာမဟုတ်လျှင် `User: <name>` ပြန်ရမည်။
- မဟုတ်လျှင် `User: unknown` ပြန်ရမည်။

လိုအပ်သည့် ရလဒ် — `exercise_1({ id: 1, name: "Ada" })` သည် `"User: Ada"`,
`exercise_1({ id: 1, name: "" })` သည် `"User: unknown"`,
`exercise_1({ id: 1, name: 42 })` သည် `"User: unknown"`,
`exercise_1({})` သည် `"User: unknown"` ဖြစ်ရမည်။

## Exercise 2 — JSDoc shape ကို type နှင့် guard သို့ ပြောင်းခြင်း

မူလ JavaScript တွင် အောက်ပါ JSDoc ဖြင့် type ပေးထားသော object ရှိသည်ဟု
မှတ်ပါ။

```js
/**
 * @param {{ id: number, tags?: string[] }} input
 * @returns {string}
 */
```

`export function exercise_2(input: { id: unknown; tags?: unknown }): string` ကို
ရေးပါ။

- `id` သည် `number` ဖြစ်လျှင် ထို တန်ဖိုးကို ယူရမည်။ မဟုတ်လျှင် `0` ယူရမည်။
- `tags` သည် array ဖြစ်လျှင် `string` member များကိုသာ ယူရမည်။ မဟုတ်လျှင်
  array ဗလာကို ယူရမည်။
- ရလဒ်စာသားသည် `#<id> tags=<count>` ဖြစ်ရမည်။ Tag ရှိလျှင် နောက်တွင် space
  တစ်ခုနှင့် `+` ဖြင့် ဆက်ထားသော tag များကို ထည့်ရမည်။

လိုအပ်သည့် ရလဒ် — `exercise_2({ id: 7, tags: ["ts", 5, "zod"] })` သည်
`"#7 tags=2 ts+zod"`, `exercise_2({ id: "7" })` သည် `"#0 tags=0"`,
`exercise_2({ id: 3, tags: "ts" })` သည် `"#3 tags=0"`,
`exercise_2({ id: 5, tags: [] })` သည် `"#5 tags=0"` ဖြစ်ရမည်။

## Exercise 3 — Rename အစဉ်ကို dependency ဖြင့် ဆုံးဖြတ်ခြင်း

`export function exercise_3(deps: Record<string, string[]>): string[]` ကို ရေးပါ။

- `deps` ၏ key များသည် module များ ဖြစ်ပြီး value သည် ထို module က import လုပ်သော
  module များ ဖြစ်သည်။
- Key များကို အက္ခရာစဉ်အတိုင်း စစ်ပြီး dependency အားလုံး ပြီးဆုံးသော module ကို
  ရလဒ်ထဲ ထည့်ရမည်။
- ထို အစဉ်ကို module အားလုံး ပြီးဆုံးသည်အထိ ထပ်ရမည်။
- Cycle ရှိသဖြင့် တိုးတက်မှု မရှိတော့လျှင် ကျန်ကို မထည့်ဘဲ ရလာသည့် ရလဒ်ကို
  ပြန်ရမည်။

လိုအပ်သည့် ရလဒ် —
`exercise_3({ "ui/app": ["ui/button"], "ui/button": ["shared/format"], "shared/format": [], "api/client": ["shared/format"] })`
သည် `["shared/format", "ui/button", "api/client", "ui/app"]` ။
`exercise_3({ b: ["a"], a: [] })` သည် `["a", "b"]`,
`exercise_3({ a: ["b"], b: ["a"] })` သည် `[]`, `exercise_3({})` သည် `[]` ဖြစ်ရမည်။

## Exercise 4 — `any` ကို `unknown` ဖြင့် အစားထိုးခြင်း

`export function exercise_4(value: unknown): number` ကို ရေးပါ။

- `number` ဖြစ်လျှင် ထို တန်ဖိုးကို ပြန်ရမည်။
- `string` ဖြစ်လျှင် `trim()` လုပ်ပြီး `Number()` ဖြင့် ပြောင်းရမည်။ ရလဒ်သည်
  finite မဟုတ်လျှင် `0` ပြန်ရမည်။
- ကျန်အားလုံးအတွက် `0` ပြန်ရမည်။

လိုအပ်သည့် ရလဒ် — `exercise_4(42)` သည် `42`, `exercise_4(" 17 ")` သည် `17`,
`exercise_4("abc")` သည် `0`, `exercise_4(null)` သည် `0`,
`exercise_4(["3"])` သည် `0`, `exercise_4(true)` သည် `0`,
`exercise_4("")` သည် `0` ဖြစ်ရမည်။

## Exercise 5 — Legacy row များကို typed summary အဖြစ်

`export function exercise_5(rows: unknown[]): string` ကို ရေးပါ။

- Row တစ်ခုချင်းသည် object ဖြစ်ပြီး `null` မဟုတ်ရမည်။
- ၎င်း၏ `name` သည် ဗလာမဟုတ်သော `string` ဖြစ်မှသာ ထည့်ရမည်။
- Valid name များကို `", "` ဖြင့် ဆက်ပြီး နောက်တွင် `(<valid>/<total>)` ထည့်ရမည်။
- Valid name မရှိလျှင် `(<valid>/<total>)` ကိုသာ ပြန်ရမည်။

လိုအပ်သည့် ရလဒ် —
`exercise_5([{ name: "Ada" }, { name: "Bo" }, { name: "" }, null, { id: 3 }])` သည်
`"Ada, Bo (2/5)"`, `exercise_5([])` သည် `"(0/0)"`,
`exercise_5([{ name: 1 }, "Ada"])` သည် `"(0/2)"` ဖြစ်ရမည်။

## Exercise 6 — tsconfig migration အဆင့်ကို ခွဲခြားခြင်း

`export function exercise_6(flags: { allowJs?: boolean; checkJs?: boolean; strict?: boolean }): string`
ကို ရေးပါ။

- `allowJs` သည် `true` မဟုတ်လျှင် `"stage 0: js excluded"` ပြန်ရမည်။
- `allowJs` true ဖြစ်ပြီး `checkJs` true မဟုတ်လျှင် `"stage 1: allowJs"` ပြန်ရမည်။
- `checkJs` true ဖြစ်ပြီး `strict` true မဟုတ်လျှင် `"stage 2: checkJs"` ပြန်ရမည်။
- သုံးခုလုံး true ဖြစ်လျှင် `"stage 3: strict"` ပြန်ရမည်။

`checkJs` သည် `allowJs` နှင့် တွဲသုံးရသော option ဖြစ်သဖြင့် `checkJs` ကိုသာ
true ပေးလျှင် အဆင့် 0 ဖြစ်သည်။

လိုအပ်သည့် ရလဒ် — `exercise_6({})` သည် `"stage 0: js excluded"`,
`exercise_6({ allowJs: true })` သည် `"stage 1: allowJs"`,
`exercise_6({ allowJs: true, strict: true })` သည် `"stage 1: allowJs"`,
`exercise_6({ allowJs: true, checkJs: true })` သည် `"stage 2: checkJs"`,
`exercise_6({ allowJs: true, checkJs: true, strict: true })` သည် `"stage 3: strict"`,
`exercise_6({ checkJs: true })` သည် `"stage 0: js excluded"` ဖြစ်ရမည်။
