# Course Writing Rules — JavaScript Foundations (မြန်မာဘာသာ)

ဤဖိုင်သည် ဤ course ၏ အရေးအသား စည်းမျဉ်း ဖြစ်သည်။ module တိုင်း မရေးမီ ဤဖိုင်ကို ဖတ်ရမည်။ ဤ course သည် MCP Full Course (AI Math Foundations စံ) ၏ ပုံစံအတိုင်း တည်ဆောက်ထားသည်။

## ၁. ဘာသာစကား နှင့် register

- စာသည် **မြန်မာဘာသာ** ဖြစ်သည်။ Code၊ command၊ file path၊ identifier၊ version၊ technical term (JavaScript, ECMAScript, runtime, scope, closure, hoisting, TDZ, promise, async, await, event loop, callback, prototype, module, fetch, debounce, throttle) အားလုံးကို English အတိုင်း ထားရမည်။
- Technical term များကို မြန်မာလို တိုက်ရိုက် ဘာသာပြန်၍ အဓိပ္ပာယ် မပျက်စေရ။ ပထမအကြိမ်တွင် အတိုချုပ် မြန်မာ ရှင်းလင်းချက် ထည့်ရမည်။
- **Formal written register** — `သည်` / `ပါသည်` / `ရမည်` / `ဖြစ်သည်`။ Genitive တွင် `၏` ကို သုံးရမည်။
- မသုံးရ — `ပါတယ်`၊ `ပါဘူး`၊ `ရမယ်`၊ `ဖြစ်တယ်`၊ `တဲ့`၊ `နဲ့`၊ `ဖို့`၊ `ရဲ့`၊ `နော်`၊ `ပေါ့`၊ `လို့`၊ `ဆိုတာ`၊ `ဒီ`၊ `ဘယ်လို`။ လိုအပ်သည့်နေရာတွင် `ဤ` / `ထို` / `ယင်း` ကို သုံးရမည်။ (`ပေါ့ပါးသော` ကဲ့သို့ စကားလုံးတွင် `ပေါ့` ပါနေလျှင်လည်း မသုံးရ — အခြားစကားလုံး ရွေးရမည်။)
- Emoji၊ အခြားဘာသာစကား အက္ခရာ (တရုတ်၊ ဂျပန်၊ ကိုရီးယား၊ ထိုင်း၊ Arabic၊ Devanagari)၊ ideographic/fullwidth punctuation ကို လုံးဝ မသုံးရ။ မြန်မာ ပုဒ်ကြောင်း `။` နှင့် `၊` ကိုသာ သုံးရမည်။
- မေးခွန်းတိုများနှင့် ပြောဟန် စကားလုံးများကို prose ထဲ မထည့်ရ (Quiz နှင့် Knowledge Check မှလွဲ၍)။

## ၂. Module တစ်ခု၏ တည်ဆောက်ပုံ

`README.md` → `explanation.md` → `exercise.md` → `solution.md` → `lab.py` → `vocabulary.md` → `quiz.md`။ ထို့ပြင် module 01–05 တိုင်းတွင် `code/` folder ပါရမည် (module 00 တွင် မလိုပါ)။

`explanation.md` ၏ အစဉ် —

