# Module 19 — Zod ဖြင့် Runtime Validation

> Source lesson — https://acedevhub.com/learn/typescript/runtime-validation-with-zod
> ရည်ညွှန်း — Zod documentation (Basics, Defining schemas, Formatting errors)

Module 06 တွင် TypeScript ၏ type များသည် compile ချိန်တွင်သာ ရှိပြီး run ချိန်တွင်
ဖျက်ထားကြောင်း လေ့လာခဲ့သည်။ ထို အချက်သည် HTTP request, `JSON.parse`,
environment variable, file မှ ဖတ်ထားသော data ကဲ့သို့သော ပြင်ပမှ ဝင်လာသည့်
တန်ဖိုးများအတွက် အရေးကြီးသည်။ `as` ဖြင့် type ကြေငြာခြင်းသည် compiler ကို
ယုံကြည်စေရုံသာ ဖြစ်ပြီး runtime တွင် မည်သည့် စစ်ဆေးမှုမှ မပြုလုပ်ပါ။ Zod
schema သည် validator နှင့် static type ကို တစ်နေရာတည်းမှ ပေးသဖြင့် ထို
ကွာဟချက်ကို ဖြည့်ဆည်းပေးသည်။ ဤ module တွင် schema ရေးသားပုံ၊ `z.infer` ဖြင့်
type ယူပုံ၊ `parse` နှင့် `safeParse` ရွေးချယ်ပုံနှင့် API boundary တွင်
တစ်ကြိမ်သာ စစ်သည့် ပုံစံကို လေ့လာမည်။

## ၁။ ပြဿနာ — `as` cast သည် ဘာမှ မစစ်ပါ

`JSON.parse` သည် `any` ပြန်သည်။ ထို `any` ကို interface တစ်ခုအဖြစ် `as` ဖြင့်
ကြေငြာလိုက်လျှင် TypeScript က ထို ကြေငြာချက်ကို လက်ခံသည်။ သို့သော်
ကွန်ရက်မှ ရလာသော JSON တွင် ဂဏန်းအစား စာသား ပါလာလျှင် run ချိန်တွင်
အမှား ဖြစ်သည်။

```ts
type User = { id: number; name: string };

const raw: unknown = JSON.parse('{"id":"1","name":"Ada"}');
const user = raw as User;

console.log(typeof user.id, user.id);
// → string 1

console.log(user.id + 1);
// → 11

try {
  console.log(user.id.toFixed(2));
} catch (error) {
  console.log(error instanceof Error ? error.message : "unknown");
  // → user.id.toFixed is not a function
}
```

`user.id` သည် type အရ `number` ဖြစ်သော်လည်း runtime တွင် စာသား `"1"` ဖြစ်သည်။
`user.id + 1` သည် `"11"` ဖြစ်လာပြီး `toFixed` ကို ခေါ်လျှင် `TypeError` ဖြစ်သည်။
`tsc --noEmit` သည် ဤ code ကို အမှား မပေးပါ — type ကြေငြာချက်နှင့် runtime
တန်ဖိုး မကိုက်ညီကြောင်းကို compiler က မသိပါ။ ထို အချက်ကို "type erasure"
ဟု ခေါ်သည်။

## ၂။ Zod schema နှင့် `z.infer` — validator နှင့် type တစ်ခုတည်းမှ

Zod တွင် schema ကို `z.object`, `z.string`, `z.number`, `z.enum`, `z.optional`
စသည့် builder များဖြင့် ရေးသည်။ Schema သည် runtime တွင် စစ်ဆေးမှု လုပ်သည့်
object တစ်ခုဖြစ်ပြီး ၎င်းမှ static type ကို `z.infer<typeof Schema>` ဖြင့်
ထုတ်ယူနိုင်သည်။ ထို့ကြောင့် type ကို သီးသန့် ရေးထားရန် မလိုဘဲ schema ကို
ပြင်လျှင် type ပါ အလိုအလျောက် လိုက်ပြောင်းသည်။

```ts
import { z } from "zod";

const UserSchema = z.object({
  id: z.number().int().positive(),
  name: z.string().min(1),
  role: z.enum(["admin", "member", "guest"]),
});

type User = z.infer<typeof UserSchema>;

const user: User = UserSchema.parse({ id: 1, name: "Ada", role: "admin" });
console.log(user.name, user.role);
// → Ada admin
```

