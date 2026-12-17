# Module 00 — Getting Started: course မိတ်ဆက်

![course map](../../images/ch00_course_map.svg)

*Figure — MCP Full Course ၏ module မြေပုံ — အခြေခံ ၃ ခု၊ တည်ဆောက်ခြင်း ၃ ခု၊ integration ၃ ခုနှင့် project ၃ ခု။*

## ဇာတ်လမ်းအစ

Developer တစ်ဦးသည် AI assistant တစ်ခု တည်ဆောက်လိုသည်။ Assistant က file များ ဖတ်ရမည်၊ database ကို မေးရမည်၊ ပြင်ပ API များ ခေါ်ရမည်။ ပထမတွင် သူသည် tool တစ်ခုချင်းစီအတွက် glue code ကိုယ်တိုင် ရေးသည် — file tool အတွက် တစ်မျိုး၊ database tool အတွက် တစ်မျိုး၊ API tool အတွက် တစ်မျိုး။ Tool အသစ်တစ်ခု ထည့်တိုင်း client code ကို ပြင်ရသည်။ Tool တစ်ခုကို app နှစ်ခုတွင် သုံးလိုလျှင် code ကို နှစ်ခါ ရေးရသည်။ ပြဿနာမှာ tool များ မဟုတ်ပါ — tool နှင့် app ကြားရှိ **ချိတ်ဆက်နည်း စံတစ်ခု မရှိခြင်း** ဖြစ်သည်။

MCP (Model Context Protocol — AI app နှင့် ပြင်ပ tool/data ကြား ချိတ်ဆက်မှုကို စံသတ်မှတ်ပေးသည့် protocol) သည် ထိုပြဿနာကို ဖြေရှင်းသည်။ Tool ကို server တစ်ခုအဖြစ် ရေးလိုက်လျှင် MCP ကို နားလည်သည့် မည်သည့် app ကမဆို ထို server ကို ချိတ်သုံးနိုင်သည်။ USB port က ကွန်ပျူတာနှင့် ပစ္စည်းမျိုးစုံကို connector တစ်မျိုးတည်းဖြင့် ချိတ်ပေးသကဲ့သို့ ဖြစ်သည်။ ဤ course သည် ထို protocol ကို အခြေခံမှ production deploy အထိ သင်ကြားပေးမည် ဖြစ်သည်။

သင်ခန်းစာကို အောက်ပါအစဉ်အတိုင်း ဖတ်ရမည် —

1. **Introduction** — course ၏ ရည်ရွယ်ချက်ကို သိရမည် (ဤအပိုင်း)။
2. **Intuitive Explanation** — နေ့စဉ်ဘဝ ဥပမာဖြင့် course ၏ လမ်းကြောင်းကို နားလည်ရမည်။
3. **Visual Explanation** — module မြေပုံနှင့် diagram ဖြင့် မြင်ရမည်။
4. **Conceptual Foundation** — course ဖွဲ့စည်းပုံ၊ project ၃ ခု၊ version pin များကို တိကျစွာ လေ့လာရမည်။
5. **Step-by-Step Examples** — setup နှင့် စစ်ဆေးမှုကို အဆင့်ဆင့် လိုက်ရမည်။
6. **AI Connection** — MCP သည် AI agent များတွင် မည်သို့နေရာယူသည်ကို ချိတ်ဆက်ရမည်။
7. **Implementation** — environment check script ဖြင့် လက်တွေ့ စမ်းရမည်။
8. **Knowledge Check** — မိမိကိုယ်တိုင် ပြန်ဖြေရမည်။

## သမိုင်းနောက်ခံ

MCP ကို **Anthropic** က ၂၀၂၄ ခုနှစ် နိုဝင်ဘာတွင် open-source အဖြစ် ထုတ်ဝေခဲ့သည်။ ရည်ရွယ်ချက်မှာ AI assistant များနှင့် data source/tool များကြား ချိတ်ဆက်မှုကို တစ်ခုချင်း glue code ရေးမည့်အစား စံ protocol တစ်ခုဖြင့် ဖြေရှင်းရန် ဖြစ်သည်။ ၂၀၂၅ ခုနှစ်တွင် **OpenAI**, **Google DeepMind**, **Microsoft** တို့က လက်ခံကျင့်သုံးလာသဖြင့် MCP သည် vendor တစ်ခုတည်း၏ စမ်းသပ်မှု မဟုတ်တော့ဘဲ industry တစ်ခုလုံး၏ စံ ဖြစ်လာသည်။

