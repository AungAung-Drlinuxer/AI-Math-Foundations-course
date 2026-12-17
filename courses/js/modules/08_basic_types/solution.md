# Module 08 — အဖြေ

## Exercise 1 — Tuple ဖြင့် အငယ်ဆုံးနှင့် အကြီးဆုံးကို ပြန်ခြင်း

```ts
export function exercise_1(values: readonly number[]): [number, number] {
  if (values.length === 0) return [0, 0];
  let min = values[0];
  let max = values[0];
  for (const value of values) {
    if (value < min) min = value;
    if (value > max) max = value;
  }
  return [min, max];
}
```

Return type ကို `[number, number]` ဟု ရေးထားသဖြင့် အရေအတွက် နှစ်ခု ပြန်ရမည်
ဖြစ်ပြီး element နှစ်ခုစလုံး `number` ဖြစ်ရမည်။ `number[]` ဟု ရေးလျှင်
အရေအတွက် မသေချာတော့ပါ။ `values` ကို `readonly number[]` ဟု လက်ခံသဖြင့်
array ကို မပြင်ကြောင်း type က အာမခံသည်။ `values[0]` ကို `min` နှင့် `max`
နှစ်ခုစလုံးအတွက် အစတန်ဖိုးအဖြစ် သုံးသည် — `strict` mode တွင်
`noUncheckedIndexedAccess` မဖွင့်ထားသဖြင့် `number` အဖြစ် ရသည်။

## Exercise 2 — `readonly` array ကို မပြင်ဘဲ သယ်ခြင်း

```ts
export function exercise_2(items: readonly string[], next: string): readonly string[] {
  if (items.includes(next)) return items;
  return [...items, next];
}
```

`readonly string[]` ပေါ်တွင် `push` မရှိသဖြင့် `[...items, next]` ဖြင့် array
အသစ် ဖန်တီးသည်။ ထို array သည် `string[]` ဖြစ်ပြီး `readonly string[]` သို့
အလိုအလျောက် assign လုပ်နိုင်သည်။ `next` ရှိပြီးသားဖြစ်လျှင် မူရင်း `items`
ကို တိုက်ရိုက် ပြန်သည် — array အသစ် မဖန်တီးသဖြင့် မလိုအပ်သော copy မဖြစ်ပါ။
မူရင်း array ကို မည်သည့်အခါမျှ မပြင်ပါ။

## Exercise 3 — Object shape ကို စစ်ခြင်း

```ts
export function exercise_3(value: unknown): boolean {
  if (typeof value !== "object" || value === null || Array.isArray(value)) return false;
  const candidate = value as Record<string, unknown>;
  if (typeof candidate.id !== "string" || candidate.id.length === 0) return false;
  if (typeof candidate.name !== "string" || candidate.name.length === 0) return false;
  if (typeof candidate.price !== "number") return false;
  if (!Number.isFinite(candidate.price) || candidate.price < 0) return false;
  if (candidate.tags === undefined) return true;
  if (!Array.isArray(candidate.tags)) return false;
  return candidate.tags.every((tag) => typeof tag === "string");
}
```

`typeof value !== "object"` နှင့် `value === null` ကို နှစ်ခုစလုံး စစ်ရခြင်းမှာ
`typeof null === "object"` ဖြစ်သောကြောင့် ဖြစ်သည်။ Array သည်လည်း
`typeof` တွင် `"object"` ဖြစ်သဖြင့် `Array.isArray` ဖြင့် ဖယ်သည်။ ထို့နောက်
`as Record<string, unknown>` ဖြင့် property များကို ဖတ်နိုင်သော်လည်း တန်ဖိုး
တစ်ခုချင်းစီကို `typeof` ဖြင့် စစ်ရသည် — `unknown` သည် မစစ်မီ မသုံးရသော
အချက်ကို ဤနေရာတွင် လိုက်နာထားသည်။ `price` အတွက် `Number.isFinite` က
`NaN` နှင့် `Infinity` ကိုပါ ဖယ်သည်။ `tags` မပါလျှင် ချက်ချင်း `true` ပြန်သည်။
Property ပိုပါလျှင် မစစ်ဘဲ လက်ခံသည် — structural typing ၏ အပြုအမူ ဖြစ်သည်။

## Exercise 4 — `unknown` ကို ကိန်းဂဏန်းအဖြစ် safe parse လုပ်ခြင်း

