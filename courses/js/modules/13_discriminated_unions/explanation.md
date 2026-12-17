# Module 13 — Discriminated Unions

> Source lesson — https://acedevhub.com/learn/typescript/discriminated-unions
> ရည်ညွှန်း — TypeScript Handbook, "Narrowing → Discriminated Unions"

API data တစ်ခုကို UI တွင် ပြသရန် loading, success, error ဟူသော အခြေအနေ သုံးမျိုးကို
ကိုင်တွယ်ရသည်။ ဤ module တွင် အခြေအနေ တစ်မျိုးစီအတွက် သက်ဆိုင်သော field များကိုသာ
ထည့်ထားပြီး discriminant field တစ်ခုဖြင့် variant များကို ခွဲခြားသော
**discriminated union** (tagged union ဟုလည်း ခေါ်သည်) ကို လေ့လာမည်။

## 1. ပြဿနာ — optional field များက invalid state ကို ခွင့်ပြုသည်

loading ဖြစ်စဉ်တွင် data မရှိသေးပါ။ success ဖြစ်လျှင် `data` ရှိရမည်။ error
ဖြစ်လျှင် `message` ရှိရမည်။ ထို စည်းမျဉ်းကို field အားလုံးကို optional လုပ်ထားသော
object တစ်ခုဖြင့် ဖော်ပြလျှင် type က မစစ်နိုင်ပါ။

```ts
type LooseState = {
  status: string;
  data?: number;
  message?: string;
};

const loadingWithData: LooseState = { status: "loading", data: 42 };
const successWithoutData: LooseState = { status: "success" };
const typo: LooseState = { status: "succes", message: "typo" };

console.log(loadingWithData.status, loadingWithData.data);
// → loading 42
console.log(successWithoutData.status, successWithoutData.data);
// → success undefined
console.log(typo.status);
// → succes
```

ကြေငြာချက် သုံးခုစလုံး compile error မရှိပါ။ loading ဖြစ်နေသော်လည်း `data`
ပါလာသည်။ success ဖြစ်နေသော်လည်း `data` မရှိပါ။ `status` သည် `string` ဖြစ်သဖြင့်
`"succes"` ဟူသော စာလုံးမှားကိုပါ လက်ခံသည်။ ထို့ကြောင့် `state.data` ကို ဖတ်မည့်
နေရာတိုင်းတွင် `undefined` ဟုတ် မဟုတ် ထပ်ခါတလဲလဲ စစ်ရသည်။ ဤသို့ ဖန်တီးနိုင်သော်လည်း
အဓိပ္ပာယ် မရှိသော အခြေအနေများကို **impossible state** ဟု ခေါ်သည်။

## 2. အယူအဆ — discriminant field က variant တစ်ခုလုံးကို ခွဲသည်

Discriminated union တွင် variant တစ်ခုစီသည် object type တစ်ခုဖြစ်ပြီး union (`|`)
ဖြင့် ဆက်ထားသည်။ အောက်ပါ စည်းမျဉ်းများကို လိုက်နာရသည်။

- discriminant ဟုခေါ်သော field တစ်ခုကို variant အားလုံးတွင် တူညီသော အမည်ဖြင့်
  ထည့်ရသည် — `status`, `kind`, `type`, `ok` စသည်ဖြင့်။
- ထို field ၏ type သည် variant တစ်ခုစီတွင် မတူညီသော string literal သို့မဟုတ်
  boolean literal ဖြစ်ရသည်။
- variant တစ်ခုစီတွင် သက်ဆိုင်သော field များကိုသာ ထည့်ရသည်။ success တွင် `data`
  သာ၊ error တွင် `message` သာ၊ loading တွင် နှစ်ခုစလုံး မပါ။
- discriminant ကို `if` သို့မဟုတ် `switch` ဖြင့် စစ်လျှင် TypeScript က ထို object
  တစ်ခုလုံးကို သက်ဆိုင်သော variant သို့ narrowing လုပ်ပေးသည်။

ထို့ကြောင့် branch တစ်ခုစီတွင် သက်ဆိုင်သော field ကိုသာ editor က autocomplete ပြသည်။
`state.status === "success"` ဟု စစ်ပြီးနောက် `state.` ကို ရိုက်လျှင် `data` ကိုသာ
ပြသည်။ ဤအကျိုးရလဒ်သည် discriminant ကို literal type အဖြစ် သတ်မှတ်ထားခြင်းမှ
တိုက်ရိုက် ရရှိသည်။

