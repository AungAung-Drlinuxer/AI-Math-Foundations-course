# Module 08 — Building and Deploying MCP with Manus

![Bookfinder deploy map](../../images/ch08_deploy_map.svg)

*Figure — Bookfinder deploy မြေပုံ — Open Library public API မှ Bookfinder MCP server သို့၊ ထို့မှ HTTPS endpoint သို့ deploy လုပ်ပြီး Manus custom plugin နှင့် Cursor `mcp.json` တို့မှ ချိတ်ဆက်ပုံ။*

## ဇာတ်လမ်းအစ

စာကြည့်တိုက်တစ်ခုတွင် စာဖတ်သူတစ်ဦးက "The Lord of the Rings ကို ဘယ်သူရေးခဲ့သလဲ၊ ပထမဆုံး ဘယ်နှစ်မှာ ထုတ်ဝေခဲ့သလဲ" ဟု မေးသည်။ စာကြည့်တိုက်မှူးသည် စာအုပ်သိမ်းထားရာ အခန်းထဲ ကိုယ်တိုင်ဝင်ရှာစရာ မလိုပါ။ စာရင်းဌာန (catalog) ကို စည်းမျဉ်တစ်ခုတည်းဖြင့် မေးမြန်းနိုင်သည် — ခေါင်းစဉ်ပေးလျှင် စာရေးသူ၊ ထုတ်ဝေနှစ်၊ စာရင်းနံပါတ် ပြန်ရသည်။ ဤ course ၏ ယခင် module များတွင် ကျွန်ုပ်တို့သည် ထို "စာကြည့်တိုက်မှူး" ကိုယ်တိုင် တည်ဆောက်ခဲ့ကြသည် — Calculator server (module 03)၊ Secure Notes server (module 04–05)၊ n8n bridge (module 06)၊ LangChain agent (module 07)။ သို့သော် ထို server များအားလုံးသည် မိမိစက်ထဲတွင်သာ အလုပ်လုပ်ခဲ့သည်။

ယခု module တွင် ပြဿနာအသစ် တစ်ခုရှိသည် — မိမိရေးထားသော tool ကို အခြားသူ၏ agent က သုံးနိုင်ရမည်။ Manus ကဲ့သို့ cloud agent service သည် မိမိစက်ထဲရှိ process ကို တိုက်ရိုက်မခေါ်နိုင်ပါ။ Cursor editor သည်လည်း မိမိ server ကို မည်သို့စတင်ရမည်၊ မည်သည့်လိပ်စာသို့ ချိတ်ရမည်ကို သိရန် config ဖိုင်တစ်ခု လိုသည်။ ထို့ကြောင့် ဤ module ၏ ဇာတ်လမ်းမှာ — Bookfinder MCP server ကို တည်ဆောက်ခြင်းမှစ၍ Open Library public API နှင့် ချိတ်ခြင်း၊ container အဖြစ် ထုပ်ပိုးခြင်း၊ HTTPS endpoint သဘောတရား၊ Manus custom plugin အဖြစ် ထည့်သွင်းခြင်း၊ Cursor `mcp.json` ရေးခြင်း၊ နောက်ဆုံးတွင် integration တစ်ခုလုံးကို စစ်ဆေးခြင်းအထိ ဖြစ်သည်။ Server တစ်ခုတည်းကို host မျိုးစုံမှ ချိတ်နိုင်သည့် "write once, connect everywhere" ပုံစံကို လက်တွေ့ မြင်ရမည်။

သင်ခန်းစာကို အောက်ပါအစဉ်အတိုင်း ဖတ်ရမည် —

1. **ဇာတ်လမ်းအစ** — ပြဿနာနှင့် ရည်ရွယ်ချက် (ဤအပိုင်း)။
2. **သမိုင်းနောက်ခံ** — MCP၊ Open Library၊ Manus၊ Cursor တို့၏ နောက်ခံ။
3. **Intuitive Explanation** — စာကြည့်တိုက် ဥပမာဖြင့် အရင်နားလည်ရမည်။
4. **Visual Explanation** — deploy မြေပုံနှင့် sequence diagram ဖြင့် မြင်ရမည်။
5. **Conceptual Foundation** — tool schema၊ JSON-RPC message၊ session စည်းမျဉ်း။
6. **Step-by-Step Examples** — အဆင့်ဆင့် run ရလဒ်များကို လိုက်ကြည့်ရမည်။
7. **AI Connection** — Manus နှင့် Cursor က tool ကို မည်သို့ရွေးသုံးသည်။
8. **လက်တွေ့ဥပမာ** — code အပြည့်နှင့် တကယ် run ရလဒ်။
9. **Knowledge Check** — မိမိကိုယ်တိုင် ပြန်ဖြေရမည်။

## သမိုင်းနောက်ခံ

