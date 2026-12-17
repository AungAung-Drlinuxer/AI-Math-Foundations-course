# Module 08 — လေ့ကျင့်ခန်း

လေ့ကျင့်ခန်း တစ်ခုစီကို `modules/08_basic_types/lab.ts` ထဲတွင် function တစ်ခုအဖြစ်
ရေးရမည်။ function အမည်ကို သတ်မှတ်ထားသည့်အတိုင်း အတိအကျ သုံးရမည်။

လေ့ကျင့်ခန်း ၅ တွင် သုံးသော type နှစ်ခုကို `lab.ts` မှ export လုပ်ထားရမည်။

```ts
export type OrderLine = {
  price: number;
  qty?: number;
};

export type Order = {
  items: readonly OrderLine[];
  discount?: number;
};
```

## Exercise 1 — Tuple ဖြင့် အငယ်ဆုံးနှင့် အကြီးဆုံးကို ပြန်ခြင်း

`exercise_1(values: readonly number[]): [number, number]` ဟူသည့် function ကို
ရေးပါ။

- အငယ်ဆုံးနှင့် အကြီးဆုံး တန်ဖိုးကို `[min, max]` tuple အဖြစ် ပြန်ရမည်။
- `values` ဗလာဖြစ်လျှင် `[0, 0]` ပြန်ရမည်။
- တန်ဖိုး တစ်ခုတည်း ရှိလျှင် `[v, v]` ပြန်ရမည်။
- ဝင်လာသော array ကို မပြင်ရ။

လိုအပ်သည့် ရလဒ် — `exercise_1([3, 1, 4, 1, 5])` သည် `[1, 5]`,
`exercise_1([7])` သည် `[7, 7]`, `exercise_1([-2.5, -9])` သည် `[-9, -2.5]`,
`exercise_1([])` သည် `[0, 0]` ဖြစ်ရမည်။

## Exercise 2 — `readonly` array ကို မပြင်ဘဲ သယ်ခြင်း

`exercise_2(items: readonly string[], next: string): readonly string[]` ဟူသည့်
function ကို ရေးပါ။

- `next` သည် `items` ထဲတွင် ရှိပြီးသား ဖြစ်လျှင် `items` ကို ပြန်ရမည်။
- မရှိလျှင် `items` ကို မပြင်ဘဲ array အသစ် တစ်ခုတွင် `next` ကို အဆုံးမှ
  ထည့်ပြီး ပြန်ရမည်။
- ရလဒ်သည် `readonly string[]` type ဖြစ်ရမည်။

လိုအပ်သည့် ရလဒ် — `exercise_2(["a", "b"], "c")` သည် `["a", "b", "c"]` ဖြစ်ပြီး
မူရင်း array သည် `["a", "b"]` အတိုင်း ကျန်ရမည်။ `exercise_2(["a", "b"], "b")`
သည် မူရင်း array ကို တိုက်ရိုက် ပြန်ရမည်။

## Exercise 3 — Object shape ကို စစ်ခြင်း

`exercise_3(value: unknown): boolean` ဟူသည့် function ကို ရေးပါ။

`value` သည် အောက်ပါ အခြေအနေများအားလုံး ပြည့်မီလျှင် `true` ပြန်ရမည်။

- `null` မဟုတ်သော object ဖြစ်ရမည်။ Array မဟုတ်ရ။
- `id` သည် ဗလာမဟုတ်သော `string` ဖြစ်ရမည်။
- `name` သည် ဗလာမဟုတ်သော `string` ဖြစ်ရမည်။
- `price` သည် `number` ဖြစ်ပြီး `Number.isFinite` မှန်၍ 0 ထက် မနည်းရမည်။
- `tags` မပါလျှင် မှန်သည်။ ပါလျှင် `string` များသာ ပါသော array ဖြစ်ရမည်။
- အခြား property ပိုပါလျှင် လက်ခံရမည်။

လိုအပ်သည့် ရလဒ် — `{ id: "p1", name: "Pen", price: 1.5 }` သည် `true`,
`{ id: "p1", name: "Pen", price: 1.5, tags: ["office"] }` သည် `true`,
`{ id: "p1", name: "Pen", price: 1.5, tags: ["office", 2] }` သည် `false`,
`{ id: "p1", name: "Pen", price: -1 }` သည် `false`, `null` သည် `false`,
`[]` သည် `false` ဖြစ်ရမည်။

