# Course Writing Rules — MCP Full Course (မြန်မာဘာသာ)

ဤဖိုင်သည် ဤ course ၏ အရေးအသား စည်းမျဉ်း ဖြစ်သည်။ module တိုင်း မရေးမီ ဤဖိုင်ကို ဖတ်ရမည်။ ဤ course သည် AI Math Foundations course ၏ စံအတိုင်း တည်ဆောက်ထားသည်။

## ၁. ဘာသာစကား နှင့် register

- စာသည် **မြန်မာဘာသာ** ဖြစ်သည်။ Code၊ command၊ file path၊ identifier၊ version၊ technical term (MCP, tool, resource, prompt, transport, session, JWT, scope, agent) အားလုံးကို English အတိုင်း ထားရမည်။
- Technical term များကို မြန်မာလို တိုက်ရိုက် ဘာသာပြန်၍ အဓိပ္ပာယ် မပျက်စေရ။ ပထမအကြိမ်တွင် အတိုချုပ် မြန်မာ ရှင်းလင်းချက် ထည့်ရမည်။
- **Formal written register** — `သည်` / `ပါသည်` / `ရမည်` / `ဖြစ်သည်`။ Genitive တွင် `၏` ကို သုံးရမည်။
- မသုံးရ — `ပါတယ်`၊ `ပါဘူး`၊ `ရမယ်`၊ `ဖြစ်တယ်`၊ `တဲ့`၊ `နဲ့`၊ `ဖို့`၊ `ရဲ့`၊ `နော်`၊ `ပေါ့`၊ `လို့`၊ `ဆိုတာ`၊ `ဒီ`။ လိုအပ်သည့်နေရာတွင် `ဤ` / `ထို` / `ယင်း` ကို သုံးရမည်။
- Emoji၊ အခြားဘာသာစကား အက္ခရာ (တရုတ်၊ ဂျပန်၊ ကိုရီးယား၊ ထိုင်း၊ Arabic၊ Devanagari)၊ ideographic/fullwidth punctuation ကို လုံးဝ မသုံးရ။ မြန်မာ ပုဒ်ကြောင်း `။` နှင့် `၊` ကိုသာ သုံးရမည်။
- မေးခွန်းတိုများနှင့် ပြောဟန် စကားလုံးများကို prose ထဲ မထည့်ရ (Quiz နှင့် Knowledge Check မှလွဲ၍)။

## ၂. Module တစ်ခု၏ တည်ဆောက်ပုံ

`README.md` → `explanation.md` → `exercise.md` → `solution.md` → `lab.py` → `vocabulary.md` → `quiz.md`။ ထို့ပြင် module 01–08 တိုင်းတွင် `code/` folder ပါရမည် (module 00 တွင် မလိုပါ)။

`explanation.md` ၏ အစဉ် —

1. **`## ဇာတ်လမ်းအစ`** — ပြဿနာကို ဇာတ်ကြောင်းဖြင့် ဖွင့်ရမည်။ ဖတ်စဉ်အစဉ် (reading order) စာရင်း ထည့်ရမည်။
2. **`## သမိုင်းနောက်ခံ`** — ခိုင်မာသည့် သမိုင်းအချက်များ (အမည်၊ နှစ်၊ အဖွဲ့အစည်း)။ MCP အတွက် — Anthropic က ၂၀၂၄ ခုနှစ် နိုဝင်ဘာတွင် open-source အဖြစ် ထုတ်ဝေခဲ့သည်၊ ၂၀၂၅ ခုနှစ်တွင် OpenAI၊ Google DeepMind၊ Microsoft တို့ လက်ခံကျင့်သုံးလာသည်၊ spec version များ (2024-11-05, 2025-03-26, 2025-06-18)။ မသေချာသည့်အချက်ကို Technical review notes တွင် မှတ်ရမည်။
3. **`## အခြေခံသဘောတရား`** — အောက်ပါ wrapper ၄ ခု အစဉ်လိုက် ပါရမည် —
   - `### Intuitive Explanation — <ခေါင်းစဉ်>` (နေ့စဉ်ဘဝ ဥပမာ)
   - `### Visual Explanation — <ခေါင်းစဉ်>` (Mermaid/plate ကို လမ်းညွှန်ရှင်းပြ)
   - `### Conceptual Foundation — <ခေါင်းစဉ်>` (အဓိပ္ပာယ်၊ structure၊ protocol message များ၊ JSON ဥပမာ)
   - `### Step-by-Step Examples — <ခေါင်းစဉ်>` (အဆင့်ဆင့် ဥပမာ ၄–၅ ခု၊ output တိုင်း တကယ် run ရလဒ်)
