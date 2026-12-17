# Module 07 — LangChain MCP Integration

ဤ module သည် MCP Full Course ၏ သတ္တမ module ဖြစ်သည်။ `langchain-mcp-adapters` ဖြင့်
MCP server ၏ tool များကို LangChain tool အဖြစ် ပြောင်းပြီး tool-enabled AI agent
တည်ဆောက်နည်းကို လေ့လာမည်။ Bookfinder project ၏ agent အပိုင်း ဖြစ်သည်။

## ရည်ရွယ်ချက်

- langchain-mcp-adapters ၏ အခန်းကဏ္ဍကို နားလည်ခြင်း (07.1 Introduction to LangChain MCP Adapter)
- Remote MCP server နှင့် authenticated server ချိတ်ဆက်ခြင်း (07.2–07.3)
- Tool discovery နှင့် LangChain tool အဖြစ် ပြောင်းလဲခြင်း (07.4–07.5)
- `createAgent` ဖြင့် tool-enabled agent တည်ဆောက်ခြင်း (07.6 Building Tool-enabled AI Agent)
- Agent မှ tool execute လုပ်ခြင်းနှင့် workflow အပြည့် စစ်ခြင်း (07.7–07.8)

API key မလိုဘဲ စစ်နိုင်ရန် agent demo တွင် **FakeToolCallingModel** (langchain မှ export) ကို
သုံးသည် — scripted tool call များဖြင့် agent loop အစစ်အမှန်ကို run သည်။ Real ChatOpenAI
pattern ကိုလည်း `code/src/realAgent.ts` တွင် ပြထားပြီး `OPENAI_API_KEY` env var လိုကြောင်း
ဖော်ပြထားသည် (key မရှိသဖြင့် run မလုပ်ပါ)။

## Prerequisites

- Module 04 (JWT authentication) နှင့် Module 06 (n8n bridge) ပြီးဆုံးထားရမည်
- Node.js v26.10.0၊ TypeScript async/await အခြေခံ
- Python 3.10+ (lab အတွက် — standard library သာ)

## အကြောင်းအရာ စာရင်း

1. Adapter သဘောတရား — MCP tool → LangChain tool conversion
2. `MultiServerMCPClient` config — url နှင့် headers
3. JWT Bearer authentication — server ဘက် verify၊ client ဘက် sign
4. Tool discovery — `getTools()`၊ `tool.name`၊ `tool.schema`၊ `tool.invoke()`
5. `createAgent({model, tools})` — agent loop ၏ model/tools state နှစ်ခု
6. FakeToolCallingModel — scripted turn များဖြင့် key-free testing
7. Message sequence — human → ai (tool_calls) → tool → ai (final)
8. Real model pattern — ChatOpenAI နှင့် env var

## Exercise ၄ ခု၏ ရည်ရွယ်ချက်

1. **Exercise 1** — MCP inputSchema (JSON Schema) → LangChain tool schema conversion စစ်ခြင်း
2. **Exercise 2** — JWT sign/verify နှင့် authenticated client config တည်ဆောက်ခြင်း
3. **Exercise 3** — AI message ၏ tool_calls ကို ToolMessage ဖြင့် dispatch လုပ်ခြင်း
4. **Exercise 4** — Agent loop state machine — model/tools အလှည့်ကျပြီး final answer ဖြင့် ရပ်ခြင်း

## ဖိုင်စာရင်း

- `README.md` — ဤဖိုင်
- `explanation.md` — 8-part သင်ခန်းစာ
- `exercise.md` — Exercise 1–4
- `solution.md` — အဖြေ ၄ ခု (တကယ် run ရလဒ်များ)
- `lab.py` — offline Python lab (standard library သာ)
- `vocabulary.md` — term ၁၂ ခု
- `quiz.md` — MCQ ၆ ခု
- `code/` — TypeScript project (`src/server.ts`, `src/main.ts`, `src/realAgent.ts`)

## Lab ကို run ခြင်း

```bash
cd /home/aungaung/Documents/MCP-Engineering-course
python3 modules/07_langchain_integration/lab.py
```

`[OK] exercise_N` ၄ ကြောင်းနှင့် `[PASS] All 4/4 exercises passed successfully.` ထွက်ရမည်။

TypeScript demo —

```bash
cd modules/07_langchain_integration/code
npx tsc --noEmit
npx tsx src/main.ts
```

Demo သည် authenticated MCP server ကို port 3907 ပေါ်တွင် in-process start လုပ်ပြီး
tool discover → invoke → agent run → close အစဉ်ဖြင့် သွားသည်။ API key မလိုပါ။
နောက်ဆုံးလိုင်း `LANGCHAIN-AGENT-DEMO-OK` ဖြစ်ရမည်။

ဤ course ၏ သမိုင်းအချက်များနှင့် နည်းပညာဖော်ပြချက်များကို စစ်ဆေးထားသည်။ သို့သော် library version နှင့် API များသည် ပြောင်းလဲနိုင်သဖြင့် run မီ မိမိ version ၏ official documentation ကို စစ်ပါ။
