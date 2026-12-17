# JavaScript + TypeScript Foundations: From Zero to MCP-Ready — သုညမှ MCP အဆင့်သို့

မြန်မာဘာသာဖြင့် ရေးသားထားသော JavaScript နှင့် TypeScript အခြေခံ သင်တန်း ဖြစ်သည်။ MCP Full Course: Build AI Apps with TypeScript ကို မတက်မီ လိုအပ်သည့် အခြေခံ အပြည့်အစုံကို ဤ course တွင် လေ့လာရမည်။

- **Part 1 — JavaScript (module 00–05)** — source https://acedevhub.com/learn/javascript ၏ chapter ၅ ခု (lesson ၂၅ ခု) ကို မြန်မာဘာသာဖြင့် ပြန်လည်ရေးသားထားပြီး အဖွင့် module 00 ကို ထပ်ထည့်ထားသည်။
- **Part 2 — TypeScript (module 06–20)** — `~/Documents/TypeScript-course` (HEAD bf90428) မှ module ၁၅ ခုကို ပေါင်းစည်းထားသည် (မူရင်း repo ကို မပြင်ရ — `PART2_SOURCE.md` ကြည့်ပါ)။

## သင်တန်း အကျဉ်း

| အချက် | တန်ဖိုး |
|---|---|
| Module | ၂၁ ခု (Part 1: 00–05, Part 2: 06–20) |
| သင်ခန်းစာ | ၄၅ ခု (Part 1: ၃၀, Part 2: ၁၅) |
| Exercise | ၁၁၄ ခု (Part 1: module တိုင်း ၄ = ၂၄, Part 2: module တိုင်း ၆ = ၉၀) |
| Lab | ၂၁ ခု (Part 1: Python stdlib ၆, Part 2: TypeScript lab.ts ၁၅ — Node v26 native) |
| Code project | ၅ ခု (Part 1 module 01–05 — plain ESM JavaScript, dependency မလို) |
| Glossary | root `GLOSSARY.md` တွင် စုစည်း |
| Quiz | module တိုင်း MCQ ၆ ခု |

## Module စာရင်း

**Part 1 — JavaScript**
- **00_getting_started** — Course မိတ်ဆက်၊ ရည်ရွယ်ချက်၊ MCP နှင့် ချိတ်ဆက်ပုံ၊ Node ပြင်ဆင်မှု
- **01_runtime_and_syntax** — JavaScript ၏ သဘောသဘာဝ၊ let/const/var၊ data type၊ typeof၊ operator နှင့် coercion
- **02_control_flow_and_functions** — strict equality၊ conditional၊ loop၊ function၊ scope/closure/hoisting
- **03_data_and_objects** — array method၊ object၊ destructuring/spread/rest၊ prototype/class၊ ES module
- **04_async_javascript** — callback နှင့် event loop၊ Promise၊ async/await၊ combinator၊ async error handling
- **05_modern_patterns** — optional chaining/nullish၊ fetch နှင့် JSON API၊ debounce/throttle၊ structuredClone၊ best practice

**Part 2 — TypeScript**
- **06_why_typescript** — TypeScript ၏ အကျိုးကျေးဇူးနှင့် compile-time safety
- **07_setting_up_typescript** — compiler ပြင်ဆင်မှု၊ NodeNext၊ tsx
- **08_basic_types** — primitive type၊ any/unknown/never
- **09_inference_and_annotations** — type inference နှင့် annotation
- **10_unions_and_literals** — union type၊ literal type
- **11_typing_functions** — function signature typing
- **12_narrowing_and_guards** — narrowing၊ type guard
- **13_discriminated_unions** — discriminated union ဖြင့် state modeling
- **14_interfaces_and_type_aliases** — interface နှင့် type alias
- **15_generics** — generic type parameter
- **16_tsconfig** — tsconfig.json နက်နက်ရှိုင်းရှိုင်း
- **17_strict_mode_and_tooling** — strict mode၊ lint/format tooling
- **18_async_and_promises** — Promise typing၊ async function
- **19_runtime_validation_zod** — zod ဖြင့် runtime validation
- **20_migrating_js_to_ts** — JavaScript မှ TypeScript သို့ ပြောင်းလဲခြင်း