4. **နည်းလမ်း နှိုင်းယှဉ်ချက် (table)** — `|---` ပါသော table အနည်းဆုံး တစ်ခု (ဥပမာ STDIO vs Streamable HTTP, function calling vs MCP)။
5. **`## AI နှင့် ဆက်စပ်မှု (AI Connection)`** — LLM agent၊ tool calling၊ Cursor/Claude Desktop ကဲ့သို့ host များနှင့် ချိတ်ဆက်ရှင်းပြ။
6. **`## လက်တွေ့ဥပမာ`** — run နိုင်သည့် TypeScript snippet နှင့် ၎င်း၏ တကယ် run ရလဒ်။ Snippet တိုင်းကို ကိုယ်တိုင် run ၍ ရလဒ်ကို ကူးထည့်ရမည်။
7. **`## သတိထားရမည့်အချက်များ`** — လက်တွေ့ အမှားများ (session reuse, transport per request, token scope, stdout pollution in STDIO)။
8. **`## မိမိကိုယ်ကို စစ်ဆေးခြင်း — Knowledge Check`** — မေးခွန်း ၄ ခု နှင့် အတိုချုပ် အဖြေ ၄ ခု။
9. **`## Technical review notes`** — စစ်ဆေးခဲ့သည့် အချက်၊ run စစ်ခဲ့သည့် version၊ မသေချာသေးသည့်နေရာ။

- အခန်းတိုင်း အရှည် — အနည်းဆုံး **၅၀၀၀ လုံး (characters)**။
- အဓိကအပိုင်း ခေါင်းစဉ်များကို ထိန်းရမည်၊ subsection များကို အကြောင်းအရာအလိုက် ကွဲပြားစွာ ရေးရမည်။

## ၃. Figure နှင့် ပုံများ

- Module တိုင်းတွင် **Mermaid** figure ၂ ခုမှ ၃ ခု (`flowchart TD/LR` သို့မဟုတ် `sequenceDiagram`)။
- Figure တိုင်း၏ အပေါ်တွင် `**Figure N — <ခေါင်းစဉ်>**` caption၊ ပြီးလျှင် `**ပုံရှင်းလင်းချက် (Figure N):**` ဖြင့်စသော ရှင်းလင်းချက် (၃–၅ လိုင်း)။ နံပါတ် ၁ မှ အစဉ်လိုက်။
- Module တိုင်းတွင် course ကိုယ်တိုင် ရေးထားသည့် SVG plate (`../../images/chXX_*.svg` — module folder မှ relative path) တစ်ပုံ။ Caption ကို `*Figure — <caption>*` အဖြစ် ပုံအောက်တွင် ရေးရမည်။
- ပုံအားလုံး၏ ရင်းမြစ်ကို `images/CREDITS.md` တွင် စုစည်းရမည် (ဤ course တွင် plate အားလုံး ကိုယ်တိုင်ရေး ဖြစ်၍ third-party ပုံ မလိုပါ)။

## ၄. File တစ်ခုစီ၏ တာဝန်