1. **`## ဇာတ်လမ်းအစ`** — ပြဿနာကို ဇာတ်ကြောင်းဖြင့် ဖွင့်ရမည်။ ဖတ်စဉ်အစဉ် (reading order) စာရင်း ထည့်ရမည်။
2. **`## သမိုင်းနောက်ခံ`** — ခိုင်မာသည့် သမိုင်းအချက်များ (အမည်၊ နှစ်၊ အဖွဲ့အစည်း)။ JavaScript အတွက် — Brendan Eich က ၁၉၉၅ ခုနှစ်တွင် Netscape ၌ ရက် ၁၀ အတွင်း ရေးသားခဲ့သည်၊ ECMA-262 စံ (၁၉၉၇)၊ ECMAScript 2015 (ES6) သည် let/const/class/Promise/module ကို မိတ်ဆက်ခဲ့သည်၊ Node.js ကို Ryan Dahl က ၂၀၀၉ ခုနှစ်တွင် ထုတ်ဝေခဲ့သည်။ မသေချာသည့်အချက်ကို Technical review notes တွင် မှတ်ရမည်။
3. **`## အခြေခံသဘောတရား`** — အောက်ပါ wrapper ၄ ခု အစဉ်လိုက် ပါရမည် —
   - `### Intuitive Explanation — <ခေါင်းစဉ်>` (နေ့စဉ်ဘဝ ဥပမာ)
   - `### Visual Explanation — <ခေါင်းစဉ်>` (Mermaid/plate ကို လမ်းညွှန်ရှင်းပြ)
   - `### Conceptual Foundation — <ခေါင်းစဉ်>` (အဓိပ္ပာယ်၊ runtime model၊ memory/execution သဘောတရား)
   - `### Step-by-Step Examples — <ခေါင်းစဉ်>` (အဆင့်ဆင့် ဥပမာ ၄–၅ ခု၊ output တိုင်း တကယ် run ရလဒ်)
4. **နည်းလမ်း နှိုင်းယှဉ်ချက် (table)** — `|---` ပါသော table အနည်းဆုံး တစ်ခု (ဥပမာ var vs let vs const, == vs ===, callback vs promise vs async/await)။
5. **`## AI နှင့် ဆက်စပ်မှု (AI Connection)`** — ဤအကြောင်းအရာသည် MCP/TypeScript/agent tool calling တွင် မည်သို့ သုံးသည်ကို ချိတ်ဆက်ရှင်းပြ (ဥပမာ closure → debounce → MCP client rate limit, promise → tool call await, JSON → MCP message)။
6. **`## လက်တွေ့ဥပမာ`** — run နိုင်သည့် JavaScript snippet နှင့် ၎င်း၏ တကယ် run ရလဒ်။ Snippet တိုင်းကို ကိုယ်တိုင် run ၍ ရလဒ်ကို ကူးထည့်ရမည်။
7. **`## သတိထားရမည့်အချက်များ`** — လက်တွေ့ အမှားများ (var loop bug, coercion trap, unhandled rejection, mutation, blocking the event loop)။
8. **`## မိမိကိုယ်ကို စစ်ဆေးခြင်း — Knowledge Check`** — မေးခွန်း ၄ ခု နှင့် အတိုချုပ် အဖြေ ၄ ခု။
9. **`## Technical review notes`** — စစ်ဆေးခဲ့သည့် အချက်၊ run စစ်ခဲ့သည့် version (Node v26.10.0)၊ မသေချာသေးသည့်နေရာ။

- အခန်းတိုင်း အရှည် — အနည်းဆုံး **၅၀၀၀ လုံး (characters)**။
- အဓိကအပိုင်း ခေါင်းစဉ်များကို ထိန်းရမည်၊ subsection များကို အကြောင်းအရာအလိုက် ကွဲပြားစွာ ရေးရမည်။

## ၃. Figure နှင့် ပုံများ

- Module တိုင်းတွင် **Mermaid** figure ၂ ခုမှ ၃ ခု (`flowchart TD/LR` သို့မဟုတ် `sequenceDiagram`)။
- Figure တိုင်း၏ အပေါ်တွင် `**Figure N — <ခေါင်းစဉ်>**` caption၊ ပြီးလျှင် `**ပုံရှင်းလင်းချက် (Figure N):**` ဖြင့်စသော ရှင်းလင်းချက် (၃–၅ လိုင်း)။ နံပါတ် ၁ မှ အစဉ်လိုက်။
- Module တိုင်းတွင် course ကိုယ်တိုင် ရေးထားသည့် SVG plate (`../../images/chXX_*.svg` — module folder မှ relative path) တစ်ပုံ။ Caption ကို `*Figure — <caption>*` အဖြစ် ပုံအောက်တွင် ရေးရမည်။
- ပုံအားလုံး၏ ရင်းမြစ်ကို `images/CREDITS.md` တွင် စုစည်းရမည် (ဤ course တွင် plate အားလုံး ကိုယ်တိုင်ရေး ဖြစ်၍ third-party ပုံ မလိုပါ)။

