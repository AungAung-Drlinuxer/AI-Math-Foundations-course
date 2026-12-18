# AI Engineering Courses — Math, ML, JS/TS, MCP (မြန်မာဘာသာ)

AI Engineer ဖြစ်လိုသူများအတွက် မြန်မာဘာသာဖြင့် ရေးသားထားသော course လေးခုကို repo တစ်ခုတည်း၊
web app တစ်ခုတည်း၊ Kubernetes deployment တစ်ခုတည်းအဖြစ် ပေါင်းစည်းထားသည်။

## Course များနှင့် သင်ယူမည့် အစီအစဉ် (roadmap)

| အစီအစဉ် | Course | Modules | Exercises | Labs | Folder |
|---|---|---|---|---|---|
| 1 | Python Bootcamp — အခြေခံမှ Concurrency အထိ | 16 | 96 | 16 | [`courses/python`](courses/python/README.md) |
| 2 | AI Math Foundations — ကိန်းများမှ ဉာဏ်ရည်တုသို့ | 9 | 36 | 9 | [`courses/math`](courses/math/README.md) |
| 3 | ML Fundamentals: From Scratch to Production — ML အခြေခံ — သုညမှ Production အထိ | 21 | 84 | 21 | [`courses/ml`](courses/ml/README.md) |
| 4 | JavaScript + TypeScript Foundations: From Zero to MCP-Ready (Part 1 JS, Part 2 TS) | 21 | 114 | 21 | [`courses/js`](courses/js/README.md) |
| 5 | MCP Full Course: Build AI Apps with TypeScript — MCP အပြည့်အစုံ သင်တန်း | 9 | 36 | 9 | [`courses/mcp`](courses/mcp/README.md) |

စုစုပေါင်း — **module 76 ခု၊ exercise 366 ခု၊ lab 76 ခု**။
Course ခေါင်းစဉ်များ၏ single source of truth သည် `courses/<course>/COURSE_TITLE.md` ဖြစ်သည်။

## ဖိုင်တည်ဆောက်ပုံ

```
AI-Math-Foundations-course/
├── README.md                  # ဤဖိုင်
├── verify_all.py              # course လေးခုလုံး၏ verifier ကို အစဉ်လိုက် run
├── courses/
│   ├── math/                  # modules 00–08, images, scripts, verifier, GLOSSARY
│   ├── ml/                    # modules 01–21, images, scripts, verifier, GLOSSARY
│   ├── js/                    # modules 00–20 (Part 1 JS 00–05, Part 2 TS 06–20), shared/
│   └── mcp/                   # modules 00–08, shared/ (pinned SDK deps), verifier
├── web/                       # Next.js static export — course လေးခုလုံးအတွက် app တစ်ခု
│   ├── scripts/sync-content.mjs   # courses/* -> content/course.json + public/images/<course>/
│   └── src/app/[course]/[module]/…  # URL scheme: /<course>/<module>/<tab>/
└── deploy/                    # Helm chart (aimath-foundations) + deploy README
```

## Web app

```bash
cd web && npm install && npm run dev   # http://localhost:3100
```

- URL scheme — `/python/01_python_basics/`, `/math/01_space_and_matrices/`, `/ml/01_what_is_ml/explanation/`, `/js/06_why_typescript/lab/`, `/mcp/03_first_mcp_server/`
- Python Bootcamp, Math နှင့် ML lab များ — browser ထဲတွင် Pyodide (Python in WebAssembly) ဖြင့် တိုက်ရိုက် run
  (Python Bootcamp modules 05/15/16 lab များသည် subprocess/multiprocessing လိုအပ်သဖြင့် read-only listing)
- JS Part 1 lab — JS သဘောတရားများကို Python ဖြင့် simulate (Pyodide)
- JS Part 2 (TypeScript) နှင့် MCP lab — read-only viewer + code/ listing၊ terminal တွင် run (Node v26 native type stripping)
- Quiz — module တိုင်းတွင် interactive MCQ 6 မေး (Part 2 TS မှလွဲ၍)
- Glossary — `/glossary/` တွင် course ၅ ခုလုံး၏ term ၁,၃၃၇ ကို course/module filter ဖြင့် ရှာနိုင်
- **လေ့ကျင့်ခန်း Game Mode — `/practice/`** — အထပ် ၅၀ (course အလိုက် ၁၀ အထပ်၊ Beginner → Expert)။
  အထပ်တိုင်းတွင် ဝေါဟာရ ကတ် ၆ ကတ်၊ MCQ အထိ ၈ မေး၊ 💡 hint နှင့် lab (Pyodide)။ XP၊ ကြယ် ★★★၊
  badge၊ ရက်ဆက် လေ့ကျင့်မှု၊ CH/L dropdown နှင့် ◀▶ ဖြင့် အထပ်ကူးခြင်း — localStorage key `allcourses-practice-v1`