`z.infer<typeof UserSchema>` သည်
`{ id: number; name: string; role: "admin" | "member" | "guest" }` နှင့်
ညီမျှသည်။ `z.enum` သည် literal union ကို ဖန်တီးသဖြင့် `role` ၏ type သည်
string မဟုတ်ဘဲ သတ်မှတ်ထားသော စာသားသုံးခုသာ ဖြစ်သည်။ ထို type ကို
`switch` ဖြင့် စစ်လျှင် exhaustiveness စစ်ဆေးမှု (module 10, 13) ကိုပါ
အသုံးချနိုင်သည်။

`z.infer` ကို သုံးမည့်အစား `type User = { ... }` ကို လက်ဖြင့် ရေးခြင်းသည်
အလုပ်လုပ်သော်လည်း schema နှင့် type နှစ်ခု ကွဲသွားနိုင်သည် (drift)။
ဥပမာ field အသစ်တစ်ခု ထည့်လိုက်ပြီး type ကို မပြင်မိလျှင် TypeScript သည်
ထို field ကို မသိသဖြင့် အမှားငုပ်သွားနိုင်သည်။

နည်းလမ်းများကို နှိုင်းယှဉ်ကြည့်ပါ။

| နည်းလမ်း | runtime စစ်ပါသလာ | static type ရပါသလာ | အားနည်းချက် |
|---|---|---|---|
| `as User` cast | မစစ်ပါ | ကြေငြာချက်အရ ရသည် | မှားသော data ကို ခွင့်ပြုသည် |
| `typeof` စစ်ဆေးမှု / type predicate | စစ်သည် | လက်ရေးဖြင့် ရေးရသည် | စစ်ဆေးမှုနှင့် type ကို နှစ်နေရာ ထိန်းရသည် |
| interface + သီးသန့် validator | စစ်သည် | ရသည် | နှစ်ခု ကွဲသွားနိုင်သည် |
| Zod schema + `z.infer` | စစ်သည် | schema မှ တိုက်ရိုက် ရသည် | dependency အသစ်၊ bundle size |
| JSON Schema + codegen | စစ်သည် | codegen လိုသည် | build step ထပ်တိုး |

Zod သည် နယ်စပ်တွင် စစ်ဆေးမှု တစ်ခုတည်းကို အခြေခံသည်။ ထို နယ်စပ်၏ အတွင်းသို့
ရောက်လာသော data သည် schema ဖြင့် စစ်ပြီးဖြစ်သဖြင့် အတွင်းပိုင်း function
များတွင် type ကို ယုံကြည်နိုင်သည်။

**Figure 1 — request နယ်စပ်တွင် schema ဖြင့် စစ်ပြီး လမ်းကြောင်း နှစ်ခုသို့ ခွဲပုံ**

```mermaid
flowchart TD
  A["request body (unknown)"] --> B["schema.safeParse(body)"]
  B -->|"success: true"| C["z.infer အရ typed data"]
  C --> D["handler သည် data ကို သုံးသည်"]
  B -->|"success: false"| E["error.issues"]
  E --> F["400 response (path + code)"]
```

ပုံရှင်းလင်းချက်။ ဤပုံသည် `unknown` အဖြစ် ဝင်လာသော request body ကို schema ဖြင့်
စစ်သည့် လမ်းကြောင်းကို ပြသည်။ စစ်ဆေးမှု အောင်မြင်လျှင် `success: true` လမ်းကြောင်း
ဖြင့် `z.infer` မှ ရထားသော type ရှိသည့် data ကို handler သို့ ပေးသည်။
မအောင်မြင်လျှင် `success: false` လမ်းကြောင်းဖြင့် `error.issues` ကို ယူပြီး
issue ၏ path နှင့် code ကို အသုံးပြု၍ 400 response ပြန်သည်။ ထို နှစ်ခုမှလွဲ၍
အခြား လမ်းကြောင်း မရှိသဖြင့် မစစ်ထားသော data သည် handler ထဲသို့ မရောက်နိုင်ပါ။

