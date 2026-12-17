# Module 06 — n8n MCP Integration

ဤ module သည် MCP Full Course ၏ ဆဋ္ဌမ module ဖြစ်သည်။ n8n workflow များကို MCP tool အဖြစ် ထုတ်ပေးပြီး
ChatGPT ကဲ့သို့ host များနှင့် ချိတ်ဆက်နည်းကို လေ့လာမည်။ Bookfinder project ၏ data table အပိုင်း ဖြစ်သည်။

## ရည်ရွယ်ချက်

- n8n ၏ webhook workflow သဘောတရားကို နားလည်ခြင်း (06.1 Introduction to n8n MCP Integration)
- Data table တည်ဆောက်ခြင်းနှင့် row insert/retrieve workflow ရေးခြင်း (06.2–06.4)
- Workflow များကို MCP server ၏ tool အဖြစ် register လုပ်ခြင်း (06.5 Creating Custom MCP Server)
- ChatGPT connector ဖြင့် ချိတ်ဆက်ခြင်းနှင့် integration စစ်ခြင်း (06.6–06.7)

n8n cloud account မရှိသဖြင့် ဤ module ၏ run စစ်မှုအားလုံးကို **local stand-in** ဖြင့် ပြုလုပ်သည် —
n8n webhook workflow ကို local Express server (port 3906) ဖြင့် simulate လုပ်ပြီး MCP server က
ထို webhook များကို `insert_book` / `retrieve_books` tool အဖြစ် register လုပ်သည်။ n8n UI အဆင့်များကို
explanation တွင် တိကျစွာ ရေးထားပြီး မစစ်နိုင်ကြောင်း Technical review notes တွင် မှတ်ထားသည်။

## Prerequisites

- Module 03 (MCP server တည်ဆောက်ခြင်း) နှင့် Module 05 (custom client) ပြီးဆုံးထားရမည်
- Node.js v26.10.0၊ TypeScript အခြေခံ၊ Express အခြေခံ (Module 01)
- Python 3.10+ (lab အတွက် — standard library သာ)

## အကြောင်းအရာ စာရင်း

1. n8n workflow သဘောတရား — trigger node၊ data table node၊ webhook URL
2. Data table schema — title, author, year column များ
3. Insert workflow (POST) နှင့် retrieve workflow (GET)
4. Workflow → MCP tool mapping — webhook URL ကို tool handler အဖြစ် ခြုံခြင်း
5. Streamable HTTP MCP server — session တစ်ခုလျှင် server instance တစ်ခု
6. ChatGPT connector အဆင့်များ (UI — မစစ်နိုင်)
7. Integration test — insert → retrieve → filter → invalid payload

## Exercise ၄ ခု၏ ရည်ရွယ်ချက်

1. **Exercise 1** — workflow definition ကို MCP tool descriptor အဖြစ် ပြောင်းသည့် mapping logic စစ်ခြင်း
2. **Exercise 2** — webhook payload validation — မှန်/မှား payload ခွဲခြားခြင်း
3. **Exercise 3** — in-memory data table ၏ insert/list/filter/count CRUD စစ်ခြင်း
4. **Exercise 4** — MCP `tools/call` မှ webhook မှ data table row အထိ end-to-end pipeline စစ်ခြင်း

## ဖိုင်စာရင်း

- `README.md` — ဤဖိုင်
- `explanation.md` — 8-part သင်ခန်းစာ
- `exercise.md` — Exercise 1–4
- `solution.md` — အဖြေ ၄ ခု (တကယ် run ရလဒ်များ)
- `lab.py` — offline Python lab (standard library သာ)
- `vocabulary.md` — term ၁၂ ခု
- `quiz.md` — MCQ ၆ ခု
- `code/` — TypeScript project (`src/dataTable.ts`, `src/mapping.ts`, `src/server.ts`, `src/main.ts`)

## Lab ကို run ခြင်း

```bash
cd /home/aungaung/Documents/MCP-Engineering-course
python3 modules/06_n8n_integration/lab.py
```

`[OK] exercise_N` ၄ ကြောင်းနှင့် `[PASS] All 4/4 exercises passed successfully.` ထွက်ရမည်။

TypeScript demo —

```bash
cd modules/06_n8n_integration/code
npx tsc --noEmit
npx tsx src/main.ts
```

Demo သည် port 3906 ပေါ်တွင် webhook stand-in နှင့် MCP server ကို in-process start လုပ်ပြီး
insert/retrieve runကာ ပြန်ပိတ်သည်။ နောက်ဆုံးလိုင်း `N8N-MCP-DEMO-OK` ဖြစ်ရမည်။

ဤ course ၏ သမိုင်းအချက်များနှင့် နည်းပညာဖော်ပြချက်များကို စစ်ဆေးထားသည်။ သို့သော် library version နှင့် API များသည် ပြောင်းလဲနိုင်သဖြင့် run မီ မိမိ version ၏ official documentation ကို စစ်ပါ။
