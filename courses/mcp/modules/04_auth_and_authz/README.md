# Module 04 — Authentication & Authorization

ဤ module သည် Secure Notes MCP server project ကို JWT ဖြင့် ကာကွယ်နည်းကို သင်ကြားပေးသည်။ Module 03 ၏ server ကို network ပေါ်တင်သည့်အခါ မည်သူမဆို ခေါ်နိုင်သော ပြဿနာကို Authentication (မည်သူဟု စစ်ဆေးခြင်း) နှင့် Authorization (လုပ်ပိုင်ခွင့် စစ်ဆေးခြင်း) ဖြင့် ဖြေရှင်းသည်။

**Prerequisite** — Module 03 (MCP server တည်ဆောက်ခြင်း)၊ JavaScript/TypeScript အခြေခံ၊ HTTP header နှင့် status code အခြေခံ။

## အကြောင်းအရာ စာရင်း

- Authentication နှင့် Authorization ခွဲခြားခြင်း
- JWT ဖွဲ့စည်းပုံ — header, payload, signature
- HS256 ဖြင့် token sign/verify (`jsonwebtoken` 9.0.3)
- Bearer token header ပုံစံ
- Scope-based authorization — `notes:read`, `notes:write`
- Read access token နှင့် restricted access token
- HTTP response code — 401 နှင့် 403 ခွဲခြားခြင်း
- MCP capabilities (tools/resources/prompts) ကို scope ဖြင့် ကာကွယ်ခြင်း

## Exercise ၄ ခု၏ ရည်ရွယ်ချက်

1. **Exercise 1** — JWT HS256 ကို stdlib ဖြင့် ကိုယ်တိုင် sign/verify ရေး၍ library token ကို cross-verify လုပ်ခြင်း။
2. **Exercise 2** — Scope string parse နှင့် method/tool အလိုက် required scope ဆုံးဖြတ်ခြင်း။
3. **Exercise 3** — 401/403/200 ဆုံးဖြတ်ချက်ကို အခြေအနေ ၈ မျိုးဖြင့် စစ်ခြင်း။
4. **Exercise 4** — Token ထုတ်ခြင်းမှ state ပြောင်းလဲမှုအထိ end-to-end auth pipeline simulate လုပ်ခြင်း။

## ဖိုင်စာရင်း

| ဖိုင် | အကြောင်းအရာ |
|---|---|
| `explanation.md` | 8-part သင်ခန်းစာ — JWT, scope, response codes |
| `exercise.md` | Exercise 1–4 |
| `solution.md` | အဖြေ ၄ ခု + တကယ် run ရလဒ် |
| `lab.py` | Offline Python lab — JWT sign/verify, scope logic, response codes |
| `vocabulary.md` | Term ၁၂ ခု |
| `quiz.md` | MCQ ၆ ခု |
| `code/` | Secure Notes MCP server — TypeScript project (port 3904) |

## Lab ကို run ခြင်း

```bash
python3 modules/04_auth_and_authz/lab.py
```

Standard library သာ လိုသည်။ Network မလိုပါ။ `[PASS] All 4/4 exercises passed successfully.` ဖြင့် အဆုံးသတ်ရမည်။

TypeScript demo run နည်း —

```bash
cd modules/04_auth_and_authz/code
npx tsc --noEmit
npx tsx src/demo.ts
```

Demo သည် port 3904 တွင် server ကို in-process start ပြီး write-token, read-token, no-token client သုံးခုဖြင့် စမ်းကာ `AUTH-DEMO-OK` ဖြင့် အဆုံးသတ်သည်။ Secret သည် `process.env.NOTES_SECRET ?? "course-demo-secret"` pattern ဖြစ်ပြီး course-local ဥပမာတန်ဖိုးသာ ဖြစ်သည်။

ဤ course ၏ သမိုင်းအချက်များနှင့် နည်းပညာဖော်ပြချက်များကို စစ်ဆေးထားသည်။ သို့သော် library version နှင့် API များသည် ပြောင်းလဲနိုင်သဖြင့် run မီ မိမိ version ၏ official documentation ကို စစ်ပါ။