Protocol specification သည် ရက်စွဲဖြင့် version သတ်မှတ်သည် — **2024-11-05** (ပထမဆုံး spec), **2025-03-26** (Streamable HTTP transport နှင့် authorization စံများ ထည့်သွင်း), **2025-06-18** (နောက်ဆက်တွဲ ပြင်ဆင်ချက်များ)။ MCP ၏ message format သည် **JSON-RPC 2.0** ပေါ်တွင် တည်ဆောက်ထားသည် — JSON-RPC 2.0 spec သည် ၂၀၁၀ တွင် ပေါ်ထွက်ခဲ့ပြီး ဆယ်စုနှစ်တစ်ခုကျော် ကျယ်ပြန့်စွာ သုံးစွဲခံခဲ့ရသည့် ရင့်ကျက်သော remote-call format ဖြစ်သည်။ ထို့ကြောင့် MCP သည် လုံးဝအသစ် တီထွင်မှု မဟုတ်ဘဲ ရင့်ကျက်သည့် အခြေခံပေါ်တွင် AI-specific သဘောတရားများ (tools, resources, prompts) တင်ထားခြင်း ဖြစ်သည်။

ဤ course သည် aiengineeringfromscratch.com ၏ MCP course outline (sections 1–8, lesson ၇၇ ခု) ကို မြန်မာဘာသာဖြင့် ပြုပြင်ရေးသားထားခြင်း ဖြစ်ပြီး module ဖွဲ့စည်းပုံသည် AI Math Foundations course ၏ စံအတိုင်း ဖြစ်သည်။

## အခြေခံသဘောတရား

### Intuitive Explanation — သင်တန်းတစ်ခုကို မြေပုံဖြင့် လျှောက်ခြင်း

Course တစ်ခုကို ခရီးစဉ်တစ်ခုအဖြစ် မြင်ယောင်ကြည့်ပါ။ မြေပုံမပါဘဲ ခရီးထွက်လျှင် ဘယ်နေရာ ရောက်နေသည်ကို မသိနိုင်ပါ။ ဤ course ၏ မြေပုံတွင် မြို့ ၉ မြို့ ရှိသည် — module ၉ ခု ဖြစ်သည်။ ပထမ မြို့ ၃ မြို့ (00, 01, 02) သည် အခြေခံ ဖြစ်သည် — course မိတ်ဆက်၊ JS/TS/Node/Express prerequisite၊ MCP protocol သဘောတရား။ ဒုတိယ မြို့ ၃ မြို့ (03, 04, 05) သည် တည်ဆောက်ခြင်း ဖြစ်သည် — server တည်ဆောက်ခြင်း၊ security ထည့်ခြင်း၊ client တည်ဆောက်ခြင်း။ နောက်ဆုံး မြို့ ၃ မြို့ (06, 07, 08) သည် integration ဖြစ်သည် — n8n workflow၊ LangChain agent၊ deploy။

ခရီးစဉ်တွင် မှတ်တိုင် ၃ ခု ရှိသည် — project ၃ ခု ဖြစ်သည်။ **Calculator MCP server** သည် ပထမ မှတ်တိုင် — tool/resource/prompt အပြည့်ပါသော server ကို ကိုယ်တိုင် တည်ဆောက်ခြင်း။ **Secure Notes MCP server + client** သည် ဒုတိယ မှတ်တိုင် — JWT authentication နှင့် scope-based authorization ပါသော လုံခြုံသည့် စနစ်။ **Bookfinder MCP server** သည် တတိယ မှတ်တိုင် — ပြင်ပ API (Open Library) ကို သုံး၍ agent နှင့် ချိတ်ကာ public deploy အထိ ပို့ဆောင်ခြင်း။ Project တစ်ခုစီသည် ယခင် သင်ခန်းစာများကို လက်တွေ့ ပေါင်းစပ်သည့် နေရာ ဖြစ်သည်။

### Visual Explanation — module မြေပုံနှင့် dependency လမ်းကြောင်း