- `README.md` — ရည်ရွယ်ချက်၊ prerequisite၊ အကြောင်းအရာ စာရင်း၊ exercise ၄ ခု၏ တစ်လိုင်း ရည်ရွယ်ချက်၊ ဖိုင်စာရင်း၊ lab run နည်း။ ဤစာသား ပါရမည် — "ဤ course ၏ သမိုင်းအချက်များနှင့် နည်းပညာဖော်ပြချက်များကို စစ်ဆေးထားသည်။ သို့သော် library version နှင့် API များသည် ပြောင်းလဲနိုင်သဖြင့် run မီ မိမိ version ၏ official documentation ကို စစ်ပါ။"
- `explanation.md` — အထက်ပါ စည်းမျဉ်းအားလုံး။
- `exercise.md` — `## Exercise N — <ခေါင်းစဉ်>` ၄ ခု။ တစ်ခုစီတွင် လိုအပ်ချက်၊ အဆင့်များ၊ `အောင်မြင်မှုကို စစ်သည့် နည်းလမ်း`။
- `solution.md` — exercise ၄ ခုစီ၏ အဖြေ။ Code block အနည်းဆုံး ၄ ခု။ Code ကို တကယ် run ၍ ရလဒ် ကူးထည့်ရမည်။
- `lab.py` — exercise ၄ ခုကို `def exercise_1()` … `def exercise_4()` ဖြင့် implement၊ `assert` ဖြင့်စစ်။ **Standard library သာ၊ network မလို၊ deterministic**။ Protocol ကိုယ်တိုင် simulate လုပ်ခြင်း (JSON-RPC message တည်ဆောက်ခြင်း၊ JWT ကိုယ်တိုင် sign/verify ခြင်း hmac/hashlib ဖြင့်၊ schema validation ကိုယ်တိုင်ရေးခြင်း) ဖြင့် သင်္ချာ/protocol သဘောတရားကို စစ်ရမည်။
- `code/` — module ၏ တကယ့် TypeScript project (package.json, tsconfig.json, src/)။ `shared/node_modules` ကို အသုံးပြုရန် symlink သို့မဟုတ် relative import ခွင့်ပြုသည်။ Code တိုင်းကို `npx tsc --noEmit` + တကယ် run ဖြင့် စစ်ပြီးမှ solution ထဲ ရလဒ်ကူးရမည်။
- `vocabulary.md` — term အနည်းဆုံး ၁၀ ခု၊ ကော်လံ ၃ ခု (`| **Term** | မြန်မာ ရှင်းလင်းချက် | တွေ့ရသည့်နေရာ |`)။
- `quiz.md` — မေးခွန်း အနည်းဆုံး ၅ ခု။ `**မေးခွန်း N။**` ဖြင့်စ၊ `- A.` … `- D.`၊ အဖြေ `**အဖြေ — X။**` + ရှင်းလင်းချက်။

## ၅. Technical accuracy

- Version pin များ (2026-12 အတည်ပြုပြီး) — `@modelcontextprotocol/sdk` **1.32.2**, `langchain-mcp-adapters` **0.6.0**, `@langchain/core` **1.5.6**, `@langchain/langgraph` **1.8.1**, `langchain` **1.6.12**, `@langchain/openai` **1.9.0**, `express` **5.3.0**, `zod` **3.25.76**, `jsonwebtoken` **9.0.3**, `tsx` **4.23.16**, `typescript` **5.9.3**, Node **v26.10.0**။
- SDK v1 ၏ import path များ — `@modelcontextprotocol/sdk/server/mcp.js` (McpServer), `.../server/stdio.js` (StdioServerTransport), `.../server/streamableHttp.js` (StreamableHTTPServerTransport), `.../client/index.js` (Client), `.../client/stdio.js`, `.../client/streamableHttp.js`။ `.js` suffix မမေ့ရ။
- Adapter import — `import { MultiServerMCPClient, loadMcpTools } from "langchain-mcp-adapters"`။ Server config တွင် `transport: "stdio"` + `command`/`args` သို့မဟုတ် `url` (+ optional `headers`)။
- **Session တစ်ခုလျှင် McpServer instance တစ်ခု** — server instance တစ်ခုကို transport နှစ်ခုနှင့် connect လုပ်၍ မရ (`Already connected to a transport` error)။
- STDIO server တွင် `console.log` မသုံးရ — stdout သည် protocol channel ဖြစ်သည်။ Log ကို `console.error` (stderr) ဖြင့်သာ။
- API key/secret ကို code ထဲ hard-code မလုပ်ရ — env var (`process.env`) သုံးပြီး ဥပမာတန်ဖိုးကိုသာ ပြရမည်။ Credential စစ်စစ် output ထဲ မထည့်ရ။
- n8n (module 06) နှင့် Manus (module 08) သည် cloud service များ ဖြစ်၍ account လိုသည်။ Account မရှိဘဲ စစ်မရသည့်အပိုင်းကို local stand-in (ဥပမာ n8n webhook ကို local Express ဖြင့် simulate) ဖြင့် run စစ်ပြီး Technical review notes တွင် မှတ်ရမည်။ UI အဆင့်များကို တိကျစွာ ရေးသားပြီး မစစ်နိုင်ကြောင်း ဖော်ပြရမည်။
- Code output တိုင်းသည် တကယ် run ရလဒ် ဖြစ်ရမည်။ ခန့်မှန်း output မရေးရ။