**MCP (Model Context Protocol)** ကို Anthropic က ၂၀၂၄ ခုနှစ် နိုဝင်ဘာတွင် open-source အဖြစ် ထုတ်ဝေခဲ့သည်။ Spec version များသည် 2024-11-05၊ 2025-03-26၊ 2025-06-18 ဟု ရက်စွဲဖြင့် သတ်မှတ်ထားသည်။ ၂၀၂၅ ခုနှစ်တွင် OpenAI၊ Google DeepMind၊ Microsoft တို့ လက်ခံကျင့်သုံးလာသဖြင့် MCP သည် vendor တစ်ခုတည်း၏ စမ်းသပ်မှုမဟုတ်တော့ဘဲ industry တစ်ခုလုံး၏ ချိတ်ဆက်စံ ဖြစ်လာသည်။ MCP ၏ အောက်ခံ JSON-RPC 2.0 specification သည် ၂၀၁၀ တွင် ပေါ်ထွက်ခဲ့သည် — ဆိုလိုသည်မှာ MCP သည် ဆယ်စုနှစ်တစ်ခုကျော် သက်တမ်းရှိသော message format ပေါ်တွင် တည်ဆောက်ထားခြင်း ဖြစ်သည်။

**Open Library** သည် Internet Archive ၏ စီမံကိန်းတစ်ခု ဖြစ်ပြီး ၂၀၀၆ ခုနှစ်တွင် စတင်ခဲ့သည်။ ရည်ရွယ်ချက်မှာ ထုတ်ဝေခဲ့သမျှ စာအုပ်တိုင်းအတွက် စာမျက်နှာတစ်ခုစီ ဖန်တီးရန် ဖြစ်သည်။ ၎င်း၏ `search.json` API သည် public ဖြစ်ပြီး API key မလိုပါ — ဤအချက်ကြောင့် သင်ယူသူတိုင်း account မဖွင့်ဘဲ လက်တွေ့ စမ်းနိုင်သည်။ ဤ module ၏ live run တွင် `q=the+lord+of+the+rings` ဖြင့် ရှာလျှင် `numFound` 1131 ရပြီး ပထမဆုံးရလဒ်မှာ The Lord of the Rings (J.R.R. Tolkien, 1954, `/works/OL27448W`) ဖြစ်သည်။

**Manus** သည် Butterfly Effect ကုမ္ပဏီ၏ cloud agent service ဖြစ်သည်။ ၂၀၂၃ ခုနှစ်တွင် Monica browser assistant ကို ထုတ်ဝေခဲ့သော အဖွဲ့ပင် ဖြစ်ပြီး ၂၀၂၅ ခုနှစ် မတ်လ ၆ ရက်တွင် Manus ကို invitation-only beta အဖြစ် စတင်ခဲ့သည်။ Manus ဟူသော အမည်သည် လက်တင်ဘာသာတွင် "လက်" ဟု အဓိပ္ပာယ်ရသည် — chatbot ကဲ့သို့ စကားပြန်ပြောရုံသာမက အလုပ်ကို ကိုယ်တိုင်လုပ်ဆောင်ပေးသည့် agent ဖြစ်ကြောင်း ဖော်ပြလိုခြင်း ဖြစ်သည်။ Manus သည် sandboxed cloud environment တွင် အလုပ်လုပ်ပြီး browser၊ code execution၊ file များကို ကိုင်တွယ်နိုင်သည်။ ၎င်း၏ connector system တွင် prebuilt app connector များအပြင် မိမိကိုယ်ပိုင် MCP server ကို custom plugin အဖြစ် URL ဖြင့် ထည့်သွင်းနိုင်သည်။

**Cursor** သည် Anysphere ၏ AI code editor ဖြစ်ပြီး ၂၀၂၅ ခုနှစ် အစောပိုင်းတွင် MCP support ထည့်သွင်းခဲ့သည်။ Cursor ၏ agent သည် `mcp.json` ဖိုင်မှ server စာရင်းကို ဖတ်ပြီး tool များကို discover လုပ်ကာ coding task အတွင်း ခေါ်ယူသုံးနိုင်သည်။ Config ဖိုင်သည် project အလိုက် `.cursor/mcp.json` သို့မဟုတ် machine တစ်ခုလုံးအတွက် `~/.cursor/mcp.json` တွင် ထားနိုင်သည်။

**Figure 1 — Bookfinder deploy pipeline**

```mermaid
flowchart LR
  A["Open Library<br/>search.json (public)"] --> B["Bookfinder MCP<br/>search_books tool"]
  B --> C["Docker container<br/>port 3908"]
  C --> D["HTTPS endpoint<br/>https://…/mcp"]
  D --> E["Manus<br/>custom plugin"]
  D --> F["Cursor<br/>.cursor/mcp.json"]
```

**ပုံရှင်းလင်းချက် (Figure 1):** ဘယ်ဘက်မှ ညာဘက်သို့ ဖတ်ရမည်။ Open Library သည် data ရင်းမြစ် ဖြစ်သည်။ Bookfinder MCP server သည် ထို API ကို `search_books` tool အဖြစ် wrap လုပ်သည်။ Docker container သည် server ကို ပတ်ဝန်းကျင်နှင့်အတူ ထုပ်ပိုးပေးပြီး HTTPS endpoint သည် အပြင်လောကမှ ချိတ်နိုင်သော တံခါး ဖြစ်သည်။ Manus နှင့် Cursor နှစ်ခုလုံးသည် ထို endpoint တစ်ခုတည်းမှ ချိတ်ဆက်သည် — server code ကို host အလိုက် ပြင်စရာမလိုပါ။

## အခြေခံသဘောတရား

### Intuitive Explanation — စာကြည့်တိုက်မှူးနှင့် စာရင်းဌာန

