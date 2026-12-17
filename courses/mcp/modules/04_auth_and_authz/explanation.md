# Module 04 — Authentication & Authorization: Secure Notes MCP Server ကို ကာကွယ်ခြင်း

![JWT ၏ header/payload/signature နှင့် scope စစ်ဆေးမှု](../../images/ch04_jwt_scopes.svg)

*Figure — JWT token ၏ အပိုင်းသုံးပိုင်းနှင့် scope အလိုက် ခွင့်ပြု/ငြင်းပယ် ဆုံးဖြတ်ချက်။*

## ဇာတ်လမ်းအစ

Module 03 တွင် notes server ကို တည်ဆောက်ခဲ့ပြီး tools, resources, prompts အားလုံး အလုပ်လုပ်ကြောင်း စစ်ဆေးခဲ့သည်။ ထို server ကို Streamable HTTP transport ဖြင့် network ပေါ်သို့ တင်လိုက်သည့်အခါ ပြဿနာတစ်ခု ပေါ်လာသည် — network ထဲရှိ မည်သူမဆို `add_note` tool ကို ခေါ်နိုင်သည်။ မိမိ၏ ကိုယ်ပိုင်မှတ်စုများကို စိတ်ကြိုက်ရေးခြင်း၊ ဖျက်ခြင်းများကို မည်သူကမျှ မတားဆီးနိုင်တော့ပါ။ Server ၏ တံခါးသည် ဖွင့်ထားပြီး သော့မရှိသော တံခါး ဖြစ်နေသည်။

ဤပြဿနာကို ဖြေရှင်းရန် မေးခွန်းနှစ်ခု ခွဲခြားရမည်။ ပထမမေးခွန်း — **ခေါ်ဆိုနေသူသည် မည်သူနည်း**။ ဤမေးခွန်းကို ဖြေခြင်းသည် Authentication (မည်သူဟု စစ်ဆေးခြင်း) ဖြစ်သည်။ ဒုတိယမေးခွန်း — **ထိုသူသည် ဘာလုပ်ပိုင်ခွင့်ရှိသနည်း**။ ဤမေးခွန်းကို ဖြေခြင်းသည် Authorization (လုပ်ပိုင်ခွင့် စစ်ဆေးခြင်း) ဖြစ်သည်။ ဤ module တွင် Secure Notes MCP server project ကို JWT (JSON Web Token) ဖြင့် ကာကွယ်မည်။ HS256 algorithm ဖြင့် sign ထားသော token များ၊ `notes:read` နှင့် `notes:write` scope နှစ်မျိုး၊ 401 နှင့် 403 response code များ၏ ကွာခြားချက်ကို လက်တွေ့ တည်ဆောက်မည်။

သင်ခန်းစာကို အောက်ပါအစဉ်အတိုင်း ဖတ်ရမည် —

1. **ဇာတ်လမ်းအစ** — ပြဿနာနှင့် ရည်ရွယ်ချက်ကို သိရမည် (ဤအပိုင်း)။
2. **သမိုင်းနောက်ခံ** — JWT၊ OAuth၊ HTTP status code များ၏ ဇာစ်မြစ်ကို နားလည်ရမည်။
3. **Intuitive Explanation** — ဟိုတယ် key card ဥပမာဖြင့် အရင် နားလည်ရမည်။
4. **Visual Explanation** — ပုံနှင့် diagram ဖြင့် မြင်ရမည်။
5. **Conceptual Foundation** — JWT ဖွဲ့စည်းပုံ၊ claim၊ scope ကို တိကျစွာ လေ့လာရမည်။
6. **Step-by-Step Examples** — token sign/verify နှင့် 401/403 ကို အဆင့်ဆင့် စမ်းရမည်။
7. **AI Connection** — agent များနှင့် remote server ချိတ်ဆက်မှုတွင် အဘယ်ကြောင့် အရေးကြီးသည်ကို ချိတ်ဆက်ရမည်။
8. **Knowledge Check** — မိမိကိုယ်တိုင် ပြန်ဖြေရမည်။