## ၃။ `parse` နှင့် `safeParse` — throw သို့မဟုတ် result

Zod တွင် စစ်ဆေးရန် method နှစ်မျိုး ရှိသည်။ `parse` သည် မအောင်မြင်လျှင်
`ZodError` ကို `throw` လုပ်သည်။ `safeParse` သည် မအောင်မြင်လျှင်
`{ success: false, error }` ကို ပြန်သည်။ Async refinement သို့မဟုတ် transform
ပါလျှင် `parseAsync` နှင့် `safeParseAsync` ကို သုံးရမည်။

| Method | မအောင်မြင်လျှင် | သင့်တော်သော နေရာ |
|---|---|---|
| `parse` | `ZodError` ကို throw | မမှန်လျှင် bug ဖြစ်သည့် အတွင်းပိုင်း data |
| `safeParse` | `{ success: false, error }` | user input, API request |
| `parseAsync` | async throw | async refinement ပါသော schema |
| `safeParseAsync` | `{ success: false, error }` | async refinement ပါသော user input |

`parse` ကို သုံးသော နေရာတွင် အမှားကို `try` / `catch` ဖြင့် ဖမ်းပြီး
`error instanceof z.ZodError` ဖြင့် စစ်သည်။

```ts
try {
  UserSchema.parse({ id: 0, name: "", role: "boss" });
} catch (error) {
  if (error instanceof z.ZodError) {
    console.log(error.issues.length, error.issues[0]?.path.join("."), error.issues[0]?.code);
    // → 3 id too_small

    console.log(error.issues.map((issue) => `${issue.path.join(".")}:${issue.code}`).join(", "));
    // → id:too_small, name:too_small, role:invalid_value
  }
}
```

`error.issues` သည် array တစ်ခုဖြစ်ပြီး issue တစ်ခုစီတွင် `path`, `code`,
`message` ပါသည်။ `code` သည် အမှား အမျိုးအစားကို စက်ဖတ်နိုင်သော စာသားဖြင့်
ဖော်ပြသည် — `too_small`, `invalid_type`, `invalid_value`, `invalid_format`,
`unrecognized_keys` စသည်ဖြင့်။ UI တွင် ပြရန် `message` ကို သုံးပြီး logic တွင်
ခွဲခြားရန် `code` ကို သုံးသည်။

`safeParse` ကို သုံးလျှင် `throw` မရှိဘဲ branch နှစ်ခုခွဲသည်။

```ts
const result = UserSchema.safeParse({ id: 1, name: "Ada", role: "boss" });

if (!result.success) {
  console.log(result.error.issues.map((issue) => `${issue.path.join(".")}:${issue.code}`).join(", "));
  // → role:invalid_value
} else {
  console.log(result.data.name);
}

const ok = UserSchema.safeParse({ id: 1, name: "Ada", role: "member" });
console.log(ok.success, ok.success ? ok.data.role : "-");
// → true member
```

`result` ၏ type သည် `{ success: true; data: User } | { success: false; error: ZodError }`
ဖြစ်သည်။ `if (!result.success)` စစ်ဆေးမှုသည် discriminated union ၏ discriminant
ဖြစ်သဖြင့် branch တစ်ခုစီတွင် သက်ဆိုင်သော field ကိုသာ ဖတ်နိုင်သည်။ ဤ ပုံစံသည်
module 13 တွင် လေ့လာခဲ့သော result union နှင့် တူညီသည်။

## ၄။ Shape ကို တိကျစေခြင်း — optional, default, coerce, strict, nested

Field တစ်ခုချင်း၏ စည်းမျဉ်းများကို schema builder ပေါ်တွင် chain လုပ်ထားသည်။
`.optional()` သည် `undefined` ကို ခွင့်ပြုပြီး `.default()` သည် key မပါလျှင်
တန်ဖိုး အစားထိုးပေးသည်။

```ts
const ProfileSchema = z.object({
  nickname: z.string().optional(),
  tags: z.array(z.string()).default([]),
});

console.log(JSON.stringify(ProfileSchema.parse({})));
// → {"tags":[]}

console.log(JSON.stringify(ProfileSchema.parse({ nickname: "A", tags: ["ts"] })));
// → {"nickname":"A","tags":["ts"]}

console.log(ProfileSchema.safeParse({ nickname: 5 }).success);
// → false
```

