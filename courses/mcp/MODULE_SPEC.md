# MODULE_SPEC — MCP Full Course

ဤဖိုင်သည် module တိုင်း၏ ဖိုင်ဖွဲ့စည်းပုံနှင့် အရည်အသွေး စံကို သတ်မှတ်သည်။ `WRITING_RULES.md` နှင့် အတူ ဖတ်ရမည်။

## ဖိုင်ဖွဲ့စည်းပုံ (module တိုင်း)

```
modules/NN_slug/
├── README.md        # ရည်ရွယ်ချက်၊ prerequisite၊ ဖိုင်စာရင်း၊ lab run နည်း
├── explanation.md   # 8-part သင်ခန်းစာ (≥5000 chars)
├── exercise.md      # Exercise 1–4
├── solution.md      # အဖြေ ၄ ခု — code + တကယ် run ရလဒ်
├── lab.py           # offline Python lab — exercise ၄ ခု assert ဖြင့်စစ်
├── vocabulary.md    # term ≥10 (3-column table)
├── quiz.md          # MCQ ≥5 (**မေးခွန်း N။** / - A. / **အဖြေ — X။**)
└── code/            # module 01–08: တကယ် run နိုင်သည့် TypeScript project
    ├── package.json
    ├── tsconfig.json
    └── src/...
```

## explanation.md ၏ 8-part စံ

1. `## ဇာတ်လမ်းအစ` (+ reading-order list)
2. `## သမိုင်းနောက်ခံ`
3. `## အခြေခံသဘောတရား` — `### Intuitive Explanation`, `### Visual Explanation`, `### Conceptual Foundation`, `### Step-by-Step Examples`
4. နည်းလမ်း နှိုင်းယှဉ်ချက် table (`|---`)
5. `## AI နှင့် ဆက်စပ်မှု (AI Connection)`
6. `## လက်တွေ့ဥပမာ` (TypeScript + တကယ် run ရလဒ်)
7. `## သတိထားရမည့်အချက်များ`
8. `## မိမိကိုယ်ကို စစ်ဆေးခြင်း — Knowledge Check` (4Q/4A)
9. `## Technical review notes`

## Figures

- Mermaid ၂–၃ ခု၊ caption `**Figure N — ...**` + `**ပုံရှင်းလင်းချက် (Figure N):**`
- SVG plate တစ်ပုံ — `images/chNN_*.svg`၊ module မှ relative path `../../images/chNN_*.svg`

## lab.py စံ

- Python standard library သာ၊ network မလို၊ deterministic။
- Protocol သဘောတရားကို ကိုယ်တိုင် simulate — JSON-RPC message တည်ဆောက်/parse၊ JWT hmac-sha256 sign/verify၊ JSON schema validation၊ lifecycle state machine။
- `[OK] exercise_N — ...` ×4 + `[PASS] All 4/4 exercises passed successfully.`

## code/ စံ

- Shared dependency များကို `../../shared/node_modules` မှ ရယူရန် `code/node_modules` symlink (သို့) shared workspace။
- `npx tsc --noEmit` error 0 ဖြစ်ရမည်။ Run နိုင်သည့် entry point တစ်ခု (`npm run demo` သို့မဟုတ် `npx tsx src/main.ts`)။
- Network လိုသည့် demo (Open Library API) သည် live run ဖြင့် စစ်ရမည်။ မရနိုင်လျှင် local fixture ဖြင့် စစ်ပြီး Technical review notes တွင် မှတ်ရမည်။
- Credential မထည့်ရ။ Env var pattern သုံးရမည်။

## Version pin (2026-12-17 တွင် probe ဖြင့် အတည်ပြုပြီး)

| package | version |
|---|---|
| @modelcontextprotocol/sdk | 1.32.2 |
| langchain-mcp-adapters | 0.6.0 |
| @langchain/core | 1.5.6 |
| @langchain/langgraph | 1.8.1 |
| langchain | 1.6.12 |
| @langchain/openai | 1.9.0 |
| express | 5.3.0 |
| zod | 3.25.76 |
| jsonwebtoken | 9.0.3 |
| tsx | 4.23.16 |
| typescript | 5.9.3 |
| Node.js | v26.10.0 |

## Probe ရလဒ်များ (shared/ တွင် run ပြီး)

- `probe_server.ts` + `probe_client.ts` — STDIO transport ဖြင့် tools/resources/prompts register + discover + call + read + getPrompt အောင်မြင် (`PROBE-OK`)။
- `probe_http_server.ts` + `probe_http_client.ts` — Streamable HTTP + JWT Bearer auth + session management အောင်မြင် (`HTTP-PROBE-OK`)။ Session တစ်ခုလျှင် server instance တစ်ခု ဖန်တီးရမည်။
- `probe_langchain.ts` — `MultiServerMCPClient.getTools()` → tool schema (JSON Schema draft-07) + `tool.invoke()` အောင်မြင် (`ADAPTER-PROBE-OK`)။

## စစ်ဆေးမှု

1. `python3 verify_course.py` — 0 error
2. `python3 run_all_labs.py` — 9/9 PASS
3. Module code တိုင်း — tsc + run PASS