## သမိုင်းနောက်ခံ

**HTTP status code များ (1999)** — HTTP/1.1 specification RFC 2616 တွင် 401 Unauthorized နှင့် 403 Forbidden ကို သတ်မှတ်ခဲ့သည်။ 401 သည် "မည်သူဟု မသိရသေး" ဟု အဓိပ္ပာယ်ရပြီး 403 သည် "မည်သူဟု သိသော်လည်း ခွင့်မပြု" ဟု အဓိပ္ပာယ်ရသည်။ RFC 7235 (2014) က HTTP authentication framework ကို ပြန်လည်တိကျစွာ ရေးသားခဲ့သည်။

**OAuth 2.0 (2012)** — IETF ၏ RFC 6749 (editor D. Hardt) သည် authorization framework ကို သတ်မှတ်ခဲ့သည်။ RFC 6750 (M. Jones, D. Hardt) က Bearer token အသုံးပြုနည်းကို သတ်မှတ်ခဲ့ပြီး `Authorization: Bearer <token>` header ပုံစံသည် ထိုစာတမ်းမှ ဆင်းသက်လာသည်။ Scope ဟူသော အယူအဆ — token တစ်ခု၏ လုပ်ပိုင်ခွင့်ကို အကျယ်အဝန်း ကန့်သတ်ခြင်း — သည်လည်း OAuth 2.0 ၏ အဓိက အစိတ်အပိုင်း ဖြစ်သည်။

**JWT (2015)** — RFC 7519 (M. Jones, J. Bradley, N. Sakimura) သည် JSON Web Token ကို သတ်မှတ်ခဲ့သည်။ Claim များကို JSON ဖြင့် ရေးပြီး signature ဖြင့် ကာကွယ်သည့် ကျစ်လျစ်သော format ဖြစ်သည်။ Signature အတွက် JWS (RFC 7515) ကို အသုံးပြုသည်။ HS256 သည် HMAC-SHA256 ဖြင့် sign သည့် algorithm ဖြစ်သည်။

**JSON-RPC 2.0 (2010)** — MCP ၏ message format သည် ၂၀၁၀ တွင် ပေါ်ထွက်ခဲ့သော JSON-RPC 2.0 specification ဖြစ်သည်။

**MCP (2024–2025)** — Anthropic က MCP ကို ၂၀၂၄ ခုနှစ် နိုဝင်ဘာတွင် open-source အဖြစ် ထုတ်ဝေခဲ့သည်။ ၂၀၂၅ ခုနှစ်တွင် OpenAI၊ Google DeepMind၊ Microsoft တို့ လက်ခံကျင့်သုံးလာသည်။ Spec version 2024-11-05 တွင် HTTP transport ၏ authorization ကို အကျဉ်းချုံးသာ ဖော်ပြခဲ့သည်။ 2025-03-26 version တွင် OAuth 2.1 အခြေခံ authorization framework ကို ထည့်သွင်းခဲ့ပြီး 2025-06-18 version တွင် MCP server များကို OAuth resource server အဖြစ် သတ်မှတ်ခဲ့သည်။ ဤ module ၏ HS256 demo သည် ထို framework ၏ သဘောတရားကို နားလည်ရန် ရိုးရှင်းစွာ တည်ဆောက်ထားသော course-local ဥပမာ ဖြစ်သည်။

## အခြေခံသဘောတရား

### Intuitive Explanation — ဟိုတယ် key card ဖြင့် နားလည်ခြင်း

ဟိုတယ်တစ်ခုသို့ ဧည့်သည်ရောက်လာသည်။ Front desk တွင် passport စစ်ဆေးပြီး မည်သူဟု အတည်ပြုသည် — ဤအဆင့်သည် **Authentication** ဖြစ်သည်။ ထို့နောက် key card တစ်ခု ထုတ်ပေးသည်။ ထို card သည် အခန်းတစ်ခုသာ မက ဘယ်အထပ်များကို ဖွင့်နိုင်သည်ကိုပါ သတ်မှတ်ထားသည် — ဤအဆင့်သည် **Authorization** ဖြစ်သည်။