`.default()` သည် `undefined` အတွက်သာ အလုပ်လုပ်သည်။ `null` ကို default ဖြင့်
မဖြည့်ပါ — `null` လက်ခံလိုလျှင် `.nullable()` ကို ထပ်ပေါင်းရမည်။

`z.object` သည် schema တွင် မပါသော key များကို ဖြုတ်ပစ်သည် (strip)။
ထို့ကြောင့် `{ id: 1, extra: true }` ကို စစ်လျှင် အောင်မြင်သော်လည်း output
တွင် `extra` မပါတော့ပါ။ Unknown key ကို အမှားအဖြစ် သတ်မှတ်လိုလျှင်
`z.strictObject` (သို့မဟုတ် `z.object(...).strict()`) ကို သုံးရမည်။

```ts
const stripped = z.object({ id: z.number() }).safeParse({ id: 1, extra: true });
console.log(stripped.success, JSON.stringify(stripped.success ? stripped.data : null));
// → true {"id":1}

const strict = z.strictObject({ sku: z.string() }).safeParse({ sku: "A", extra: true });
if (!strict.success) {
  const issue = strict.error.issues[0];
  console.log(issue?.code, issue?.path.length, issue?.message);
  // → unrecognized_keys 0 Unrecognized key: "extra"
}
```

Nested object နှင့် optional ကို ပေါင်းစပ်လျှင် အောက်ပါအတိုင်း ရေးသည်။

```ts
const AccountSchema = z.object({
  profile: z.object({ name: z.string().min(1) }).optional(),
});

console.log(JSON.stringify(AccountSchema.parse({})));
// → {}

console.log(AccountSchema.safeParse({ profile: { name: "" } }).success);
// → false
```

URL query string ကဲ့သို့သော စာသားများကို ဂဏန်းအဖြစ် ပြောင်းရန်
`z.coerce.number()` ကို သုံးသည်။ `.trim()` သည် စာသား၏ အစနှင့် အဆုံးမှ
နေရာလွတ်များကို ဖယ်သည်။

```ts
const QuerySchema = z.object({
  page: z.coerce.number().int().min(1).default(1),
  q: z.string().trim().default(""),
});

console.log(JSON.stringify(QuerySchema.parse({})));
// → {"page":1,"q":""}

console.log(JSON.stringify(QuerySchema.parse({ page: "2", q: "  ada  " })));
// → {"page":2,"q":"ada"}

console.log(QuerySchema.safeParse({ page: "0" }).success);
// → false
```

## ၅။ API boundary pattern — နယ်စပ်တွင် တစ်ကြိမ်သာ စစ်ခြင်း

အသုံးချ program တွင် ပြင်ပမှ data ဝင်လာသည့် နေရာများ ရှိသည် — HTTP request
body, query string, environment variable, `localStorage`, config file, webhook
payload, ပြင်ပ API ၏ response။ ထို နေရာတစ်ခုချင်းစီတွင် schema ဖြင့် တစ်ကြိမ်
စစ်ပြီး အတွင်းပိုင်းသို့ typed data ကိုသာ ပို့သင့်သည်။

```ts
type CreateUser = z.infer<typeof UserSchema>;

function handleCreate(body: unknown): { status: number; body: string } {
  const result = UserSchema.safeParse(body);
  if (!result.success) {
    const first = result.error.issues[0];
    const path = first?.path.join(".") ?? "shape";
    return { status: 400, body: `invalid field: ${path}` };
  }
  return { status: 201, body: `created: ${result.data.name}` };
}

console.log(handleCreate({ id: 1, name: "Ada", role: "admin" }));
// → { status: 201, body: 'created: Ada' }

console.log(handleCreate({ id: 0, name: "Ada", role: "admin" }));
// → { status: 400, body: 'invalid field: id' }
```

**Figure 2 — Request တစ်ခုသည် schema ကို ဖြတ်ပြီး service သို့ ရောက်ပုံ**