စာကြည့်တိုက်တစ်ခုကို မြင်ယောင်ကြည့်ပါ။ စာဖတ်သူ (agent) သည် စာအုပ်ရှာချင်သည်။ စာအုပ်သိမ်းခန်း (Open Library database) ထဲ ဝင်ရှာလျှင် စည်းမျဉ်းမသိ၍ လမ်းပျောက်နိုင်သည်။ ထို့ကြောင့် စာကြည့်တိုက်မှူး (Bookfinder MCP server) ကို ခံထားသည် — မှူးသည် စာရင်းဌာန၏ မေးမြန်းပုံစံ (search URL format) ကို ကျွမ်းကျင်သည်။ စာဖတ်သူက ခေါင်းစဉ်သာ ပေးရသည်၊ မှူးက မေးခွန်းကို စံပုံစံပြောင်းပြီး (query normalization)၊ စာရင်းဌာနထံ မေးပြီး (API fetch)၊ အဖြေကို ဖတ်ရလွယ်အောင် စီပေးသည် (result formatting)။

ဤ ဥပမာတွင် အရေးကြီးသည့်အချက် သုံးချက်ရှိသည်။ ပထမ — စာဖတ်သူသည် မှူးနှင့်သာ ဆက်ဆံရသဖြင့် စာရင်းဌာန၏ အသေးစိတ်ကို သိစရာမလိုပါ။ ဒုတိယ — မှူးသည် စာရင်းဌာန ပိတ်ထားလျှင် (network ပြတ်လျှင်) မိမိလက်ထဲရှိ နောက်ဆုံးမှတ်တမ်း (fixture) ဖြင့် ဖြေနိုင်သည်။ တတိယ — မှူးတစ်ဦးတည်းကို စာဖတ်သူများစွာ (Manus, Cursor, မိမိ client) က တစ်ပြိုင်နက် မေးနိုင်သည်။ ဤ သုံးချက်သည် MCP server ၏ encapsulation, fallback, multi-host သဘောတရားများပင် ဖြစ်သည်။

### Visual Explanation — deploy မြေပုံနှင့် message စီးဆင်းပုံ

အပေါ်ဆုံးရှိ SVG plate သည် deploy မြေပုံကို ပြသည် — Open Library API၊ Bookfinder MCP၊ Deploy (HTTPS endpoint) ဟူသော အလွှာသုံးခုနှင့် Manus, Cursor ဟူသော host နှစ်ခု။ Figure 1 ၏ flowchart သည် ထိုမြေပုံကို အဆင့်လိုက် ပြန်စီထားခြင်း ဖြစ်သည်။ အောက်ပါ Figure 2 သည်ကား host တစ်ခုမှ tool call တစ်ခု ပြီးဆုံးအထိ message များ မည်သို့စီးဆင်းသည်ကို ပြသည်။

**Figure 2 — search_books call တစ်ခု၏ sequence**

```mermaid
sequenceDiagram
  participant H as Host (Manus / Cursor / demo client)
  participant S as Bookfinder MCP server
  participant O as Open Library API
  H->>S: initialize (POST /mcp)
  S-->>H: capabilities + mcp-session-id
  H->>S: tools/list
  S-->>H: search_books (inputSchema)
  H->>S: tools/call {query, limit}
  S->>O: GET search.json?q=…&limit=…&fields=…
  O-->>S: numFound + docs[]
  S-->>H: content[{type:"text", text:"Found …"}]
```

**ပုံရှင်းလင်းချက် (Figure 2):** Host သည် `initialize` ဖြင့် session စတင်ပြီး server ထံမှ `mcp-session-id` ရသည်။ ထို့နောက် `tools/list` ဖြင့် tool စာရင်းနှင့် schema ကို discover လုပ်သည်။ `tools/call` ရောက်သောအခါ server က Open Library ကို GET request ဖြင့် မေးပြီး ရလဒ်ကို text content အဖြစ် ပြန်ပို့သည်။ HTTP request တိုင်းသည် JSON-RPC 2.0 message တစ်ခုစီ ဖြစ်သည်။

### Conceptual Foundation — tool schema၊ URL၊ session စည်းမျဉ်း

**Tool ၏ သတ်မှတ်ချက်။** MCP SDK v1 တွင် `registerTool(name, config, handler)` ဖြင့် tool တစ်ခု ထည့်သည်။ `inputSchema` သည် zod schema ဖြစ်ပြီး SDK က JSON Schema အဖြစ် ပြောင်းပေးသည် —

```json
{
  "name": "search_books",
  "description": "Search books via the Open Library public API (no API key). Returns title, author, first publish year and work key.",
  "inputSchema": {
    "type": "object",
    "properties": {
      "query": { "type": "string" },
      "limit": { "type": "number" }
    },
    "required": ["query"]
  }
}
```

`query` သည် မဖြစ်မနေ လိုအပ်ပြီး `limit` သည် optional ဖြစ်သည်။ Handler ၏ ပြန်ရလဒ်သည် `{ content: [{ type: "text", text: "…" }] }` ပုံစံ ဖြစ်ရမည်။

**URL တည်ဆောက်ပုံ။** Open Library search endpoint သည် —