အထက်ပါ plate ပုံတွင် module ၉ ခုကို အုပ်စု ၃ စု ခွဲထားသည် — အခြေခံ၊ တည်ဆောက်ခြင်း၊ Integration။ အောက်ဘက်တွင် project ၃ ခုကို သက်ဆိုင်ရာ module များနှင့် ချိတ်ပြထားသည်။ ပုံကို ကြည့်လျှင် module 02 သည် သဘောတရား အချက်အချာ ဖြစ်ပြီး 03–05 က လက်တွေ့ တည်ဆောက်မှု၊ 06–08 က ပြင်ပကမ္ဘာနှင့် ချိတ်ဆက်မှု ဖြစ်ကြောင်း မြင်နိုင်သည်။

**Figure 1 — module dependency လမ်းကြောင်း**

```mermaid
flowchart TD
  M00["00 Getting Started"] --> M01["01 Prerequisites<br/>JS/TS/Node/Express"]
  M01 --> M02["02 MCP Fundamentals"]
  M02 --> M03["03 First MCP Server<br/>Calculator project"]
  M03 --> M04["04 Auth & Authorization"]
  M04 --> M05["05 Custom Client<br/>Secure Notes project"]
  M03 --> M06["06 n8n Integration"]
  M05 --> M07["07 LangChain Agent"]
  M06 --> M08["08 Deploy + Manus<br/>Bookfinder project"]
  M07 --> M08
```

**ပုံရှင်းလင်းချက် (Figure 1):** Module တိုင်းသည် ယခင် module ၏ အသိပညာကို အခြေခံသည်။ 00 နှင့် 01 သည် အခြေခံ ပြင်ဆင်မှု ဖြစ်ပြီး 02 တွင် protocol သဘောတရားကို သင်ယူသည်။ 03 တွင် ပထမဆုံး server တည်ဆောက်ပြီးနောက် လမ်းကြောင်း နှစ်ခု ခွဲထွက်သည် — security/client လမ်းကြောင်း (04 → 05) နှင့် workflow integration လမ်းကြောင်း (06)။ လမ်းကြောင်း နှစ်ခုလုံးသည် 07 နှင့် 08 တွင် ပြန်ပေါင်းဆုံကာ Bookfinder project ကို deploy အထိ ပို့ဆောင်သည်။ ထို့ကြောင့် module များကို အစဉ်လိုက် ဖတ်ခြင်းသည် အရေးကြီးသည်။

### Conceptual Foundation — course ဖွဲ့စည်းပုံ၊ project၊ version pin

**Module ဖွဲ့စည်းပုံ** — module တိုင်းတွင် ဖိုင် ၇ ခု ရှိသည်။ `README.md` (မိတ်ဆက်)၊ `explanation.md` (8-part သင်ခန်းစာ)၊ `exercise.md` (လေ့ကျင့်ခန်း ၄ ခု)၊ `solution.md` (အဖြေနှင့် တကယ် run ရလဒ်)၊ `lab.py` (offline Python lab)၊ `vocabulary.md` (ဝေါဟာရ)၊ `quiz.md` (MCQ)။ Module 01–08 တွင် `code/` folder ထပ်ပါသည် — တကယ် run နိုင်သည့် TypeScript project ဖြစ်သည်။ Module 00 တွင် `code/` မလိုပါ။

**Lab ၏ သဘောတရား** — lab.py သည် Python standard library သာ သုံး၍ သင်ခန်းစာ၏ သဘောတရားကို offline simulate လုပ်သည်။ Network မလို၊ deterministic ဖြစ်သည်။ ဥပမာ — ဤ module ၏ lab သည် version check logic၊ module dependency order (topological sort)၊ project mapping၊ ဖိုင်စာရင်း ပြည့်စုံမှုကို စစ်သည်။ နောက် module များတွင် JSON-RPC message တည်ဆောက်ခြင်း၊ JWT sign/verify၊ schema validation ကဲ့သည့် protocol သဘောတရားများကို ကိုယ်တိုင် ရေးစစ်မည် ဖြစ်သည်။

**Version pin များ** — course တစ်ခုလုံးတွင် အောက်ပါ version များကို တူညီစွာ သုံးသည် (probe ဖြင့် အတည်ပြုပြီး) —

| package | version | အခန်းကဏ္ဍ |
|---|---|---|
| `@modelcontextprotocol/sdk` | 1.32.2 | MCP server/client တည်ဆောက်သည့် SDK |
| `express` | 5.3.0 | HTTP server framework |
| `zod` | 3.25.76 | Input schema validation |
| `tsx` | 4.23.16 | TypeScript ကို compile မလုပ်ဘဲ run သည့် runner |
| `typescript` | 5.9.3 | Type checker/compiler |
| Node.js | v26.10.0 | Runtime |
| `jsonwebtoken` | 9.0.3 | JWT sign/verify (module 04) |
| `langchain-mcp-adapters` | 0.6.0 | LangChain နှင့် MCP ချိတ်ဆက်မှု (module 07) |

