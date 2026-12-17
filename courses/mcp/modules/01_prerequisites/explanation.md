# Module 01 — Prerequisites: JS/TS/Node/Express

![TypeScript pipeline](../../images/ch01_ts_pipeline.svg)

*Figure — TypeScript source မှ compile/run လမ်းကြောင်း — tsc သည် type check လုပ်ပြီး tsx သည် dev mode တွင် compile + run တစ်ခါတည်း လုပ်သည်။*

## ဇာတ်လမ်းအစ

App တစ်ခု production တွင် run နေသည်။ ရုတ်တရက် error တက်သည် — `"3" + 4` က `7` မဟုတ်ဘဲ `"34"` ဖြစ်နေသည်။ User က ပို့လိုက်သည့် ကိန်းသည် JSON ထဲတွင် string အဖြစ် ရောက်လာပြီး code က ၎င်းကို number ဟု ထင်ထားသည်။ Bug သည် တစ်လိုင်းတည်း ဖြစ်သော်လည်း ရှာရန် နာရီပေါင်းများစွာ ကြာသည်။ ထိုနေ့တွင် team သည် ဆုံးဖြတ်ချက်တစ်ခု ချသည် — **type ကို runtime မှာ မဟုတ်ဘဲ compile မတိုင်မီ စစ်မည်**။ ထိုဆုံးဖြတ်ချက်သည် JavaScript မှ TypeScript သို့ ပြောင်းလဲခြင်း၏ အနှစ်သာရ ဖြစ်သည်။

MCP server တစ်ခုသည် JSON message များကို အမြဲ ကိုင်တွယ်ရသည် — tool ၏ argument၊ resource ၏ content၊ client ၏ request။ JSON သည် string/number/boolean ကို ခွဲခြားထားသော်လည်း လူ့အမှားကြောင့် type လွဲမှု ဖြစ်နိုင်သည်။ ထို့ကြောင့် ဤ course ၏ server အားလုံးကို TypeScript strict mode ဖြင့် ရေးပြီး input ကို zod ဖြင့် ထပ်စစ်သည်။ ဤ module သည် ထိုအကာအကွယ် နှစ်ထပ်၏ အခြေခံကို တည်ဆောက်ပေးမည် ဖြစ်သည်။

သင်ခန်းစာကို အောက်ပါအစဉ်အတိုင်း ဖတ်ရမည် —

1. **Introduction** — အဘယ်ကြောင့် prerequisite လိုသည်ကို သိရမည် (ဤအပိုင်း)။
2. **Intuitive Explanation** — နေ့စဉ်ဘဝ ဥပမာဖြင့် type system ကို နားလည်ရမည်။
3. **Visual Explanation** — pipeline ပုံနှင့် diagram ဖြင့် မြင်ရမည်။
4. **Conceptual Foundation** — JS/TS/Node/Express ၏ သဘောတရားကို တိကျစွာ လေ့လာရမည်။
5. **Step-by-Step Examples** — coercion၊ routing၊ validation ကို အဆင့်ဆင့် လိုက်ရမည်။
6. **AI Connection** — MCP server ရေးရာတွင် ဤအခြေခံများ မည်သို့သုံးသည်ကို ချိတ်ဆက်ရမည်။
7. **Implementation** — Express demo ကို ကိုယ်တိုင် run ရမည်။
8. **Knowledge Check** — မိမိကိုယ်တိုင် ပြန်ဖြေရမည်။

## သမိုင်းနောက်ခံ

**JavaScript — Brendan Eich, 1995**။ Netscape တွင် ရက်ပိုင်းအတွင်း ရေးသားခဲ့သည့် ဘာသာစကား ဖြစ်ပြီး browser ၏ scripting အတွက် ရည်ရွယ်ခဲ့သည်။ Dynamic typing (variable ၏ type ကို runtime တွင်သာ သိခြင်း) သည် လွယ်ကူမြန်ဆန်စေသော်လည်း `"3" + 4` ကဲ့သည့် coercion အံ့အားသင့်မှုများကို ဖြစ်စေသည်။ ၂၀၀၉ တွင် **Ryan Dahl** က **Node.js** ကို တင်ပြခဲ့သည် — Google ၏ V8 engine ကို browser ပြင်ပတွင် run နိုင်အောင် လုပ်ပြီး event-driven, non-blocking I/O ဖြင့် server-side JavaScript ကို လက်တွေ့ကျစေခဲ့သည်။

