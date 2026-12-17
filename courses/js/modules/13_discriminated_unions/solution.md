# Module 13 — အဖြေ

## Exercise 1 — AsyncState ကို စာသားအဖြစ် ပြခြင်း

```ts
export function exercise_1(state: AsyncState<number>): string {
  switch (state.status) {
    case "loading":
      return "loading";
    case "success":
      return `success: ${state.data}`;
    case "error":
      return `error: ${state.message}`;
  }
}
```

switch သည် discriminant ဖြစ်သော `state.status` ကို စစ်သည်။ `case "success"` branch
တွင် TypeScript က `state` ကို `{ status: "success"; data: number }` သို့ narrowing
လုပ်ပေးသဖြင့် `state.data` ကို ဖတ်နိုင်သည်။ `case "error"` တွင်လည်း `state.message`
ကိုသာ ဖတ်နိုင်သည်။ default branch မလိုအပ်ပါ — case သုံးခုလုံးသည် variant အားလုံးကို
ဖုံးလွှမ်းသဖြင့် function ၏ အဆုံးသို့ ရောက်နိုင်သော လမ်းကြောင်း မရှိတော့ပါ။

## Exercise 2 — CounterAction reducer

```ts
export function exercise_2(count: number, action: CounterAction): number {
  switch (action.type) {
    case "increment":
      return count + action.by;
    case "decrement":
      return count - action.by;
    case "reset":
      return 0;
    default:
      return _assertNever(action);
  }
}
```

reducer သည် state အမျိုးအစားတူ တန်ဖိုးကို ပြန်ပေးပြီး action ၏ discriminant က
လုပ်ဆောင်ချက်ကို ဆုံးဖြတ်သည်။ `default` တွင် `action` သည် `never` ဖြစ်နေသဖြင့်
`_assertNever` ကို ခေါ်နိုင်သည်။ `CounterAction` တွင် variant အသစ် ထည့်ပြီး case
မထည့်လျှင် ထို လိုင်းတွင် compile error ပေါ်လာမည်။

## Exercise 3 — Notification channel handler

```ts
export function exercise_3(notification: Notification): string {
  switch (notification.channel) {
    case "email":
      return `email -> ${notification.to}: ${notification.subject}`;
    case "sms":
      return `sms -> ${notification.to}: ${notification.text}`;
    case "push":
      return `push -> ${notification.deviceId}`;
    default:
      return _assertNever(notification);
  }
}
```

discriminant သည် `channel` ဖြစ်သည်။ email နှင့် sms တွင် `to` ကို မျှဝေသုံးသော်လည်း
သက်ဆိုင်သော ဒုတိယ field ကွာခြားသည် — email တွင် `subject`, sms တွင် `text`။ push
တွင် `to` မရှိဘဲ `deviceId` သာ ရှိသည်။ branch တစ်ခုစီတွင် ထို field များကိုသာ
ဖတ်နိုင်သည်။

## Exercise 4 — Shape ၏ ဧရိယာကို exhaustive switch ဖြင့် တွက်ခြင်း

```ts
export function exercise_4(shape: Shape): number {
  let area: number;
  switch (shape.kind) {
    case "circle":
      area = Math.PI * shape.radius ** 2;
      break;
    case "rect":
      area = shape.width * shape.height;
      break;
    case "square":
      area = shape.side ** 2;
      break;
    default:
      return _assertNever(shape);
  }
  return Math.round(area * 100) / 100;
}
```

case တစ်ခုစီက area ကို တွက်ပြီး `break` ဖြင့် ထွက်သည်။ ထို့ကြောင့် switch ပြီးနောက်တွင်
`area` သည် အမြဲ သတ်မှတ်ပြီး ဖြစ်ကြောင်း TypeScript က သိသည်။ default branch က
`return` ဖြင့် ချက်ချင်း ထွက်သဖြင့် ထို branch တွင် `area` ကို မသုံးရပါ။
`Math.round(area * 100) / 100` သည် ဒသမ နှစ်နေရာအထိ ဖြတ်သည်။

## Exercise 5 — Result type ကို စာသားအဖြစ် ပြခြင်း

```ts
export function exercise_5(result: Result<number>): string {
  return result.ok ? `ok: ${result.data}` : `error: ${result.error}`;
}
```

`ok` သည် boolean literal discriminant ဖြစ်သည်။ ternary ၏ ပထမ branch တွင် `result` သည်
`{ ok: true; data: number }` ဖြစ်ပြီး ဒုတိယ branch တွင် `{ ok: false; error: string }`
ဖြစ်သည်။ ထို့ကြောင့် `data` နှင့် `error` ကို သက်ဆိုင်ရာ branch တွင်သာ ဖတ်နိုင်သည်။

## Exercise 6 — Loose object ကို AsyncState သို့ ပြောင်းခြင်း

```ts
export function exercise_6(legacy: LegacyState): AsyncState<number> {
  if (legacy.status === "loading") {
    return { status: "loading" };
  }
  if (legacy.status === "success" && legacy.data !== undefined) {
    return { status: "success", data: legacy.data };
  }
  return { status: "error", message: `invalid legacy status: ${legacy.status}` };
}
```

`LegacyState` သည် `status: string` နှင့် optional `data` ကိုသာ သိသည်။ ထို input ကို
တိုက်ရိုက် `AsyncState` အဖြစ် မသတ်မှတ်နိုင်ပါ — variant သုံးခုအနက် မည်သည့်တစ်ခု
ဖြစ်ကြောင်း စစ်ရသည်။ loading ကို အရင် စစ်သည်။ success ဖြစ်လျှင် `data` ရှိမရှိ
ထပ်စစ်ရသည်။ `data` မရှိသော success သည် AsyncState ၏ success variant နှင့် မကိုက်ညီသဖြင့်
error variant အဖြစ် ပြောင်းသည်။ ဤနည်းဖြင့် ပြန်ပေးသော object တိုင်းသည် variant
တစ်ခုတည်းနှင့်သာ ကိုက်ညီသည်။

## စမ်းသပ်ခြင်း

```bash
node modules/13_discriminated_unions/lab.ts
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
