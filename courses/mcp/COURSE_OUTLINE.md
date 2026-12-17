# Course Outline — MCP Full Course: Build AI Apps with TypeScript (မြန်မာဘာသာ)

**ခေါင်းစဉ်** — MCP Full Course: Build AI Apps with TypeScript (မြန်မာ — MCP အပြည့်အစုံ သင်တန်း — TypeScript ဖြင့် AI App များ တည်ဆောက်ခြင်း)
**Tagline** — Tool များမှ Agent အထိ
**ရင်းမြစ် syllabus** — aiengineeringfromscratch.com ၏ MCP course outline (sections 1–8) ကို မြန်မာဘာသာဖြင့် ပြုပြင်ရေးသားထားသည်။ Module ဖွဲ့စည်းပုံသည် AI Math Foundations course ၏ စံအတိုင်း ဖြစ်သည်။
**မူရင်း lesson အရေအတွက်** — ၇၇ ခု (00.1–00.5, 01.1–01.7, 02.1–02.12, 03.1–03.12, 04.1–04.9, 05.1–05.9, 06.1–06.7, 07.1–07.8, 08.1–08.8)

## Modules

| Module | ခေါင်းစဉ် | မူရင်း lessons | အဓိက ရလဒ် |
|---|---|---|---|
| 00_getting_started | Getting Started — course မိတ်ဆက် | 00.1–00.5 | course မြေပုံ၊ project ၃ ခု၏ ရည်ရွယ်ချက်၊ environment setup |
| 01_prerequisites | Prerequisites — JS/TS/Node/Express | 01.1–01.7 | TypeScript + Express boilerplate ကို နားလည်ခြင်း |
| 02_mcp_fundamentals | MCP Fundamentals — protocol သဘောတရား | 02.1–02.12 | architecture, lifecycle, capabilities, transports, function calling နှင့် ကွာခြားချက် |
| 03_first_mcp_server | Building Your First MCP Server | 03.1–03.12 | tools/resources/prompts ပါသော server၊ Inspector ဖြင့်စစ်၊ STDIO + HTTP |
| 04_auth_and_authz | MCP Authentication & Authorization | 04.1–04.9 | JWT, Bearer token, scope-based authorization, response codes |
| 05_custom_client | Building a Custom MCP Client | 05.1–05.9 | client architecture, discovery, tool execution, resource/prompt ဖတ်ခြင်း |
| 06_n8n_integration | n8n MCP Integration | 06.1–06.7 | n8n workflow များကို MCP server အဖြစ် ထုတ်ပေးခြင်း၊ ChatGPT နှင့် ချိတ်ခြင်း |
| 07_langchain_integration | LangChain MCP Integration | 07.1–07.8 | langchain-mcp-adapters, tool-enabled agent, agent workflow စစ်ခြင်း |
| 08_deploy_with_manus | Building and Deploying MCP with Manus | 08.1–08.8 | Bookfinder MCP server, public API, deploy, custom plugin, Cursor |

## Projects (course တစ်လျှောက် တည်ဆောက်မည့် အရာများ)

1. **Calculator MCP server** (module 03) — tools/resources/prompts အပြည့်၊ STDIO + Streamable HTTP နှစ်မျိုးလုံး။
2. **Secure Notes MCP server + client** (module 04–05) — JWT auth, read/write scope, ကိုယ်ပိုင် client။
3. **Bookfinder MCP server** (module 06–08) — Open Library public API၊ n8n workflow bridge၊ LangChain agent၊ deploy + Manus/Cursor ချိတ်ဆက်။

## စံ (AI Math Foundations course အတိုင်း)

- Module တိုင်း — README + explanation (8-part) + exercise ၄ ခု + solution + lab.py (offline Python) + vocabulary (≥10 terms) + quiz (≥5 MCQ)။
- Module 01–08 တိုင်း — `code/` folder တွင် တကယ် run နိုင်သည့် TypeScript project။
- `verify_course.py` — structure, writing rules, figures, labs စစ်။ `run_all_labs.py` — lab ၉ ခု run။
- Web app — Next.js + TypeScript static export (math course ၏ web app pattern အတိုင်း)၊ K8s deploy။
- စုစုပေါင်း — module ၉ ခု၊ exercise ၃၆ ခု၊ lab ၉ ခု၊ vocabulary term ≥ ၉၀၊ quiz ≥ ၄၅ ခု။

## သင်ယူမှု လမ်းကြောင်း

00 → 01 (အခြေခံ) → 02 (protocol) → 03 (server) → 04 (security) → 05 (client) → 06 (n8n) → 07 (LangChain agent) → 08 (deploy + integration)။
Module 02 သည် သဘောတရား အဓိက ဖြစ်ပြီး 03–05 သည် လက်တွေ့ အဓိက ဖြစ်သည်။ 06–08 သည် integration နှင့် production ဖြစ်သည်။