```mermaid
sequenceDiagram
    participant C as Client
    participant H as Route handler
    participant S as UserSchema
    participant D as Service
    C->>H: POST /users (JSON)
    H->>S: safeParse(body)
    alt success: false
        S-->>H: issues
        H-->>C: 400 invalid field: id
    else success: true
        S-->>H: data (User)
        H->>D: createUser(data)
        D-->>H: saved user
        H-->>C: 201 created: Ada
    end
```

ပုံရှင်းလင်းချက်။ Client မှ လာသော JSON သည် route handler ထံ `unknown` အဖြစ်
ရောက်သည်။ Handler သည် ၎င်းကို `UserSchema.safeParse` သို့ ပေးသည်။
မအောင်မြင်လျှင် `issues` ကို ယူပြီး 400 ပြန်သည် — service သို့ ဘာမှ မပို့ပါ။
အောင်မြင်လျှင် `data` ၏ type သည် `User` ဖြစ်သဖြင့် service သို့ တိုက်ရိုက်
ပေးနိုင်သည်။ Service ထဲတွင် schema ကို ထပ်မစစ်တော့ပါ — စစ်ဆေးမှုသည်
နယ်စပ်တွင် တစ်ကြိမ်သာ ဖြစ်သည်။ ထို့ကြောင့် validation နှင့် business logic
ကို ရောနှောခြင်း မရှိဘဲ handler သည် mapping တာဝန်ကိုသာ ယူသည်။

Schema ကို domain type အဖြစ် သတ်မှတ်ပြီး service function များက ထို type ကို
လက်ခံခြင်းသည် နယ်စပ်၏ တာဝန်ကို ရှင်းလင်းစေသည်။

```ts
function createUser(data: CreateUser): string {
  return `saved ${data.name} (${data.role})`;
}
```

`handleCreate` သည် result ကို စစ်ပြီးမှ `createUser(result.data)` ကို ခေါ်သည်။
`createUser` သည် `unknown` ကို လက်မခံသဖြင့် မစစ်ထားသော data ကို မပေးနိုင်ပါ။
ဤ ပုံစံကို module 20 တွင် JavaScript မှ TypeScript သို့ ရွှေ့သည့်အခါ
နယ်စပ်အလွှာအဖြစ် ထပ်မံ အသုံးချမည်။

## ၆။ သတိပြုရန်

1. **`as` ကြေငြာချက်သည် validation မဟုတ်ပါ။** `raw as User` သည် compiler ကို
   ယုံကြည်စေရုံသာ ဖြစ်သည်။ Schema ဖြင့် `safeParse` သို့မဟုတ် `parse` ကို
   ဖြတ်ပြီးမှ type ကို ယုံကြည်နိုင်သည်။
2. **`.default()` သည် `undefined` အတွက်သာ ဖြစ်သည်။** `null` ကို default ဖြင့်
   မဖြည့်ပါ။ `null` ကို လက်ခံလိုလျှင် `.nullable()` ကို သီးသန့် ထည့်ရမည်။
3. **Unknown key များကို default အနေအထားဖြင့် ဖြုတ်ပစ်သည်။** ထို အပြုအမူသည်
   များသောအားဖြင့် လိုအပ်သည့် အရာ ဖြစ်သော်လည်း security အတွက် တင်းကြပ်လိုလျှင်
   `z.strictObject` ကို သုံးရမည်။
4. **`z.infer` နှင့် `z.input` ကွာခြားချက်။** `.default()` သို့မဟုတ် `transform`
   ပါသော schema တွင် input type (မစစ်မီ) နှင့် output type (စစ်ပြီး) မတူပါ။
   `z.input<typeof S>` သည် လက်ခံသော type ကို၊ `z.output<typeof S>` သည်
   ပြန်ပေးသော type ကို ပြသည်။ `z.infer` သည် output type ဖြစ်သည်။
5. **စစ်ဆေးမှုကို နယ်စပ်တွင် တစ်ကြိမ်သာ လုပ်ရမည်။** Function တိုင်းတွင်
   schema စစ်ခြင်းသည် ကုန်ကျစရိတ် တိုးစေပြီး type ကို မယုံကြည်နိုင်ကြောင်း
   ပြသည်။ စစ်ပြီးသော data ကို typed parameter ဖြင့် လက်ခံရမည်။