- **Formula** — `$…$` inline နှင့် `$$…$$` display ကို KaTeX ဖြင့် render (`web/src/lib/markdown.ts`)
- **Flowchart** — ` ```mermaid ` block ၁၈၆ ခုကို client တွင် render; တစ်ပုံ မအောင်လျှင် မူရင်း code ပြသည်
- **TLDR** — math module တိုင်းတွင် `TLDR.md` မှ ၃၀ စက္ကန့် အနှစ်ချုပ်၊ အဓိက formula၊ သင်္ကေတ ဖတ်ပုံ နှင့်
  မေးခွန်း ၃ ခု — module page တိုင်း၏ အထက်တွင် ဖွင့်/ပိတ် နိုင်သည့် အကွက် (`web/src/components/TldrBox.tsx`)
- **Interactive demo — `/interactive/`** — slider ဖြင့် စမ်းနိုင်သည့် demo ၉ ခု (vector/dot product၊ matrix
  transformation၊ derivative၊ gradient descent၊ Bayes update၊ softmax + temperature + entropy၊ PCA projection၊
  floating point error၊ Fourier)၊ အားလုံး browser ထဲတွင်၊ install မလို
- **သင်္ကေတ ဖတ်နည်း — `/symbols/`** — သင်္ကေတ ၁၇၂ ခုကို English ဖတ်ပုံ၊ မြန်မာ အသံထွက်၊ ဥပမာ formula
  ဖတ်ပုံနှင့်တကွ; 🔊 ဖြင့် browser အသံထွက် နားထောင်နိုင်၊ drill (ဖတ်ပုံရွေးခြင်း / အသံနားထောင်ပြီး ရွေးခြင်း) ပါ
- **Drill lab — `/math/<module>/lab/`** — math lab တစ်ခုစီတွင် သီးသန့် run နိုင်သည့် drill ၃ ခု (စုစုပေါင်း ၂၇ ခု၊
  exercise ၃–၅ ခုစီ)၊ တစ်ခုချင်း Run နှိပ်၍ browser ထဲတွင် ချက်ချင်း run
- **လေ့ကျင့်ခန်း Lab ၂၀ — `/labs/`** — lab တစ်ခုစီတွင် ပိုင်း ၃ ပိုင်း — **လေ့ကျင့်ခန်း ၃ ခု**၊ **အဖြေ ၃ ခု**
  (အဆင့်လိုက်၊ ကိန်းဂဏန်း အစစ်နှင့်) နှင့် **quiz ၃ မေး** (module ၏ quiz.md မှ၊ အဖြေ အလိုအလျောက် စစ်ဆေးသည်) —
  စုစုပေါင်း စစ်ဆေးချက် ၁၈၀။ module ၉ ခုအတွက် ၂ ခုစီ + mixed review ၂ ခု; တစ်ခုချင်း Run နိုင်
- Maths — Python Bootcamp, Math နှင့် ML lab များကို browser ထဲတွင် run
- Progress — localStorage key `allcourses-progress-v2` (ယခင် `amf-progress-v1` ကို auto-migrate)

## Verify

```bash
python3 verify_all.py
```

Course တစ်ခုချင်းစီ — `(cd courses/<course> && python3 verify_course.py)`။
JS Part 2 အတွက် ထပ်ဆောင်း — `(cd courses/js && python3 scripts/verify_part2.py)`။
Math interactivity layer (TLDR ၉၊ drill ၂၇၊ SYMBOLS.md ၁၇၂ row) — `python3 scripts/verify_interactive_layer.py`။
လေ့ကျင့်ခန်း lab ၂၀ (ပိုင်း ၃ ပိုင်း၊ စစ်ဆေးချက် ၉ ခုစီ) — `python3 scripts/verify_labs.py`။

## Deploy

Static export ကို nginx ဖြင့် serve သော image တစ်ခုတည်း — `harbor.drlinuxer.com/aimath/aimath-foundations`။
Helm chart `deploy/helm/aimath-foundations`၊ namespace/release `aimath`၊ host `aimath.drlinuxer.com`။
အသေးစိတ်ကို [`deploy/README.md`](deploy/README.md) တွင် ကြည့်ပါ။

## ရင်းမြစ်များ

- AI Math နှင့် ML — [`rohitg00/ai-engineering-from-scratch`](https://github.com/rohitg00/ai-engineering-from-scratch) (MIT) နှင့် [`aiengineeringfromscratch.com`](https://aiengineeringfromscratch.com)
- JavaScript — [`acedevhub.com/learn/javascript`](https://acedevhub.com/learn/javascript)
- TypeScript — မူရင်း TypeScript course (ကိုယ်ပိုင်၊ `bf90428` မှ ပေါင်းစည်း)
- MCP — [`modelcontextprotocol.io`](https://modelcontextprotocol.io) spec နှင့် SDK

မြန်မာဘာသာဖြင့် ပြန်လည်ရေးသားရာတွင် မူရင်း သင်္ချာသဘောတရား၊ formula၊ variable၊ code များကို
မပျက်စေဘဲ သဘာဝကျကျ နားလည်လွယ်အောင် ရေးသားထားသည်။ Technical term များကို English အတိုင်း ထားရှိသည်။