```text
https://openlibrary.org/search.json?q=<encoded-query>&limit=<n>&fields=title,author_name,first_publish_year,key
```

`fields` parameter ဖြင့် လိုအပ်သော field များကိုသာ တောင်းသဖြင့် response သေးငယ်ပြီး မြန်သည်။ Query ကို URL-encode လုပ်ရမည် — ဥပမာ `the lord of the rings` သည် `the%20lord%20of%20the%20rings` ဖြစ်သွားသည်။ `limit` ကို 1 မှ 20 အတွင်း clamp လုပ်ထားခြင်းဖြင့် API အပေါ် ဝန်မပိစေရန် ထိန်းသည်။

**Session စည်းမျဉ်း။** MCP server instance တစ်ခုသည် transport တစ်ခုနှင့်သာ connect နိုင်သည်။ ထို့ကြောင့် HTTP session အသစ်တိုင်းအတွက် `buildServer()` factory ဖြင့် instance အသစ် ဖန်တီးရမည် — probe-verified ပုံစံအတိုင်း ဖြစ်သည်။ Session တစ်ခုကို transport နှစ်ခုနှင့် ချိတ်လျှင် `Already connected to a transport` error တက်သည်။

**Fixture fallback။** Network မရသည့်အခါ live run မပြတ်စေရန် တကယ့် live response မှ ကူးယူထားသော fixture JSON ကို ပြန်သုံးသည်။ ရလဒ်တွင် `source: live` သို့မဟုတ် `source: fixture` ဟု ဖော်ပြထားသဖြင့် စမ်းသပ်သူသည် မည်သည့်လမ်းကြောင်းမှ ရလဒ်ထွက်ကြောင်း ခွဲခြားသိနိုင်သည်။

### Step-by-Step Examples — အဆင့်ဆင့် run ရလဒ်များ

**အဆင့် ၁ — query normalization နှင့် URL တည်ဆောက်ခြင်း။** `lab.py` ၏ exercise_1 သည် whitespace များကို ဖယ်ပြီး URL ဆောက်ပုံကို စစ်သည်။ တကယ် run ရလဒ် —

```text
normalize_query('  the   lord of  the rings ') -> 'the lord of the rings'
clamp_limit(0)=1, clamp_limit(100)=20, clamp_limit(3.7)=3
build_search_url -> https://openlibrary.org/search.json?q=the%20lord%20of%20the%20rings&limit=3&fields=title,author_name,first_publish_year,key
```

**အဆင့် ၂ — response parsing။** Open Library ၏ JSON response မှ `numFound` နှင့် `docs` ကို ထုတ်ယူသည်။ Fixture ဖြင့် run ရလဒ် —

```text
fixture numFound = 1131, docs kept = 3
first book = The Lord of the Rings / /works/OL27448W / 1954
limit=2 caps docs to 2; malformed docs skipped; non-object payload rejected
```

**အဆင့် ၃ — HTTP server ကို in-process စတင်ပြီး client ဖြင့် ချိတ်ခြင်း။** Port 3908 တွင် start → connect → listTools။ တကယ် run ရလဒ် —

```text
[demo] bookfinder HTTP listening on 127.0.0.1:3908
[demo] connected, session: ec5041c5-4d28-41bd-a688-d78100e12c61
[demo] TOOLS: search_books
```

**အဆင့် ၄ — tool call နှင့် live API ရလဒ်။** `search_books` ကို `query: "the lord of the rings", limit: 3` ဖြင့် ခေါ်သောအခါ —

```text
[demo] RESULT:
Found 1131 books (source: live). Top 3:
1. The Lord of the Rings — J.R.R. Tolkien (1954) [/works/OL27448W]
2. The Fellowship of the Ring — J.R.R. Tolkien (1954) [/works/OL27513W]
3. The Two Towers — J.R.R. Tolkien (1954) [/works/OL27479W]
```

ဒုတိယ call (`harry potter`, limit 2) ၏ ရလဒ် —

```text
[demo] RESULT 2:
Found 4105 books (source: live). Top 2:
1. Harry Potter and the Philosopher's Stone — J. K. Rowling (1997) [/works/OL82563W]
2. Harry Potter and the Chamber of Secrets — J. K. Rowling (1998) [/works/OL82537W]
```

**အဆင့် ၅ — container အဖြစ် run ခြင်း။** Dockerfile ဖြင့် image build ပြီး container run လျှင် host မှ client က ချိတ်နိုင်သည်။ တကယ် run ရလဒ် —

```text
[container] connected to http://127.0.0.1:3908/mcp
[container] TOOLS: search_books
[container] RESULT:
Found 1131 books (source: live). Top 2:
1. The Lord of the Rings — J.R.R. Tolkien (1954) [/works/OL27448W]
2. The Fellowship of the Ring — J.R.R. Tolkien (1954) [/works/OL27513W]
[container] BOOKFINDER-CONTAINER-OK
```

## နည်းလမ်း နှိုင်းယှဉ်ချက်

Bookfinder server ကို ချိတ်ဆက်နိုင်သည့် နည်းလမ်းများကို အောက်ပါ table တွင် နှိုင်းယှဉ်ထားသည် —

