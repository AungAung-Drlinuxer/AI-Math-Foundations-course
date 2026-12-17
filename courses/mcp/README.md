# MCP Full Course: Build AI Apps with TypeScript — Tool များမှ Agent အထိ

![cover](images/ch00_course_map.svg)

AI agent တစ်ခုသည် စကားပြောရုံဖြင့် အလုပ်မပြီးပါ။ Database ကို ဖတ်ရမည်၊ file ကို ရေးရမည်၊ API ကို ခေါ်ရမည်။
ထိုအလုပ်များကို LLM တစ်ခုချင်းစီအတွက် integration ကိုယ်စီ ရေးနေရလျှင် N×M ပြဿနာ ဖြစ်လာသည် —
model N ခုနှင့် tool M ခုအတွက် integration N×M ခု လိုအပ်လာသည်။ **MCP (Model Context Protocol)** သည်
ထိုပြဿနာကို ဖြေရှင်းသည့် open standard ဖြစ်သည် — server တစ်ခု ရေးလျှင် host မျိုးစုံမှ ချိတ်ဆက်နိုင်သည်။

ဤ course သည် MCP ကို **အခြေခံမှ production deploy အထိ** မြန်မာဘာသာဖြင့် သင်ပေးသည်။
JavaScript/TypeScript အခြေခံမှစ၍ protocol သဘောတရား၊ server တည်ဆောက်ခြင်း၊ authentication၊
custom client၊ n8n နှင့် LangChain integration၊ Bookfinder server ကို deploy လုပ်ပြီး Manus/Cursor နှင့်
ချိတ်ဆက်ခြင်းအထိ module ၉ ခုဖြင့် လေ့လာရမည်။

ဤ course သည် aiengineeringfromscratch.com ၏ **MCP course outline (sections 1–8, lesson ၇၇ ခု)** ကို
အခြေခံပြီး မြန်မာဘာသာဖြင့် အသစ်ရေးထားသည်။ Module ၉ ခု၊ exercise ၃၆ ခု၊ lab ၉ ခု ပါဝင်သည်။
ဖွဲ့စည်းပုံသည် AI Math Foundations course ၏ စံအတိုင်း ဖြစ်သည်။

## ဘယ်သူအတွက် ဖြစ်သလဲ

- AI agent များ တည်ဆောက်လိုပြီး tool integration ကို စနစ်တကျ နားလည်လိုသူ
- Cursor / Claude Desktop ကဲ့သို့ host များတွင် MCP server ချိတ်ဆက်ဖူးပြီး နောက်ကွယ်က protocol ကို သိလိုသူ
- JavaScript အခြေခံရှိပြီး TypeScript နှင့် Node.js ကို လက်တွေ့ project ဖြင့် လေ့လာလိုသူ
- Function calling နှင့် MCP ၏ ကွာခြားချက်ကို ရှင်းလင်းစွာ နားလည်လိုသူ

## လိုအပ်ချက် (Prerequisites)

- Node.js v22+ (ဤ course တွင် v26.10.0 ဖြင့် စစ်ထားသည်)
- Terminal အသုံးပြုနိုင်ခြင်း၊ JavaScript အခြေခံ (variable, function, async/await)
- Python 3.10+ (lab များအတွက် — standard library သာ သုံးသဖြင့် pip install မလိုပါ)
- Module 06 (n8n) နှင့် 08 (Manus) ၏ cloud အပိုင်းများတွက် account လိုအပ်နိုင်သည် — မရှိလျှင် local stand-in ဖြင့် လေ့လာနိုင်ရန် ရေးထားသည်

## Module စာရင်း

| # | Module | မူရင်း lessons | Lab exercises |
|---|---|---|---|
| 00 | [Getting Started — course မိတ်ဆက်](modules/00_getting_started/README.md) | 00.1–00.5 | 4 |
| 01 | [Prerequisites — JS/TS/Node/Express](modules/01_prerequisites/README.md) | 01.1–01.7 | 4 |
| 02 | [MCP Fundamentals — protocol သဘောတရား](modules/02_mcp_fundamentals/README.md) | 02.1–02.12 | 4 |
| 03 | [Building Your First MCP Server](modules/03_first_mcp_server/README.md) | 03.1–03.12 | 4 |
| 04 | [MCP Authentication & Authorization](modules/04_auth_and_authz/README.md) | 04.1–04.9 | 4 |
| 05 | [Building a Custom MCP Client](modules/05_custom_client/README.md) | 05.1–05.9 | 4 |
| 06 | [n8n MCP Integration](modules/06_n8n_integration/README.md) | 06.1–06.7 | 4 |
| 07 | [LangChain MCP Integration](modules/07_langchain_integration/README.md) | 07.1–07.8 | 4 |
| 08 | [Building and Deploying MCP with Manus](modules/08_deploy_with_manus/README.md) | 08.1–08.8 | 4 |

အသေးစိတ် အစီအစဉ်သည် [`COURSE_OUTLINE.md`](COURSE_OUTLINE.md) တွင် ရှိသည်။

## Projects (course တစ်လျှောက်)

1. **Calculator MCP server** (module 03) — tools/resources/prompts အပြည့်၊ STDIO + Streamable HTTP။
2. **Secure Notes MCP server + client** (module 04–05) — JWT auth, read/write scope, ကိုယ်ပိုင် client။
3. **Bookfinder MCP server** (module 06–08) — Open Library public API၊ n8n workflow bridge၊ LangChain agent၊ deploy + Manus/Cursor။

## Lab များ run ခြင်း

```bash
python3 run_all_labs.py          # lab ၉ ခုလုံး
python3 verify_course.py         # structure + writing rules + figures စစ်
```

Module တစ်ခုချင်း၏ TypeScript code ကို run ရန် —

```bash
cd shared && npm install         # တစ်ကြိမ်တည်း
cd ../modules/03_first_mcp_server/code && npx tsx src/server.ts
```

## အရေးအသား စည်းမျဉ်း

[`WRITING_RULES.md`](WRITING_RULES.md) — မြန်မာ formal register၊ technical term English အတိုင်း၊
code/output တိုင်း တကယ် run စစ်ပြီး။ [`MODULE_SPEC.md`](MODULE_SPEC.md) — ဖိုင်ဖွဲ့စည်းပုံနှင့် version pin များ။

## မူပိုင်ခွင့်

ဤ course ၏ စာသား၊ ပုံနှင့် code များသည် MIT license။ ရင်းမြစ် syllabus ၏ lesson ခေါင်းစဉ်များကို
ကိုးကားထားပြီး အကြောင်းအရာအားလုံးကို မြန်မာဘာသာဖြင့် အသစ်ရေးသားထားသည်။