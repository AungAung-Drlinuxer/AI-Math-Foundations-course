# Module 04 — Exercise 1–4

ဤ exercise ၄ ခုသည် Secure Notes MCP server ၏ authentication နှင့် authorization သဘောတရားများကို လက်တွေ့ စမ်းသပ်ရန် ဖြစ်သည်။ Exercise 1 နှင့် 2 ကို offline lab (`lab.py`) ဖြင့် စစ်နိုင်ပြီး exercise 3 နှင့် 4 ကို TypeScript code ဖြင့် စစ်နိုင်သည်။ Lab သည် exercise ၄ ခုလုံး၏ သဘောတရားကို stdlib ဖြင့် simulate လုပ်ထားသည်။

## Exercise 1 — JWT HS256 ကိုယ်တိုင် sign/verify ရေးခြင်း

**လိုအပ်ချက်** — `hmac`, `hashlib`, `base64`, `json` (standard library) သာသုံး၍ JWT HS256 sign နှင့် verify function နှစ်ခု ရေးရမည်။ `jsonwebtoken` library ဖြင့် sign ထားသော token ကို မိမိ၏ manual verify ဖြင့် verify နိုင်ရမည်။

**အဆင့်များ** —

1. `b64url_encode` / `b64url_decode` helper ရေးပါ (padding `=` ဖယ်ခြင်း/ပြန်ထည့်ခြင်း သတိပြုပါ)။
2. `jwt_sign(payload, secret)` — header `{"alg":"HS256","typ":"JWT"}` နှင့် payload ကို compact JSON ဖြင့် encode ပြီး `HMAC-SHA256(secret, header.payload)` signature တွက်ပါ။
3. `jwt_verify(token, secret, now)` — အပိုင်းသုံးပိုင်း ခွဲခြား၊ signature ပြန်တွက်၍ `hmac.compare_digest` ဖြင့် တိုက်စစ်၊ `exp` ကျော်လွန်လျှင် ငြင်းပါ။
4. `src/fixed-token.ts` မှ token ကို manual verify ဖြင့် စစ်ပါ (secret — `course-demo-secret`၊ now — 1765900860)။
5. Payload တစ်လုံးပြင်ထားသော token နှင့် secret မှားသော verify ကို ငြင်းကြောင်း စစ်ပါ။

**အောင်မြင်မှုကို စစ်သည့် နည်းလမ်း** — `python3 modules/04_auth_and_authz/lab.py` ၏ exercise_1 တွင် `[OK] exercise_1` ပေါ်ရမည်။ Library token verify အောင်မြင်ပြီး tampered token ငြင်းကြောင်း output တွင် မြင်ရမည်။

## Exercise 2 — Scope စစ်ဆေးမှု logic ရေးခြင်း

**လိုအပ်ချက်** — Token ၏ scope string ကို parse လုပ်ပြီး JSON-RPC method နှင့် tool name အလိုက် လိုအပ်သော scope ကို ဆုံးဖြတ်သည့် function ရေးရမည်။

**အဆင့်များ** —

1. Scope string (`"notes:read notes:write"`) ကို whitespace ဖြင့် ခွဲ၍ set အဖြစ် ပြောင်းပါ။
2. `required_scope(method, tool_name)` ရေးပါ — `tools/call` + `list_notes` → `notes:read`၊ `tools/call` + `add_note` → `notes:write`၊ `resources/read` နှင့် `prompts/get` → `notes:read`၊ `tools/list` → scope မလို (`None`)။
3. Read-only grant (`{"notes:read"}`) တွင် `list_notes` ခွင့်ပြုပြီး `add_note` ငြင်းကြောင်း စစ်ပါ။
4. Scope လုံးဝ မပါသော grant တွင် tool call နှစ်မျိုးလုံး ငြင်းကြောင်း စစ်ပါ။

**အောင်မြင်မှုကို စစ်သည့် နည်းလမ်း** — Lab ၏ exercise_2 တွင် `[OK] exercise_2` ပေါ်ရမည်။ TypeScript ဘက်တွင် `scopeMiddleware` သည် ထို logic အတိုင်း အလုပ်လုပ်ကြောင်း demo run ဖြင့် စစ်နိုင်သည်။

## Exercise 3 — 401/403/200 ဆုံးဖြတ်ချက် စမ်းသပ်ခြင်း

**လိုအပ်ချက်** — Middleware အစဉ် (auth → scope → handler) အတိုင်း response code ဆုံးဖြတ်သည့် function ရေးပြီး အခြေအနေ ၈ မျိုးဖြင့် စစ်ရမည်။

**အဆင့်များ** —

1. `decide_response(auth_header, method, tool_name)` ရေးပါ — header မပါ/မမှန် → 401၊ verify မအောင်မြင် → 401၊ scope မလုံလောက် → 403၊ ကျန် → 200။
2. Token မပါ၊ token ပျက်၊ သက်တမ်းကုန် token — သုံးမျိုးလုံး 401 ရကြောင်း စစ်ပါ။
3. Read token + `add_note` → 403၊ read token + `list_notes` → 200၊ write token + `add_note` → 200 စစ်ပါ။
4. TypeScript demo (`npx tsx src/demo.ts`) run ၍ raw request များ၏ HTTP status ကို တိုက်ဆိုင်စစ်ပါ — no token → 401၊ read token + add_note → 403။

**အောင်မြင်မှုကို စစ်သည့် နည်းလမ်း** — Lab ၏ exercise_3 တွင် case ၈ ခုလုံး၏ code မှန်ကြောင်း `[OK] exercise_3` ဖြင့် ပြရမည်။ Demo output ၏ `[raw]` လိုင်းနှစ်ခုတွင် 401 နှင့် 403 တိကျစွာ ပေါ်ရမည်။

## Exercise 4 — End-to-end auth pipeline တည်ဆောက်ခြင်း

**လိုအပ်ချက်** — Token ထုတ်ပေးခြင်းမှစ၍ request ဖြတ်သန်းမှု၊ state ပြောင်းလဲမှုအထိ pipeline တစ်ခုလုံးကို simulate လုပ်ရမည်။ 403 ဖြင့် ငြင်းခံရသော request သည် state ကို မပြောင်းလဲစေရ။

**အဆင့်များ** —

1. Reader နှင့် writer အတွက် token နှစ်ခု ထုတ်ပါ (fixed `iat`/`exp` ဖြင့် deterministic ဖြစ်စေပါ)။
2. In-memory notes store တစ်ခုထားပါ (note တစ်ခုဖြင့် စပါ)။
3. Handler ရေးပါ — auth/scope စစ်ပြီးမှသာ tool logic run ပါ။ `add_note` အောင်မြင်လျှင် store တိုးပါ၊ `list_notes` သည် store တစ်ခုလုံး ပြန်ပါ။
4. No-token request → 401၊ read-token `add_note` → 403 (store မပြောင်း)၊ write-token `add_note` → 200 (store တိုး)၊ read-token `list_notes` → 200 (note နှစ်ခုမြင်) ကို အစဉ်လိုက် စစ်ပါ။
5. TypeScript demo တွင် write-client၊ read-client၊ no-token client သုံးခု၏ အပြုအမူနှင့် တိုက်ဆိုင်ပါ။

**အောင်မြင်မှုကို စစ်သည့် နည်းလမ်း** — Lab ၏ exercise_4 တွင် `[OK] exercise_4` ပေါ်ပြီး နောက်ဆုံးလိုင်း `[PASS] All 4/4 exercises passed successfully.` ဖြစ်ရမည်။ Demo သည် `AUTH-DEMO-OK` ဖြင့် အဆုံးသတ်ရမည်။
