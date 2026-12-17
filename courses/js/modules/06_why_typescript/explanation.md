# Module 06 — TypeScript ကို အဘယ်ကြောင့် သုံးရသနည်း

> Source lesson — https://acedevhub.com/learn/typescript/why-typescript
> ရည်ညွှန်း — TypeScript Handbook, "TypeScript for the New Programmer"

JavaScript ဖြင့် အလုပ်လုပ်သော application သည် အစပိုင်းတွင် ကောင်းစွာ
လည်ပတ်သည်။ သို့သော် code ပမာဏ ကြီးလာပြီး လူအများ တစ်ပြိုင်နက် ပြင်ဆင်လာသောအခါ
"ဘယ်သူက ဘယ်လို shape ပေးမည်" ဆိုသည့် သဘောတူညီချက် ပျက်စီးလာသည်။
TypeScript သည် ထို သဘောတူညီချက်ကို **type** အဖြစ် ရေးထားပြီး run မလုပ်မီ
စစ်ဆေးပေးသည်။ ဤ module တွင် TypeScript ဖြေရှင်းသော ပြဿနာ၊ ၎င်း၏ အလုပ်လုပ်ပုံ
နှင့် JavaScript နှင့် ဆက်နွယ်ပုံကို လေ့လာမည်။

## ၁။ ပြဿနာ — JavaScript က အမှားကို runtime အထိ စောင့်သည်

JavaScript တွင် တန်ဖိုးတစ်ခုတွင် မည်သည့် property များ ရှိသည်ကို compiler
မသိပါ။ `user.profile.name` ဟု ရေးလျှင် `profile` မရှိသောအခါ ဘာဖြစ်မည်ကို
JavaScript က run ချိန်တွင်မှ သိသည်။

```js
// user.js — JavaScript, type မရှိ
const user = { id: 1 };
console.log(user.profile.name);
// → TypeError: Cannot read properties of undefined (reading 'name')
```

အမှားသည် run ချိန်တွင် ပေါ်လာသည်။ ထို code လိုင်းကို ဖြတ်မသွားသော
အသုံးပြုသူများအတွက် program သည် ကောင်းစွာ လည်ပတ်နေမည်။ အမှားကို
တွေ့ရှိသည်မှာ နောက်ကျပြီ ဖြစ်သည်။

TypeScript တွင် ထို shape ကို type အဖြစ် ကြေငြာသည်။

```ts
// user.ts — TypeScript
type User = { id: number; profile?: { name?: string } };

function displayName(user: User): string {
  return user.profile?.name ?? "anonymous";
}

console.log(displayName({ id: 1 }));
// → anonymous
```

`profile` နှင့် `name` သည် optional ဖြစ်ကြောင်း type က ဖော်ပြထားသည်။
ထို့ကြောင့် `user.profile.name` ဟု တိုက်ရိုက် ရေးလျှင် `tsc` က
"`profile` သည် `undefined` ဖြစ်နိုင်သည်" ဟု error ထုတ်မည်။ optional
chaining (`?.`) သို့မဟုတ် စစ်ဆေးမှု တစ်ခုခု ထည့်ရမည်။

TypeScript က ခေါ်သော နေရာတွင်လည်း စစ်သည်။

```ts
function greet(user: { name: string }): string {
  return `Hello, ${user.name}`;
}

greet({ id: 1 });
// error TS2353: Object literal may only specify known properties,
// and 'id' does not exist in type '{ name: string; }'.

const payload = { id: 1 };
greet(payload);
// error TS2741: Property 'name' is missing in type '{ id: number; }'
// but required in type '{ name: string; }'.
```

နှစ်ခုစလုံးသည် compile error ဖြစ်သည်။ program run မလုပ်ရသေးပါ။
editor တွင် ရေးနေစဉ်ကပင် error လိုင်း ပေါ်လာမည်။

**Figure 1 — TypeScript က အမှားကို run မလုပ်မီ ဖမ်းသည့် နေရာ**

```mermaid
flowchart LR
  A["source .ts"] --> B["tsc / editor<br/>type check"]
  B -->|"error"| C["compile error<br/>(run မလုပ်မီ)"]
  B -->|"ok"| D["type erasure<br/>→ .js"]
  D --> E["Node / browser<br/>runtime"]
  E -->|"runtime error"| F["TypeError<br/>(အသုံးပြုသူ ဆီ)"]
```