**TypeScript — Anders Hejlsberg, Microsoft, 2012**။ C# နှင့် Delphi ကို ဦးဆောင်ခဲ့သည့် Hejlsberg သည် JavaScript ပေါ်တွင် static type layer တင်ပေးသည့် superset ကို တည်ဆောက်ခဲ့သည်။ TypeScript code သည် compile ပြီးလျှင် ရိုးရိုး JavaScript ဖြစ်သွားသဖြင့် မည်သည့် JS runtime တွင်မဆို run နိုင်သည်။ Type error များကို run မတိုင်မီ ဖမ်းမိခြင်းသည် ကြီးမားသည့် codebase များအတွက် အဓိက အားသာချက် ဖြစ်သည်။

**Express — TJ Holowaychuk, 2010**။ Node.js ပေါ်တွင် minimal web framework အဖြစ် ပေါ်ထွက်ခဲ့ပြီး routing နှင့် middleware သဘောတရားဖြင့် HTTP server ရေးခြင်းကို လွယ်ကူစေခဲ့သည်။ ဤ course တွင် Express 5.3.0 ကို သုံးသည် — module 04 ၏ Streamable HTTP transport server သည် Express ပေါ်တွင် တည်ဆောက်မည် ဖြစ်သည်။

**ECMAScript Modules (ESM)** — JavaScript ၏ တရားဝင် module system ဖြစ်ပြီး Node.js က ၂၀၁၉–၂၀၂၀ ခုနှစ်များတွင် တည်ငြိမ်စွာ ပံ့ပိုးလာခဲ့သည်။ `import`/`export` syntax နှင့် `"type": "module"` သတ်မှတ်ချက်တို့သည် ယနေ့ Node project များ၏ စံ ဖြစ်သည်။ MCP SDK ၏ import path များတွင် `.js` suffix ပါရခြင်း (`@modelcontextprotocol/sdk/server/mcp.js`) သည် ESM ၏ NodeNext resolution စည်းမျဉ်းကြောင့် ဖြစ်သည်။

## အခြေခံသဘောတရား

### Intuitive Explanation — စာချုပ်နှင့် အလုပ်ခန့်စာ

Type မရှိသည့် JavaScript ကို ပွင့်လင်းသည့် အလုပ်ခေါ်စာတစ်ခုနှင့် နှိုင်းယှဉ်နိုင်သည် — "ကိန်းတစ်ခု ပေးပါ" ဟု ရေးထားသော်လည်း လူတစ်ဦးက `"3"` ဟု စာလုံးရေးထားသည့် စာရွက် ပေးလိုက်လျှင် လက်ခံလိုက်သည်။ အလုပ်လုပ်သည့်အခါမှ ပြဿနာ ပေါ်သည် — `"3" + 4` သည် `"34"` ဖြစ်သွားသည်။ TypeScript သည် အလုပ်ခန့်စာတွင် **စာချုပ်** ထည့်လိုက်ခြင်း ဖြစ်သည် — "number အမျိုးအစားသာ လက်ခံမည်၊ string လာလျှင် ဝင်ခွင့် မပြုပါ"။ စာချုပ်ကို အလုပ်မစမီ (compile မတိုင်မီ) စစ်သဖြင့် ပြဿနာကို အစောပိုင်းတွင် ဖမ်းမိသည်။

Node.js ကို စက်ရုံတစ်ရုံအဖြစ် မြင်ယောင်ပါ — JavaScript သည် အလုပ်သမား၏ ဘာသာစကား ဖြစ်ပြီး Node သည် ထိုအလုပ်သမားကို browser ပြင်ပတွင် အလုပ်ခန့်နိုင်သည့် စက်ရုံ ဖြစ်သည်။ စက်ရုံတွင် ဝင်ထွက်ကုန် (I/O) များစွာ ရှိသည် — file ဖတ်ခြင်း၊ network ခေါ်ခြင်း။ Node ၏ event loop သည် အလုပ်တစ်ခု စောင့်နေရုံဖြင့် အားလုံး ရပ်မနေဘဲ တစ်ပြိုင်နက် ကိုင်တွယ်သည်။ Express သည် စက်ရုံ၏ ဧည့်ခံကောင်တာ ဖြစ်သည် — လာသမျှ request ကို လမ်းကြောင်း (route) အလိုက် ခွဲဝေပေးပြီး သက်ဆိုင်ရာ handler ထံ ပို့သည်။