| နည်းလမ်း | Transport | ဘယ်နေရာမှာ run သလဲ | Host ဘယ်သူလဲ | ကန့်သတ်ချက် |
|---|---|---|---|---|
| Local STDIO | STDIO | မိမိစက် (child process) | Cursor, Claude Desktop, custom client | စက်တစ်ခုတည်း၊ process တစ်ခုတည်း |
| Local HTTP demo | Streamable HTTP | မိမိစက် port 3908 | မိမိ client, local agent | Network အပြင်ဘက်မှ မရောက်နိုင် |
| Docker + HTTPS remote | Streamable HTTP | cloud server / container platform | Manus, Cursor, မည်သည့် MCP host မဆို | HTTPS, auth, uptime တာဝန်ယူရမည် |
| Manus custom plugin | Streamable HTTP (remote URL) | မိမိ deploy ထားသော server | Manus cloud agent | Manus account လိုသည်၊ URL သည် public HTTPS ဖြစ်ရမည် |

Local STDIO သည် သင်ယူရန် အလွယ်ဆုံး ဖြစ်သည်။ Remote deploy သည် အသုံးဝင်ဆုံး ဖြစ်သော်လည်း လုံခြုံရေးတာဝန် ပိုကြီးသည်။ ဤ module တွင် နှစ်မျိုးလုံးကို code ဖြင့် ပြထားသည်။

## AI နှင့် ဆက်စပ်မှု (AI Connection)

LLM agent တစ်ခု၏ အလုပ်လုပ်ပုံမှာ — model က မေးခွန်းကို ဖတ်ပြီး မိမိသုံးနိုင်သော tool စာရင်းထဲမှ သင့်တော်သည့် tool ကို ရွေးကာ argument များ ရေးပြီး ခေါ်ရန် ဆုံးဖြတ်သည်။ ထို "tool စာရင်း" မည်သို့ရောက်လာသနည်း — MCP host က server နှင့် `initialize` လုပ်ပြီး `tools/list` ဖြင့် ဆွဲယူလာခြင်း ဖြစ်သည်။ Bookfinder ၏ `search_books` description တွင် "Search books via the Open Library public API" ဟု ရေးထားသဖြင့် model က စာအုပ်ရှာခိုင်းသော task တွင် ဤ tool ကို ရွေးမည်။ Description သည် model အတွက် လမ်းညွှန်စာ ဖြစ်သောကြောင့် တိကျစွာ ရေးရန် အရေးကြီးသည်။

Manus တွင် ဤဖြစ်စဉ်သည် cloud ၌ ဖြစ်ပွားသည် — Manus agent သည် မိမိထည့်ထားသော custom plugin URL သို့ ချိတ်ပြီး tool များကို စာရင်းသွင်းကာ task အတွင်း အလိုအလျောက် ခေါ်သည်။ Cursor တွင်မူ editor ၏ agent mode က `mcp.json` မှ server များကို ဖတ်ပြီး coding task အတွင်း tool သုံးခွင့် တောင်းသည်။ Host နှစ်ခုလုံးအတွက် server ဘက်မှ ပြင်ဆင်စရာ မရှိပါ — protocol တူညီသောကြောင့် ဖြစ်သည်။ ဤအချက်သည် MCP ၏ အဓိကတန်ဖိုး ဖြစ်သည် — function calling ကဲ့သို့ vendor-specific ပုံစံဖြင့် ရေးထားလျှင် host တစ်ခုပြောင်းတိုင်း ပြန်ရေးရမည်၊ MCP ဖြင့်ရေးလျှင် တစ်ကြိမ်တည်း ရေးပြီး နေရာတိုင်း ချိတ်နိုင်သည်။

Module 07 တွင် LangChain agent ဖြင့် Bookfinder ကို ခေါ်ခဲ့ပြီး ဖြစ်သည်။ ယခု module ၏ deploy ပြီး server ကို ထို agent ကပင် remote URL ဖြင့် ချိတ်နိုင်သည် — `MultiServerMCPClient` ၏ config တွင် `url` ပြောင်းထည့်ရုံသာ ဖြစ်သည်။

## လက်တွေ့ဥပမာ

အောက်ပါ code သည် `code/src/server.ts` ၏ အပြည့်အစုံ ဖြစ်သည် — Bookfinder server factory —

```typescript
import { McpServer } from "@modelcontextprotocol/sdk/server/mcp.js";
import { z } from "zod";
import { searchBooks, formatBooks, normalizeQuery, clampLimit } from "./bookfinder.js";

// One McpServer instance per session — a Protocol cannot connect twice.
export function buildServer(): McpServer {
  const server = new McpServer({ name: "bookfinder", version: "1.0.0" });
  server.registerTool(
    "search_books",
    {
      description:
        "Search books via the Open Library public API (no API key). Returns title, author, first publish year and work key.",
      inputSchema: { query: z.string(), limit: z.number().optional() },
    },
    async ({ query, limit }) => {
      const q = normalizeQuery(query);
      if (q === "") {
        return { content: [{ type: "text", text: "Query must not be empty." }], isError: true };
      }
      const lim = clampLimit(limit ?? 5);
      const { numFound, books, source } = await searchBooks(q, lim);
      const text = `Found ${numFound} books (source: ${source}). Top ${books.length}:\n${formatBooks(books)}`;
      return { content: [{ type: "text", text }] };
    },
  );
  return server;
}
```