```ts
export function exercise_4(value: unknown): number | null {
  if (typeof value === "number") return Number.isFinite(value) ? value : null;
  if (typeof value === "string") {
    const trimmed = value.trim();
    if (!/^[+-]?(\d+\.?\d*|\.\d+)([eE][+-]?\d+)?$/.test(trimmed)) return null;
    const parsed = Number(trimmed);
    return Number.isFinite(parsed) ? parsed : null;
  }
  return null;
}
```

`unknown` ကို `typeof` ဖြင့် ခွဲပြီးမှ ဖတ်သည်။ String အတွက် `trim` လုပ်ပြီး
ကိန်းဂဏန်း ပုံစံနှင့် ကိုက်ညီမှသာ `Number` ဖြင့် ပြောင်းသည်။ Regex က
`"0x10"`, `"12px"`, `""` တို့ကို ဖယ်ပြီး `"1e3"`, `"-0.25"`, `".5"` တို့ကို
လက်ခံသည်။ `"12px"` ကို `Number("12px")` က `NaN` ပြန်မည်ဖြစ်သော်လည်း regex
ဖြင့် ကြိုတင် စစ်ထားသဖြင့် ရလဒ် ပိုမို တိကျသည်။ `Number.isFinite` ကို
နောက်ဆုံးတွင် ထပ်စစ်ရခြင်းမှာ `1e400` ကဲ့သို့ ကြီးမားသော string သည်
`Infinity` ဖြစ်သွားနိုင်သောကြောင့် ဖြစ်သည်။ ကျန်သော type အားလုံးအတွက်
`null` ပြန်သည်။

## Exercise 5 — Optional property ပါသော အော်ဒါ တွက်ချက်ခြင်း

```ts
export function exercise_5(order: Order): number {
  let total = 0;
  for (const line of order.items) {
    total += line.price * (line.qty ?? 1);
  }
  const discount = order.discount ?? 0;
  const afterDiscount = total * (1 - discount / 100);
  return Math.round(afterDiscount * 100) / 100;
}
```

`qty?: number` နှင့် `discount?: number` နှစ်ခုစလုံးသည် `undefined` ဖြစ်နိုင်ရန်
TypeScript က သိသည်။ ထို့ကြောင့် `??` ဖြင့် default တန်ဖိုး ပေးရသည် —
`??` သည် `0` ကို အစားမထိုးသဖြင့် `qty: 0` ဖြစ်သော လိုင်းသည် အရေအတွက် 0
ဖြစ်သည့်အတိုင်း ကျန်သည်။ `discount` ကို ရာခိုင်နှုန်းအဖြစ် ယူပြီး
`1 - discount / 100` ဖြင့် မြှောက်သည်။ Floating point ကြောင့်
`0.1 * 3 === 0.30000000000000004` ဖြစ်နိုင်သောကြောင့် ဒသမ နှစ်နေရာအထိ
`Math.round` ဖြင့် ဖြတ်သည်။

## Exercise 6 — `void` return ပါသော writer

```ts
export function exercise_6(names: readonly string[], write: (line: string) => void): void {
  let index = 0;
  for (const name of names) {
    index += 1;
    write(`${index}. ${name}`);
  }
}
```

`write` parameter ၏ type သည် `(line: string) => void` ဖြစ်သည်။ ခေါ်သူက
callback ကို ပေးရမည်ဖြစ်ပြီး function သည် ထို callback ကို အစဉ်လိုက် ခေါ်သည်။
Return type ကို `void` ဟု သတ်မှတ်ထားသဖြင့် တန်ဖိုး မပြန်ပါ။ `index` ကို
loop အပြင်ဘက်တွင် သတ်မှတ်ပြီး တစ်ကြိမ်စီ တိုးသဖြင့် နံပါတ်သည် 1 မှ စသည်။
ခေါ်သူသည် `lines` array ကို closure ဖြင့် ဖမ်းယူထားသောကြောင့် စာသားများကို
စုဆောင်းနိုင်သည်။ `void` သည် callback ၏ return တန်ဖိုးကို အသုံးမပြုကြောင်း
ဖော်ပြသည်; `(line: string) => number` ကဲ့သို့ တန်ဖိုး ပြန်သော function ကိုလည်း
`void` နေရာတွင် ပေးနိုင်သည်။

## စမ်းသပ်ခြင်း

```bash
node modules/08_basic_types/lab.ts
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