| နည်းလမ်း | invalid state | narrowing | သင့်တော်သည့် နေရာ |
|---|---|---|---|
| optional field အားလုံး | ဖန်တီးနိုင်သည် | field တစ်ခုစီကို သီးသန့် စစ်ရသည် | အစပိုင်း prototype |
| boolean flag များစွာ | flag နှစ်ခု တစ်ပြိုင်နက် true ဖြစ်နိုင်သည် | flag များကို တွဲစစ်ရသည် | မသင့်တော်ပါ |
| class hierarchy | constructor က စစ်ရသည် | `instanceof` | အပြုအမူပါ လိုအပ်လျှင် |
| discriminated union | discriminant တစ်ခုတည်းက တားသည် | discriminant တစ်ခုတည်းက လုံလောက်သည် | state machine, API result, action |

**Figure 1 — AsyncState ၏ variant များကို discriminant ဖြင့် ခွဲခြားပုံ**

```mermaid
flowchart TD
  S["AsyncState<T>"] --> L["{ status: 'loading' }"]
  S --> OK["{ status: 'success'; data: T }"]
  S --> E["{ status: 'error'; message: string }"]
  L --> D["switch (state.status)"]
  OK --> D
  E --> D
  D -->|"loading"| R1["payload မရှိပါ"]
  D -->|"success"| R2["state.data ကို ဖတ်နိုင်သည်"]
  D -->|"error"| R3["state.message ကို ဖတ်နိုင်သည်"]
```

ပုံရှင်းလင်းချက်။ `AsyncState<T>` သည် variant သုံးခုကို union ဖြင့် ဆက်ထားသည်။
variant တစ်ခုစီတွင် discriminant ဖြစ်သော `status` ၏ literal တန်ဖိုး ကွဲပြားသည်။
`switch (state.status)` သည် ထို တန်ဖိုးကို ဖတ်ပြီး branch တစ်ခုစီသို့ ပို့သည်။
loading branch တွင် payload မရှိသဖြင့် ဖတ်စရာ မရှိပါ။ success branch တွင် `state`
သည် success variant ဖြစ်သောကြောင့် `data` ကို ဖတ်နိုင်သည်။ error branch တွင်လည်း
`message` ကို ဖတ်နိုင်သည်။ ထို ခွင့်ပြုချက်ကို switch က စစ်ပေးသဖြင့် `as` cast
ရေးရန် မလိုပါ။

```ts
type AsyncState<T> =
  | { status: "loading" }
  | { status: "success"; data: T }
  | { status: "error"; message: string };

function describe(state: AsyncState<number>): string {
  switch (state.status) {
    case "loading":
      return "loading";
    case "success":
      return `success: ${state.data}`;
    case "error":
      return `error: ${state.message}`;
  }
}

console.log(describe({ status: "loading" }));
// → loading
console.log(describe({ status: "success", data: 42 }));
// → success: 42
console.log(describe({ status: "error", message: "timeout" }));
// → error: timeout

// @ts-expect-error - the success variant requires data
const broken: AsyncState<number> = { status: "success" };

// @ts-expect-error - the loading variant has no data field
const extra: AsyncState<number> = { status: "loading", data: 42 };
```

`broken` တွင် `data` မပါသဖြင့်လည်းကောင်း၊ `extra` တွင် loading ၌ မရှိသော `data`
ပါသဖြင့်လည်းကောင်း error ဖြစ်သည်။ `@ts-expect-error` က ထို error များကို
မျှော်လင့်ထားကြောင်း ပြသပြီး error မပေါ်တော့လျှင် comment ကိုယ်တိုင် error ဖြစ်လာမည်။

## 3. `never` ဖြင့် exhaustiveness ကို compile-time တွင် သေချာစေခြင်း

switch တစ်ခုတွင် variant အားလုံးကို ကိုင်တွယ်ထားခြင်း ရှိ၊ မရှိကို TypeScript က
ကိုယ်တိုင် သိသည်။ variant အသစ် ထည့်ပြီး case မထည့်လျှင် `never` ဖြင့် ရေးထားသော
default branch က error ထုတ်မည်။ ဤနည်းကို **exhaustiveness checking** ဟု ခေါ်သည်။