HTTP host (`code/src/http_server.ts`) ၏ အဓိကအပိုင်း — session အသစ်တိုင်းအတွက် `buildServer()` ကို ခေါ်သည် —

```typescript
const app = express();
app.use(express.json()); // must be registered before routes
const transports: Record<string, StreamableHTTPServerTransport> = {};

app.post("/mcp", async (req, res) => {
  const sessionId = req.headers["mcp-session-id"] as string | undefined;
  let transport: StreamableHTTPServerTransport;
  if (sessionId && transports[sessionId]) {
    transport = transports[sessionId];
  } else if (!sessionId && req.body?.method === "initialize") {
    const server = buildServer(); // one instance per session
    transport = new StreamableHTTPServerTransport({
      sessionIdGenerator: () => crypto.randomUUID(),
      onsessioninitialized: (sid) => { transports[sid] = transport; },
    });
    transport.onclose = () => {
      if (transport.sessionId) delete transports[transport.sessionId];
    };
    await server.connect(transport);
  } else {
    res.status(400).json({ error: "bad session" });
    return;
  }
  await transport.handleRequest(req, res, req.body);
});
```

Run နည်းနှင့် တကယ် run ရလဒ် (live Open Library API) —

```bash
cd modules/08_deploy_with_manus/code
npx tsc --noEmit   # error 0
npx tsx src/demo.ts
```

```text
[demo] bookfinder HTTP listening on 127.0.0.1:3908
[demo] connected, session: ec5041c5-4d28-41bd-a688-d78100e12c61
[demo] TOOLS: search_books
[demo] RESULT:
Found 1131 books (source: live). Top 3:
1. The Lord of the Rings — J.R.R. Tolkien (1954) [/works/OL27448W]
2. The Fellowship of the Ring — J.R.R. Tolkien (1954) [/works/OL27513W]
3. The Two Towers — J.R.R. Tolkien (1954) [/works/OL27479W]
[demo] RESULT 2:
Found 4105 books (source: live). Top 2:
1. Harry Potter and the Philosopher's Stone — J. K. Rowling (1997) [/works/OL82563W]
2. Harry Potter and the Chamber of Secrets — J. K. Rowling (1998) [/works/OL82537W]
[demo] BOOKFINDER-DEMO-OK
```

STDIO demo (`npx tsx src/stdio_demo.ts`) ၏ တကယ် run ရလဒ် —

```text
bookfinder stdio server ready
[stdio] TOOLS: search_books
[stdio] RESULT:
Found 1131 books (source: live). Top 2:
1. The Lord of the Rings — J.R.R. Tolkien (1954) [/works/OL27448W]
2. The Fellowship of the Ring — J.R.R. Tolkien (1954) [/works/OL27513W]
[stdio] BOOKFINDER-STDIO-OK
```

Deploy အတွက် Dockerfile (`code/Dockerfile`) —

```dockerfile
FROM node:26-slim
WORKDIR /app
COPY package.json ./
RUN npm install --omit=dev
COPY tsconfig.json ./
COPY src ./src
ENV PORT=3908
EXPOSE 3908
CMD ["npx", "tsx", "src/http_server.ts"]
```

Build နှင့် run ကို တကယ် စစ်ခဲ့သည် — `docker build -t bookfinder-mcp .` အောင်မြင်ပြီး (image size 527MB)၊ `docker run -d -p 3908:3908 bookfinder-mcp` ပြီးလျှင် container ထဲမှ server သည် live API ဖြင့် အလုပ်လုပ်ကြောင်း အထက်ပါ container client ရလဒ်တွင် တွေ့ရသည်။ Production တွင် port 3908 ၏ ရှေ့၌ HTTPS reverse proxy (သို့) platform TLS ထားရမည် — Manus ကဲ့သို့ cloud host များသည် `https://` URL ကိုသာ လက်ခံသည်။

Manus တွင် custom plugin ထည့်သွင်းပုံ (official documentation အရ) —

1. Manus တွင် **Settings → Integrations → Custom MCP Servers** သို့ သွားပြီး **Add Server** ကို နှိပ်ပါ (Connectors view တွင်မူ **Create → Add MCP by URL**)။
2. **Server name** တွင် `Bookfinder` ဟု ရေးပါ။
3. **Server URL** တွင် deploy ပြီး endpoint ဥပမာ `https://bookfinder.example.com/mcp` ကို ထည့်ပါ။
4. Authentication လိုအပ်လျှင် Bearer token ကို သတ်မှတ်ပါ — ဤ Bookfinder သည် public data ဖြစ်၍ auth မထည့်ဘဲ စမ်းနိုင်သည်။
5. Manus က connection ကို စစ်ပြီး tool စာရင်း (`search_books`) ကို ပြလိမ့်မည်။ ထို့နောက် task တစ်ခုတွင် "The Lord of the Rings ၏ ပထမဆုံးထုတ်ဝေနှစ်ကို ရှာပါ" ဟု ခိုင်းလျှင် agent သည် tool ကို ခေါ်သုံးမည်။

Cursor တွင် ချိတ်ဆက်ပုံ — project root ၌ `.cursor/mcp.json` ဖန်တီးပါ (machine တစ်ခုလုံးအတွက်မူ `~/.cursor/mcp.json`) —