အသေးစိတ် — `COURSE_OUTLINE.md`။

## ဖတ်ရှုနည်း

1. Module တစ်ခုစီ၏ `README.md` မှ စပါ။ Part 1 → Part 2 အစဉ်လိုက် တက်ရန် အကြံပြုသည်။
2. `explanation.md` ကို အစဉ်လိုက် ဖတ်ပါ။
3. Exercise များကို ကိုယ်တိုင် လုပ်ကြည့်ပါ (Part 1: ၄ ခု၊ Part 2: ၆ ခု)။ ပြီးမှ `solution.md` နှင့် တိုက်ပါ။
4. Lab ကို run ပါ —
   - Part 1: `python3 modules/<folder>/lab.py` (သို့) အားလုံး — `python3 run_all_labs.py`
   - Part 2: `node modules/<folder>/lab.ts` (Node v26 native type stripping)
5. Part 1 module 01–05 ၏ `code/` project ကို `node src/<file>.js` ဖြင့် run ပါ (dependency မလို)။
6. `vocabulary.md` နှင့် `quiz.md` ဖြင့် မိမိကိုယ်ကို စစ်ပါ။

## ပြင်ဆင်မှု (Part 2 အတွက်)

```bash
cd shared && npm install   # typescript, zod, @types/node
```

Part 2 module များသည် root `shared/node_modules` ကို symlink ဖြင့် သုံးသည်။

## စစ်ဆေးခြင်း

```bash
python3 verify_course.py                  # Part 1 writing rules + structure
python3 run_all_labs.py                   # Part 1 lab ၆ ခု
python3 scripts/verify_part2.py --repo .  # Part 2 (depth, figures, register, byte-stable labs)
python3 scripts/make_figures.py           # SVG plate များ ပြန်ထုတ်
```

## စည်းမျဉ်း ဖိုင်များ

- `WRITING_RULES.md` — အရေးအသား စည်းမျဉ်း (formal register၊ ban list၊ ဖွဲ့စည်းပုံ)
- `MODULE_SPEC.md` — Part 1 module တစ်ခု၏ ဖိုင်စာရင်းနှင့် အနည်းဆုံး စံ
- `COURSE_TITLE.md` — ခေါင်းစဉ် single source of truth
- `COURSE_OUTLINE.md` — lesson mapping (Part 1 + Part 2)
- `PART2_SOURCE.md` — Part 2 မူရင်း repo နှင့် module mapping

## နည်းပညာ စစ်ဆေးမှု မှတ်ချက်

ဤ course ၏ သမိုင်းအချက်များနှင့် နည်းပညာဖော်ပြချက်များကို စစ်ဆေးထားသည်။ Code output အားလုံးသည် Node v26.10.0 တွင် တကယ် run ရလဒ် ဖြစ်သည်။ Part 2 သည် zod 4 ကို သင်ကြားပြီး MCP Full Course ၏ SDK 1.32.2 သည် zod 3 ကို သုံးသည် — သဘောတရားများ တူညီသော်လည်း version ကွာခြားချက်ကို module 19 တွင် ဖော်ပြထားသည်။ Library version နှင့် API များသည် ပြောင်းလဲနိုင်သဖြင့် run မီ မိမိ version ၏ official documentation ကို စစ်ပါ။

## ဆက်လက် လေ့လာရန် (MCP Roadmap)

**Part 1 JavaScript → Part 2 TypeScript → MCP Full Course: Build AI Apps with TypeScript** (`~/Documents/MCP-Engineering-course`)။ Module 20 (Migrating JS to TS) ပြီးလျှင် MCP course ၏ module 01_prerequisites မှ ဆက်လက် သင်ယူနိုင်သည်။