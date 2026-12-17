# Module 08 — Building and Deploying MCP with Manus

MCP Full Course ၏ နောက်ဆုံး module ဖြစ်သည်။ ဤ module တွင် Bookfinder MCP server ကို အစမှ အဆုံးထိ တည်ဆောက်ပြီး Open Library public API နှင့် ချိတ်ကာ deploy လုပ်နည်း၊ Manus cloud agent ၏ custom plugin အဖြစ် ချိတ်နည်း၊ Cursor editor ၏ `mcp.json` ဖြင့် ချိတ်နည်းတို့ကို လေ့လာမည်။

## ရည်ရွယ်ချက်

- MCP SDK v1 ဖြင့် `search_books` tool တစ်ခုပါသော Bookfinder server ကို တည်ဆောက်တတ်ရန်။
- Open Library public API (API key မလို) ကို tool အဖြစ် wrap လုပ်တတ်ရန်။
- Streamable HTTP transport ဖြင့် remote deploy ၏ သဘောတရား (Dockerfile, HTTPS endpoint) ကို နားလည်ရန်။
- Manus custom plugin နှင့် Cursor `mcp.json` config များကို တိကျစွာ ရေးတတ်ရန်။
- Integration တစ်ခုလုံးကို in-process demo ဖြင့် စစ်တတ်ရန်။

## Prerequisite

- Module 03 (MCP server တည်ဆောက်ခြင်း)၊ Module 05 (custom client)၊ Module 07 (LangChain integration) ပြီးစီးထားရမည်။
- Node.js v26.10.0၊ TypeScript 5.9.3၊ `@modelcontextprotocol/sdk` 1.32.2 (shared workspace တွင် install ပြီးသား)။
- Open Library API သည် public ဖြစ်၍ account သို့မဟုတ် API key မလိုပါ။ Network မရသည့်အခါ local fixture fallback ပါဝင်သည်။

## အကြောင်းအရာ စာရင်း

1. 08.1 Introduction to Manus — Manus သည် cloud agent service ဖြစ်ပုံ။
2. 08.2 Building MCP Server with MCP SDK — `buildServer()` factory နှင့် `registerTool`။
3. 08.3 Creating Bookfinder MCP Server — `search_books` tool ၏ schema နှင့် handler။
4. 08.4 Integrating External Public API — Open Library `search.json` ကို fetch ဖြင့် ခေါ်ခြင်း။
5. 08.5 Deploying MCP Server — Dockerfile၊ HTTPS endpoint သဘောတရား။
6. 08.6 Connecting MCP as Custom Plugin — Manus တွင် remote MCP URL ထည့်သွင်းခြင်း။
7. 08.7 Connecting MCP to Cursor — `.cursor/mcp.json` config။
8. 08.8 Testing MCP Integration — in-process start → client run → close pattern။

## Exercise ၄ ခု၏ ရည်ရွယ်ချက်

- **Exercise 1** — query normalization နှင့် Open Library search URL တည်ဆောက်ခြင်း။
- **Exercise 2** — Open Library response (fixture JSON string) ကို parse လုပ်ခြင်း။
- **Exercise 3** — ရလဒ်များကို စာဖတ်သူဖတ်နိုင်သော format ဖြင့် ပြခြင်း။
- **Exercise 4** — deploy config (`mcp.json`) ကို schema check ဖြင့် စစ်ခြင်း။

## ဖိုင်စာရင်း

| ဖိုင် | တာဝန် |
|---|---|
| `README.md` | ဤဖိုင် — module မိတ်ဆက် |
| `explanation.md` | 8-part သင်ခန်းစာ |
| `exercise.md` | Exercise 1–4 |
| `solution.md` | အဖြေ ၄ ခု — code နှင့် တကယ် run ရလဒ် |
| `lab.py` | offline Python lab (stdlib only) |
| `vocabulary.md` | term ၁၂ ခု |
| `quiz.md` | MCQ ၆ ခု |
| `code/` | Bookfinder TypeScript project (HTTP + STDIO + demo + Dockerfile) |

## Lab ကို run ခြင်း

```bash
cd /home/aungaung/Documents/MCP-Engineering-course
python3 modules/08_deploy_with_manus/lab.py
```

ရလဒ် — `[OK] exercise_1` မှ `[OK] exercise_4` အထိ ၄ လိုင်း၊ နောက်ဆုံးတွင် `[PASS] All 4/4 exercises passed successfully.`။ Network မလိုပါ။

TypeScript demo (live Open Library API) —

```bash
cd modules/08_deploy_with_manus/code
npx tsc --noEmit
npx tsx src/demo.ts        # HTTP :3908 in-process demo
npx tsx src/stdio_demo.ts  # STDIO demo
```

ဤ course ၏ သမိုင်းအချက်များနှင့် နည်းပညာဖော်ပြချက်များကို စစ်ဆေးထားသည်။ သို့သော် library version နှင့် API များသည် ပြောင်းလဲနိုင်သဖြင့် run မီ မိမိ version ၏ official documentation ကို စစ်ပါ။
