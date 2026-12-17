# Course Outline — JavaScript + TypeScript Foundations: From Zero to MCP-Ready (မြန်မာဘာသာ)

**ခေါင်းစဉ်** — JavaScript + TypeScript Foundations: From Zero to MCP-Ready (မြန်မာ — JavaScript နှင့် TypeScript အခြေခံ — သုညမှ MCP အဆင့်သို့)
**Tagline** — Runtime mental model မှ type-safe MCP development အထိ
**ရည်ရွယ်ချက်** — MCP Full Course: Build AI Apps with TypeScript ကို မတက်မီ လိုအပ်သည့် JavaScript နှင့် TypeScript အခြေခံ အပြည့်အစုံ။

## Part 1 — JavaScript (module 00–05)

Source — https://acedevhub.com/learn/javascript ၏ chapter ၅ ခု (lesson ၂၅ ခု) ကို မြန်မာဘာသာဖြင့် ပြန်လည်ရေးသားသည်။ Module 00 သည် course ၏ ကိုယ်ပိုင် အဖွင့်အခန်း ဖြစ်သည်။ Lab များသည် Python ဖြင့် သဘောတရားကို simulate လုပ်သည်။

| Module | ခေါင်းစဉ် | Source lessons | သင်ခန်းစာ |
|---|---|---|---|
| 00_getting_started | Course မိတ်ဆက်နှင့် ပြင်ဆင်မှု | (ကိုယ်ပိုင် အဖွင့်) | 00.1 Course Overview, 00.2 What You Will Learn, 00.3 MCP နှင့် ချိတ်ဆက်ပုံ, 00.4 Tools and Technologies, 00.5 Source Code Setup |
| 01_runtime_and_syntax | Runtime နှင့် Syntax | Chapter 1 — Runtime & Syntax | 01.1 What Is JavaScript?, 01.2 Running JavaScript, 01.3 Variables: let, const, and var, 01.4 Data Types and typeof, 01.5 Operators and Type Coercion |
| 02_control_flow_and_functions | Control Flow နှင့် Functions | Chapter 2 — Control Flow & Functions | 02.1 Strict Equality and Comparison, 02.2 Conditionals and Control Flow, 02.3 Loops and Iteration, 02.4 Functions: Declarations and Expressions, 02.5 Scope, Closures, and Hoisting |
| 03_data_and_objects | Data နှင့် Objects | Chapter 3 — Data & Objects | 03.1 Arrays and Array Methods, 03.2 Objects and Properties, 03.3 Destructuring, Spread, and Rest, 03.4 Prototypes and Classes, 03.5 ES Modules: import and export |
| 04_async_javascript | Async JavaScript | Chapter 4 — Async JavaScript | 04.1 Callbacks and the Event Loop, 04.2 Promises Fundamentals, 04.3 async/await, 04.4 Promise Combinators, 04.5 Error Handling in Async Code |
| 05_modern_patterns | Modern Patterns | Chapter 5 — Modern Patterns | 05.1 Optional Chaining and Nullish Coalescing, 05.2 fetch and JSON APIs, 05.3 Debounce and Throttle, 05.4 structuredClone and Immutability, 05.5 JavaScript Best Practices |

Part 1 စုစုပေါင်း — module ၆ ခု၊ သင်ခန်းစာ ၃၀၊ exercise ၂၄၊ lab ၆။

## Part 2 — TypeScript (module 06–20)

Source — `~/Documents/TypeScript-course` (HEAD bf90428) မှ module ၁၅ ခုကို ကူးယူပေါင်းစည်းထားသည် (မူရင်း 01→06 … 15→20)။ Lab များသည် TypeScript ဖြစ်ပြီး Node v26 ၏ native type stripping ဖြင့် `node modules/<folder>/lab.ts` run သည် (exercise ၆ ခုစီ)။

| Module | ခေါင်းစဉ် |
|---|---|
| 06_why_typescript | Why TypeScript? |
| 07_setting_up_typescript | Setting Up TypeScript |
| 08_basic_types | Basic Types |
| 09_inference_and_annotations | Type Inference and Annotations |
| 10_unions_and_literals | Unions and Literal Types |
| 11_typing_functions | Typing Functions |
| 12_narrowing_and_guards | Narrowing and Type Guards |
| 13_discriminated_unions | Discriminated Unions |
| 14_interfaces_and_type_aliases | Interfaces and Type Aliases |
| 15_generics | Generics |
| 16_tsconfig | tsconfig.json |
| 17_strict_mode_and_tooling | Strict Mode and Tooling |
| 18_async_and_promises | Async and Promises in TypeScript |
| 19_runtime_validation_zod | Runtime Validation with zod |
| 20_migrating_js_to_ts | Migrating JavaScript to TypeScript |

Part 2 စုစုပေါင်း — module ၁၅ ခု၊ သင်ခန်းစာ ၁၅၊ exercise ၉၀၊ lab ၁၅။

## သင်ယူမှု လမ်းကြောင်း (MCP Roadmap)

**Part 1 JavaScript (00–05) → Part 2 TypeScript (06–20) → MCP Full Course: Build AI Apps with TypeScript** (`~/Documents/MCP-Engineering-course`, mcp.drlinuxer.com)။
Module 20 (Migrating JS to TS) သည် Part 1 ၏ JS demo များကို TS သို့ တင်ပြောင်းပြီး MCP course module 01_prerequisites သို့ ဝင်ပေါက် ဖြစ်သည်။

## Projects

- Part 1 Module 01–02 — console calculator နှင့် closure counter
- Part 1 Module 03 — data pipeline (map/filter/reduce) နှင့် ES module library
- Part 1 Module 04 — async task runner (Promise.all/allSettled, retry with backoff)
- Part 1 Module 05 — JSON API client (fetch + AbortController) နှင့် debounce/throttle utility
- Part 2 — module တိုင်းတွင် lab.ts (exercise ၆ ခုစီ၊ စုစုပေါင်း ၉၀) — zod validation, generics, discriminated unions အပါအဝင်