## Exercise 4 — `unknown` ကို ကိန်းဂဏန်းအဖြစ် safe parse လုပ်ခြင်း

`exercise_4(value: unknown): number | null` ဟူသည့် function ကို ရေးပါ။

- `value` သည် `number` ဖြစ်လျှင် finite ဖြစ်မှ ၎င်းကို ပြန်ရမည်၊ မဟုတ်လျှင် `null`။
- `value` သည် `string` ဖြစ်လျှင် အစနှင့် အဆုံးရှိ ကွက်လပ်များကို ဖြတ်ပြီး
  အောက်ပါ ပုံစံများကိုသာ ကိန်းဂဏန်းအဖြစ် လက်ခံရမည် — အမှတ်အသား (`+`/`-`)
  ပါနိုင်သည်၊ ဒသမကိန်း ပါနိုင်သည်၊ `e`/`E` exponent ပါနိုင်သည်။ ကိုက်ညီလျှင်
  `Number` ဖြင့် ပြောင်းပြီး finite ဖြစ်မှ ပြန်ရမည်။
- `"0x10"`, `"12px"`, `""`, ကွက်လပ်သာ ပါသော string တို့သည် `null` ဖြစ်ရမည်။
- အခြား type အားလုံး (`boolean`, `null`, `undefined`, object, array) သည် `null`။

လိုအပ်သည့် ရလဒ် — `exercise_4(42)` သည် `42`, `exercise_4(" 42 ")` သည် `42`,
`exercise_4("3.5")` သည် `3.5`, `exercise_4("1e3")` သည် `1000`,
`exercise_4("abc")` သည် `null`, `exercise_4("0x10")` သည် `null`,
`exercise_4(true)` သည် `null`, `exercise_4(Number.NaN)` သည် `null` ဖြစ်ရမည်။

## Exercise 5 — Optional property ပါသော အော်ဒါ တွက်ချက်ခြင်း

`exercise_5(order: Order): number` ဟူသည့် function ကို ရေးပါ။

- လိုင်း တစ်ခုစီအတွက် `price * (qty ?? 1)` ကို ပေါင်းရမည်။
- `discount` မပါလျှင် 0 ဟု ယူရမည်။ `discount` သည် ရာခိုင်နှုန်း ဖြစ်ပြီး
  ပေါင်းလဒ်မှ ထို ရာခိုင်နှုန်းကို လျှော့ရမည်။
- ရလဒ်ကို ဒသမ နှစ်နေရာအထိ ဖြတ်ရမည် — `Math.round(x * 100) / 100`။
- `items` ဗလာဖြစ်လျှင် `0` ပြန်ရမည်။

လိုအပ်သည့် ရလဒ် — `exercise_5({ items: [] })` သည် `0`,
`exercise_5({ items: [{ price: 10, qty: 2 }, { price: 5 }] })` သည် `25`,
`exercise_5({ items: [{ price: 10, qty: 2 }, { price: 5 }], discount: 10 })` သည် `22.5`,
`exercise_5({ items: [{ price: 0.1, qty: 3 }] })` သည် `0.3` ဖြစ်ရမည်။

## Exercise 6 — `void` return ပါသော writer

`exercise_6(names: readonly string[], write: (line: string) => void): void` ဟူသည့်
function ကို ရေးပါ။

- `names` ၏ element တစ်ခုစီအတွက် `write` ကို တစ်ကြိမ် ခေါ်ရမည်။
- ပေးသော စာသားသည် `<index>. <name>` ဖြစ်ပြီး `index` သည် 1 မှ စတင်ရမည်။
- Function သည် တန်ဖိုး မပြန်ရ — return statement မထည့်ရ။

လိုအပ်သည့် ရလဒ် — `exercise_6(["Ada", "Bo"], write)` သည် `write` ကို
`"1. Ada"`, `"2. Bo"` ဖြင့် အစဉ်လိုက် ခေါ်မည်ဖြစ်ပြီး return တန်ဖိုးသည်
`undefined` ဖြစ်ရမည်။ `exercise_6([], write)` သည် `write` ကို လုံးဝ မခေါ်ရ။
