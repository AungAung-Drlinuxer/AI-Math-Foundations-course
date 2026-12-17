# Module 05 — Modern Patterns — API Client၊ Debounce/Throttle နှင့် Immutability

ဤ module သည် **JavaScript Foundations: From Zero to MCP-Ready** (မြန်မာ — JavaScript အခြေခံ — သုညမှ MCP အဆင့်သို့) ၏ ပဉ္စမနှင့် နောက်ဆုံးအခန်း ဖြစ်သည်။ Optional chaining (`?.`) နှင့် nullish coalescing (`??`) ဖြင့် nested data ကို ဘေးကင်းစွာ ကိုင်တွယ်ပုံ၊ `fetch` နှင့် JSON API client တည်ဆောက်ပုံ၊ debounce/throttle ဖြင့် rate ထိန်းချုပ်ပုံ၊ `structuredClone` နှင့် immutable update ပုံစံများ၊ production JavaScript ၏ best practice များကို လေ့လာမည် ဖြစ်သည်။ ဤ pattern များသည် MCP Streamable HTTP transport နှင့် agent tool calling ၏ တိုက်ရိုက်အခြေခံများ ဖြစ်သည်။

## ရည်ရွယ်ချက်

- `?.` နှင့် `??` ၏ semantics ကို `&&`/`||` နှင့် ခွဲခြား နားလည်ရန်။
- `fetch` ဖြင့် GET/POST JSON request များ ပြုလုပ်ပြီး `response.ok` စစ်တတ်ရန်။
- `AbortController` ဖြင့် in-flight request ကို cancel လုပ်တတ်ရန်။
- Debounce နှင့် throttle ကို closure + setTimeout ဖြင့် ရေးတတ်ရန်။
- Shallow copy, deep clone (`structuredClone`), immutable update တို့၏ ကွာခြားချက်ကို သိရန်။
- Clarity, pure function, module boundary, trust boundary စသည့် best practice များကို ကျင့်သုံးရန်။

## Prerequisite

Module 01–04 ပြီးစီးထားရမည် — closure, object/array reference semantics, spread, Promise, async/await, error handling တို့ကို သုံးတတ်ရမည်။ Node v26.10.0 (asdf shim) ထည့်သွင်းထားရမည်။ Fetch demo အတွက် network ရှိလျှင် Open Library ကို တိုက်ရိုက်ခေါ်မည် — မရှိလျှင် local fixture ဖြင့် အလိုအလျောက် ဆက်လုပ်သည်။

## အကြောင်းအရာ စာရင်း (syllabus 05.1–05.5)

1. 05.1 Optional Chaining and Nullish Coalescing — `?.` short-circuit, `??` default, API mapper, logical operator ပေါင်းစပ်မှု
2. 05.2 fetch and JSON APIs — GET/JSON, POST body, API client, AbortController, content type
3. 05.3 Debounce and Throttle — wait-until-pause, at-most-once-per-interval, cancel/flush
4. 05.4 structuredClone and Immutability — shallow copy, deep clone, immutable update, clone ၏ ကန့်သတ်ချက်
5. 05.5 JavaScript Best Practices — clarity, pure function, module boundary, security, review checklist

## Exercise ၄ ခု၏ ရည်ရွယ်ချက်

1. **Exercise 1** — `?.`/`??` ဖြင့် incomplete API payload ကို mapper ဖြင့် ဘေးကင်းစွာ ပြောင်းခြင်း။
2. **Exercise 2** — fetch + AbortController + fixture fallback ပါသည့် API client run စစ်ခြင်း။
3. **Exercise 3** — Debounce/throttle utility ရေးပြီး timing ဖြင့် run စစ်ခြင်း။
4. **Exercise 4** — Shallow copy ၏ အန္တရာယ်ကို ပြပြီး structuredClone/immutable update ဖြင့် ပြင်ခြင်း။

## ဖိုင်စာရင်း

| ဖိုင် | တာဝန် |
|---|---|
| `README.md` | ဤဖိုင် — module မိတ်ဆက် |
| `explanation.md` | 8-part သင်ခန်းစာ |
| `exercise.md` | Exercise ၄ ခု |
| `solution.md` | အဖြေ ၄ ခု — တကယ် run ရလဒ်များ |
| `lab.py` | Offline Python lab (stdlib သာ) |
| `vocabulary.md` | Technical term များ |
| `quiz.md` | MCQ မေးခွန်း ၆ ခု |
| `code/` | JavaScript ESM project — JSON API client + utilities |

`code/src/` ၏ entry point များ — `optional-nullish-demo.js`၊ `api-client.js` (module project — Open Library fetch + AbortController + fixture fallback)၊ `debounce-throttle-demo.js`၊ `clone-immutable-demo.js`၊ `best-practices-demo.js`။ `fixture.js` သည် local stand-in data ဖြစ်သည်။ Dependency မလိုပါ — Node built-in (`fetch`, `structuredClone`, `setTimeout`, `node:assert`) သာ သုံးသည်။ Server/port မဖွင့်ပါ — POST/abort demo ကို local stand-in ဖြင့် ပြသည်။

## Lab ကို run ခြင်း

```bash
cd /home/aungaung/Documents/JavaScript-Foundations-course
python3 modules/05_modern_patterns/lab.py
```

ရလဒ်သည် `[OK] exercise_N` လိုင်း ၄ ခုနှင့် `[PASS] All 4/4 exercises passed successfully.` ဖြင့် ဆုံးရမည်။ Network မလိုပါ။

JavaScript code ကို စစ်ရန် —

```bash
export PATH="$HOME/.asdf/shims:$PATH"
cd modules/05_modern_patterns/code
node src/optional-nullish-demo.js
node src/api-client.js
node src/debounce-throttle-demo.js
node src/clone-immutable-demo.js
node src/best-practices-demo.js
```

ဖိုင်တိုင်းသည် နောက်ဆုံးလိုင်းတွင် `*-OK` marker ထုတ်ပြီး exit code 0 ဖြင့် ပြီးရမည်။ `api-client.js` သည် network ရလျှင် `GET source=live`၊ မရလျှင် `FALLBACK ... -> using local fixture` နှင့် `GET source=fixture` ထုတ်သည် — နှစ်မျိုးလုံး မှန်ကန်သော ရလဒ် ဖြစ်သည်။

ဤ course ၏ သမိုင်းအချက်များနှင့် နည်းပညာဖော်ပြချက်များကို စစ်ဆေးထားသည်။ သို့သော် library version နှင့် API များသည် ပြောင်းလဲနိုင်သဖြင့် run မီ မိမိ version ၏ official documentation ကို စစ်ပါ။