```json
{
  "mcpServers": {
    "bookfinder": {
      "url": "https://bookfinder.example.com/mcp"
    }
  }
}
```

Local STDIO ဖြင့် စမ်းလိုလျှင် `url` အစား `command` ပုံစံ သုံးနိုင်သည် —

```json
{
  "mcpServers": {
    "bookfinder": {
      "command": "node",
      "args": ["--import", "tsx", "src/stdio_server.ts"],
      "env": {}
    }
  }
}
```

Cursor Settings ၏ MCP section တွင် server status နှင့် tool စာရင်း ပေါ်လာမည်။ Agent mode တွင် စာအုပ်ရှာခိုင်းလျှင် `search_books` ကို ခေါ်မည်။ Auth လိုသော remote server အတွက် `headers` field ဖြင့် `Authorization: Bearer …` ထည့်နိုင်သည် — token စစ်စစ်ကို ဖိုင်ထဲ မရေးဘဲ environment မှ ထည့်သွင်းသင့်သည်။

## သတိထားရမည့်အချက်များ

- **Session reuse မလုပ်ရ။** Server instance တစ်ခုကို session နှစ်ခုအတွက် ပြန်သုံးလျှင် `Already connected to a transport` error တက်သည်။ `initialize` ရောက်တိုင်း `buildServer()` အသစ် ဖန်တီးရမည်။
- **`express.json()` ကို route များမတိုင်မီ register လုပ်ရမည်။** မလုပ်လျှင် `req.body` သည် undefined ဖြစ်ပြီး `initialize` detection ပျက်ကာ session မစတင်နိုင်ပါ။
- **STDIO server တွင် `console.log` မသုံးရ။** Stdout သည် protocol channel ဖြစ်သည် — log စာကြောင်းတစ်ကြောင်း ညစ်ညမ်းသွားလျှင် JSON-RPC parse ပျက်သည်။ `console.error` (stderr) သာ သုံးရမည်။ ဤ module ၏ `stdio_server.ts` တွင် ထိုစည်းမျဉ်းကို လိုက်နာထားသည်။
- **Fixture fallback ကို အမြဲမမှီခိုရ။** Fallback သည် သင်ယူမှုနှင့် offline demo အတွက်သာ ဖြစ်သည်။ `source: fixture` ပါလာလျှင် network ပြတ်နေကြောင်း သတိပြုရမည် — production တွင် error handling နှင့် retry သီးခြား ထည့်သင့်သည်။
- **Public API ကို ယဉ်ကျေးစွာ သုံးရမည်။** `limit` ကို clamp လုပ်ခြင်း၊ `fields` ဖြင့် လိုအပ်သည်ကိုသာ တောင်းခြင်း၊ timeout (15 စက္ကန့်) ထားခြင်းတို့သည် Open Library ၏ ဝန်ကို လျှော့ချသည်။ Rate limit ခံရလျှင် ခဏစောင့်ပြီး ပြန်ကြိုးစားရမည်။
- **Remote deploy တွင် HTTPS မဖြစ်မနေ လိုသည်။** Manus သည် public HTTPS URL ကိုသာ လက်ခံသည်။ HTTP plain ဖြင့် deploy လျှင် cloud host များ ချိတ်၍မရပါ။
- **Credential ကို code ထဲ မထည့်ရ။** Auth လိုလာလျှင် `process.env` မှ ဖတ်ရမည်။ ဤ Bookfinder သည် API key မလိုသောကြောင့် credential မပါသော်လည်း ပုံစံမှန်ကို ယခင် module များအတိုင်း ဆက်ထိန်းရမည်။
- **Config ဖိုင်၏ schema ကို စစ်ရမည်။** `mcp.json` တွင် entry တစ်ခုလျှင် `url` သို့မဟုတ် `command` တစ်ခုတည်းသာ ရှိရမည် — နှစ်ခုလုံးထည့်လျှင် host က မည်သို့ချိတ်ရမည် မသိတော့ပါ။ Lab ၏ exercise_4 သည် ဤစည်းမျဉ်းကို စစ်သည်။

## မိမိကိုယ်ကို စစ်ဆေးခြင်း — Knowledge Check

**မေးခွန်း ၁။** Manus သည် မိမိစက်ထဲရှိ STDIO server ကို တိုက်ရိုက်ခေါ်၍ မရသောအခါ မည်သို့ချိတ်ဆက်ရမည်နည်း။
**အဖြေ ၁။** Server ကို HTTPS endpoint အဖြစ် deploy လုပ်ပြီး Manus ၏ Custom MCP Servers တွင် remote URL ထည့်ရမည်။ Manus သည် cloud agent ဖြစ်၍ public HTTPS URL မှသာ ချိတ်နိုင်သည်။

**မေးခွန်း ၂။** HTTP session အသစ်တိုင်းအတွက် `buildServer()` အသစ် ဖန်တီးရသည့် အကြောင်းရင်းမှာ အဘယ်နည်း။
**အဖြေ ၂။** MCP server instance တစ်ခုသည် transport တစ်ခုနှင့်သာ connect နိုင်သောကြောင့် ဖြစ်သည်။ Instance တစ်ခုကို transport နှစ်ခုနှင့် ချိတ်လျှင် `Already connected to a transport` error တက်သည်။