```ts
type AsyncState<T> =
  | { status: "loading" }
  | { status: "success"; data: T }
  | { status: "error"; message: string };

function assertNever(value: never): never {
  throw new Error(`Unhandled variant: ${JSON.stringify(value)}`);
}

function label(state: AsyncState<number>): string {
  switch (state.status) {
    case "loading":
      return "loading";
    case "success":
      return `success: ${state.data}`;
    case "error":
      return `error: ${state.message}`;
    default:
      return assertNever(state);
  }
}

console.log(label({ status: "success", data: 7 }));
// → success: 7
console.log(label({ status: "error", message: "offline" }));
// → error: offline

type TwoStep = { step: "draft"; savedAt: string } | { step: "published"; url: string };

function stepLabel(step: TwoStep): string {
  switch (step.step) {
    case "draft":
      return "draft";
    default:
      // @ts-expect-error - a case is missing, so step is not never yet
      return assertNever(step);
  }
}

console.log(stepLabel({ step: "draft", savedAt: "2024-01-05" }));
// → draft
```

`label` တွင် case သုံးခုလုံး ပါသဖြင့် default branch သို့ ရောက်နိုင်သော တန်ဖိုး
မရှိတော့ပါ။ TypeScript က `state` ကို `never` အဖြစ် သိသဖြင့် `assertNever` ကို
ခေါ်ခွင့်ပြုသည်။ `stepLabel` တွင်မူ case တစ်ခု လွတ်နေသဖြင့် default branch တွင်
`step` သည် `{ step: "published"; url: string }` ဖြစ်နေသေးသည်။ `never` မဟုတ်သဖြင့်
`tsc` က error ထုတ်သည်။ variant အသစ် ထည့်သူသည် ထို error ကို တွေ့ရမည် ဖြစ်သဖြင့်
case အသစ် ထည့်ရန် မမေ့နိုင်ပါ။

## 4. Result type နှင့် handler dispatch

Result type သည် discriminant နှစ်ခုသာရှိသော အသေးဆုံး discriminated union ဖြစ်သည်။
`ok: true` တွင် `data` ရှိပြီး `ok: false` တွင် `error` ရှိသည်။

```ts
function assertNever(value: never): never {
  throw new Error(`Unhandled variant: ${JSON.stringify(value)}`);
}

type Result<T> = { ok: true; data: T } | { ok: false; error: string };

function unwrapOr<T>(result: Result<T>, fallback: T): T {
  return result.ok ? result.data : fallback;
}

console.log(unwrapOr({ ok: true, data: 42 }, 0));
// → 42
console.log(unwrapOr({ ok: false, error: "not found" }, 0));
// → 0

type Action =
  | { type: "add"; item: string }
  | { type: "remove"; item: string }
  | { type: "clear" };

function apply(items: string[], action: Action): string[] {
  switch (action.type) {
    case "add":
      return [...items, action.item];
    case "remove":
      return items.filter((item) => item !== action.item);
    case "clear":
      return [];
    default:
      return assertNever(action);
  }
}

console.log(apply(["pen"], { type: "add", item: "book" }));
// → [ 'pen', 'book' ]
console.log(apply(["pen", "book"], { type: "remove", item: "pen" }));
// → [ 'book' ]
console.log(apply(["pen"], { type: "clear" }));
// → []
```

dispatch function သည် discriminant တန်ဖိုးကို ဖတ်ပြီး သက်ဆိုင်သော handler ကို
ရွေးသည်။ discriminant ၏ အမည်ကို domain တစ်ခုလုံးတွင် တစ်မျိုးတည်း သုံးရမည်။

**Figure 2 — Discriminant ကို ဖတ်ပြီး handler ကို ရွေးသည့် dispatch လမ်းကြောင်း**

```mermaid
sequenceDiagram
    participant C as Caller
    participant D as dispatch(items, action)
    participant S as switch (action.type)
    participant H as variant handler
    C->>D: { type: 'add', item: 'book' }
    D->>S: discriminant ကို ဖတ်သည်
    S-->>D: "add" branch
    D->>H: action.item ကို ပေးသည်
    H-->>C: items အသစ်
```

ပုံရှင်းလင်းချက်။ Caller က action တစ်ခုကို dispatch function သို့ ပေးသည်။ dispatch
သည် discriminant ဖြစ်သော `action.type` ကို switch သို့ ပေးပြီး switch က သက်ဆိုင်သော
branch ကို ပြန်ရွေးသည်။ ထို branch တွင်သာ `action.item` ကဲ့သို့သော variant-specific
field ကို ဖတ်နိုင်သည်။ handler သည် ရလဒ်ကို ပြန်ပေးပြီး Caller သို့ ပြန်ရောက်သည်။
branch ရွေးချယ်မှုသည် discriminant တစ်ခုတည်းအပေါ် မူတည်သဖြင့် branch အားလုံး
ဖုံးလွှမ်းကြောင်း `never` default က အာမခံသည်။

