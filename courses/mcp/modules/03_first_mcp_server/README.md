# Module 03 — Building Your First MCP Server

ဤ module တွင် calculator MCP server တစ်ခုကို အစမှ တည်ဆောက်မည် — `add`/`subtract`/`multiply`/`divide` tool လေးခု၊ `calc://history` resource၊ `calc_prompt` prompt။ STDIO နှင့် Streamable HTTP transport နှစ်မျိုးလုံးဖြင့် run နိုင်သည်။ MCP Inspector နှင့် Cursor ချိတ်ဆက်ပုံကိုလည်း ဖော်ပြထားသည်။

ဤ course ၏ သမိုင်းအချက်များနှင့် နည်းပညာဖော်ပြချက်များကို စစ်ဆေးထားသည်။ သို့သော် library version နှင့် API များသည် ပြောင်းလဲနိုင်သဖြင့် run မီ မိမိ version ၏ official documentation ကို စစ်ပါ။

## Prerequisite

- Module 02 (MCP Fundamentals) ပြီးထားရမည် — lifecycle၊ capability၊ transport သဘောတရားများ လိုအပ်သည်။
- Module 01 ၏ TypeScript/Node အခြေခံ။

## အကြောင်းအရာ စာရင်း (03.1–03.12)

1. Server Architecture — capability/protocol/transport သုံးလွှာ
2. TypeScript Setup — project ဖွဲ့စည်းပုံနှင့် version pin
3. From Scratch — McpServer instance နှင့် connect
4. Registering Tools — registerTool နှင့် zod inputSchema
5. Resources — calc://history
6. Prompts — calc_prompt
7. MCP Inspector — UI ဖြင့် စမ်းသပ်ခြင်း
8. Cursor — .cursor/mcp.json ဖြင့် ချိတ်ခြင်း
9. STDIO — local transport entry point
10. Streamable HTTP — session-based transport
11. Express Integration — /mcp route သုံးခု
12. HTTP Communication — client/server ဆက်သွယ်ပုံ

## Exercise ၄ ခု၏ ရည်ရွယ်ချက်

1. **Exercise 1** — Calculator handler လေးခုနှင့် divide-by-zero guard ကို implement လုပ်တတ်ရန်။
2. **Exercise 2** — JSON-RPC `tools/call` dispatch ဖြင့် tool အမည်မှ handler သို့ လမ်းကြောင်းချတတ်ရန်။
3. **Exercise 3** — Zod-style schema validation (type/required/unknown field) ကို simulate လုပ်တတ်ရန်။
4. **Exercise 4** — History resource နှင့် prompt rendering ကို တည်ဆောက်တတ်ရန်။

## ဖိုင်စာရင်း

- `README.md` — ဤဖိုင်
- `explanation.md` — 8-part သင်ခန်းစာ
- `exercise.md` — Exercise 1–4
- `solution.md` — အဖြေ ၄ ခု (တကယ် run ရလဒ်များ)
- `lab.py` — offline Python lab (stdlib only)
- `vocabulary.md` — term များ
- `quiz.md` — MCQ မေးခွန်းများ
- `code/` — TypeScript project (`src/server.ts`, `src/stdio.ts`, `src/http_app.ts`, `src/http.ts`, `src/demo_http.ts`)

## Lab ကို run ခြင်း

```bash
python3 modules/03_first_mcp_server/lab.py
```

မျှော်လင့်ရလဒ် — `[OK] exercise_N` လေးကြောင်းနှင့် `[PASS] All 4/4 exercises passed successfully.`။ Network မလိုပါ။

TypeScript project —

```bash
cd modules/03_first_mcp_server/code
npx tsc --noEmit          # type check — error 0 ဖြစ်ရမည်
npx tsx src/demo_http.ts  # in-process HTTP demo (port 3903) — start/run/close တစ်ခုတည်း
npx tsx src/stdio.ts      # STDIO server (host က spawn ရန်)
npx tsx src/http.ts       # standalone HTTP server (Inspector ချိတ်ရန်)
```

HTTP demo သည် port **3903** ကိုသာ သုံးသည်။ Demo script တစ်ခုတည်းတွင် server start → client run → close ပြုလုပ်သဖြင့် background process ကျန်မနေပါ။