`package.json` သည် စက်ရုံ၏ ပစ္စည်းစာရင်း ဖြစ်သည် — မည်သည့် အစိတ်အပိုင်း (dependency) ကို မည်သည့် version ဖြင့် သုံးသည်ကို မှတ်ထားသည်။ `tsconfig.json` သည် စာချုပ်စစ်ဆေးသူ (compiler) ၏ လုပ်ထုံးလုပ်နည်း ဖြစ်သည် — မည်မျှ တင်းကျပ်စွာ စစ်မည် (strict)၊ မည်သည့် ပုံစံဖြင့် ထုတ်မည် (module/target) ကို သတ်မှတ်သည်။ Boilerplate ဟု ခေါ်သည့် အစပိုင်း code များသည် ဤစာရင်းနှင့် လုပ်ထုံးများကို အမှန်တကယ် ချိတ်ဆက်ပေးသည့် ကြိုးများ ဖြစ်သည်။

### Visual Explanation — pipeline နှင့် request လမ်းကြောင်း

အထက်ပါ plate ပုံတွင် `server.ts` (TypeScript source) မှ စသည်။ လမ်းကြောင်း နှစ်ခု ရှိသည် — `tsc` သည် type check လုပ်ပြီး `server.js` (JavaScript output) ထုတ်ပေးသည်၊ `tsx` သည် dev mode အတွက် compile နှင့် run ကို တစ်ခါတည်း လုပ်သည်။ လမ်းကြောင်း နှစ်ခုလုံး၏ အဆုံးသည် Node.js v26 runtime ဖြစ်သည်။ ပုံအောက်ခြေတွင် Express (HTTP framework)၊ package.json (dependencies)၊ tsconfig.json (compiler options) တို့၏ အခန်းကဏ္ဍကို ဖော်ပြထားသည်။

**Figure 1 — Express request ၏ လမ်းကြောင်း**

```mermaid
sequenceDiagram
  participant C as Client (fetch)
  participant E as Express app
  participant M as express.json() middleware
  participant H as POST /add handler
  participant Z as zod schema
  C->>E: POST /add {"a":3,"b":4}
  E->>M: body ကို JSON parse
  M->>H: req.body = {a:3, b:4}
  H->>Z: AddSchema.safeParse(req.body)
  Z-->>H: success {a:3, b:4}
  H-->>C: 200 {"sum":7}
  C->>E: POST /add {"a":"three","b":4}
  E->>M: body ကို JSON parse
  M->>H: req.body = {a:"three", b:4}
  H->>Z: AddSchema.safeParse(req.body)
  Z-->>H: failure — a is not a number
  H-->>C: 400 {"error":"a and b must be numbers"}
```

**ပုံရှင်းလင်းချက် (Figure 1):** Request တစ်ခုသည် middleware အဆင့်ကို အရင် ဖြတ်ရသည် — `express.json()` က raw body ကို JavaScript object အဖြစ် ပြောင်းပေးသည်။ ထို့နောက် route handler က zod schema ဖြင့် input ကို စစ်သည်။ Input မှန်လျှင် 200 နှင့် ရလဒ် ပြန်ပြီး မှားလျှင် 400 နှင့် error ပြန်သည်။ Type validation ကို handler ၏ ပထမဆုံး အလုပ်အဖြစ် ထားခြင်းသည် MCP server များတွင်လည်း အလားတူ ဖြစ်မည် — SDK က zod schema ဖြင့် tool argument ကို အလိုအလျောက် စစ်ပေးသည်။

### Conceptual Foundation — JS/TS/Node/Express ၏ အဓိက သဘောတရားများ

**JavaScript ၏ type coercion** — operator အလိုက် တန်ဖိုးများကို အလိုအလျောက် type ပြောင်းခြင်း ဖြစ်သည်။ `+` သည် တစ်ဖက်ဖက်က string ဖြစ်လျှင် concatenation လုပ်သည် (`"3" + 4` → `"34"`)။ `-` နှင့် `*` သည် နှစ်ဖက်လုံးကို number ပြောင်းသည် (`"3" - 4` → `-1`)။ Equality နှစ်မျိုး ရှိသည် — `==` (loose) သည် type ပြောင်းပြီး နှိုင်းယှဉ်သဖြင့် `1 == "1"` သည် true ဖြစ်သည်၊ `===` (strict) သည် type ပါ တူညီမှ true ဖြစ်သဖြင့် `1 === "1"` သည် false ဖြစ်သည်။ **`===` ကိုသာ သုံးရမည်** ဟူသည်မှာ လက်တွေ့ စည်းမျဉ်း ဖြစ်သည်။ Truthiness တွင် `""`, `0`, `null`, `undefined`, `NaN`, `false` တို့သည် falsy ဖြစ်ပြီး ကျန်တန်ဖိုးအားလုံး truthy ဖြစ်သည် — `"0"` သည် non-empty string ဖြစ်၍ truthy ဖြစ်သည်ကို သတိပြုရမည်။