Card မပါဘဲ အခန်းတံခါးကို ဖွင့်ကြိုးစားလျှင် တံခါးက "card မရှိ" ဟု ငြင်းသည် — ဤသည်မှာ **401** ဖြစ်သည်။ Card ရှိသော်လည်း မိမိအထပ်မဟုတ်သော အထပ်ကို ဖွင့်ကြိုးစားလျှင် "card မှန်သော်လည်း ဤအထပ်အတွက် ခွင့်မပြု" ဟု ငြင်းသည် — ဤသည်မှာ **403** ဖြစ်သည်။ Card ၏ သံလိုက် strip တွင် အချက်အလက်များကို ဟိုတယ်၏ လျှို့ဝှက်ကုဒ်ဖြင့် ရေးထားသဖြင့် ဧည့်သည်က မိမိအထပ်ကို ကိုယ်တိုင် ပြင်ရေး၍ မရပါ — ဤသည်မှာ **signature** ၏ အခန်းကဏ္ဍ ဖြစ်သည်။

JWT သည် ထို key card နှင့် တူသည်။ Token ထဲတွင် မည်သူ (`sub`)၊ ဘာလုပ်ခွင့် (`scope`)၊ မည်သည့်အချိန်အထိ (`exp`) ကို ရေးထားပြီး server ၏ secret ဖြင့် sign ထားသည်။ Server သည် token ကို စစ်ဆေးရန် database သို့ မသွားရပါ — signature ကို ကိုယ်တိုင် တွက်ကြည့်ရုံဖြင့် လုံလောက်သည်။ ဤသို့ stateless ဖြစ်ခြင်းက JWT ၏ အဓိက အားသာချက် ဖြစ်သည်။

### Visual Explanation — ပုံများဖြင့် ကြည့်ခြင်း

အထက်ပါ plate ပုံတွင် JWT ၏ အပိုင်းသုံးပိုင်း — header (မည်သည့် algorithm)၊ payload (claim များ)၊ signature (ကာကွယ်မှု) — ကို ပြထားသည်။ Payload တွင် `scope` claim ပါဝင်ပုံနှင့် server က ထို scope ကို tool တစ်ခုချင်းစီ၏ လိုအပ်ချက်နှင့် တိုက်စစ်ပုံကို ညာဘက်အပိုင်းတွင် မြင်နိုင်သည်။

**Figure 1 — request တစ်ခု၏ authentication/authorization လမ်းကြောင်း**

```mermaid
flowchart TD
  A["HTTP POST /mcp"] --> B{"Bearer header ပါသလား"}
  B -- "မပါ" --> C["401 missing token"]
  B -- "ပါ" --> D{"signature နှင့် exp မှန်သလား"}
  D -- "မမှန်" --> E["401 invalid token"]
  D -- "မှန်" --> F{"scope လုံလောက်သလား"}
  F -- "မလုံလောက်" --> G["403 insufficient scope"]
  F -- "လုံလောက်" --> H["MCP handler — 200"]
```

**ပုံရှင်းလင်းချက် (Figure 1):** Request တိုင်းသည် အဆင့်သုံးဆင့်ကို အစဉ်လိုက် ဖြတ်ရသည်။ ပထမဆင့်တွင် token ရှိမရှိ စစ်သည် — မရှိလျှင် 401 ဖြင့် ချက်ချင်း ပြန်သည်။ ဒုတိယဆင့်တွင် signature နှင့် သက်တမ်း စစ်သည် — မမှန်လျှင်လည်း 401 ပင် ဖြစ်သည်။ တတိယဆင့်ရောက်မှ scope စစ်ပြီး မလုံလောက်လျှင် 403 ဖြင့် ပြန်သည်။ အဆင့်သုံးဆင့်လုံး အောင်မြင်မှသာ MCP handler က အလုပ်လုပ်သည်။ Authentication မအောင်မြင်သော request သည် Authorization အဆင့်သို့ လုံးဝ မရောက်ပါ။

