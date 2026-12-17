# Module 05 — Building a Custom MCP Client

ဤ module သည် ကိုယ်ပိုင် MCP client project ကို တည်ဆောက်နည်းကို သင်ကြားပေးသည်။ STDIO client (calculator-style server ကို မိမိ code ထဲတွင်ပင် ထည့်ပြီး spawn) နှင့် authenticated HTTP client (Secure Notes server ကို in-process start, port 3905) — အပိုင်းနှစ်ပိုင်း ပါဝင်သည်။ Capability method ခြောက်ခုလုံး (listTools/callTool/listResources/readResource/listPrompts/getPrompt) နှင့် isError handling ကို လက်တွေ့ ပြသည်။

**Prerequisite** — Module 03 (server တည်ဆောက်ခြင်း)၊ Module 04 (JWT auth)၊ TypeScript async/await အခြေခံ။

## အကြောင်းအရာ စာရင်း

- Client architecture — host, client, server ဆက်နွယ်မှု
- Connecting — STDIO spawn နှင့် HTTP connect
- Discovering capabilities — initialize handshake
- Listing tools — listTools
- Executing tools — callTool နှင့် isError handling
- Reading resources — listResources, readResource
- Accessing prompts — listPrompts, getPrompt
- Authenticated remote server — Bearer token ဖြင့် ချိတ်ဆက်ခြင်း
- Handling responses — success, tool error, protocol error, transport error

## Exercise ၄ ခု၏ ရည်ရွယ်ချက်

1. **Exercise 1** — Initialize handshake နှင့် capability negotiation ကို simulate လုပ်ခြင်း။
2. **Exercise 2** — Request id ထုတ်ပေးခြင်း၊ pending map၊ out-of-order response တွဲဖက်ခြင်း။
3. **Exercise 3** — Success/isError/protocol error သုံးမျိုးကို ခွဲခြားဖတ်ခြင်း။
4. **Exercise 4** — Pagination cursor ကုန်သည်အထိ စုစည်းဖတ်ခြင်း။

## ဖိုင်စာရင်း

| ဖိုင် | အကြောင်းအရာ |
|---|---|
| `explanation.md` | 8-part သင်ခန်းစာ — client architecture, lifecycle, methods |
| `exercise.md` | Exercise 1–4 |
| `solution.md` | အဖြေ ၄ ခု + တကယ် run ရလဒ် |
| `lab.py` | Offline Python lab — negotiation, id matching, parsing, pagination |
| `vocabulary.md` | Term ၁၂ ခု |
| `quiz.md` | MCQ ၆ ခု |
| `code/` | Custom client project — STDIO + authenticated HTTP (port 3905) |

## Lab ကို run ခြင်း

```bash
python3 modules/05_custom_client/lab.py
```

Standard library သာ လိုသည်။ Network မလိုပါ။ `[PASS] All 4/4 exercises passed successfully.` ဖြင့် အဆုံးသတ်ရမည်။

TypeScript demo run နည်း —

```bash
cd modules/05_custom_client/code
npx tsc --noEmit
npx tsx src/demo.ts
```

Demo ၏ Part 1 သည် calculator server ကို STDIO ဖြင့် spawn ပြီး method ခြောက်ခုလုံး စမ်းသည်။ Part 2 သည် notes server ကို port 3905 တွင် in-process start ပြီး Bearer token ဖြင့် ချိတ်ဆက်ကာ ထပ်စမ်းသည်။ `CLIENT-DEMO-OK` ဖြင့် အဆုံးသတ်သည်။ Secret သည် `process.env.NOTES_SECRET ?? "course-demo-secret"` pattern ဖြစ်ပြီး course-local ဥပမာတန်ဖိုးသာ ဖြစ်သည်။

ဤ course ၏ သမိုင်းအချက်များနှင့် နည်းပညာဖော်ပြချက်များကို စစ်ဆေးထားသည်။ သို့သော် library version နှင့် API များသည် ပြောင်းလဲနိုင်သဖြင့် run မီ မိမိ version ၏ official documentation ကို စစ်ပါ။