ပုံရှင်းလင်းချက်။ ဤပုံသည် code တစ်ခု ရေးပြီး အသုံးပြုသူဆီ ရောက်သည့်
လမ်းကြောင်းကို ပြသည်။ `.ts` ဖိုင်သည် `tsc` ၏ type check ကို အရင် ဖြတ်သည်။
error ရှိလျှင် ဘယ်ဘက်လမ်းကြောင်းဖြင့် ရပ်သွားပြီး run မလုပ်ရ။ error မရှိလျှင်
type များကို ဖျက်လိုက်ပြီး (`erasure`) ရိုးရိုး JavaScript ဖိုင်ကို Node
သို့မဟုတ် browser သို့ ပေးသည်။ runtime အမှားသည် ထို အဆင့်တွင်သာ
ဖြစ်နိုင်သည်။

## ၂။ TypeScript ဆိုသည်မှာ JavaScript ပေါ်က static analysis အလွှာ

TypeScript သည် JavaScript ၏ အစားထိုး ဘာသာစကား မဟုတ်ပါ။ ၎င်းသည်
JavaScript ကို အတိုင်း သုံးပြီး အပေါ်တွင် type စစ်ဆေးမှု အလွှာတစ်ခု
ထပ်ထားသည်။ ဖိုင် extension မှာ `.ts` ဖြစ်ပြီး JSX ပါလျှင် `.tsx` ဖြစ်သည်။

- ရေးထားသော type များသည် compile ချိန်တွင်သာ ရှိသည်။ output JavaScript
  တွင် type ကြေငြာချက် လုံးဝ မပါ။
- runtime အသစ် သို့မဟုတ် engine အသစ် မလိုသည်။ ထို JavaScript ကို
  ရှိပြီးသား Node သို့မဟုတ် browser တွင် run သည်။
- TypeScript ၏ compiler (`tsc`) နှင့် editor ၏ language service သည်
  တူညီသော checker ကို သုံးသည်။ ထို့ကြောင့် editor တွင် မြင်ရသော error
  နှင့် CI တွင် မြင်ရသော error သည် တူညီသည်။

```ts
// types ကို ရေးထားသည်
function add(a: number, b: number): number {
  return a + b;
}

console.log(add(2, 3));
// → 5
```

ထို ဖိုင်ကို compile လုပ်လျှင် output သည် အောက်ပါအတိုင်း ဖြစ်မည်။

```js
// emit လုပ်ပြီးနောက် — type များ ပျောက်သွားသည်
function add(a, b) {
  return a + b;
}
console.log(add(2, 3));
```

**Figure 2 — compile-time check နှင့် runtime ကို ခွဲထားပုံ**

```mermaid
sequenceDiagram
    participant Dev as Developer
    participant TSC as tsc
    participant Node as Node.js
    Dev->>TSC: user.ts (type ပါ)
    TSC->>TSC: type check
    TSC-->>Dev: error သို့မဟုတ် ok
    TSC->>Node: user.js (type ဖျက်ပြီး)
    Node-->>Dev: runtime output
```

ပုံရှင်းလင်းချက်။ Developer က `.ts` ဖိုင်ကို `tsc` သို့ ပေးသည်။ `tsc` သည်
type ကို စစ်ပြီး ရလဒ်ကို Developer သို့ ပြန်ပေးသည်။ error မရှိလျှင် type
ဖျက်ထားသော `.js` ဖိုင်ကို Node သို့ ပေးသည်။ Node သည် type ကို လုံးဝ
မမြင်ပါ — ၎င်းသည် ရိုးရိုး JavaScript ကိုသာ run သည်။

## ၃။ JavaScript-only နှင့် TypeScript နှိုင်းယှဉ်ချက်

| ကိစ္စ | JavaScript သာ | TypeScript နှင့် |
|---|---|---|
| မရှိသော nested property | runtime `TypeError` | ခေါ်သည့်နေရာတွင် compile error |
| မှားသော argument type | အလိုအလျောက် ပြောင်းလဲမှု သို့မဟုတ် နောက်မှ error | compile error |
| Object ပေါ်တွင် autocomplete | JSDoc တိကျလျှင် ရနိုင် | inferred type မှ တိကျစွာ ရ |
| Module အနှံ့ rename | text search ဖြင့် ရှာရ | language service က အကိုးအကား အားလုံး ပြောင်းပြီး စစ် |
| Module အသစ် လေ့လာခြင်း | implementation ကို ဖတ်ရ | type ကို အရင် ဖတ်ရ |

ဇယား၏ နောက်ဆုံးတန်းသည် အသင်းအဖွဲ့ အတွက် အရေးကြီးသည်။ type သည်
"ဤ function က ဘာကို လက်ခံပြီး ဘာကို ပြန်သည်" ဆိုသည့် စာချုပ် ဖြစ်သည်။
implementation ကို မဖတ်ဘဲ စာချုပ်ကို ဖတ်ပြီး အသုံးပြုနိုင်သည်။