## ၄. File တစ်ခုစီ၏ တာဝန်

- `README.md` — ရည်ရွယ်ချက်၊ prerequisite၊ အကြောင်းအရာ စာရင်း၊ exercise ၄ ခု၏ တစ်လိုင်း ရည်ရွယ်ချက်၊ ဖိုင်စာရင်း၊ lab run နည်း။ ဤစာသား ပါရမည် — "ဤ course ၏ သမိုင်းအချက်များနှင့် နည်းပညာဖော်ပြချက်များကို စစ်ဆေးထားသည်။ သို့သော် library version နှင့် API များသည် ပြောင်းလဲနိုင်သဖြင့် run မီ မိမိ version ၏ official documentation ကို စစ်ပါ။" ထို့ပြင် `## Lab ကို run ခြင်း` heading နှင့် `python3 modules/<folder>/lab.py` command ပါရမည်။ README ၏ ပထမ heading သည် `# Module NN — <ခေါင်းစဉ်>` ပုံစံ ဖြစ်ရမည်။
- `explanation.md` — အထက်ပါ စည်းမျဉ်းအားလုံး။
- `exercise.md` — `## Exercise N — <ခေါင်းစဉ်>` ၄ ခု။ တစ်ခုစီတွင် လိုအပ်ချက်၊ အဆင့်များ၊ `အောင်မြင်မှုကို စစ်သည့် နည်းလမ်း`။
- `solution.md` — exercise ၄ ခုစီ၏ အဖြေ။ Code block (` ```javascript ` သို့မဟုတ် ` ```bash `) အနည်းဆုံး ၄ ခု။ Code ကို တကယ် run ၍ ရလဒ် ကူးထည့်ရမည်။
- `lab.py` — exercise ၄ ခုကို `def exercise_1()` … `def exercise_4()` ဖြင့် implement၊ `assert` ဖြင့်စစ်။ **Standard library သာ၊ network မလို၊ deterministic**။ JavaScript သဘောတရားကို Python ဖြင့် simulate လုပ်ခြင်း (ဥပမာ coercion table ကိုယ်တိုင်တွက်ခြင်း၊ event loop queue ကို list ဖြင့် simulate လုပ်ခြင်း၊ closure ကို Python closure ဖြင့် ပြခြင်း၊ prototype chain lookup ကို dict ဖြင့် simulate လုပ်ခြင်း) ဖြင့် သဘောတရား မှန်ကန်ကြောင်း စစ်ရမည်။
- `code/` — module ၏ တကယ့် JavaScript project (package.json `"type": "module"`, src/*.js)။ **Dependency မလို** — Node built-in သာ (`node:assert`, `node:test`, fetch, structuredClone, setTimeout)။ `node src/<file>.js` ဖြင့် run နိုင်ရမည်။ Code တိုင်းကို ကိုယ်တိုင် run ၍ စစ်ပြီးမှ solution ထဲ ရလဒ်ကူးရမည်။
- `vocabulary.md` — term အနည်းဆုံး ၁၀ ခု၊ ကော်လံ ၃ ခု (`| **Term** | မြန်မာ ရှင်းလင်းချက် | တွေ့ရသည့်နေရာ |`)။
- `quiz.md` — မေးခွန်း အနည်းဆုံး ၅ ခု (၆ ခု ရေးပါ)။ `**မေးခွန်း N။**` ဖြင့်စ၊ `- A.` … `- D.`၊ အဖြေ `**အဖြေ — X။**` + ရှင်းလင်းချက်။

## ၅. Technical accuracy

- Runtime — **Node v26.10.0** (asdf shim)။ Browser API (DOM) ကို မသုံးရ — console/Node တွင် run နိုင်သည့် code သာ။ `fetch` နှင့် `structuredClone` သည် Node တွင် built-in ဖြစ်သည်။
- ES module — code/ ၏ package.json တွင် `"type": "module"` ရှိရမည်။ import သည် relative path + `.js` extension ဖြင့် (`import { x } from "./lib.js"`)။
- Code output တိုင်းသည် တကယ် run ရလဒ် ဖြစ်ရမည်။ ခန့်မှန်း output မရေးရ။ Async output ၏ အစဉ်သည် တကယ် run ရလဒ်အတိုင်း ဖြစ်ရမည်။
- Network လိုသည့် demo (module 05 fetch) သည် `https://openlibrary.org/search.json` (key မလို) ကို သုံးနိုင်သည်။ Network မရလျှင် local stand-in ဖြင့် run စစ်ပြီး Technical review notes တွင် မှတ်ရမည်။ lab.py သည် network လုံးဝ မသုံးရ။
- API key/secret ကို code ထဲ hard-code မလုပ်ရ။ Credential စစ်စစ် output ထဲ မထည့်ရ။
- `console.log` output ကို solution တွင် ကူးထည့်ရာ၌ တကယ် run ရလဒ်နှင့် စာလုံးတိုင်း တူရမည်။

## ၆. Lab စည်းမျဉ်း

- Standard library သာ — third-party import မရ။ Network မလိုရ။
- Deterministic — unseeded `random` မသုံးရ။ `random.random()` / `random.choice(` module level တွင် မသုံးရ။
- `python3 modules/<folder>/lab.py` → exit 0။ Exercise တိုင်း `[OK] exercise_N — <အတိုချုပ်>` print။ နောက်ဆုံးလိုင်း `[PASS] All 4/4 exercises passed successfully.`
- Exercise တိုင်း၏ ရလဒ်ကို လူဖတ်နိုင်သော လိုင်းများဖြင့် ပြရမည်။

## ၇. သင်ခန်းစာ အစဉ် (Pedagogy order)

Introduction → Intuitive → Visual → Conceptual Foundation → Step-by-Step → AI Connection → Implementation → Knowledge Check။ အင်္ဂလိပ်စာကြောင်း တိုက်ရိုက်ဘာသာပြန်ဟန် မဖြစ်စေရ — အဓိပ္ပာယ်ကို မြန်မာလို သဘာဝကျစွာ ပြန်ရေးရမည်။

## ၈. ဝေါဟာရ စံ (Terminology)

| မသုံးရ / ရှောင်ရမည့် စကားလုံး | သုံးရမည့် စကားလုံး |
|---|---|
| javaScript, Javascript, JS ကို ရောသုံးခြင်း | **JavaScript** — စာလုံးပေါင်း တစ် course လုံး တူညီရမည် (အတိုကောက် JS ကို ရှင်းပြီးနောက် သုံးနိုင်သည်) |
| ကိန်းဂဏန်းများ | ကိန်းများ |
| ဆာဗာ / ဆာဗှာ | Server |
| function ကို "လုပ်ဆောင်ချက်" ဟုသာ ပြန်ခြင်း | Function (လုပ်ဆောင်ချက်) — ပထမအကြိမ်ရှင်းပြီးနောက် Function ဟုသာ သုံးရမည် |
| promise ကို မြန်မာလို အသံထွက်ပြန်ခြင်း | Promise — English အတိုင်း |

## ၉. Vocabulary၊ Quiz နှင့် Glossary

- `vocabulary.md` — အထက်ပါ format၊ term ≥ ၁၀၊ ရှင်းလင်းချက် သဘာဝကျသော မြန်မာဟန်၊ နည်းပညာသဘောတရား မပျောက်ရ။
- `quiz.md` — မေးခွန်း ≥ ၅၊ format တိကျရမည် (web app တွင် interactive parse လုပ်မည်)။
- `GLOSSARY.md` (root) — module အားလုံး၏ term များ စုစည်း။ Web app `/glossary/` က ဤဖိုင်မှ ထုတ်ယူသည်။