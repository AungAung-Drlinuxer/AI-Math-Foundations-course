# AI Math Foundations — Web App

ဤဖိုင်သည် course ၏ interactive web app ကို run နှင့် build လုပ်နည်းကို ဖော်ပြသည်။

- **Next.js 16 + TypeScript** — static export (`output: "export"`)
- **Markdown rendering** — `marked` (GFM tables၊ code highlight မပါ) + **Mermaid** client-side
- **Lab** — browser ထဲတွင် **Pyodide** (Python 3.14 in WebAssembly) ဖြင့် `lab.py` များကို run
- **Editor** — **CodeMirror 6** (`@codemirror/lang-python`, One Dark theme)
- **Quiz** — module တိုင်း၏ `quiz.md` ကို interactive အဖြစ် ပြသည် (ရွေးချယ်ဖြေ၊ မှန်/မှား ချက်ချင်းပြ၊ score)
- **Glossary** — `/glossary/` တွင် course တစ်ခုလုံး၏ term ၁၂၆ ခုကို ရှာဖွေနိုင်သည် (search + module filter)
- **တိုးတက်မှု** — `localStorage` (`amf-progress-v1`) တွင် သိမ်းသည်။ ဖတ်ပြီးကြောင်း မှတ်ခြင်းနှင့်
  lab ၏ `[OK] exercise_N` ထွက်ခြင်းတို့ကို အလိုအလျောက် ရေတွက်သည် (module တစ်ခုလျှင် စာမျက်နှာ ၆ + lab ၄ = ၁၀ ပိုင်း၊ စုစုပေါင်း ၉၀ ပိုင်း)။

## Run ခြင်း

```bash
cd web
npm install
npm run dev          # http://localhost:3100
```

`npm run dev` နှင့် `npm run build` တို့သည် `scripts/sync-content.mjs` ကို အရင် run ပြီး
`../modules/*/*.md`, `../modules/*/lab.py` နှင့် `../images/*` ကို ဖတ်၍ `content/course.json`,
`public/images/`, `public/pyodide/` ကို ဖန်တီးသည်။ `node_modules/pyodide` မှ runtime ဖိုင်များကို
`public/pyodide/` သို့ ကူးထည့်သဖြင့် CDN မလိုပါ။

## Production build နှင့် hosting

```bash
npm run build        # out/ ထဲတွင် static site ထွက်သည်
python3 -m http.server 3100 --directory out
```

`out/` ကို static hosting (GitHub Pages, Cloudflare Pages, Vercel, nginx) တွင် တိုက်ရိုက်တင်နိုင်သည်။
GitHub Pages ဖြင့် serve လုပ်လျှင် repository name ကို `basePath` အဖြစ် `next.config.ts` တွင်
ထည့်ရန် လိုသည် (ဥပမာ `basePath: "/AI-Math-Foundations-course"`)။

## ဖိုင်တည်ဆောက်ပုံ

```
web/
├── scripts/sync-content.mjs   # modules + images + pyodide → content/, public/
├── src/app/
│   ├── page.tsx               # home (hero + progress + module cards)
│   ├── about/page.tsx         # course README
│   ├── glossary/page.tsx      # searchable glossary (GLOSSARY.md)
│   └── [module]/
│       ├── layout.tsx         # module header + tabs
│       ├── page.tsx           # README
│       ├── [page]/page.tsx    # explanation | exercise | solution | vocabulary | quiz
│       └── lab/page.tsx       # interactive lab
├── src/components/            # Sidebar, MarkdownView, Mermaid, LabRunner, ReadToggle, HomeDashboard, QuizWidget, GlossaryView
├── src/lib/                   # content.ts, markdown.ts, progress.ts
└── public/fonts/              # Noto Sans Myanmar (Regular, Bold)
```

## Docker နှင့် Kubernetes

```bash
docker build -f web/Dockerfile -t harbor.drlinuxer.com/aimath/aimath-foundations:<tag> .
```

Helm chart သည် `deploy/helm/aimath-foundations` တွင်ရှိပြီး အသေးစိတ်ကို [`deploy/README.md`](../deploy/README.md) တွင် ကြည့်ပါ။
nginx သည် `.mjs` ကို `application/javascript`၊ `.wasm` ကို `application/wasm`၊ `.ttf` ကို `font/ttf`
အဖြစ် သတ်မှတ်ရန် `web/nginx.conf` ထဲတွင် `types` ကို တိတိကျကျ ထည့်ထားသည် — မဟုတ်လျှင်
Pyodide ၏ module import ကို browser က ငြင်းပယ်သည်။

## စမ်းသပ်စစ်ဆေးခဲ့သည့်အချက်

- `next build` — static page ၆၈ ခု အောင်မြင်စွာ ထွက်သည် (module ၉ × ၇ + home/about/glossary)
- Quiz — ရွေးချယ်စရာ နှိပ်လျှင် မှန်/မှား ချက်ချင်းပြပြီး ရှင်းလင်းချက် ဖော်သည်၊ score တွက်သည်
- Glossary — "softmax" ရှာလျှင် သက်ဆိုင်ရာ term များသာ စစ်ထုတ်ပြသည်
- browser ထဲတွင် module 00 lab ကို Run လုပ်ပြီး `[PASS] All 4/4 exercises passed successfully.` ရသည်
- editor တွင် code ပြင်ခြင်း၊ `Ctrl+Enter` run၊ "မူလ code ပြန်" reset လုပ်ခြင်း အားလုံး အလုပ်လုပ်သည်
- ဖတ်ပြီးကြောင်း မှတ်ခြင်းနှင့် lab အောင်မြင်ခြင်းတို့ကို home နှင့် sidebar တွင် ချက်ချင်း ပြန်ပြသည်
- မိုဘိုင်း ၃၉၀px တွင် horizontal overflow မရှိပါ
