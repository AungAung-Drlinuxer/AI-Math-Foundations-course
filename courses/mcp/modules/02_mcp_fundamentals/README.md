# Module 02 — MCP Fundamentals

ဤ module သည် MCP (Model Context Protocol) ၏ သဘောတရား အခြေခံ ဖြစ်သည်။ Architecture၊ connection lifecycle၊ capability သုံးမျိုး၊ transport နှစ်မျိုး၊ input schema validation၊ function calling နှင့် ကွာခြားချက်တို့ကို လေ့လာမည်။ Module 03 တွင် server တည်ဆောက်မည့် အခြေခံ ဖြစ်သည်။

ဤ course ၏ သမိုင်းအချက်များနှင့် နည်းပညာဖော်ပြချက်များကို စစ်ဆေးထားသည်။ သို့သော် library version နှင့် API များသည် ပြောင်းလဲနိုင်သဖြင့် run မီ မိမိ version ၏ official documentation ကို စစ်ပါ။

## Prerequisite

- Module 00 (environment setup) နှင့် Module 01 (TypeScript/Node အခြေခံ) ပြီးထားရမည်။
- JSON ဖတ်ရေးတတ်ရမည်။ HTTP request/response အခြေခံ သိထားလျှင် ပိုကောင်းသည်။

## အကြောင်းအရာ စာရင်း (02.1–02.12)

1. What is MCP — protocol ၏ အဓိပ္ပာယ်
2. Why MCP — M × N integration ပြဿနာ
3. Architecture — သုံးလွှာ ဖွဲ့စည်းပုံ
4. Host / Client / Server — တာဝန်ခွဲဝေမှု
5. Connection Lifecycle — initialize handshake
6. Capabilities — Tools / Resources / Prompts
7. Tool Discovery and Execution — tools/list နှင့် tools/call
8. Input Schema Validation — JSON Schema ဖြင့် input စစ်ခြင်း
9. Local vs Remote — နေရာနှစ်မျိုး၏ ကွာခြားချက်
10. Streamable HTTP Transport — session-based HTTP
11. Traditional LLM Integration vs MCP
12. Function Calling vs MCP

## Exercise ၄ ခု၏ ရည်ရွယ်ချက်

1. **Exercise 1** — JSON-RPC 2.0 message လေးမျိုး (request, notification, result, error) ကို ကိုယ်တိုင် တည်ဆောက်/parse လုပ်တတ်ရန်။
2. **Exercise 2** — Connection lifecycle state machine ဖြင့် initialize handshake အစဉ်ကို enforce လုပ်တတ်ရန်။
3. **Exercise 3** — tools/list result မှ tool ၏ name/description/inputSchema ကို ဖတ်တတ်ရန်။
4. **Exercise 4** — Input schema validation ဖြင့် မှန်/မှား input ကို ခွဲခြားတတ်ရန်။

## ဖိုင်စာရင်း

- `README.md` — ဤဖိုင်
- `explanation.md` — 8-part သင်ခန်းစာ
- `exercise.md` — Exercise 1–4
- `solution.md` — အဖြေ ၄ ခု (တကယ် run ရလဒ်များ)
- `lab.py` — offline Python lab (stdlib only)
- `vocabulary.md` — term များ
- `quiz.md` — MCQ မေးခွန်းများ
- `code/` — TypeScript project (`src/server.ts`, `src/demo.ts`, `src/wire_demo.ts`)

## Lab ကို run ခြင်း

```bash
python3 modules/02_mcp_fundamentals/lab.py
```

မျှော်လင့်ရလဒ် — `[OK] exercise_N` လေးကြောင်းနှင့် `[PASS] All 4/4 exercises passed successfully.`။ Network မလိုပါ။

TypeScript demo များ —

```bash
cd modules/02_mcp_fundamentals/code
npx tsc --noEmit        # type check — error 0 ဖြစ်ရမည်
npx tsx src/demo.ts     # SDK client ဖြင့် lifecycle တစ်ခုလုံး
npx tsx src/wire_demo.ts  # JSON-RPC message အစစ်များ
```