## ၄။ Editor နှင့် နေ့စဉ် workflow တွင် ပြောင်းလဲမှု

- **Inline documentation** — function ပေါ် hover လုပ်လျှင် parameter type နှင့်
  return type ကို မြင်ရသည်။ ဖိုင်တစ်ခုလုံး ဖတ်ရန် မလိုသည်။
- **Safer refactor** — field အမည် ပြောင်းလျှင် အကိုးအကား အားလုံး ပြောင်းပြီး
  အဟောင်း အမည် ကျန်နေသည့် နေရာတိုင်း error ပြသည်။
- **Fewer defensive checks** — `typeof` စစ်ဆေးမှုများကို လျှော့ပြီး union
  ကို narrowing ဖြင့် ကိုင်တွယ်နိုင်သည်။
- **Shared contracts** — `packages/shared` ရှိ type များကို web နှင့် api
  နှစ်ခုလုံးက သုံးသည်။
- **Gradual adoption** — `.js` နှင့် `.ts` ဖိုင်များ အတူ ရှိနိုင်သည်။

## ၅။ Type နှင့် test — တာဝန် မတူ

TypeScript သည် test များကို အစားထိုးသော ကိရိယာ မဟုတ်ပါ။ type သည်
shape နှင့် ချိတ်ဆက်မှုကို စစ်သည်။ အပြုအမူ (business logic) ကို မစစ်ပါ။

```ts
function finalPrice(price: number, percent: number): number {
  return price - percent; // type မှန်၊ လုပ်ထုံးမှား
}

console.log(finalPrice(200, 10));
// → 190
```

ထို function သည် type အားဖြင့် လုံးဝ မှန်ကန်သည် — `number` နှစ်ခု လက်ခံပြီး
`number` ပြန်သည်။ သို့သော် 200 ၏ 10% လျှော့စျေးဆိုလျှင် 180 ဖြစ်ရမည်။
ရလဒ် 190 သည် မှားသည်။ `tsc` သည် ထို အမှားကို ဖမ်းနိုင်မည် မဟုတ်ပါ။
ထို့ကြောင့် type သည် "wiring အမှား" များကို ဖယ်ရှားပြီး test သည်
"အပြုအမူ" ကို သက်သေပြသည်။

## ၆။ သတိပြုရန်

1. **Type သည် runtime တွင် မရှိ။** HTTP request, `JSON.parse`, database row
   မှ လာသော data ကို type က မစစ်နိုင်ပါ။ နယ်စပ်တွင် runtime validation
   (module 19 — Zod) လိုသည်။
2. **`any` သည် စစ်ဆေးမှုကို ပိတ်လိုက်သည်။** `any` ကို သုံးလျှင် TypeScript
   သည် JavaScript သို့ ပြန်ရောက်သွားသည်။ `unknown` ကို သုံးပြီး စစ်ဆေးမှု
   ဖြင့် ခွဲထုတ်ရမည်။
3. **Type မှန်၍ logic မှားနိုင်သည်။** အထက်ပါ `finalPrice` ကဲ့သို့သော
   အမှားအတွက် unit test လိုသည်။
4. **Compile error များကို မျက်စိမှိတ် မဖျောက်ရ။** `@ts-ignore` ကို
   ရေရှည် မသုံးရ။ အလုပ်ခေါင်းစဉ်အတွက် `@ts-expect-error` ဖြင့် စစ်ဆေးခြင်း
   ကို module 17 တွင် လေ့လာမည်။

## ၇။ ကိုယ်တိုင် စစ်ဆေးရန်

**မေးခွန်း 1** — TypeScript ကို browser တွင် တိုက်ရိုက် run နိုင်သလော။

**အဖြေ** — မရနိုင်ပါ။ browser သည် JavaScript ကိုသာ နားလည်သည်။ `.ts` ဖိုင်ကို
`tsc` သို့မဟုတ် bundler ဖြင့် JavaScript အဖြစ် အရင် ပြောင်းရမည်။ types များကို
compile ချိန်တွင် ဖျက်လိုက်သည်။

**မေးခွန်း 2** — TypeScript က type စစ်ဆေးမှုကို မည်သည့်အချိန်တွင် လုပ်သနည်း။

**အဖြေ** — code ကို run မလုပ်မီ compile ချိန်တွင်လည်းကောင်း၊ editor ထဲ
ရေးနေစဉ်တွင်လည်းကောင်း လုပ်သည်။ runtime တွင် မလုပ်ပါ။