Version pin ဆိုသည်မှာ dependency ၏ version ကို တိတိကျကျ သတ်မှတ်ထားခြင်း ဖြစ်သည်။ `^5.3.0` ကဲ့သည့် range သုံးလျှင် npm သည် major တူညီသည့် နောက်ဆုံး version ကို ရွေးနိုင်သဖြင့် တစ်နေ့နှင့်တစ်နေ့ ရလဒ် မတူနိုင်ပါ။ Course တွင် exact pin သုံးခြင်းက သင်ယူသူတိုင်း တူညီသည့် ရလဒ် ရစေသည်။

**Shared workspace** — repo ၏ `shared/` folder တွင် dependency အားလုံး install ပြီးသား ဖြစ်သည်။ Module တိုင်း၏ `code/node_modules` သည် `../../../shared/node_modules` သို့ symlink ဖြစ်သဖြင့် module ၉ ခုအတွက် dependency တစ်ကြိမ်တည်း install ရသည်။ `shared/` တွင် probe script များလည်း ရှိသည် — SDK ၏ API shape ကို အတည်ပြုထားသည့် အကိုးအကား code များ ဖြစ်သည်။

### Step-by-Step Examples — environment ကို အဆင့်ဆင့် စစ်ခြင်း

**အဆင့် ၁ — Node version စစ်ခြင်း။** Terminal တွင် `node --version` run လျှင် `v26.10.0` ရရမည်။ Major version 26 မပြည့်လျှင် course code အချို့ run မရနိုင်ပါ။ asdf သုံးသူများအတွက် `export PATH="$HOME/.asdf/shims:$PATH"` လိုသည်။

**အဆင့် ၂ — Python version စစ်ခြင်း။** `python3 --version` သည် 3.12.x ဖြစ်ရမည်။ Lab များသည် standard library သာ သုံးသဖြင့် package install မလိုပါ။

**အဆင့် ၃ — dependency pin စစ်ခြင်း။** `shared/node_modules` ထဲရှိ package များ၏ version ကို စစ်ရမည်။ အောက်ပါ command သည် express၊ typescript၊ tsx ၏ version ကို တစ်ခါတည်း ပြသည် —

```bash
node -e "console.log(require('./shared/node_modules/express/package.json').version, require('./shared/node_modules/typescript/package.json').version, require('./shared/node_modules/tsx/package.json').version)"
```

တကယ် run ရလဒ် —

```
5.3.0 5.9.3 4.23.16
```

**အဆင့် ၄ — environment check script run ခြင်း။** ဤ module ၏ `check_environment.ts` သည် Node version စစ်ခြင်း၊ pin စာရင်း ပြခြင်း၊ module dependency order တွက်ခြင်း၊ project mapping ပြခြင်းကို တစ်ခါတည်း လုပ်သည်။ Run command —

```bash
./shared/node_modules/.bin/tsx modules/00_getting_started/check_environment.ts
```

တကယ် run ရလဒ် —

```
NODE: v26.10.0 (required major >= 26) -> OK
PIN: @modelcontextprotocol/sdk@1.32.2 — MCP server/client SDK
PIN: express@5.3.0 — HTTP framework
PIN: zod@3.25.76 — schema validation
PIN: tsx@4.23.16 — TypeScript runner
PIN: typescript@5.9.3 — type checker/compiler
ORDER: 00 -> 01 -> 02 -> 03 -> 04 -> 05 -> 06 -> 07 -> 08
PROJECT: Calculator <- modules 03
PROJECT: Secure Notes <- modules 04,05
PROJECT: Bookfinder <- modules 06,07,08
ENV-CHECK-OK
```

**အဆင့် ၅ — lab run ခြင်း။** `python3 modules/00_getting_started/lab.py` run လျှင် `[OK] exercise_N` လိုင်း ၄ ခုနှင့် `[PASS] All 4/4 exercises passed successfully.` ရရမည်။ ဤအဆင့် ပြီးလျှင် environment သည် course တစ်ခုလုံးအတွက် အဆင်သင့် ဖြစ်သည်။