## 5. Tagged union မသင့်တော်သော အခြေအနေများ

Discriminated union သည် variant အစု **ပိတ်** (closed) ဖြစ်သောအခါ အကောင်းဆုံး
အလုပ်လုပ်သည်။ အောက်ပါ အခြေအနေများတွင် အခြားနည်းလမ်းကို ရွေးသင့်သည်။

- **Open-ended JSON** — ပြင်ပမှ လာသော JSON ၏ key များကို ကြိုတင် မသိနိုင်ပါ။
  `unknown` ဖြင့် လက်ခံပြီး နယ်စပ်တွင် validate လုပ်ရမည် (module 19 — Zod)။
- **Plugin architecture** — plugin များကို အချိန်မရွေး ထည့်နိုင်လျှင် variant အစုသည်
  မပိတ်တော့ပါ။ registry map နှင့် interface အပေါ် မူတည်ထားရမည်။
- **Boolean သုံးခုဖြင့် ဖော်ပြလိုသော state** — `"public" | "private" | "unlisted"`
  ကဲ့သို့ literal union တစ်ခုတည်းက ပိုရှင်းလင်းသည်။
- **variant ဆယ်နှစ်ခုထက် ကျော်လွန်သော အခါ** — discriminant ကို key အဖြစ်ထားသော
  registry map သို့မဟုတ် domain အလိုက် type ခွဲခြင်းကို စဉ်းစားရမည်။

```ts
type EventKind = "click" | "focus" | "blur";
const handlers: Record<EventKind, () => string> = {
  click: () => "clicked",
  focus: () => "focused",
  blur: () => "blurred",
};
console.log(handlers["focus"]());
// → focused
```

variant အရေအတွက် များလာသောအခါ switch အစား discriminant ကို key အဖြစ်ထားသော
`Record` map ကို သုံးနိုင်သည်။ `Record` ကို module 14 တွင် ဆက်လက်လေ့လာမည်။

## 6. သတိပြုရန်

1. **Discriminant ကို literal type ဖြစ်ရမည်။** `status: string` ဟု ရေးလျှင်
   narrowing မဖြစ်ပါ။ variant အားလုံးတွင် discriminant ၏ type မထပ်ရပါ။
2. **Field များကို variant အားလုံးတွင် မထည့်ရ။** success အပြင် error တွင်ပါ
   `data?` ထည့်လျှင် impossible state ပြန်ပေါ်လာသည်။
3. **`switch` တွင် default ကို ချန်မထားရ။** `assertNever` ပါသော default မရှိလျှင်
   variant အသစ် ထည့်သည့်အခါ `tsc` က error မထုတ်ပါ။
4. **`as` cast မသုံးရ။** discriminant ကို စစ်ပြီးလျှင် narrowing က အလိုအလျောက်
   လုပ်ပေးသည်။ `state as SuccessState` သည် စစ်ဆေးမှုကို ဖျက်လိုက်ခြင်း ဖြစ်သည်။
5. **`never` သည် runtime တွင် မရှိ။** `assertNever` သည် error ကို runtime တွင်
   ပစ်သည်။ compile-time အာမခံချက်ကို runtime data အတွက် အစားထိုးမရပါ။

## 7. ကိုယ်တိုင်စစ်ဆေးရန်

**မေးခွန်း 1** — Discriminated union တွင် discriminant အတွက် မည်သည့် type
လိုအပ်သနည်း။

**အဖြေ** — variant တစ်ခုစီတွင် မတူညီသော string literal သို့မဟုတ် boolean literal
လိုအပ်သည်။ `string` ကဲ့သို့ ကျယ်သော type ဖြစ်လျှင် narrowing မဖြစ်ပါ။

**မေးခွန်း 2** — `switch` ၏ default branch တွင် `assertNever(state)` ရေးထားခြင်း၏
အကျိုးမှာ အဘယ်နည်း။

**အဖြေ** — case အားလုံး ဖုံးလွှမ်းပြီးလျှင် `state` သည် `never` ဖြစ်သဖြင့် error
မရှိပါ။ variant အသစ် ထည့်ပြီး case မထည့်လျှင် default branch တွင် error ထုတ်သဖြင့်
လွတ်နေသော case ကို compile-time တွင် တွေ့ရသည်။