**မေးခွန်း 3** — `user.profile.name` ကို `profile?: { name?: string }` ဟု
ကြေငြာထားသော type နှင့် ရေးလျှင် ဘာဖြစ်မည်။

**အဖြေ** — `profile` သို့မဟုတ် `name` သည် `undefined` ဖြစ်နိုင်သောကြောင့်
compile error ဖြစ်သည်။ `user.profile?.name` သို့မဟုတ် စစ်ဆေးမှုတစ်ခုခု
သုံးရမည်။

**မေးခွန်း 4** — type နှင့် test ၏ တာဝန် ဘယ်လို ကွာသနည်း။

**အဖြေ** — type သည် static shape (property ရှိခြင်း၊ argument type မှန်ခြင်း) ကို
စစ်သည်။ test သည် runtime အပြုအမူ (တွက်ချက်မှု မှန်ခြင်း၊ edge case) ကို
စစ်သည်။ နှစ်ခုလုံး လိုသည်။

**မေးခွန်း 5** — `any` နှင့် `unknown` မှ မည်သည့်အရာကို ပြင်ပ data အတွက်
ပိုသင့်တော်သနည်း။

**အဖြေ** — `unknown`။ `any` သည် type စစ်ဆေးမှုကို ပိတ်လိုက်သည်။ `unknown`
သည် တန်ဖိုးကို လက်ခံသော်လည်း အသုံးမပြုမီ စစ်ဆေးရန် တွန်းအားပေးသည်။

## AI နှင့် ဆက်စပ်မှု (AI Connection)

MCP SDK (`@modelcontextprotocol/sdk`) ကို TypeScript ဖြင့် ရေးသားထားသည်။ Server တစ်ခုတွင် `registerTool` ဖြင့် tool ကြေညာရာ၌ `inputSchema` သည် zod schema ဖြစ်ပြီး handler ၏ parameter type များကို ထို schema မှ ဆင်းသက်စေသည်။ Argument type လွဲမှားပါက server ကို run မလုပ်မီ compile ချိန်တွင်ပင် error မြင်ရသည် — ဤသည်မှာ ဤ module တွင် လေ့လာခဲ့သော compile-time စစ်ဆေးမှု၏ လက်တွေ့ အကျိုးကျေးဇူး ဖြစ်သည်။ သို့သော် type erasure ကြောင့် runtime တွင် type မကျန်ပါ။ Model ထံမှ ဝင်လာသော JSON argument သည် မှန်ကန်ကြောင်း zod က runtime ၌ စစ်ဆေးပေးရသည်။ ထို့ကြောင့် MCP server တစ်ခုတွင် compile-time safety နှင့် runtime validation နှစ်ခုလုံး လိုအပ်ပြီး ယင်းသည် type နှင့် test တာဝန် မတူဟူသော သဘောတရားနှင့် တိုက်ဆိုင်သည်။

## Technical review notes

- AceDevHub သင်ခန်းစာတွင် ပါသော "TypeScript is not a replacement for
  JavaScript" ဆိုသည့် အချက်ကို ထပ်မံ အတည်ပြုသည် — TypeScript သည် JavaScript
  ကို emit လုပ်သည်၊ ကိုယ်ပိုင် runtime မရှိ။
- error code များ (TS2353, TS2741, TS18046) နှင့် message စာသားများကို
  TypeScript 7.0.2 တွင် run ပြီး ရေးထားသည်။ version အလိုက် message စာသား
  အနည်းငယ် ကွဲနိုင်သည် — code နံပါတ် ကိုသာ အတည်ယူရန်။
- Node ၏ type stripping (`node file.ts`) သည် Node 22.6 မှ စတင်ပြီး
  experimental ဖြစ်ခဲ့သည်။ ဤ course ၏ lab များကို Node 26.10.0 တွင်
  စမ်းသပ်ထားသည်။ Node version အလိုက် behaviour ကို "needs verification"
  အဖြစ် မှတ်ထားရမည်။

## References & Further Reading

- AceDevHub — Why TypeScript? https://acedevhub.com/learn/typescript/why-typescript
- TypeScript Handbook — https://www.typescriptlang.org/docs/handbook/intro.html
- TypeScript for the New Programmer —
  https://www.typescriptlang.org/docs/handbook/typescript-from-scratch.html
- TypeScript Playground (browser ထဲတွင် စမ်းရန်) — https://www.typescriptlang.org/play
- Node.js — Modules: TypeScript (type stripping) — https://nodejs.org/api/typescript.html