6. **`parse` ကို user input အတွက် မသုံးသင့်ပါ။** User input သည် မမှန်နိုင်သောကြောင့်
   `safeParse` ဖြင့် ရလဒ်ကို စစ်ပြီး သင့်တော်သော HTTP status ပြန်ရမည်။
   `parse` သည် မမှန်လျှင် bug ဖြစ်သည့် အတွင်းပိုင်း data အတွက် သင့်တော်သည်။
7. **Zod version ကွာခြားချက်။** ဤ lab သည် Zod 4.6.7 ကို သုံးသည်။ Zod 4 တွင်
   `z.string().email()` အစား `z.email()` ကို အကြံပြုပြီး issue code အများအပြား
   ပြောင်းလဲထားသည် (ဥပမာ `invalid_string` → `invalid_format`)။ Zod 3 မှ code
   ကူးယူလျှင် code အမည်များကို ပြန်စစ်ရမည်။
8. **Message ကို ပြင်နိုင်သည်။** `z.string().min(1, "name is required")` ကဲ့သို့
   ဒုတိယ argument ဖြင့် message ကို အစားထိုးနိုင်သည်။ UI ဘာသာစကားအတွက်
   message များကို တစ်နေရာတည်းတွင် စီမံရန် အကြံပြုသည်။

## ၇။ ကိုယ်တိုင် စစ်ဆေးရန်

**မေးခွန်း 1** — `const user = raw as User;` သည် runtime တွင် ဘာစစ်ဆေးမှု လုပ်သနည်း။

**အဖြေ** — ဘာမှ မလုပ်ပါ။ TypeScript ၏ type များသည် compile ချိန်တွင်သာ ရှိပြီး
run ချိန်တွင် ဖျက်ထားသည်။ `as` သည် compiler အတွက် ကြေငြာချက်သာ ဖြစ်သည်။

**မေးခွန်း 2** — `z.infer<typeof UserSchema>` ကို သုံးခြင်း၏ အကျိုးကျေးဇူးကား
အဘယ်နည်း။

**အဖြေ** — Schema နှင့် static type ကို တစ်နေရာတည်းမှ ရသဖြင့် နှစ်ခု ကွဲသွားခြင်း
(drift) မဖြစ်နိုင်ပါ။ Schema ကို ပြင်လျှင် type ပါ အလိုအလျောက် လိုက်ပြောင်းသည်။

**မေးခွန်း 3** — HTTP request body ကို စစ်ရန် `parse` နှင့် `safeParse` မှ
မည်သည့်အရာကို ရွေးရမည်နည်း။ အဘယ်ကြောင့်နည်း။

**အဖြေ** — `safeParse` ကို ရွေးရမည်။ User input သည် မမှန်နိုင်သဖြင့် `throw`
မဖြစ်စေဘဲ `success` ကို စစ်ပြီး 400 response ပြန်နိုင်သည်။ `parse` ကို
အတွင်းပိုင်း data အတွက်သာ သုံးသင့်သည်။

**မေးခွန်း 4** — `z.object` နှင့် `z.strictObject` ၏ ကွာခြားချက်ကို ရှင်းပြပါ။

**အဖြေ** — `z.object` သည် unknown key များကို ဖြုတ်ပစ်ပြီး အောင်မြင်သည်။
`z.strictObject` သည် ထို key များကို `unrecognized_keys` code ဖြင့် ငြင်းပယ်သည်။

**မေးခွန်း 5** — `{ page: "2" }` ကို `z.object({ page: z.number() })` ဖြင့် စစ်လျှင်
ဘာဖြစ်မည်နည်း။ `z.coerce.number()` နှင့် ကွာခြားချက်ကား။

**အဖြေ** — `z.number()` သည် စာသားကို ဂဏန်းအဖြစ် မပြောင်းသဖြင့် `invalid_type`
ဖြင့် မအောင်မြင်သည်။ `z.coerce.number()` သည် `Number("2")` ကို ခေါ်ပြီး `2` ကို
ရသည်။ သို့သော် `"abc"` ကို `NaN` ဖြစ်စေသဖြင့် မအောင်မြင်ပါ။

## ၈။ AI နှင့် ဆက်စပ်မှု (AI Connection)