**မေးခွန်း 3** — Open-ended JSON အတွက် discriminated union ကို အဘယ်ကြောင့်
မသင့်တော်သနည်း။

**အဖြေ** — JSON ၏ key နှင့် shape များကို ကြိုတင် မသိနိုင်သဖြင့် variant အစုသည်
မပိတ်ပါ။ `unknown` ဖြင့် လက်ခံပြီး နယ်စပ်တွင် validate လုပ်ရမည်။

## 8. AI နှင့် ဆက်စပ်မှု (AI Connection)

JSON-RPC 2.0 protocol ကိုယ်တိုင်သည် discriminated union ဖြစ်သည်။ Request တွင် `method` ပါပြီး `id` ပါလျှင် response ကို မျှော်လင့်ရသည်။ Response တွင် `result` သို့မဟုတ် `error` တစ်ခုသာ ပါရပြီး နှစ်ခုလုံး တစ်ပြိုင်နက် မပါရ။ Notification တွင် `id` မပါသဖြင့် အဖြေ ပြန်စရာ မလိုပါ။ MCP SDK ၏ message များကို ဤ variant များအဖြစ် သတ်မှတ်ထားခြင်းက မမှန်ကန်သော message ပေါင်းစပ်မှုများကို compile-time တွင် တားဆီးပေးသည်။ Tool result အတွင်းရှိ content block များသည်လည်း `type` field ဖြင့် `text`, `image`, `resource` ဟူ၍ ခွဲခြားထားသော union ဖြစ်သည်။ Handler တစ်ခုသည် `switch` ဖြင့် block အမျိုးအစားအလိုက် ကွဲပြားစွာ တုံ့ပြန်နိုင်ပြီး exhaustiveness စစ်ဆေးမှုက block အသစ် ထပ်ထည့်သည့်အခါ handler များကို ပြင်ရန် သတိပေးသည်။

## Technical review notes

- AceDevHub သင်ခန်းစာသည် အယူအဆနှင့် ဥပမာ အနှစ်ချုပ်ကိုသာ ပေးထားပြီး code နမူနာ
  အပြည့်အစုံ မပါပါ။ ဤ module ၏ code နမူနာအားလုံးကို TypeScript 7.0.2 နှင့်
  Node 26.10.0 တွင် run ပြီး output ကို စစ်ထားသည်။ `@ts-expect-error` လိုင်းများကို
  `tsc --noEmit` ဖြင့် အတည်ပြုထားသည်။
- သင်ခန်းစာတွင် variant များကို `status`, `kind`, `type` ဟု ခေါ်ထားပြီး `ok`
  discriminant ကို result type ၏ အသေးဆုံး ဥပမာအဖြစ် ဖော်ပြထားသည်။ ဤ module တွင်
  ထို အမည်များကိုပင် ဆက်လက် သုံးထားသည်။
- "variant ဆယ်နှစ်ခုထက် ကျော်လျှင် registry map" ဟူသော အကြံပြုချက်သည် သင်ခန်းစာ၏
  မူရင်း အကြံပြုချက် ဖြစ်သည်။ ထို map ကို `Record<Kind, Handler>` အဖြစ် ရေးနိုင်ပြီး
  key များ ဖုံးလွှမ်းကြောင်း `tsc` က စစ်ပေးသည် — ဤအချက်ကို module 14 တွင်
  အသေးစိတ် လေ့လာမည်။
- `assertNever` ၏ error message အတွက် `JSON.stringify` ကို သုံးထားသည်။ circular
  reference ပါသော object ဖြစ်လျှင် `JSON.stringify` ကိုယ်တိုင် throw နိုင်သဖြင့်
  production code တွင် discriminant တန်ဖိုးကိုသာ ထည့်ရေးသင့်သည် — needs verification။

## References & Further Reading

- AceDevHub — Discriminated Unions —
  https://acedevhub.com/learn/typescript/discriminated-unions
- TypeScript Handbook — Narrowing, "Discriminated Unions" —
  https://www.typescriptlang.org/docs/handbook/2/narrowing.html#discriminated-unions
- TypeScript Handbook — The `never` Type —
  https://www.typescriptlang.org/docs/handbook/2/functions.html#never
- TypeScript Handbook — Unions and Intersection Types —
  https://www.typescriptlang.org/docs/handbook/unions-and-intersections.html
- TypeScript Playground — https://www.typescriptlang.org/play