**Figure 2 — setup မှ ပထမ server အထိ လုပ်ငန်းစဉ်**

```mermaid
flowchart LR
  A["Node v26 + Python 3.12<br/>install"] --> B["shared/node_modules<br/>dependency install"]
  B --> C["code/node_modules<br/>symlink"]
  C --> D["npx tsc --noEmit<br/>type check"]
  D --> E["npx tsx src/main.ts<br/>run"]
  E --> F["python3 lab.py<br/>offline verify"]
```

**ပုံရှင်းလင်းချက် (Figure 2):** Module 01 မှစ၍ code ပါသည့် module တိုင်းသည် ဤလုပ်ငန်းစဉ်ကို လိုက်နာသည်။ Runtime နှစ်ခု ပြင်ဆင်ပြီးလျှင် shared workspace မှ dependency ကို symlink ဖြင့် ရယူသည်။ TypeScript code ကို type check လုပ်ပြီးမှ tsx ဖြင့် run သည်။ နောက်ဆုံးတွင် offline lab က သဘောတရား နားလည်မှုကို သီးခြား စစ်ဆေးသည်။ Type check နှင့် run နှစ်ခုလုံး passမှ code သည် မှန်ကန်သည်ဟု ဆိုနိုင်သည်။

## နည်းလမ်း နှိုင်းယှဉ်ချက် — သင်ယူမှု ပုံစံများ

| အချက် | Video သက်သက် ကြည့်ခြင်း | ဤ course ၏ နည်းလမ်း (ဖတ် + run + lab) |
|---|---|---|
| နားလည်မှု စစ်ဆေးခြင်း | မရှိ — ကြည့်ပြီးသည်ဟု ခံစားရုံ | Exercise ၄ ခု + quiz + knowledge check |
| Code မှန်ကန်မှု | Presenter ၏ screen ကိုသာ ယုံရသည် | `tsc --noEmit` + တကယ် run ရလဒ် ကူးထည့်ထားသည် |
| Offline ပြန်လေ့ကျင့်ခြင်း | Video ပြန်ကြည့်ရသည် | `lab.py` ကို network မလိုဘဲ ပြန် run နိုင်သည် |
| Version ကွဲလွဲမှု | Video ရိုက်စဉ်က version နှင့် ကွဲနိုင်သည် | Exact pin + probe ဖြင့် အတည်ပြုထားသည် |
| ဘာသာစကား အတားအဆီး | အင်္ဂလိပ် video နားထောင်ရသည် | မြန်မာ formal register ဖြင့် ရေးထားသည် |

## AI နှင့် ဆက်စပ်မှု (AI Connection)

MCP သည် AI engineering ၏ မည်သည့်နေရာတွင် ရှိသနည်း။ LLM (Large Language Model) တစ်ခုတည်းသည် စာသား ထုတ်ပေးနိုင်ရုံသာ ဖြစ်သည် — file မဖတ်နိုင်၊ database မမေးနိုင်၊ API မခေါ်နိုင်ပါ။ ထိုအရည်အချင်းများ ရရှိရန် **tool calling** လိုသည် — model က မည်သည့် function ကို မည်သည့် argument ဖြင့် ခေါ်လိုသည်ကို JSON ဖြင့် ပြောပြီး host app က အမှန်တကယ် execute လုပ်ပေးခြင်း ဖြစ်သည်။

Tool calling ကို app တစ်ခုချင်းစီ ကိုယ်တိုင် implement လုပ်လျှင် tool တစ်ခုကို app တိုင်းအတွက် ပြန်ရေးရသည်။ MCP က ထိုအလွှာကို စံသတ်မှတ်ပေးသည် — tool များကို **MCP server** တစ်ခုတွင် စုရေးပြီး **MCP client** ပါသည့် မည်သည့် host (Claude Desktop, Cursor, ကိုယ်ပိုင် agent) ကမဆို ချိတ်သုံးနိုင်သည်။ Cursor တွင် MCP server config ထည့်လိုက်လျှင် editor ၏ AI assistant သည် ထို server ၏ tool များကို အလိုအလျောက် discover လုပ်ပြီး သုံးနိုင်သည်။ Claude Desktop တွင်လည်း ထိုနည်းတူ ဖြစ်သည်။