### Conceptual Foundation — JWT ဖွဲ့စည်းပုံ၊ claim နှင့် scope

JWT သည် `.` ဖြင့် ခွဲထားသော အပိုင်းသုံးပိုင်း ဖြစ်သည် — `header.payload.signature`။ အပိုင်းတိုင်းသည် base64url encode လုပ်ထားသော စာသား ဖြစ်သည်။ Header တွင် algorithm ကို ကြေညာသည် —

```json
{ "alg": "HS256", "typ": "JWT" }
```

Payload တွင် claim များ ပါသည်။ `sub` (subject — မည်သူ)၊ `scope` (လုပ်ပိုင်ခွင့်များ)၊ `iat` (issued at — ထုတ်ပေးချိန်)၊ `exp` (expiration — သက်တမ်းကုန်ချိန်) တို့ ဖြစ်သည် —

```json
{ "sub": "reader", "scope": "notes:read", "iat": 1765900800, "exp": 1765904400 }
```

Signature သည် `HMAC-SHA256(secret, header + "." + payload)` ဖြစ်သည်။ Payload ကို တစ်လုံးပြောင်းလျှင် signature မကိုက်တော့သဖြင့် server က ချက်ချင်း သိသည်။ HS256 သည် symmetric algorithm ဖြစ်၍ sign သူနှင့် verify သူသည် secret တစ်ခုတည်းကို မျှသုံးသည်။

Scope သည် space ဖြင့် ခွဲထားသော စာသား ဖြစ်သည် — `"notes:read notes:write"`။ Tool တစ်ခုချင်းစီတွင် လိုအပ်သော scope ကို သတ်မှတ်ထားသည် — `list_notes` အတွက် `notes:read`၊ `add_note` အတွက် `notes:write`။ Token ၏ scope စာရင်းထဲတွင် လိုအပ်သော scope မပါလျှင် 403 ဖြစ်သည်။

**Figure 2 — token sign နှင့် verify လုပ်ငန်းစဉ်**

```mermaid
sequenceDiagram
  participant I as Issuer
  participant C as Client
  participant S as MCP Server
  I->>I: header.payload ကို secret ဖြင့် HMAC-SHA256 sign
  I->>C: token (header.payload.signature)
  C->>S: POST /mcp + Authorization: Bearer token
  S->>S: signature ပြန်တွက်၍ တိုက်စစ်
  S->>S: exp နှင့် scope စစ်
  S-->>C: 200 result (သို့) 401/403 error
```

**ပုံရှင်းလင်းချက် (Figure 2):** Issuer သည် claim များကို secret ဖြင့် sign ပြီး token ထုတ်ပေးသည်။ Client သည် request တိုင်းတွင် `Authorization: Bearer` header ဖြင့် token တင်ပို့သည်။ Server သည် secret ဖြင့် signature ကို ပြန်တွက်ပြီး တိုက်စစ်သည် — database lookup မလိုပါ။ ထို့နောက် သက်တမ်းနှင့် scope ကို စစ်ပြီးမှ result ပြန်သည်။ Token သည် client လက်ထဲတွင် ရှိနေသဖြင့် server က session state များစွာ မသိမ်းရပါ။

Bearer token ပို့ပုံမှာ HTTP header တစ်ခုတည်း ဖြစ်သည် — `Authorization: Bearer <token>`။ `Bearer` ဟူသည် "ကိုင်ဆောင်လာသူ" ဟု အဓိပ္ပာယ်ရပြီး token ကိုင်ဆောင်သူတိုင်းကို ခွင့်ပြုသည့် သဘော ဖြစ်သည်။ ထို့ကြောင့် token ကို လုံခြုံစွာ သိမ်းရမည် — token ပေါက်ကြားလျှင် ကိုင်ဆောင်သူတိုင်း ထိုသူကဲ့သို့ လုပ်နိုင်သည်။