**TypeScript ၏ type system** — variable/function ၏ type ကို ကြေညာပြီး compiler က စစ်သည်။ အဓိက အဆောက်အအုံများ —

```typescript
interface ToolResult {
  ok: boolean;
  value: number | string; // union type — နှစ်မျိုးလုံး ဖြစ်နိုင်သည်
}

function firstItem<T>(items: T[]): T | undefined {
  return items[0]; // generic — မည်သည့် type အတွက်မဆို အလုပ်လုပ်သည်
}
```

`strict: true` သည် type စစ်ဆေးမှု အားလုံးကို ဖွင့်သည် — `null` ဖြစ်နိုင်ခြင်း၊ implicit `any`၊ arithmetic တွင် string သုံးခြင်း စသည်တို့ကို error အဖြစ် ဖမ်းသည်။ Coercion နမူနာများကို TypeScript တွင် ပြလိုလျှင် တန်ဖိုးကို `any` အဖြစ် ကြေညာရသည် — ဤအချက်ကိုယ်တိုင်က strict mode ၏ တန်ဖိုးကို ပြနေသည်။ Type error သည် runtime error မဖြစ်မီ compile အဆင့်တွင် ရပ်တန့်ခံရသည်။

**Node.js ၏ ESM** — `"type": "module"` ပါသည့် package တွင် `import`/`export` ကို သုံးသည်။ NodeNext module resolution တွင် relative import သည် `.js` suffix ပါရမည် (`import { x } from "./util.js"`) — source သည် `.ts` ဖြစ်သော်လည်း compile ပြီးထွက်လာမည့် `.js` ကို ညွှန်းခြင်း ဖြစ်သည်။ Package import (`express`, `zod`) တွင် suffix မလိုပါ။ `process.versions.node` က runtime version ကို ပေးပြီး `process.env` က environment variable များကို ပေးသည် — credential များကို code ထဲ မရေးဘဲ ဤနေရာမှ ဖတ်ရမည်။

**Express ၏ အဓိက သဘောတရား ၃ ခု** —

1. **Routing** — `app.get("/health", handler)` သည် method + path ကို handler နှင့် ချိတ်သည်။ ကိုက်ညီမှု မရှိလျှင် 404 ပြန်သည်။
2. **Middleware** — request သည် handler မရောက်မီ ဖြတ်ရသည့် function များ။ `app.use(express.json())` သည် JSON body ကို parse လုပ်ပေးသည့် middleware ဖြစ်သည်။
3. **Response** — `res.json(obj)` သည် object ကို JSON serialize လုပ်ပြီး content-type မှန်ကန်စွာ ပြန်ပို့သည်။ `res.status(400)` ဖြင့် status code သတ်မှတ်သည်။

**zod ၏ validation** — TypeScript type သည် compile-time သာ ဖြစ်သဖြင့် runtime တွင် ဝင်လာသည့် JSON ကို မစစ်နိုင်ပါ။ zod က runtime validation ကို ဖြည့်ပေးသည် —

```typescript
const AddSchema = z.object({ a: z.number(), b: z.number() });
const parsed = AddSchema.safeParse(req.body);
// parsed.success ဖြစ်လျှင် parsed.data သည် type-safe ဖြစ်သည်
```

