# Module 19 — အဖြေ

## Exercise 1 — `safeParse` ရလဒ်ကို ခွဲခြားခြင်း

```ts
export const UserSchema = z.object({
  id: z.number().int().positive(),
  name: z.string().min(1),
  role: z.enum(["admin", "member", "guest"]),
  nickname: z.string().optional(),
});

export function exercise_1(input: unknown): string {
  const result = UserSchema.safeParse(input);
  if (result.success) return `valid: ${result.data.name}`;
  const issue = result.error.issues[0];
  if (issue === undefined) return "invalid: shape";
  const path = issue.path.length > 0 ? issue.path.join(".") : "shape";
  return `invalid: ${path}.${issue.code}`;
}
```

`safeParse` သည် ဘယ်တော့မှ `throw` မလုပ်ဘဲ `{ success: true, data }` သို့မဟုတ်
`{ success: false, error }` ကို ပြန်သည်။ `if (result.success)` စစ်ဆေးမှုသည်
discriminated union ကို narrow လုပ်သဖြင့် ထို branch တွင် `result.data` ကို၊
ကျန်တွင် `result.error` ကို ဖတ်နိုင်သည်။ `error.issues` သည် array ဖြစ်သဖြင့်
`issues[0]` သည် `undefined` ဖြစ်နိုင်သည် — ထို အခြေအနေကို `if (issue === undefined)`
ဖြင့် ဖမ်းထားသည်။ Code များဖြစ်သည့် `too_small`, `invalid_type`, `invalid_value`
သည် Zod ၏ issue code များ ဖြစ်သည်။

## Exercise 2 — Issue အားလုံး၏ path ကို စုစည်းခြင်း

```ts
export function exercise_2(input: unknown): string[] {
  const result = UserSchema.safeParse(input);
  if (result.success) return [];
  return result.error.issues.map((issue) =>
    issue.path.length > 0 ? issue.path.join(".") : "shape",
  );
}
```

Zod သည် ပထမ issue တွင်သာ ရပ်မနေဘဲ field အားလုံးကို စစ်ပြီး issue အားလုံးကို
စုစည်းထားသည်။ `path` သည် `(string | number)[]` ဖြစ်သဖြင့် array index ပါလျှင်
`tags.1` ကဲ့သို့ ဖော်ပြသည်။ `{}` ကို စစ်လျှင် field သုံးခုလုံး မရှိသဖြင့် issue
သုံးခု ရသည်။

## Exercise 3 — Nested optional field

```ts
const ProfileSchema = z.object({
  profile: z.object({ name: z.string().min(1) }).optional(),
});

export function exercise_3(input: unknown): string {
  const result = ProfileSchema.safeParse(input);
  if (!result.success) return "invalid";
  return result.data.profile?.name ?? "anonymous";
}
```

`.optional()` သည် key မပါခြင်း (`undefined`) ကို ခွင့်ပြုသည်။ သို့သော် key ပါပြီး
`name` ဗလာဖြစ်လျှင် `min(1)` ကြောင့် မအောင်မြင်ပါ။ `profile: null` သည်လည်း
`optional()` မဟုတ်ဘဲ `.nullish()` ဖြင့်သာ ခွင့်ပြုမည်ဖြစ်သဖြင့် `"invalid"`
ပြန်သည်။ Result အောင်မြင်သည့်အခါ `result.data.profile` ၏ type သည်
`{ name: string } | undefined` ဖြစ်သဖြင့် `?.` ဖြင့် လုံခြုံစွာ ဖတ်သည်။

## Exercise 4 — Enum validation

```ts
const RoleSchema = z.enum(["admin", "member", "guest"]);

export function exercise_4(input: unknown): string {
  const result = RoleSchema.safeParse(input);
  return result.success ? `role: ${result.data}` : "role: invalid";
}
```

`z.enum` သည် literal value သုံးခုပါသော union ကို schema အဖြစ် ဖော်ပြသည်။
`result.data` ၏ type သည် `"admin" | "member" | "guest"` ဖြစ်သဖြင့် နောက်ပိုင်းတွင်
switch ဖြင့် exhaustiveness စစ်နိုင်သည်။ `z.enum` သည် type တွင်သာမက runtime
တွင်ပါ စစ်သဖြင့် `"boss"`, `1`, `undefined` အားလုံး မအောင်မြင်ပါ။

## Exercise 5 — Default, trim နှင့် coerce

```ts
const QuerySchema = z.object({
  page: z.coerce.number().int().min(1).default(1),
  q: z.string().trim().default(""),
});

export function exercise_5(input: unknown): string {
  const result = QuerySchema.safeParse(input);
  if (!result.success) return "invalid query";
  return `q=${result.data.q}&page=${result.data.page}`;
}
```

URL query string မှ ရလာသော တန်ဖိုးများသည် စာသားအမြဲ ဖြစ်သည်။ `z.coerce.number()`
သည် `"2"` ကို `2` သို့ ပြောင်းသည်။ `"abc"` ကို `NaN` ဖြစ်စေသဖြင့် မအောင်မြင်ပါ။
`.default(1)` သည် key မပါခြင်း (`undefined`) အတွက်သာ အသုံးဝင်သည်။
`.trim()` သည် စာသား၏ အစနှင့် အဆုံးမှ နေရာလွတ်များကို ဖယ်သည်။
ထို့ကြောင့် `{ page: "2", q: "  ada  " }` သည် `q=ada&page=2` ဖြစ်လာသည်။

## Exercise 6 — `strictObject` ဖြင့် unknown key ကို ငြင်းပယ်ခြင်း

```ts
const OrderSchema = z.strictObject({
  sku: z.string().min(3),
  qty: z.number().int().positive(),
  discount: z.number().min(0).max(1).optional(),
});

export function exercise_6(input: unknown): string {
  const result = OrderSchema.safeParse(input);
  if (result.success) {
    const discount = result.data.discount ?? 0;
    return `${result.data.sku} x${result.data.qty} (discount ${discount})`;
  }
  const issue = result.error.issues[0];
  if (issue === undefined) return "invalid: shape.unknown";
  const path = issue.path.length > 0 ? issue.path.join(".") : "shape";
  return `invalid: ${path}.${issue.code}`;
}
```

`z.object` သည် unknown key များကို ဖြုတ်ပစ်သည် (strip)။ `z.strictObject` သည်
ထို key များကို `unrecognized_keys` code ဖြင့် ငြင်းပယ်သည်။ ထို issue ၏ `path` သည်
ဗလာဖြစ်သဖြင့် `shape` ဟု ပြသည်။ `discount` သည် optional ဖြစ်သဖြင့်
`result.data.discount` သည် `number | undefined` ဖြစ်သည်။ `?? 0` ဖြင့်
မပါသော အခြေအနေကို ကိုင်တွယ်သည်။

## စမ်းသပ်ခြင်း

```bash
node modules/19_runtime_validation_zod/lab.ts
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