### Step-by-Step Examples — အဆင့်ဆင့် စမ်းသပ်ခြင်း

**အဆင့် ၁ — token sign ကြည့်ခြင်း။** `jsonwebtoken` 9.0.3 ဖြင့် fixed timestamp token ထုတ်ကြည့်သည် —

```bash
cd modules/04_auth_and_authz/code && npx tsx src/fixed-token.ts
```

တကယ် run ရလဒ် —

```
eyJhbG...fMGA
```

အပိုင်းသုံးပိုင်းကို `.` ဖြင့် ခွဲထားသည်ကို မြင်နိုင်သည်။ Header နှင့် payload သည် base64url စာသားသာ ဖြစ်၍ decode လုပ်လျှင် ဖတ်နိုင်သည် — လျှို့ဝှက်ချက် မဟုတ်ပါ။ လုံခြုံမှုသည် signature မှ လာသည်။

**အဆင့် ၂ — library token ကို manual verify ဖြင့် စစ်ခြင်း။** Lab ၏ `jwt_verify` သည် hmac/hashlib ဖြင့် signature ကို ကိုယ်တိုင် တွက်သည်။ Library ဖြင့် sign ထားသော token ကို manual code ဖြင့် verify နိုင်ကြောင်း တကယ် run ရလဒ် —

```
exercise_1:
  manual sign -> verify round-trip: OK
  jsonwebtoken-signed token verified by manual HMAC: OK
  tampered payload rejected (bad signature): OK
  wrong secret rejected: OK
```

**အဆင့် ၃ — write-token client။** `notes:read notes:write` scope ပါသော token ဖြင့် `add_note` ခေါ်သည် — အောင်မြင်သည်။ Demo ၏ တကယ် run ရလဒ် —

```
[write-client] tools: list_notes,add_note
[write-client] add_note: [{"type":"text","text":"{\"id\":2,\"text\":\"ဒုတိယ မှတ်စု — write scope ဖြင့် ရေးသည်။\"}"}]
```

**အဆင့် ၄ — read-token client ၏ write ကြိုးစားမှု။** `notes:read` သာပါသော token ဖြင့် `add_note` ခေါ်လျှင် middleware က 403 ပြန်သည် —

```
[read-client] add_note rejected: Streamable HTTP error: Error POSTing to endpoint: {"error":"insufficient scope","required":"notes:write"}
```

**အဆင့် ၅ — token မပါသော client။** Authentication အဆင့်မှာပင် 401 ဖြင့် ရပ်သွားသည် —

```
[raw] no token -> HTTP 401 {"error":"missing token"}
[raw] read token + add_note -> HTTP 403 {"error":"insufficient scope","required":"notes:write"}
```

**Figure 3 — tool တစ်ခုချင်းစီ၏ required scope ဆုံးဖြတ်ချက်**

```mermaid
flowchart LR
  A["tools/call list_notes"] --> R["notes:read လိုသည်"]
  B["tools/call add_note"] --> W["notes:write လိုသည်"]
  C["resources/read"] --> R
  D["prompts/get"] --> R
  E["tools/list"] --> N["scope မလိုပါ"]
```

**ပုံရှင်းလင်းချက် (Figure 3):** JSON-RPC method နှင့် tool name ပေါ်မူတည်၍ လိုအပ်သော scope ကို middleware က ဆုံးဖြတ်သည်။ ဖတ်သည့် လုပ်ငန်းများ (list_notes, resources/read, prompts/get) သည် `notes:read` လိုသည်။ ရေးသည့် လုပ်ငန်း (add_note) သည် `notes:write` လိုသည်။ Discovery method များ (tools/list) သည် scope မလိုဘဲ token မှန်ရုံဖြင့် ခွင့်ပြုသည် — မည်သည့် tool ရှိသည်ကို သိခြင်းသည် ကိုယ်တိုင် အန္တရာယ် မဟုတ်ပါ။