## ၆. Lab စည်းမျဉ်း

- Standard library သာ — third-party import မရ။ Network မလိုရ။
- Deterministic — unseeded `random` မသုံးရ။
- `python3 modules/<folder>/lab.py` → exit 0။ Exercise တိုင်း `[OK] exercise_N — <အတိုချုပ်>` print။ နောက်ဆုံးလိုင်း `[PASS] All 4/4 exercises passed successfully.`
- Exercise တိုင်း၏ ရလဒ်ကို လူဖတ်နိုင်သော လိုင်းများဖြင့် ပြရမည်။

## ၇. သင်ခန်းစာ အစဉ် (Pedagogy order)

Introduction → Intuitive → Visual → Conceptual Foundation → Step-by-Step → AI Connection → Implementation → Knowledge Check။ အင်္ဂလိပ်စာကြောင်း တိုက်ရိုက်ဘာသာပြန်ဟန် မဖြစ်စေရ — အဓိပ္ပာယ်ကို မြန်မာလို သဘာဝကျစွာ ပြန်ရေးရမည်။

## ၈. ဝေါဟာရ စံ (Terminology)

| မသုံးရ / ရှောင်ရမည့် စကားလုံး | သုံးရမည့် စကားလုံး |
|---|---|
| mcb, MCP ကို အခြားစာလုံးပေါင်းဖြင့်ရေးခြင်း | **MCP** (Model Context Protocol) — စာလုံးပေါင်း တစ် course လုံး တူညီရမည် |
| ကိန်းဂဏန်းများ | ကိန်းများ |
| ဉာဏ်ရည် (AI အဓိပ္ပာယ်ဖြင့်) | ဉာဏ်ရည်တု (Artificial Intelligence) |
| ကိရိယာ (tool အဓိပ္ပာယ်ဖြင့်) | Tool (လုပ်ဆောင်ချက်) — ပထမအကြိမ်ရှင်းပြီးနောက် Tool ဟုသာ သုံးရမည် |
| ဆာဗာ / ဆာဗှာ | Server |
| သယ်ယူပို့ဆောင်ရေး (transport အဓိပ္ပာယ်ဖြင့်) | Transport (ဆက်သွယ်လမ်းကြောင်း) |
| ခွင့်ပြုချက် (authorization) | Authorization (လုပ်ပိုင်ခွင့် စစ်ဆေးခြင်း) — Authentication (မည်သူဟု စစ်ဆေးခြင်း) နှင့် ခွဲခြားရမည် |

## ၉. Vocabulary၊ Quiz နှင့် Glossary

- `vocabulary.md` — အထက်ပါ format၊ term ≥ ၁၀၊ ရှင်းလင်းချက် သဘာဝကျသော မြန်မာဟန်၊ နည်းပညာသဘောတရား မပျောက်ရ။
- `quiz.md` — မေးခွန်း ≥ ၅၊ format တိကျရမည် (web app တွင် interactive parse လုပ်မည်)။
- `GLOSSARY.md` (root) — module အားလုံး၏ term များ စုစည်း။ Web app `/glossary/` က ဤဖိုင်မှ ထုတ်ယူသည်။