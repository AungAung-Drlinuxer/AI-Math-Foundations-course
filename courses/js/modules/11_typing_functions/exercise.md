# Module 11 — လေ့ကျင့်ခန်း

လေ့ကျင့်ခန်း တစ်ခုစီကို `modules/11_typing_functions/lab.ts` ထဲတွင် function တစ်ခုအဖြစ်
ရေးရမည်။ function အမည်နှင့် signature ကို သတ်မှတ်ထားသည့်အတိုင်း အတိအကျ
သုံးရမည်။ Helper function လိုအပ်လျှင် `_exercise_N_<name>` ဟု အမည်ပေးရမည်။

## Exercise 1 — Default parameter ပါသော greeting

`exercise_1(name: string, role: string = "guest"): string` ဟူသည့် function ကို
ရေးပါ။

- `role` မပါလျှင် သို့မဟုတ် `undefined` ဖြစ်လျှင် `"guest"` ကို သုံးရမည်။
- ရလဒ်ကို `Hello, <name> (<role>)` ပုံစံဖြင့် ပြန်ရမည်။

လိုအပ်သည့် ရလဒ် — `exercise_1("Ada")` နှင့် `exercise_1("Ada", undefined)` သည်
`"Hello, Ada (guest)"`, `exercise_1("Ada", "admin")` သည် `"Hello, Ada (admin)"`
ဖြစ်ရမည်။

## Exercise 2 — Rest parameter ဖြင့် ပေါင်းခြင်း

`exercise_2(base: number, ...extras: number[]): number` ဟူသည့် function ကို
ရေးပါ။

- `base` နှင့် `extras` အားလုံး၏ ပေါင်းလဒ်ကို ပြန်ရမည်။
- ရလဒ်ကို ဒသမ နှစ်နေရာအထိ ဖြတ်ရမည်။
- `extras` ဗလာဖြစ်လျှင် `base` ကိုသာ ပြန်ရမည်။

လိုအပ်သည့် ရလဒ် — `exercise_2(10)` သည် `10`, `exercise_2(10, 1, 2, 3)` သည် `16`,
`exercise_2(0.1, 0.2)` သည် `0.3`, `exercise_2(0)` သည် `0` ဖြစ်ရမည်။

## Exercise 3 — Optional discount parameter

`exercise_3(price: number, discount?: number): number` ဟူသည့် function ကို
ရေးပါ။

- `discount` မပါလျှင် `price` ကို ပြန်ရမည်။
- `discount` ပါလျှင် `price - discount` ကို ပြန်ရမည်။
- ရလဒ်ကို ဒသမ နှစ်နေရာအထိ ဖြတ်ရမည်။
- `discount` သည် `0` ဖြစ်လျှင်လည်း ပါဝင်သည်ဟု သတ်မှတ်ရမည် — `if (discount)`
  သုံးလျှင် `0` ကို လွတ်သွားမည်။

လိုအပ်သည့် ရလဒ် — `exercise_3(100)` သည် `100`, `exercise_3(100, 15)` သည် `85`,
`exercise_3(100, 0)` သည် `100`, `exercise_3(99.99, 10.005)` သည် `89.99` ဖြစ်ရမည်။

## Exercise 4 — Callback parameter လက်ခံသော function

`exercise_4(values: number[], format: (value: number) => string): string` ဟူသည့်
function ကို ရေးပါ။

- `values` ဒြပ်စင် တစ်ခုစီကို `format` ဖြင့် ပြောင်းရမည်။
- ရလဒ်များကို `", "` ဖြင့် ဆက်ရမည်။
- `values` ဗလာဖြစ်လျှင် `""` ကို ပြန်ရမည်။

လိုအပ်သည့် ရလဒ် — `exercise_4([1, 2], (value) => "#" + value)` သည် `"#1, #2"`,
`exercise_4([87.5], (value) => value.toFixed(1) + "%")` သည် `"87.5%"`,
`exercise_4([], (value) => String(value))` သည် `""` ဖြစ်ရမည်။

## Exercise 5 — Overload ရှိသော normalize helper

`lab.ts` ထဲတွင် overload signature နှစ်ခုပါသော `_exercise_5_normalize` helper ကို
ရေးပါ။

```ts
function _exercise_5_normalize(value: string): string;
function _exercise_5_normalize(value: number): number;
```

ထို့နောက် `exercise_5(value: string | number): string | number` ဟူသည့် function ကို
ရေးပါ။

- `_exercise_5_normalize` ၏ implementation သည် `string` ဖြစ်လျှင် အစနှင့် အဆုံး
  နေရာလွတ်များ ဖယ်ပြီး စာလုံးကြီးသို့ ပြောင်းရမည်။ `number` ဖြစ်လျှင် ဒသမ
  နှစ်နေရာအထိ ဖြတ်ရမည်။
- `exercise_5` သည် `typeof` ဖြင့် ခွဲပြီး ကိုက်ညီသော overload ကို ခေါ်ရမည်။

လိုအပ်သည့် ရလဒ် — `exercise_5("  ada ")` သည် `"ADA"`, `exercise_5(2.345)` သည်
`2.35`, `exercise_5("bo")` သည် `"BO"`, `exercise_5(2)` သည် `2` ဖြစ်ရမည်။

## Exercise 6 — `void` callback ပါသော higher-order function

`exercise_6(messages: string[], visit: (line: string) => void): number` ဟူသည့်
function ကို ရေးပါ။

- `messages` ဒြပ်စင် တစ်ခုစီကို `trim()` လုပ်ရမည်။
- ဗလာဖြစ်သွားသော စာသားကို ကျော်ရမည်။
- ကျန်သော စာသားတစ်ခုစီအတွက် `visit` ကို `<count>. <trimmed>` ပုံစံဖြင့်
  ခေါ်ရမည်။ `count` သည် 1 မှ စတင်ပြီး တစ်ခုစီ တိုးသည်။
- `visit` ခေါ်ခဲ့သော အရေအတွက်ကို ပြန်ရမည်။

လိုအပ်သည့် ရလဒ် — `exercise_6(["  first ", "", "second"], visit)` သည် `2` ကို
ပြန်ပြီး `visit` ကို `"1. first"`, `"2. second"` ဖြင့် အစဉ်လိုက် ခေါ်ရမည်။
`exercise_6([], visit)` နှင့် `exercise_6(["   "], visit)` သည် `0` ကို ပြန်ရမည်။