**package.json ၏ အဓိက field များ** — `name`, `type` (module/commonjs), `scripts` (run command များ), `dependencies` (production လိုအပ်ချက်), `devDependencies` (development သာ လိုအပ်ချက် — typescript, tsx, @types/*)။ Version spec တွင် exact pin (`5.3.0`)၊ caret (`^5.3.0` — major တူညီသည့် နောက်ဆုံး)၊ tilde (`~5.3.0` — minor တူညီသည့် နောက်ဆုံး) ဟူ၍ ရှိသည်။ `^0.6.0` သည် 0.x အတွက် minor အထိသာ ခွင့်ပြုသည် — 0.x တွင် minor တိုးခြင်းသည် breaking change ဖြစ်နိုင်သောကြောင့် ဖြစ်သည်။

**tsconfig.json ၏ အဓိက option များ** — `target` (ထုတ်မည့် JS version — ES2023)၊ `module`/`moduleResolution` (NodeNext)၊ `strict` (true)၊ `noEmit` (type check သာ လုပ်ပြီး JS မထုတ် — tsx က run တာဝန် ယူသဖြင့်)၊ `include` (စစ်မည့် ဖိုင်များ — `src/**/*.ts`)။

### Step-by-Step Examples — coercion မှ validation အထိ

**အဆင့် ၁ — coercion ကို တိုက်ရိုက် ကြည့်ခြင်း။** `code/src/coercion.ts` ကို run ရမည် —

```bash
cd modules/01_prerequisites/code && npx tsx src/coercion.ts
```

တကယ် run ရလဒ် —

```
COERCE "3" + 4      = 34
COERCE "3" - 4      = -1
COERCE "3" * "4"    = 12
COERCE 1 == "1"     = true
COERCE 1 === "1"    = false
COERCE Boolean("")  = false
COERCE Boolean("0") = true
COERCE null == undefined  = true
COERCE null === undefined = false
COERCION-OK
```

`+` နှင့် `-` ၏ ကွာခြားချက်ကို သတိပြုပါ — operator တစ်ခုတည်း ကွဲရုံဖြင့် ရလဒ် လုံးဝ ကွဲသည်။ `null == undefined` သည် true ဖြစ်သော်လည်း strict တွင် false ဖြစ်သည်။

**အဆင့် ၂ — manifest ဖိုင်များကို ဖတ်ခြင်း။** `code/src/manifest.ts` သည် package.json နှင့် tsconfig.json ကို ဖတ်ပြီး အဓိက field များကို ပြသည် —

```bash
npx tsx src/manifest.ts
```

တကယ် run ရလဒ် —

```
PKG: mcp-module-01-prerequisites (type=module)
DEP: express@5.3.0
DEP: zod@3.25.76
SCRIPTS: typecheck, demo, coercion, manifest
TSCONFIG: module=NodeNext, strict=true, noEmit=true
INCLUDE: src/**/*.ts
TS-TYPES: ok=true, value=7, first=a
MANIFEST-OK
```

**အဆင့် ၃ — type check run ခြင်း။** `npx tsc --noEmit` သည် error 0 ဖြင့် ပြီးရမည်။ တကယ် run ရလဒ်မှာ output မထုတ်ဘဲ exit code 0 ဖြစ်သည် — error ရှိလျှင် ဖိုင်အမည်၊ လိုင်းနံပါတ်၊ error code (ဥပမာ TS2362) ဖြင့် ဖော်ပြမည် ဖြစ်သည်။ စမ်းသပ်စဉ်က string arithmetic ကို `any` မကြေညာဘဲ ရေးမိလျှင် TS2362/TS2363 error တက်သည်ကို တွေ့ခဲ့ရသည် — strict mode ၏ အလုပ်လုပ်ပုံ သက်သေ ဖြစ်သည်။

**အဆင့် ၄ — Express demo run ခြင်း။** `npx tsx src/demo.ts` သည် port 3901 တွင် server ဖွင့်ပြီး client ၃ ခု ခေါ်ကာ ပိတ်သည် —

```bash
npx tsx src/demo.ts
```

တကယ် run ရလဒ် —

```
SERVER: listening on http://127.0.0.1:3901
HEALTH: 200 {"status":"ok","runtime":"node 26.10.0"}
ADD: 200 {"sum":7}
ADD-BAD: 400 {"error":"a and b must be numbers"}
SERVER: closed
EXPRESS-DEMO-OK
```

**အဆင့် ၅ — offline lab ဖြင့် သဘောတရား ပြန်စစ်ခြင်း။** Repo root မှ `python3 modules/01_prerequisites/lab.py` run လျှင် coercion rules၊ semver resolution၊ tsconfig parsing၊ routing + validation တို့ကို Python stdlib ဖြင့် simulate စစ်ပြီး `[PASS] All 4/4 exercises passed successfully.` ရသည်။

**Figure 2 — dependency resolution ၏ ဆုံးဖြတ်ချက် လမ်းကြောင်း**

```mermaid
flowchart TD
  A["version spec ဖတ်"] --> B{"spec ပုံစံ?"}
  B -->|"5.3.0 (exact)"| C["version တူညီမှသာ pass"]
  B -->|"^5.3.0 (caret)"| D["major တူ + >= base"]
  B -->|"~5.3.0 (tilde)"| E["major.minor တူ + >= base"]
  D --> F{"base major = 0?"}
  F -->|"ဟုတ်"| G["minor ပါ lock — 0.6.x သာ"]
  F -->|"မဟုတ်"| H["major အတွင်း လွတ်လပ်"]
  C --> I["resolved version"]
  E --> I
  G --> I
  H --> I
```

**ပုံရှင်းလင်းချက် (Figure 2):** npm ၏ semver range resolution ကို ရိုးရှင်းစွာ ပြထားခြင်း ဖြစ်သည်။ Exact pin သည် တူညီမှုသာ လိုသည်။ Caret သည် major အတွင်း အဆင့်မြှင့်ခွင့် ပြုသော်လည်း 0.x တွင် minor အထိသာ ခွင့်ပြုသည်။ Tilde သည် patch အဆင့်သာ လွတ်လပ်သည်။ Course တွင် exact pin သုံးခြင်းက ဤဆုံးဖြတ်ချက် လမ်းကြောင်းအားလုံးကို ဖြတ်တောက်ပြီး ရလဒ် တစ်ခုတည်း ဖြစ်စေသည်။ Lab ၏ Exercise 2 သည် ဤ logic ကို Python ဖြင့် ပြန်ရေးစစ်ထားသည်။

## နည်းလမ်း နှိုင်းယှဉ်ချက် — JavaScript vs TypeScript vs အခြားနည်းလမ်းများ

| အချက် | JavaScript (type မပါ) | TypeScript strict | Runtime validation (zod) သာ |
|---|---|---|---|
| Error ဖမ်းမိသည့်အချိန် | Runtime — user ထိမှ သိ | Compile — run မတိုင်မီ | Runtime — request ဝင်မှ သိ |
| Refactor လုံခြုံမှု | နည်း — call site အားလုံး ကိုယ်တိုင် ရှာရ | မြင့် — compiler က အားလုံး ပြပေး | မရှိ — schema သာ စစ်သည် |
| ပြင်ပ input (JSON) ကာကွယ်မှု | မရှိ | မရှိ — compile-time သာ | ရှိ — အဓိက တာဝန် |
| ရေးသားမှု အမြန်နှုန်း | အမြန်ဆုံး | အစတွင် နှေး၊ နောက်ပိုင်း မြန် | အလယ်အလတ် |
| MCP server အတွက် သင့်တော်မှု | မသင့် — type လွဲမှု များ | သင့် — SDK ၏ type များနှင့် ကိုက် | လိုအပ် — argument စစ်ရန် |

နိဂုံး — TypeScript နှင့် zod သည် ပြိုင်ဘက် မဟုတ်ဘဲ ဖြည့်ဘက် ဖြစ်သည်။ TypeScript က ကိုယ့် code အတွင်းမှ အမှားကို compile တွင် ဖမ်းပြီး zod က ပြင်ပမှ ဝင်လာသည့် data ၏ အမှားကို runtime တွင် ဖမ်းသည်။ MCP server တွင် နှစ်ခုလုံး လိုအပ်သည်။

## AI နှင့် ဆက်စပ်မှု (AI Connection)

MCP server တစ်ခု၏ နေ့စဉ်အလုပ်သည် JSON ကိုင်တွယ်ခြင်း ဖြစ်သည်။ Client က `tools/call` request ပို့လျှင် argument များသည် JSON object အဖြစ် ရောက်လာသည် — model က ထုတ်ပေးသည့် JSON ဖြစ်၍ type လွဲနိုင်ခြေ ရှိသည်။ Model တစ်ခါတစ်ရံ number နေရာတွင် string ထုတ်တတ်သည်။ ထို့ကြောင့် MCP SDK ၏ `registerTool` သည် zod schema လက်ခံသည် —

```typescript
server.registerTool(
  "add_numbers",
  {
    title: "Add two numbers",
    description: "Return a + b.",
    inputSchema: { a: z.number(), b: z.number() },
  },
  async ({ a, b }) => ({ content: [{ type: "text", text: String(a + b) }] }),
);
```

ဤ snippet ၏ `inputSchema` သည် ယခု module တွင် သင်ခဲ့သည့် zod validation ပင် ဖြစ်သည်။ SDK က schema မှ JSON Schema ထုတ်ပြီး client ထံ ကြေညာသည်၊ ဝင်လာသည့် argument ကို validate လုပ်သည်၊ handler ၏ parameter များကို TypeScript type ဖြင့် ကိုက်ညီစေသည်။ Shared workspace ၏ `probe_server.ts` + `probe_client.ts` သည် ဤပုံစံအတိုင်း ရေးထားပြီး STDIO transport ဖြင့် `PROBE-OK` ရအောင် စစ်ပြီး ဖြစ်သည် — module 03 တွင် ဤပုံစံကို ကိုယ်တိုင် ပြန်ရေးမည် ဖြစ်သည်။

Express ၏ အခန်းကဏ္ဍမှာ module 04 တွင် ပေါ်လာမည် — Streamable HTTP transport သည် HTTP endpoint ပေါ်တွင် run သဖြင့် Express app တစ်ခု လိုအပ်သည်။ ယခု module ၏ `buildApp()` factory pattern သည် ထိုအခါ server instance တစ်ခုလျှင် transport တစ်ခု ဟူသော စည်းမျဉ်းကို လိုက်နာရန် အခြေခံ ဖြစ်လာမည်။ Cursor/Claude Desktop ကဲ့သို့ host များနှင့် ချိတ်ဆက်ရာတွင်လည်း server ၏ HTTP layer သည် Express ဖြင့် တည်ဆောက်ထားခြင်း ဖြစ်မည်။

## လက်တွေ့ဥပမာ

`code/src/demo.ts` ၏ အဓိက အပိုင်း — Express app factory နှင့် zod validation —

```typescript
import express from "express";
import { z } from "zod";

export function buildApp() {
  const app = express();
  app.use(express.json()); // request body ကို JSON အဖြစ် parse လုပ်သည်

  app.get("/health", (_req, res) => {
    res.json({ status: "ok", runtime: `node ${process.versions.node}` });
  });

  const AddSchema = z.object({ a: z.number(), b: z.number() });
  app.post("/add", (req, res) => {
    const parsed = AddSchema.safeParse(req.body);
    if (!parsed.success) {
      res.status(400).json({ error: "a and b must be numbers" });
      return;
    }
    const { a, b } = parsed.data;
    res.json({ sum: a + b });
  });

  return app;
}
```

ဖိုင်အပြည့်အစုံတွင် server ကို `app.listen(3901)` ဖြင့် ဖွင့်ပြီး `fetch` client ၃ ခု (health, add, bad add) ခေါ်ကာ `server.close()` ဖြင့် ပိတ်သည်။ Run command နှင့် တကယ် run ရလဒ် —

```bash
cd modules/01_prerequisites/code && npx tsx src/demo.ts
```

```
SERVER: listening on http://127.0.0.1:3901
HEALTH: 200 {"status":"ok","runtime":"node 26.10.0"}
ADD: 200 {"sum":7}
ADD-BAD: 400 {"error":"a and b must be numbers"}
SERVER: closed
EXPRESS-DEMO-OK
```

ဤ output ၏ လိုင်းတိုင်းသည် အဓိပ္ပာယ် ရှိသည် — `HEALTH` က GET routing အလုပ်လုပ်ကြောင်း၊ `ADD` က JSON parse + validation + computation ကွင်းဆက် မှန်ကြောင်း၊ `ADD-BAD` က validation မှားလျှင် 400 ပြန်ကြောင်း၊ `SERVER: closed` က process သန့်ရှင်းစွာ ပိတ်ကြောင်း သက်သေပြသည်။

## သတိထားရမည့်အချက်များ

- **`==` သုံးမိခြင်း** — loose equality သည် coercion ကြောင့် မမျှော်လင့်သည့် true များ ထုတ်သည်။ `===` ကိုသာ သုံးရမည်။ `null == undefined` သည် true ဖြစ်သည်ကို သိထားရမည်။
- **`+` ၏ နှစ်မျိုးသဘော** — JSON မှ ဝင်လာသည့် `"3"` ကို number ဟု ထင်ပြီး ပေါင်းလျှင် concatenation ဖြစ်သွားသည်။ ပေါင်းမီ `Number()` ဖြင့် ပြောင်းခြင်း (သို့) zod ဖြင့် validate လုပ်ခြင်း လိုအပ်သည်။
- **`express.json()` မေ့ခြင်း** — middleware မထည့်လျှင် `req.body` သည် `undefined` ဖြစ်နေပြီး handler ပျက်မည်။ POST route မရေးမီ middleware ကို စစ်ရမည်။
- **NodeNext တွင် `.js` suffix မေ့ခြင်း** — relative import တွင် suffix မပါလျှင် `Cannot find module` error တက်သည်။ SDK import (`@modelcontextprotocol/sdk/server/mcp.js`) တွင်လည်း `.js` suffix ပါရမည်။
- **Server process ကျန်ရစ်ခြင်း** — demo script တွင် `server.close()` မခေါ်လျှင် port 3901 ကို ဆက်ကိုင်ထားပြီး နောက် run တွင် `EADDRINUSE` တက်မည်။ In-process start → client → close pattern ကို လိုက်နာရမည်။
- **Credential hard-code ခြင်း** — API key ကို code ထဲ မရေးရ။ `process.env.OPENAI_API_KEY` ကဲ့သို့ environment variable မှ ဖတ်ရမည်။ Output ထဲတွင်လည်း credential စစ်စစ် မပါစေရ။

## မိမိကိုယ်ကို စစ်ဆေးခြင်း — Knowledge Check

**မေးခွန်း ၁။** `"3" + 4` နှင့် `"3" - 4` ၏ ရလဒ်များသည် အဘယ်ကြောင့် ကွဲပြားသနည်း။
**အဖြေ ၁။** `+` သည် string ပါလျှင် concatenation လုပ်၍ `"34"` ရသည်။ `-` သည် နှစ်ဖက်လုံးကို number ပြောင်း၍ `-1` ရသည်။ Operator အလိုက် coercion စည်းမျဉ်း မတူပါ။

**မေးခွန်း ၂။** TypeScript strict mode ရှိပြီးသားဆိုလျှင် zod validation အဘယ်ကြောင့် ထပ်လိုသနည်း။
**အဖြေ ၂။** TypeScript type သည် compile ပြီးလျှင် ပျောက်သွားပြီး runtime တွင် ဝင်လာသည့် JSON ကို မစစ်နိုင်ပါ။ zod က runtime တွင် input ကို စစ်ပေးသဖြင့် ပြင်ပ data ၏ type လွဲမှုကို ဖမ်းမိသည်။

**မေးခွန်း ၃။** `"type": "module"` ပါသည့် package တွင် relative import ၌ `.js` suffix အဘယ်ကြောင့် လိုသနည်း။
**အဖြေ ၃။** NodeNext resolution သည် compile ပြီး ထွက်လာမည့် JavaScript ဖိုင်ကို ညွှန်းခြင်း ဖြစ်သည်။ Source သည် `.ts` ဖြစ်သော်လည်း runtime တွင် `.js` ဖြစ်လာမည် ဖြစ်၍ import တွင် `.js` ရေးရသည်။

**မေးခွန်း ၄။** `^0.6.0` နှင့် `^5.3.0` ၏ ခွင့်ပြုချက် အကျယ်အဝန်း မည်သို့ ကွာသနည်း။
**အဖြေ ၄။** `^5.3.0` သည် major 5 အတွင်း မည်သည့် version မဆို ခွင့်ပြုသည်။ `^0.6.0` သည် 0.x ၏ minor ကိုပါ lock လုပ်၍ 0.6.x အတွင်းသာ ခွင့်ပြုသည် — 0.x တွင် minor တိုးခြင်းသည် breaking ဖြစ်နိုင်သောကြောင့် ဖြစ်သည်။

## Technical review notes

- `code/` ကို Node v26.10.0 + typescript 5.9.3 ဖြင့် `npx tsc --noEmit` run စစ်ပြီး — error 0။ `src/demo.ts`၊ `src/coercion.ts`၊ `src/manifest.ts` သုံးခုလုံးကို tsx 4.23.16 ဖြင့် run စစ်ပြီး ရလဒ်များကို အတိုင်း ကူးထည့်ထားသည်။
- Express version သည် `shared/node_modules/express/package.json` မှ 5.3.0 ဖြစ်ကြောင်း တိုက်ရိုက် စစ်ထားသည်။ zod သည် 3.25.76 ဖြစ်သည်။
- Demo server သည် port 3901 ကို သုံးပြီး script အတွင်း start → client → close pattern ဖြင့် run သည်။ Run ပြီးနောက် port ကို ဆက်ကိုင်ထားသည့် process မကျန်ကြောင်း `SERVER: closed` output ဖြင့် အတည်ပြုသည်။
- `coercion.ts` တွင် `any` ကြေညာချက်များသည် ရည်ရွယ်ချက်ရှိရှိ ဖြစ်သည် — strict mode တွင် string arithmetic ကို compile error (TS2362/TS2363) ဖြင့် တားကြောင်း စမ်းသပ်တွေ့ရှိခဲ့ရသဖြင့် runtime coercion ပြရန် `any` သုံးထားသည်။ ဤအချက်ကို သင်ခန်းစာထဲတွင်ပါ ရှင်းပြထားသည်။
- သမိုင်းအချက်များ (Eich 1995, Dahl 2009, Hejlsberg/Microsoft 2012, Holowaychuk 2010) သည် ကျယ်ပြန့်စွာ မှတ်တမ်းတင်ခံထားရသည့် အချက်များ ဖြစ်သည်။ Express ၏ ဖန်တီးသူအမည်နှင့် ပတ်သက်၍ အငြင်းပွားမှု မရှိသော်လည်း တိကျသည့် ထုတ်ဝေရက်ကို မဖော်ပြထားပါ။
- lab.py ကို Python 3.12.14 ဖြင့် run စစ်ပြီး — `[PASS] All 4/4 exercises passed successfully.` ရသည်။