MCP server တစ်ခု၏ tool တိုင်းတွင် `inputSchema` ရှိရမည် — client ပို့သော arguments ကို run ချိန်တွင် စစ်ဆေးရန် ဖြစ်သည်။ Zod schema သည် ထို validation ၏ သဘာဝကျသော နည်းလမ်း ဖြစ်ပြီး `safeParse` ဖြင့် မအောင်မြင်သော input ကို error အဖြစ် ပြန်ပို့နိုင်သည်။ ဤ module သည် zod 4 ကို သင်ကြားသော်လည်း MCP TypeScript SDK 1.32.2 သည် zod 3 (3.25.76) ကို တွဲဖက် အသုံးပြုသည် — version ကွာခြားသော်လည်း schema ရေးနည်း၊ `z.infer` နှင့် `safeParse` သဘောတရားများသည် အတူတူပင် ဖြစ်ပြီး SDK ၏ zod 3 schema များသို့ တိုက်ရိုက် ကူးပြောင်း အသုံးချနိုင်သည်။ Boundary တွင် တစ်ကြိမ်သာ စစ်သည့် pattern သည် tool handler ၏ ပထမ လုပ်ငန်း ဖြစ်သင့်သည်။

## Technical review notes

- Source lesson ၏ အဓိက အချက်များ — type erasure၊ schema မှ `z.infer` ဖြင့် type
  ယူခြင်း၊ `parse` နှင့် `safeParse` ၏ ကွာခြားချက်၊ API boundary တွင် တစ်ကြိမ်သာ
  စစ်ခြင်း — ကို Zod 4.6.7 နှင့် Node 26.10.0 တွင် run ပြီး အတည်ပြုထားသည်။
- Zod 4 တွင် issue code အမည်များ ပြောင်းထားသည်။ ဤ module ၏ ဥပမာများတွင်
  `too_small`, `invalid_type`, `invalid_value`, `invalid_format`,
  `unrecognized_keys` ကို run ပြီး ရှာထားသည်။ Zod 3 နှင့် နှိုင်းယှဉ်လျှင်
  `invalid_string` ကဲ့သို့သော code များ မတူပါ — version ကွာခြားချက်ကို
  "needs verification" အဖြစ် မှတ်ရန်။
- `z.string().email()` သည် Zod 4.6.7 တွင် အလုပ်လုပ်သော်လည်း official docs က
  `z.email()` ကို သုံးရန် ပြသည်။ နှစ်ခုလုံး `invalid_format` code ကို ပြန်သည်။
- `z.object(...).strict()` နှင့် `z.strictObject(...)` သည် တူညီသော
  `unrecognized_keys` issue ကို ပြန်ကြောင်း စမ်းသပ်အတည်ပြုထားသည်။
- `z.number().int()` သည် ကိန်းမပြည့်သော တန်ဖိုးအတွက် Zod 4 တွင် `invalid_type`
  code ကို (expected: `"int"`) ပြန်သည်။ ဤ အချက်သည် version အလိုက် ကွာနိုင်သဖြင့်
  lab များတွင် `.int()` ၏ code ကို assert မလုပ်ထားပါ။
- `error.issues` သည် Zod 4 ၏ တရားဝင် property ဖြစ်သည်။ `error.format()` နှင့်
  `z.treeifyError()` တို့ဖြင့် formatting လုပ်နိုင်သည် — ဤ module တွင်
  `issues` ကိုသာ သုံးသည်။

## References & Further Reading

- AceDevHub — Runtime Validation with Zod —
  https://acedevhub.com/learn/typescript/runtime-validation-with-zod
- Zod — Basic usage (parse, safeParse, z.infer) — https://zod.dev/basics
- Zod — Defining schemas (object, string, number, enum, optional, coerce) —
  https://zod.dev/api
- Zod — Formatting errors (issues, treeifyError) — https://zod.dev/error-formatting
- TypeScript Handbook — TypeScript for JavaScript Programmers —
  https://www.typescriptlang.org/docs/handbook/typescript-in-5-minutes.html
- MDN — `JSON.parse()` —
  https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/JSON/parse
- Node.js — Modules: TypeScript (type stripping) — https://nodejs.org/api/typescript.html