**မေးခွန်း ၃။** Open Library API ကို ခေါ်ရာတွင် `fields=title,author_name,first_publish_year,key` ထည့်ရသည့် အကျိုးကျေးဇူးမှာ အဘယ်နည်း။
**အဖြေ ၃။** လိုအပ်သော field များကိုသာ ပြန်တောင်းသဖြင့် response size သေးငယ်ပြီး မြန်ဆန်သည်။ API ၏ ဝန်ကိုလည်း လျှော့ချပေးသည်။

**မေးခွန်း ၄။** Cursor ၏ `.cursor/mcp.json` တွင် remote server နှင့် local server ကို မည်သို့ခွဲခြားရေးသနည်း။
**အဖြေ ၄။** Remote server အတွက် `url` field (HTTPS endpoint) သုံးသည်။ Local server အတွက် `command` နှင့် `args` field များ သုံးသည်။ Entry တစ်ခုတွင် နှစ်မျိုးလုံး တစ်ပြိုင်နက် မထည့်ရပါ။

## Technical review notes

- **စစ်ဆေးခဲ့သည့် version များ (2026-12-17)** — Node v26.10.0၊ `@modelcontextprotocol/sdk` 1.32.2၊ `express` 5.3.0၊ `zod` 3.25.76၊ `tsx` 4.23.16၊ `typescript` 5.9.3။ Shared workspace ၏ `node_modules` ကို symlink ဖြင့် သုံးထားသည်။
- **Live API စစ်ဆေးမှု** — Open Library `search.json` ကို တကယ်ခေါ်ခဲ့သည်။ `q=the+lord+of+the+rings&limit=3` → `numFound` 1131၊ ပထမ doc: The Lord of the Rings, J.R.R. Tolkien, 1954, `/works/OL27448W`။ `q=harry+potter&limit=2` → `numFound` 4105၊ ပထမ doc: Harry Potter and the Philosopher's Stone, J. K. Rowling, 1997, `/works/OL82563W`။ HTTP demo (port 3908, in-process start → client run → close)၊ STDIO demo၊ Docker container run သုံးခုလုံး live ရလဒ်ဖြင့် အောင်မြင်သည်။
- **Fixture fallback** — network မရသည့်အခါအတွက် live response မှ ကူးထားသော fixture ကို `bookfinder.ts` နှင့် `lab.py` နှစ်ခုလုံးတွင် ထည့်ထားသည်။ ရလဒ်တွင် `source` field ဖြင့် live/fixture ခွဲခြားဖော်ပြသည်။ Lab သည် network လုံးဝမသုံးပါ။
- **Docker စစ်ဆေးမှု** — `docker build -t bookfinder-mcp .` အောင်မြင် (Docker 29.10.2, image 527MB)၊ container run ပြီး MCP client ဖြင့် tool call အောင်မြင်ခဲ့သည်။ HTTPS termination ကို local တွင် မစစ်ခဲ့ပါ — production တွင် reverse proxy သို့မဟုတ် platform TLS လိုအပ်ကြောင်း သဘောတရားအဖြစ်သာ ဖော်ပြထားသည်။
- **Manus UI မစစ်နိုင်ပါ** — Manus account မရှိသောကြောင့် custom plugin ထည့်သွင်းသည့် UI အဆင့်များကို ကိုယ်တိုင် မစစ်ဆေးနိုင်ခဲ့ပါ။ အဆင့်များကို Manus official documentation (`manus.im/docs/integrations/custom-mcp`, `manus.im/features/connectors`) အရ ရေးထားသည်။ UI သည် version အလိုက် ပြောင်းလဲနိုင်သည်။
- **Cursor UI မစစ်နိုင်ပါ** — Cursor editor ကို ဤ environment တွင် မတပ်ဆင်ထားသောကြောင့် `mcp.json` config ကို editor ၏ MCP panel ဖြင့် ကိုယ်တိုင် မစစ်ခဲ့ပါ။ Config schema ကို lab ၏ exercise_4 ဖြင့် စစ်ထားပြီး format သည် Cursor official documentation ၏ `mcpServers` ပုံစံအတိုင်း ဖြစ်သည်။ Cursor ၏ MCP support စတင်သည့် အတိအကျ version ကို မစစ်နိုင်ခဲ့ပါ။
- **သမိုင်းအချက် ရင်းမြစ်များ** — MCP ထုတ်ဝေမှု (Anthropic, 2024 နိုဝင်ဘာ) နှင့် spec version များသည် course ၏ probe-verified အချက်များ ဖြစ်သည်။ Manus launch (2025 မတ် 6, Butterfly Effect, invitation-only beta) ကို Wikipedia နှင့် MIT Technology Review (2025 မတ် 11) ဖော်ပြချက်များဖြင့် တိုက်ဆိုင်စစ်ခဲ့သည်။ Open Library သည် Internet Archive ၏ ၂၀၀၆ စီမံကိန်း ဖြစ်သည်။
- **Code output အားလုံး** သည် ဤစက်တွင် တကယ် run ခဲ့သော ရလဒ်များ ဖြစ်သည် — ခန့်မှန်းထားသော output မပါပါ။ Session ID သည် run တိုင်း ပြောင်းသော UUID ဖြစ်သည်။
