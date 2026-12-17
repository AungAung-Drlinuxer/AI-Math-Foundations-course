# Module 06 — လေ့ကျင့်ခန်း

လေ့ကျင့်ခန်း တစ်ခုစီကို `modules/06_why_typescript/lab.ts` ထဲတွင် function တစ်ခုအဖြစ်
ရေးရမည်။ function အမည်ကို သတ်မှတ်ထားသည့်အတိုင်း အတိအကျ သုံးရမည်။

## Exercise 1 — Optional argument ပါသော greeting

`exercise_1(name: string, age?: number): string` ဟူသည့် function ကို ရေးပါ။

- `age` မပါလျှင် `Hello, <name>!` ကို ပြန်ရမည်။
- `age` ပါလျှင် `Hello, <name>! (<age>)` ကို ပြန်ရမည်။
- `age` သည် `0` ဖြစ်လျှင်လည်း ပါဝင်ရမည် — `if (age)` သုံးလျှင် `0` ကို လွတ်သွားမည်။

လိုအပ်သည့် ရလဒ် — `exercise_1("Ada")` သည် `"Hello, Ada!"`, `exercise_1("Ada", 30)` သည်
`"Hello, Ada! (30)"`, `exercise_1("Bo", 0)` သည် `"Hello, Bo! (0)"` ဖြစ်ရမည်။

## Exercise 2 — Type ပါသော area function

`exercise_2(width: number, height: number): number` ဟူသည့် function ကို ရေးပါ။

- ထည့်လိုက်သော နှစ်ခု၏ မြှောက်လဒ်ကို ဒသမ နှစ်နေရာအထိ ဖြတ်ပြီး ပြန်ရမည်။
- parameter နှစ်ခုစလုံး `number` ဖြစ်ရမည် — `string` ပေးလျှင် compile error ဖြစ်ရမည်။

လိုအပ်သည့် ရလဒ် — `exercise_2(3, 4)` သည် `12`, `exercise_2(2.5, 1.6)` သည် `4`,
`exercise_2(0, 9)` သည် `0` ဖြစ်ရမည်။

## Exercise 3 — Typed array ကို ပေါင်းခြင်း

`exercise_3(prices: number[]): number` ဟူသည့် function ကို ရေးပါ။

- `prices` သည် `number` array ဖြစ်ရမည်။
- ပေါင်းလဒ်ကို ဒသမ နှစ်နေရာအထိ ဖြတ်ပြီး ပြန်ရမည်။
- array ဗလာဖြစ်လျှင် `0` ပြန်ရမည်။

လိုအပ်သည့် ရလဒ် — `exercise_3([])` သည် `0`, `exercise_3([1.1, 2.2, 3.3])` သည်
`6.6`, `exercise_3([0.1, 0.2])` သည် `0.3` ဖြစ်ရမည်။

## Exercise 4 — Object shape ကို လက်ခံခြင်း

`exercise_4(user: { name: string; joined?: string }): string` ဟူသည့် function ကို
ရေးပါ။

- `joined` မပါလျှင် `user.name` ကိုသာ ပြန်ရမည်။
- `joined` ပါလျှင် `<name> (<joined>)` ကို ပြန်ရမည်။

လိုအပ်သည့် ရလဒ် — `exercise_4({ name: "Ada", joined: "2024-01-05" })` သည်
`"Ada (2024-01-05)"`, `exercise_4({ name: "Bo" })` သည် `"Bo"` ဖြစ်ရမည်။

## Exercise 5 — `unknown` ကို ခွဲခြားခြင်း

`exercise_5(value: unknown): string` ဟူသည့် function ကို ရေးပါ။

- `null` ဖြစ်လျှင် `"null"` ကို ပြန်ရမည်။
- `Array` ဖြစ်လျှင် `"array"` ကို ပြန်ရမည်။
- ကျန်အားလုံးအတွက် `typeof value` ရလဒ်ကို ပြန်ရမည် (`"string"`, `"number"`,
  `"boolean"`, `"undefined"`, `"object`)။

လိုအပ်သည့် ရလဒ် — `exercise_5("hi")` သည် `"string"`, `exercise_5(null)` သည် `"null"`,
`exercise_5([1, 2])` သည် `"array"`, `exercise_5({ a: 1 })` သည် `"object"` ဖြစ်ရမည်။

## Exercise 6 — Optional nesting ကို ဖတ်ခြင်း

`exercise_6(input: { profile?: { name?: string } }): string` ဟူသည့် function ကို
ရေးပါ။

- `input.profile?.name` ကို ဖတ်ရမည်။
- `name` မရှိလျှင် `"anonymous"` ကို ပြန်ရမည်။
- `input` တွင် `profile` မပါလျှင် error မ ဖြစ်ရမည်။

လိုအပ်သည့် ရလဒ် — `exercise_6({})` သည် `"anonymous"`,
`exercise_6({ profile: {} })` သည် `"anonymous"`,
`exercise_6({ profile: { name: "Ada" } })` သည် `"Ada"` ဖြစ်ရမည်။