## နည်းလမ်း နှိုင်းယှဉ်ချက်

Authentication နှင့် Authorization ၏ ကွာခြားချက် —

| အချက် | Authentication | Authorization |
|---|---|---|
| မေးခွန်း | မည်သူနည်း | ဘာလုပ်ခွင့်ရှိသနည်း |
| စစ်ဆေးသည့်အရာ | token ၏ signature၊ သက်တမ်း | token ၏ scope နှင့် tool ၏ လိုအပ်ချက် |
| မအောင်မြင်လျှင် | 401 Unauthorized | 403 Forbidden |
| ဤ project တွင် | `authMiddleware` | `scopeMiddleware` |
| ဥပမာ | token မပါ၊ signature မှား | read token ဖြင့် add_note ခေါ်ခြင်း |

Response code များ၏ အဓိပ္ပာယ် —

| Code | အဓိပ္ပာယ် | ဤ server တွင် ဖြစ်ပွားသည့် အခြေအနေ |
|---|---|---|
| 401 | မည်သူဟု မအတည်ပြုနိုင် | token မပါ၊ token ပျက်၊ သက်တမ်းကုန် |
| 403 | အတည်ပြုပြီးသော်လည်း ခွင့်မပြု | scope မလုံလောက် |
| 400 | request ပုံစံ မှား | session id မှား၊ initialize မဟုတ်ဘဲ session မရှိ |
| 200 | အောင်မြင် | auth နှင့် scope နှစ်ခုလုံး ပြည့်စုံ |

## AI နှင့် ဆက်စပ်မှု (AI Connection)

Claude Desktop၊ Cursor ကဲ့သို့ host များသည် remote MCP server များနှင့် ချိတ်ဆက်သည့်အခါ token များဖြင့် ချိတ်ဆက်ရသည်။ MCP spec 2025-03-26 မှစ၍ HTTP transport အတွက် OAuth 2.1 အခြေခံ authorization ကို သတ်မှတ်ထားသဖြင့် production server များသည် token ထုတ်ပေးခြင်း၊ scope စစ်ဆေးခြင်းကို စံအတိုင်း လုပ်ဆောင်ရသည်။

Agent တစ်ခုသည် tool များကို အလိုအလျောက် ခေါ်သဖြင့် scope ကန့်သတ်ချက်သည် ပို၍ အရေးကြီးလာသည်။ Prompt injection ကြောင့် agent လမ်းကြောင်း လွဲသွားလျှင် read-only token က အန္တရာယ်ကို ကန့်သတ်ပေးသည် — agent သည် မှတ်စုများကို ဖတ်နိုင်သော်လည်း ဖျက်ခြင်း၊ ပြင်ခြင်း မလုပ်နိုင်ပါ။ Least privilege (အနည်းဆုံး လိုအပ်သော ခွင့်ပြုချက်သာ ပေးခြင်း) ဟူသော မူသည် agent ခေတ်တွင် လက်တွေ့ ကာကွယ်မှု ဖြစ်လာသည်။ ဤ module ၏ read/write scope ခွဲခြားမှုသည် ထိုမူ၏ အရိုးရှင်းဆုံး အကောင်အထည်ဖော်မှု ဖြစ်သည်။

## လက်တွေ့ဥပမာ

အောက်ပါ TypeScript snippet သည် authentication middleware ၏ အဓိက အစိတ်အပိုင်း ဖြစ်သည် (`code/src/auth.ts` မှ) —

```typescript
export function authMiddleware(req: Request, res: Response, next: NextFunction): void {
  const header = req.headers.authorization;
  if (!header?.startsWith("Bearer ")) {
    res.status(401).json({ error: "missing token" });
    return;
  }
  let payload: TokenPayload;
  try {
    payload = verifyToken(header.slice(7));
  } catch {
    res.status(401).json({ error: "invalid token" });
    return;
  }
  res.locals.payload = payload;
  next();
}
```

Demo တစ်ခုလုံးကို run သည့် command —