ဤ course ၏ နောက်ဆုံးပိုင်း (module 07–08) တွင် LangChain agent နှင့် MCP server ကို ချိတ်ဆက်ပြီး agent ၏ tool-calling loop ကို လက်တွေ့ မြင်ရမည် ဖြစ်သည်။ ထိုအခါ ယခု module တွင် မြင်ခဲ့သည့် မြေပုံသည် အဓိပ္ပာယ် ပြည့်လာမည် — အခြေခံမှ agent အထိ ဆက်တိုက် တည်ဆောက်ထားသော လမ်းကြောင်း ဖြစ်သည်။

## လက်တွေ့ဥပမာ

ဤ module ၏ TypeScript နမူနာသည် `check_environment.ts` ဖြစ်သည်။ အဓိက အပိုင်း ၃ ပိုင်း ပါသည် — Node version check၊ dependency graph ၏ topological sort၊ project mapping။ အောက်ပါ snippet သည် topological sort အပိုင်း ဖြစ်သည် —

```typescript
const DEPENDENCIES: Record<string, string[]> = {
  "00": [],
  "01": ["00"],
  "02": ["01"],
  "03": ["02"],
  "04": ["03"],
  "05": ["04"],
  "06": ["03"],
  "07": ["05"],
  "08": ["06", "07"],
};

function topoOrder(deps: Record<string, string[]>): string[] {
  const done = new Set<string>();
  const order: string[] = [];
  const visit = (id: string, stack: Set<string>) => {
    if (done.has(id)) return;
    if (stack.has(id)) throw new Error(`cycle at module ${id}`);
    stack.add(id);
    for (const pre of deps[id] ?? []) visit(pre, stack);
    stack.delete(id);
    done.add(id);
    order.push(id);
  };
  for (const id of Object.keys(deps).sort()) visit(id, new Set());
  return order;
}

console.log(`ORDER: ${topoOrder(DEPENDENCIES).join(" -> ")}`);
```

ဖိုင်အပြည့်အစုံကို run သည့် command နှင့် တကယ် run ရလဒ် —

```bash
./shared/node_modules/.bin/tsx modules/00_getting_started/check_environment.ts
```

```
NODE: v26.10.0 (required major >= 26) -> OK
PIN: @modelcontextprotocol/sdk@1.32.2 — MCP server/client SDK
PIN: express@5.3.0 — HTTP framework
PIN: zod@3.25.76 — schema validation
PIN: tsx@4.23.16 — TypeScript runner
PIN: typescript@5.9.3 — type checker/compiler
ORDER: 00 -> 01 -> 02 -> 03 -> 04 -> 05 -> 06 -> 07 -> 08
PROJECT: Calculator <- modules 03
PROJECT: Secure Notes <- modules 04,05
PROJECT: Bookfinder <- modules 06,07,08
ENV-CHECK-OK
```

Topological sort ဆိုသည်မှာ dependency ရှိသည့် အရာများကို "prerequisite အရင် ပြီးရမည်" ဟူသော စည်းမျဉ်းဖြင့် စီခြင်း ဖြစ်သည်။ Module 08 သည် 06 နှင့် 07 နှစ်ခုလုံးကို လိုအပ်သဖြင့် နှစ်ခုလုံးပြီးမှသာ စီထဲ ရောက်သည်။ Cycle (A က B ကို လို၊ B က A ကို လို) ရှိလျှင် စီ၍ မရနိုင်သဖြင့် error ပစ်ရမည် — lab ၏ Exercise 2 တွင် ထိုအချက်ကို စစ်သည်။

## သတိထားရမည့်အချက်များ

