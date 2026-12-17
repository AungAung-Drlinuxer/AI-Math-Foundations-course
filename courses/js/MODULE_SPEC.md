# Module Spec — JavaScript + TypeScript Foundations

## Part 1 — JavaScript (module 00–05)

Module တိုင်း (00–05) တွင် ဖိုင် ၇ ခု ရှိရမည် — `README.md`, `explanation.md`, `exercise.md`, `solution.md`, `lab.py`, `vocabulary.md`, `quiz.md`။ Module 01–05 တွင် ထပ်ဆောင်း `code/` folder (`package.json` — `"type": "module"`, `src/*.js` အနည်းဆုံး ၂ ဖိုင်) ပါရမည်။ Module 00 တွင် code/ မလိုပါ။

## အနည်းဆုံး စံ

- explanation — ≥ ၅၀၀၀ chars၊ အပိုင်း ၈ ခု (WRITING_RULES §2)၊ wrapper ၄ ခု၊ Mermaid ၂–၃ ခု + caption + ပုံရှင်းလင်းချက်၊ SVG plate ၁ ပုံ (`../../images/chXX_*.svg`) + `*Figure — ...*` caption၊ နှိုင်းယှဉ် table ≥ ၁
- exercise — ၄ ခု၊ success criteria ပါ
- solution — code block ≥ ၄ ခု (` ```javascript ` / ` ```bash `)၊ output တိုင်း တကယ် run ရလဒ်
- lab.py — stdlib only၊ network မလို၊ deterministic၊ `exercise_1()`…`exercise_4()`၊ assert၊ နောက်ဆုံး `[PASS] All 4/4 exercises passed successfully.`
- vocabulary — term ≥ ၁၀၊ ကော်လံ ၃ ခု
- quiz — MCQ ၆ ခု၊ format `**မေးခွန်း N။**` / `- A.`…`- D.` / `**အဖြေ — X။**` + ရှင်းလင်းချက်
- code — dependency မလို (Node built-in သာ)၊ `node src/<file>.js` run နိုင်၊ demo သည် in-process ပြီးဆုံးရမည် (server port မဖွင့်ရ — module 05 fetch demo သည် Open Library ကို သုံးနိုင်ပြီး fallback ပါရမည်)

## Module → plate → lesson

| Module | SVG plate | Source lessons |
|---|---|---|
| 00_getting_started | ch00_course_map.svg | (ကိုယ်ပိုင် ၅ ခု) |
| 01_runtime_and_syntax | ch01_runtime_syntax.svg | what-is-javascript, running-javascript, variables-let-const-var, data-types-and-typeof, operators-and-type-coercion |
| 02_control_flow_and_functions | ch02_scope_closure.svg | strict-equality-and-comparison, conditionals-and-control-flow, loops-and-iteration, functions-declarations-and-expressions, scope-closures-and-hoisting |
| 03_data_and_objects | ch03_data_objects.svg | arrays-and-array-methods, objects-and-properties, destructuring-spread-rest, prototypes-and-classes, modules-import-export |
| 04_async_javascript | ch04_event_loop.svg | callbacks-and-event-loop-basics, promises-fundamentals, async-await, promise-combinators, error-handling-async |
| 05_modern_patterns | ch05_modern_patterns.svg | modern-syntax-optional-chaining-nullish, fetch-and-json-apis, debounce-and-throttle, structured-clone-and-immutability, javascript-best-practices |

Lesson အသေးစိတ် (source ၏ section ခေါင်းစဉ်များ) — `/home/aungaung/.hermes/profiles/ai-engineer/cache/scratch/js-lesson-outlines.json`။ ဤ JSON သည် syllabus coverage ၏ reference ဖြစ်သည် — lesson တိုင်း၏ အကြောင်းအရာကို explanation ထဲ လွှမ်းခြုံရမည်။

## Part 2 — TypeScript (module 06–20)

မူရင်း — `~/Documents/TypeScript-course` (HEAD bf90428၊ ဖတ်ရုံသာ — `PART2_SOURCE.md` ကြည့်ပါ)။ Module တိုင်းတွင် ဖိုင် ၇ ခု — `README.md`, `explanation.md`, `exercise.md`, `solution.md`, `lab.ts`, `vocabulary.md`, `quiz.md`။ `code/` folder မရှိပါ။

- explanation — ≥ ၆၀၀၀ chars၊ numbered `##` sections (မူရင်း TS course ဖွဲ့စည်းပုံ)၊ Mermaid ≥ ၂ + Figure caption + `ပုံရှင်းလင်းချက်`၊ `## AI နှင့် ဆက်စပ်မှု (AI Connection)` အပိုင်း ပါရမည်
- exercise — ၆ ခု၊ `### Exercise N — …` format၊ success criteria ပါ
- lab.ts — `node modules/<folder>/lab.ts` (Node v26 native type stripping)၊ `exercise_1()`…`exercise_6()`၊ byte-stable stdout၊ နောက်ဆုံး `[PASS] All 6/6 exercises passed successfully.`
- vocabulary — term ≥ ၁၀၊ ကော်လံ ၃ ခု (Part 1 format အတိုင်း)
- quiz — MCQ ၆ ခု (Part 1 format အတိုင်း)
- dependency — root `shared/node_modules` symlink (typescript ^7.0.2, zod ^4.6.7, @types/node)၊ `cd shared && npm install`
- စစ်ဆေး — `python3 scripts/verify_part2.py --repo .` (depth, figures, register, byte-stable labs) + `python3 run_all_labs.py` (Part 1 + Part 2 အားလုံး ၂၁ ခု)