```bash
cd modules/04_auth_and_authz/code && npx tsx src/demo.ts
```

တကယ် run ရလဒ် (အပြည့်အစုံ) —

```
[server] secure-notes listening on http://127.0.0.1:3904/mcp
[write-client] tools: list_notes,add_note
[write-client] add_note: [{"type":"text","text":"{\"id\":2,\"text\":\"ဒုတိယ မှတ်စု — write scope ဖြင့် ရေးသည်။\"}"}]
[read-client] tools: list_notes,add_note
[read-client] list_notes: [{"type":"text","text":"[{\"id\":1,\"text\":\"ပထမ မှတ်စု — MCP server ကို JWT ဖြင့် ကာကွယ်ထားသည်။\"},{\"id\":2,\"text\":\"ဒုတိယ မှတ်စု — write scope ဖြင့် ရေးသည်။\"}]"}]
[read-client] add_note rejected: Streamable HTTP error: Error POSTing to endpoint: {"error":"insufficient scope","required":"notes:write"}
[no-token] connect rejected: Streamable HTTP error: Error POSTing to endpoint: {"error":"missing token"}
[raw] no token -> HTTP 401 {"error":"missing token"}
[raw] read token + add_note -> HTTP 403 {"error":"insufficient scope","required":"notes:write"}
AUTH-DEMO-OK
```

Demo script တစ်ခုတည်းတွင် server ကို in-process start ပြီး write-token client၊ read-token client၊ no-token client သုံးခုလုံးကို runကာ ပြန်ပိတ်သည်။ Port 3904 ကိုသာ အသုံးပြုသည်။

## သတိထားရမည့်အချက်များ

- **Secret ကို env var ဖြင့် ထားရမည်။** ဤ demo တွင် `process.env.NOTES_SECRET ?? "course-demo-secret"` pattern ကို သုံးသည်။ `course-demo-secret` သည် course-local ဥပမာတန်ဖိုးသာ ဖြစ်ပြီး credential စစ်စစ် မဟုတ်ပါ။ Production တွင် secret ကို source code ထဲ မရေးရ။
- **401 နှင့် 403 ကို မရောရ။** Token မရှိ/မမှန်လျှင် 401၊ token မှန်သော်လည်း scope မလုံလောက်လျှင် 403 ဖြစ်သည်။ 403 ပြန်သည့်အခါ client က token အသစ် ထုတ်ရန် မကြိုးစားသင့်ပါ — scope ပိုပါသော token လိုသည်။
- **Middleware အစဉ် မှန်ရမည်။** `express.json()` သည် route များမတိုင်မီ ရှိရမည်။ Authentication ပြီးမှ authorization စစ်ရမည် — ပြောင်းပြန်ဆိုလျှင် token မရှိသူကို 403 ပြန်မိတတ်သည်။
- **Session တစ်ခုလျှင် server instance တစ်ခု။** Server instance တစ်ခုကို transport နှစ်ခုနှင့် connect လုပ်၍ မရပါ (`Already connected to a transport` error တက်သည်)။ Session အသစ်တိုင်းအတွက် `buildServer()` factory ဖြင့် instance အသစ် ဖန်တီးရမည်။
- **Token ကို log မထုတ်ရ။** Bearer token သည် ကိုင်ဆောင်သူတိုင်းကို ခွင့်ပြုသောကြောင့် log file ထဲ token ပါသွားလျှင် ပေါက်ကြားမှု ဖြစ်သည်။
- **HS256 ၏ ကန့်သတ်ချက်။** Symmetric secret ဖြစ်သဖြင့် verify လုပ်သူတိုင်း sign လည်း လုပ်နိုင်သည်။ Service များစွာ ပါဝင်သော production စနစ်တွင် asymmetric algorithm (RS256) သို့မဟုတ် OAuth 2.1 flow ကို သုံးသင့်သည်။
- **exp စစ်ဆေးမှု မမေ့ရ။** `jwt.verify` သည် exp ကို အလိုအလျောက် စစ်ပေးသော်လည်း ကိုယ်တိုင် verify ရေးလျှင် exp စစ်ရန် မမေ့ရ။ Lab တွင် ထိုအချက်ကို တိကျစွာ ထည့်သွင်းထားသည်။

