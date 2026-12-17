# Module 01 — Exercises

လေ့ကျင့်ခန်း ၄ ခုလုံးသည် Python standard library ဖြင့် ဖြေနိုင်သည်။ `lab.py` တွင် အဖြေများ ရှိပြီး solution.md တွင် တကယ် run ရလဒ်များ ဖော်ပြထားသည်။ မိမိကိုယ်တိုင် အရင်ရေးပြီးမှ solution ကို ကြည့်ရန် အကြံပြုသည်။

## Exercise 1 — type coercion rules

JavaScript ၏ coercion စည်းမျဉ်းများကို Python function များဖြင့် simulate လုပ်ရမည် — `js_plus`, `js_minus`, `js_loose_eq`, `js_truthy`။

လိုအပ်ချက် —

1. `js_plus(a, b)` — တစ်ဖက်ဖက်က string ဖြစ်လျှင် concatenation၊ မဟုတ်လျှင် ပေါင်းခြင်း။ `("3", 4)` → `"34"`၊ `(3, 4)` → `7`။
2. `js_minus(a, b)` — နှစ်ဖက်လုံးကို number ပြောင်းပြီး နုတ်ခြင်း။ `("3", 4)` → `-1`။
3. `js_loose_eq(a, b)` — number vs string ဖြစ်လျှင် string ကို number ပြောင်း၍ နှိုင်းယှဉ်ခြင်း။ `(1, "1")` → `True`။
4. `js_truthy(v)` — `""`, `0`, `None` သည် falsy၊ `"0"` သည် truthy။

အဆင့်များ —

1. `isinstance` ဖြင့် type စစ်ပြီး operator အလိုက် ခွဲရေးရမည်။
2. Loose equality တွင် string → float ပြောင်းပြီး နှိုင်းယှဉ်ရမည်။
3. Truthiness တွင် Python ၏ `bool()` သည် JS ၏ falsy စာရင်းနှင့် ကိုက်ညီကြောင်း စစ်ရမည်။

အောင်မြင်မှုကို စစ်သည့် နည်းလမ်း — `[OK] exercise_1 — type coercion rules passed` ပေါ်လာရမည်။ `"3" + 4 = "34"`၊ `"3" - 4 = -1`၊ `1 == "1"` true ဖြစ်ရမည်။

## Exercise 2 — dependency resolution

npm semver range ၏ ပုံစံ ၃ မျိုး (exact, caret `^`, tilde `~`) ကို ဖြေရှင်းသည့် `satisfies(version, spec)` function ရေးရမည်။

လိုအပ်ချက် —

1. Exact pin (`5.3.0`) — version တူညီမှသာ `True`။
2. Caret (`^5.3.0`) — major တူညီပြီး base ထက် မငယ်ရ။ Base major 0 ဖြစ်လျှင် minor ပါ lock လုပ်ရမည် (`^0.6.0` သည် `0.7.0` ကို ပယ်ရမည်)။
3. Tilde (`~5.3.0`) — major နှင့် minor တူညီပြီး base ထက် မငယ်ရ။
4. Version string ကို `(major, minor, patch)` tuple အဖြစ် parse လုပ်ရမည်။

အဆင့်များ —

1. `re.fullmatch` ဖြင့် `X.Y.Z` ပုံစံ စစ်ပြီး int tuple ထုတ်ရမည်။
2. Spec ၏ prefix (`^`, `~`, မပါ) အလိုက် ခွဲရေးရမည်။
3. Case ၈ ခု (exact ၂၊ caret ၃၊ tilde ၂၊ 0.x caret ၂ — စုစုပေါင်း ၈) ဖြင့် assert စစ်ရမည်။

အောင်မြင်မှုကို စစ်သည့် နည်းလမ်း — `[OK] exercise_2 — dependency resolution passed` ပေါ်လာရမည်။ `6.0.0` vs `^5.3.0` သည် False၊ `0.6.1` vs `^0.6.0` သည် True ဖြစ်ရမည်။

## Exercise 3 — tsconfig option parsing

tsconfig.json ၏ JSON text ကို parse လုပ်ပြီး course ၏ လိုအပ်ချက်များနှင့် ကိုက်ညီကြောင်း စစ်ရမည်။ ထို့ပြင် NodeNext ၏ import suffix စည်းမျဉ်းကို simulate လုပ်ရမည်။

လိုအပ်ချက် —

1. `module` နှင့် `moduleResolution` နှစ်ခုလုံး `NodeNext` ဖြစ်ရမည်။
2. `strict: true`၊ `noEmit: true`၊ `target: ES2023` ဖြစ်ရမည်။
3. `include` သည် `["src/**/*.ts"]` ဖြစ်ရမည်။
4. `import_ok(specifier)` — relative import (`.` ဖြင့်စ) သည် `.js` ဖြင့် ဆုံးရမည်၊ package import သည် suffix မလိုရ။

အဆင့်များ —

1. `json.loads` ဖြင့် parse လုပ်ရမည်။
2. Option တစ်ခုချင်းစီကို assert ဖြင့် စစ်ရမည်။
3. Import စည်းမျဉ်းကို `startswith(".")` နှင့် `endswith(".js")` ဖြင့် စစ်ရမည်။

အောင်မြင်မှုကို စစ်သည့် နည်းလမ်း — `[OK] exercise_3 — tsconfig option parsing passed` ပေါ်လာရမည်။ `./server` သည် False၊ `./server.js` နှင့် `express` သည် True ဖြစ်ရမည်။

## Exercise 4 — routing and validation

Express ၏ route matching နှင့် zod ၏ input validation ကို stdlib ဖြင့် simulate လုပ်ရမည်။

လိုအပ်ချက် —

1. Route စာရင်း — `GET /health`၊ `POST /add`။ Method + path ကိုက်မှ handler ရှိရမည် (`GET /add` သည် 404)။
2. `validate_add(body)` — `a` နှင့် `b` နှစ်ခုလုံး number ဖြစ်မှ `{sum: a+b}` ပြန်ရမည်။ String (သို့) boolean ဖြစ်လျှင် error ပြန်ရမည်။
3. Boolean သည် Python တွင် int ၏ subclass ဖြစ်သဖြင့် `isinstance(v, bool)` ဖြင့် သီးခြား ပယ်ရမည် — zod ၏ `z.number()` သည် boolean ကို လက်မခံပါ။

အဆင့်များ —

1. Route set ကို `(method, path)` tuple ဖြင့် သိမ်းရမည်။
2. Validation တွင် key တစ်ခုချင်းစီ၏ type စစ်ရမည်။
3. မှန်သည့် input `{"a": 3, "b": 4}` → `{"sum": 7}`၊ မှားသည့် input `{"a": "three", "b": 4}` → error ဖြစ်ကြောင်း assert စစ်ရမည်။

အောင်မြင်မှုကို စစ်သည့် နည်းလမ်း — `[OK] exercise_4 — routing and validation passed` ပေါ်လာရမည်။ Boolean input ကို ပယ်ကြောင်း output တွင် ပါရမည်။