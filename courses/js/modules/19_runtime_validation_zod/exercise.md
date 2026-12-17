# Module 19 — လေ့ကျင့်ခန်း

လေ့ကျင့်ခန်း တစ်ခုစီကို `modules/19_runtime_validation_zod/lab.ts` ထဲတွင် function
တစ်ခုအဖြစ် ရေးရမည်။ Schema များကို module အဆင့်တွင် ကြေငြာရမည်။ Import ကို
`import { z } from "zod"` ဟု အတိအကျ သုံးရမည်။ Helper function များကို
`_exercise_N_<name>` ပုံစံဖြင့် အမည်ပေးရမည်။

ဤ module တွင် သုံးမည့် `UserSchema` သည် အောက်ပါအတိုင်း ဖြစ်ရမည်။

```ts
const UserSchema = z.object({
  id: z.number().int().positive(),
  name: z.string().min(1),
  role: z.enum(["admin", "member", "guest"]),
  nickname: z.string().optional(),
});
```

## Exercise 1 — `safeParse` ရလဒ်ကို ခွဲခြားခြင်း

`exercise_1(input: unknown): string` ကို ရေးပါ။

- `UserSchema.safeParse(input)` ကို သုံးရမည်။
- အောင်မြင်လျှင် `valid: <name>` ပြန်ရမည်။
- မအောင်မြင်လျှင် ပထမ issue ၏ path နှင့် code ကို `invalid: <path>.<code>` ပုံစံဖြင့်
  ပြန်ရမည်။ Path ဗလာဖြစ်လျှင် `shape` ဟု သုံးရမည်။

လိုအပ်သည့် ရလဒ် —
`exercise_1({ id: 1, name: "Ada", role: "admin" })` သည် `"valid: Ada"`,
`exercise_1({ id: 0, name: "", role: "boss" })` သည် `"invalid: id.too_small"`,
`exercise_1({ id: "1", name: "Ada", role: "admin" })` သည် `"invalid: id.invalid_type"`,
`exercise_1({ id: 1, name: "Ada", role: "boss" })` သည် `"invalid: role.invalid_value"`
ဖြစ်ရမည်။

## Exercise 2 — Issue အားလုံး၏ path ကို စုစည်းခြင်း

`exercise_2(input: unknown): string[]` ကို ရေးပါ။

- `UserSchema.safeParse(input)` ကို သုံးရမည်။
- အောင်မြင်လျှင် `[]` ပြန်ရမည်။
- မအောင်မြင်လျှင် issue တစ်ခုချင်း၏ path ကို issue အစဉ်အတိုင်း array အဖြစ်
  ပြန်ရမည်။ Path ဗလာဖြစ်လျှင် `"shape"` ကို ထည့်ရမည်။

လိုအပ်သည့် ရလဒ် —
`exercise_2({ id: 1, name: "Ada", role: "member" })` သည် `[]`,
`exercise_2({})` သည် `["id", "name", "role"]`,
`exercise_2({ id: 1, name: "", role: "boss" })` သည် `["name", "role"]` ဖြစ်ရမည်။

## Exercise 3 — Nested optional field

`ProfileSchema` ကို `z.object({ profile: z.object({ name: z.string().min(1) }).optional() })`
ဟု ကြေငြာပြီး `exercise_3(input: unknown): string` ကို ရေးပါ။

- မအောင်မြင်လျှင် `"invalid"` ပြန်ရမည်။
- အောင်မြင်ပြီး `profile` မပါလျှင် `"anonymous"` ပြန်ရမည်။
- အောင်မြင်ပြီး `profile.name` ပါလျှင် ထို စာသားကို ပြန်ရမည်။

လိုအပ်သည့် ရလဒ် — `exercise_3({})` သည် `"anonymous"`,
`exercise_3({ profile: { name: "Ada" } })` သည် `"Ada"`,
`exercise_3({ profile: { name: "" } })` သည် `"invalid"`,
`exercise_3({ profile: {} })` သည် `"invalid"`,
`exercise_3({ profile: null })` သည် `"invalid"` ဖြစ်ရမည်။

## Exercise 4 — Enum validation

`RoleSchema` ကို `z.enum(["admin", "member", "guest"])` ဟု ကြေငြာပြီး
`exercise_4(input: unknown): string` ကို ရေးပါ။

- အောင်မြင်လျှင် `role: <value>` ပြန်ရမည်။
- မအောင်မြင်လျှင် `"role: invalid"` ပြန်ရမည်။

လိုအပ်သည့် ရလဒ် — `exercise_4("admin")` သည် `"role: admin"`,
`exercise_4("guest")` သည် `"role: guest"`,
`exercise_4("boss")` သည် `"role: invalid"`, `exercise_4(1)` သည် `"role: invalid"`,
`exercise_4(undefined)` သည် `"role: invalid"` ဖြစ်ရမည်။

## Exercise 5 — Default, trim နှင့် coerce

`QuerySchema` ကို အောက်ပါအတိုင်း ကြေငြာပြီး `exercise_5(input: unknown): string` ကို
ရေးပါ။

```ts
const QuerySchema = z.object({
  page: z.coerce.number().int().min(1).default(1),
  q: z.string().trim().default(""),
});
```

- မအောင်မြင်လျှင် `"invalid query"` ပြန်ရမည်။
- အောင်မြင်လျှင် `q=<q>&page=<page>` ပြန်ရမည်။

လိုအပ်သည့် ရလဒ် — `exercise_5({})` သည် `"q=&page=1"`,
`exercise_5({ page: "2", q: "  ada  " })` သည် `"q=ada&page=2"`,
`exercise_5({ page: "0" })` သည် `"invalid query"`,
`exercise_5({ page: "abc" })` သည် `"invalid query"`,
`exercise_5({ q: 5 })` သည် `"invalid query"` ဖြစ်ရမည်။

## Exercise 6 — `strictObject` ဖြင့် unknown key ကို ငြင်းပယ်ခြင်း

`OrderSchema` ကို အောက်ပါအတိုင်း ကြေငြာပြီး `exercise_6(input: unknown): string` ကို
ရေးပါ။

```ts
const OrderSchema = z.strictObject({
  sku: z.string().min(3),
  qty: z.number().int().positive(),
  discount: z.number().min(0).max(1).optional(),
});
```

- အောင်မြင်လျှင် `<sku> x<qty> (discount <discount>)` ပြန်ရမည်။ `discount` မပါလျှင်
  `0` ကို သုံးရမည်။
- မအောင်မြင်လျှင် `invalid: <path>.<code>` ပြန်ရမည်။ Path ဗလာဖြစ်လျှင် `shape`
  ဟု သုံးရမည်။

လိုအပ်သည့် ရလဒ် — `exercise_6({ sku: "ABC-1", qty: 2 })` သည်
`"ABC-1 x2 (discount 0)"`,
`exercise_6({ sku: "ABC-1", qty: 2, discount: 0.1 })` သည် `"ABC-1 x2 (discount 0.1)"`,
`exercise_6({ sku: "ABC-1", qty: 2, extra: true })` သည် `"invalid: shape.unrecognized_keys"`,
`exercise_6({ sku: "AB", qty: 2 })` သည် `"invalid: sku.too_small"`,
`exercise_6({ sku: "ABC-1", qty: 0 })` သည် `"invalid: qty.too_small"` ဖြစ်ရမည်။