- **Version drift** — exact pin မသုံးဘဲ `npm install express` ဟု ရေးလျှင် နောက်ဆုံး version ရောက်လာပြီး course code နှင့် API ကွဲနိုင်သည်။ `shared/node_modules` ကိုသာ သုံးရမည်၊ module တစ်ခုချင်း install မလုပ်ရ။
- **PATH ပြဿနာ** — asdf ဖြင့် Node install ထားလျှင် shim path မထည့်ဘဲ terminal အသစ်ဖွင့်တိုင်း `node` command မတွေ့နိုင်သည်။ `export PATH="$HOME/.asdf/shims:$PATH"` ကို session တိုင်းတွင် စစ်ရမည်။
- **Symlink မှားခြင်း** — `code/node_modules` ၏ relative path သည် `../../../shared/node_modules` ဖြစ်ရမည်။ အဆင့် တစ်ခုလွဲလျှင် module resolution ပျက်ပြီး `Cannot find module` error တက်မည်။
- **Module အစဉ် ကျော်ခြင်း** — module 02 ၏ protocol သဘောတရား မသိဘဲ 03 ကို ခုန်ဖတ်လျှင် code ကို ကူးရေးနိုင်သော်လည်း အဘယ်ကြောင့် ထိုသို့ရေးသည်ကို မသိနိုင်ပါ။ Dependency order အတိုင်း ဖတ်ရမည်။
- **Lab ကို ကျော်ခြင်း** — lab.py သည် network မလိုသဖြင့် အလွယ်တကူ ကျော်သွားနိုင်သည်။ သို့သော် lab သည် သဘောတရားကို ကိုယ်တိုင် ရေးစစ်သည့် အပိုင်း ဖြစ်၍ ကျော်လျှင် နားလည်မှု အာမခံချက် ဆုံးရှုံးသည်။

## မိမိကိုယ်ကို စစ်ဆေးခြင်း — Knowledge Check

**မေးခွန်း ၁။** MCP ကို မည်သည့်အဖွဲ့အစည်းက မည်သည့်အချိန်တွင် open-source အဖြစ် ထုတ်ဝေခဲ့သနည်း။
**အဖြေ ၁။** Anthropic က ၂၀၂၄ ခုနှစ် နိုဝင်ဘာတွင် ထုတ်ဝေခဲ့သည်။

**မေးခွန်း ၂။** Course ၏ project ၃ ခုသည် မည်သည့် module များတွင် တည်ဆောက်သနည်း။
**အဖြေ ၂။** Calculator သည် module 03၊ Secure Notes သည် module 04–05၊ Bookfinder သည် module 06–08 တွင် တည်ဆောက်သည်။

**မေးခွန်း ၃။** Module တိုင်း၏ `code/node_modules` သည် အဘယ်ကြောင့် symlink ဖြစ်သနည်း။
**အဖြေ ၃။** Dependency အားလုံးကို `shared/node_modules` တွင် တစ်ကြိမ်တည်း install ထားသဖြင့် module ၉ ခုလုံးက ထိုနေရာမှ မျှသုံးခြင်း ဖြစ်သည်။ Disk နေရာ ချွေတာပြီး version တူညီမှုကို အာမခံသည်။

**မေးခွန်း ၄။** lab.py တွင် third-party package နှင့် network အဘယ်ကြောင့် မသုံးရသနည်း။
**အဖြေ ၄။** Lab သည် မည်သည့် environment တွင်မဆို install မလိုဘဲ ပြန် run နိုင်ရမည် ဖြစ်သဖြင့် standard library သာ သုံးပြီး deterministic ဖြစ်အောင် ရေးထားသည်။

## Technical review notes

- ဤ module ၏ TypeScript script (`check_environment.ts`) ကို Node v26.10.0 + tsx 4.23.16 ဖြင့် run စစ်ပြီး — ရလဒ်တွင် `ENV-CHECK-OK` ပါသည်။ Output ကို run ရလဒ်အတိုင်း ကူးထည့်ထားသည်။
- Version pin များကို `shared/node_modules` အတွင်းရှိ package.json များမှ တိုက်ရိုက် ဖတ်၍ အတည်ပြုထားသည် (express 5.3.0, typescript 5.9.3, tsx 4.23.16)။ SDK 1.32.2 သည် shared workspace ၏ probe run (`PROBE-OK`) ဖြင့် အတည်ပြုပြီး ဖြစ်သည်။
- သမိုင်းအချက်များ (Anthropic 2024 နိုဝင်ဘာ၊ spec versions 2024-11-05 / 2025-03-26 / 2025-06-18၊ JSON-RPC 2.0 ၂၀၁၀) ကို WRITING_RULES ၏ အတည်ပြုပြီး စာရင်းအတိုင်း ရေးထားသည်။
- `check_environment.ts` သည် repo root မှ run ရန် ရေးထားသည် (shared/node_modules ၏ tsx binary ကို သုံးသည်)။ Module 00 တွင် `code/` folder မရှိသဖြင့် tsc project စစ်ဆေးမှု မလိုပါ။
- lab.py ကို Python 3.12.14 ဖြင့် run စစ်ပြီး — `[PASS] All 4/4 exercises passed successfully.` ရသည်။