## မိမိကိုယ်ကို စစ်ဆေးခြင်း — Knowledge Check

**မေးခွန်း ၁။** Token မပါသော request နှင့် read-only token ဖြင့် write tool ခေါ်သော request တို့၏ response code မည်သို့ ကွာသနည်း။

**အဖြေ ၁။** ပထမ request သည် 401 (authentication မအောင်မြင်)၊ ဒုတိယ request သည် 403 (authorization မအောင်မြင်) ဖြစ်သည်။

**မေးခွန်း ၂။** JWT ၏ အပိုင်းသုံးပိုင်းမှာ အဘယ်နည်း၊ signature က ဘာကို ကာကွယ်သနည်း။

**အဖြေ ၂။** header, payload, signature ဖြစ်သည်။ Signature သည် header နှင့် payload ကို secret ဖြင့် HMAC တွက်ထားခြင်း ဖြစ်ပြီး payload တစ်လုံးပြောင်းလျှင် မကိုက်တော့သဖြင့် ပြင်ဆိုင်မှုကို ကာကွယ်သည်။

**မေးခွန်း ၃။** Authentication middleware ကို scope middleware ထက် အရင် ထားရသည့် အကြောင်းရင်းမှာ အဘယ်နည်း။

**အဖြေ ၃။** Scope သည် token ထဲမှ ဖတ်ရသောကြောင့် token မှန်ကန်ကြောင်း အရင် အတည်ပြုရမည်။ Token မရှိသူကို scope စစ်လျှင် မှားယွင်းသော 403 ပြန်မိနိုင်သည်။

**မေးခွန်း ၄။** `resources/read` method အတွက် မည်သည့် scope လိုသနည်း၊ အဘယ်ကြောင့်နည်း။

**အဖြေ ၄။** `notes:read` လိုသည်။ Resource ဖတ်ခြင်းသည် ဒေတာကို ဖတ်သည့် လုပ်ငန်း ဖြစ်သဖြင့် read scope ဖြင့် လုံလောက်သည်။ Write scope ပေးလျှင် မလိုအပ်သော ခွင့်ပြုချက် ပိုသွားမည်။

## Technical review notes

- Run စစ်ခဲ့သည့် version များ (2026-12-17) — Node v26.10.0, `@modelcontextprotocol/sdk` 1.32.2, `jsonwebtoken` 9.0.3, `express` 5.3.0, `zod` 3.25.76, `tsx` 4.23.16, `typescript` 5.9.3။
- Demo port — 3904။ Server ကို demo script တစ်ခုတည်းတွင် in-process start/close လုပ်သည်။
- `npx tsc --noEmit` — error 0။ `npx tsx src/demo.ts` — `AUTH-DEMO-OK` ဖြင့် အဆုံးသတ်။
- Lab ၏ `LIBRARY_TOKEN` သည် `src/fixed-token.ts` မှ ထုတ်သော token အစစ် ဖြစ်သည် (iat=1765900800, exp=1765904400 အသေ)။ Manual HMAC verify ဖြင့် verify အောင်မြင်ကြောင်း တကယ် run စစ်ပြီး ဖြစ်သည်။
- ဤ demo သည် MCP spec ၏ OAuth 2.1 authorization အပြည့်အစုံ မဟုတ်ပါ — HS256 Bearer token ဖြင့် သဘောတရားကို သင်ကြားရန် ရိုးရှင်းစွာ တည်ဆောက်ထားသည်။ Production အတွက် spec 2025-06-18 ၏ resource server model ကို လိုက်နာရမည်။
- Secret သည် env var pattern ဖြင့်သာ ဖြစ်ပြီး credential စစ်စစ် မပါဝင်ပါ။
