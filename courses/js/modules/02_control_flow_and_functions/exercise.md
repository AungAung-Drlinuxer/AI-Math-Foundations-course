# Module 02 — Exercises

လေ့ကျင့်ခန်း ၄ ခုလုံးသည် Python standard library ဖြင့် ဖြေနိုင်သည်။ `lab.py` တွင် အဖြေများ ရှိပြီး solution.md တွင် တကယ် run ရလဒ်များ ဖော်ပြထားသည်။ JavaScript ဖက်တွင် `code/src/` ၏ ဖိုင်များသည် သက်ဆိုင်ရာ သဘောတရားများ၏ run နိုင်သော နမူနာများ ဖြစ်သည်။ မိမိကိုယ်တိုင် အရင်ရေးပြီးမှ solution ကို ကြည့်ရန် အကြံပြုသည်။

## Exercise 1 — equality and comparison rules

JavaScript ၏ equality စည်းမျဉ်းများကို Python function များဖြင့် simulate လုပ်ရမည် — `js_strict_eq`, `js_object_is`, `js_loose_eq`။ JS တန်ဖိုးများကို Python ဖြင့် ကိုယ်စားပြုရမည် — `None` → null၊ `"UNDEF"` sentinel → undefined၊ `float("nan")` → NaN၊ dict/list → object။

လိုအပ်ချက် —

1. `js_strict_eq(a, b)` — type မတူလျှင် False။ NaN သည် မည်သည့်တန်ဖိုးနှင့်မျှ မတူရ။ Object များတွင် identity (`is`) ဖြင့်သာ နှိုင်းယှဉ်ရမည်။ `0 == -0.0` သည် True ဖြစ်ရမည်။
2. `js_object_is(a, b)` — NaN နှစ်ခု တူညီရမည် (True)၊ `0` နှင့် `-0.0` ကွဲရမည် (False) — `math.copysign` ဖြင့် sign စစ်ရမည်။
3. `js_loose_eq(a, b)` — number vs string တွင် string ကို number ပြောင်း၍ ယှဉ်ရမည်။ `None` (null) နှင့် `"UNDEF"` (undefined) သည် loose တွင် True ဖြစ်ရမည်။
4. Object နှစ်ခု contents တူသော်လည်း identity မတူလျှင် strict False ဖြစ်ကြောင်း စစ်ရမည်။

အဆင့်များ —

1. Type ကို ကိုယ်စားပြုသည့် helper (`js_typeof`) ရေးပြီး strict equality တွင် type စစ်ရမည်။
2. NaN ကို `math.isnan` ဖြင့် သီးခြား ကိုင်တွယ်ရမည်။
3. `math.copysign(1, a)` ဖြင့် `-0` ၏ sign ကို ခွဲခြားရမည်။
4. Case စာရင်းဖြင့် assert စစ်ရမည် — strict ၇ ခု၊ loose ၃ ခု၊ Object.is ၃ ခု၊ reference ၂ ခု။

အောင်မြင်မှုကို စစ်သည့် နည်းလမ်း — `[OK] exercise_1 — equality and comparison rules passed` ပေါ်လာရမည်။ `1 === "1"` False၊ `NaN === NaN` False၊ `Object.is(NaN, NaN)` True၊ `{id:1} === {id:1}` False ဖြစ်ရမည်။

## Exercise 2 — calculator dispatch and guards

Console calculator ၏ logic ကို Python ဖြင့် ရေးရမည် — guard clause ဖြင့် input စစ်ပြီး switch-style dispatch ဖြင့် တွက်ချက်ရမည်။ JavaScript ဖက်တွင် `code/src/calculator.js` သည် ဤပုံစံ အတိုင်း ဖြစ်သည်။

လိုအပ်ချက် —

1. `is_number(v)` — int/float ဖြစ်ရမည်၊ bool မဖြစ်ရ (Python တွင် bool သည် int ၏ subclass)၊ finite ဖြစ်ရမည် (`math.isfinite`)။
2. `calculate(op, a, b)` — operand မမှန်လျှင် `{"ok": False, "error": "operands must be finite numbers"}` ချက်ချင်း ပြန်ရမည် (early return)။
3. Operator လေးမျိုး — add, subtract, multiply, divide။ Divide တွင် `b == 0` လျှင် division by zero error ပြန်ရမည်။
4. မသိသော operator တွင် `unknown operator: <op>` error ပြန်ရမည်။

အဆင့်များ —

1. Guard ကို function ၏ ပထမဆုံး စာကြောင်းအဖြစ် ထားရမည်။
2. Operator အလိုက် ခွဲရေးပြီး case တိုင်းတွင် ချက်ချင်း return ရမည် (fall-through မရှိစေရ)။
3. Case ၇ ခု — အောင်မြင် ၄ ခု၊ division by zero ၁ ခု၊ string operand ၁ ခု၊ unknown operator ၁ ခု — ဖြင့် assert စစ်ရမည်။

အောင်မြင်မှုကို စစ်သည့် နည်းလမ်း — `[OK] exercise_2 — calculator dispatch and guards passed` ပေါ်လာရမည်။ `add(7, 5) = 12`၊ `divide(5, 0) = ERROR division by zero`၊ `add("3", 4)` သည် error ဖြစ်ရမည်။

## Exercise 3 — closures: counter and once

Python closure ဖြင့် JavaScript ၏ closure pattern နှစ်ခုကို တည်ဆောက်ရမည် — counter factory နှင့် once။ JavaScript ဖက်တွင် `code/src/closure-counter.js` သည် ဤပုံစံ အတိုင်း ဖြစ်သည်။

လိုအပ်ချက် —

1. `create_counter(start)` — `increment`, `value`, `reset` function သုံးခု ပါသည့် dict ပြန်ရမည်။ `count` သည် private ဖြစ်ရမည် — `nonlocal` ဖြင့်သာ ပြင်နိုင်ရမည်။
2. Factory နှစ်ကြိမ် ခေါ်လျှင် environment သီးခြားစီ ဖြစ်ရမည် — counter `a` ၏ တိုးမှုသည် counter `b` ကို မထိရ။
3. `once(fn)` — ထုပ်ထားသော function ကို မည်မျှပင် ခေါ်စေ ကိုယ်ထည် တစ်ကြိမ်သာ run ရမည်၊ ရလဒ်ကို မှတ်ထားပြီး ပြန်ပေးရမည်။
4. `make_adder(x)` — `x` ကို မှတ်မိနေသော function ပြန်ရမည် (lexical scope)။

အဆင့်များ —

1. Inner function ထဲတွင် `nonlocal count` ကြေညာပြီး ပြင်ရမည် — ဤသည်မှာ JS ၏ closure capture နှင့် တူညီသည်။
2. Once တွင် state dict (`called`, `result`) ကို capture လုပ်ရမည်။
3. Counter `a` ကို 10 မှ စ၍ increment ၂ ကြိမ်၊ reset ၁ ကြိမ်၊ counter `b` ကို increment ၁ ကြိမ် စမ်းရမည်။
4. Once ကို ၂ ကြိမ် ခေါ်ပြီး run count 1 ဖြစ်ကြောင်း assert စစ်ရမည်။

အောင်မြင်မှုကို စစ်သည့် နည်းလမ်း — `[OK] exercise_3 — closures passed` ပေါ်လာရမည်။ `a`: 10 → 11 → 12 → reset 10၊ `b`: 1၊ once ၏ body run count 1၊ `make_adder(5)(3)` → 8 ဖြစ်ရမည်။

## Exercise 4 — hoisting, TDZ, scope chain, loop bindings

Hoisting/TDZ/scope chain ကို dict ဖြင့် simulate လုပ်ပြီး var loop bug ကို Python ဖြင့် ပြရမည်။ JavaScript ဖက်တွင် `code/src/scope-hoisting.js` သည် ဤအပြုအမူများကို တိုက်ရိုက် ပြသည်။

လိုအပ်ချက် —

1. Scope chain ကို dict list ဖြင့် ကိုယ်စားပြုရမည် (အတွင်းဆုံး အရင်)။ `lookup(chain, name)` သည် အနီးဆုံး binding ကို ပြန်ရမည်၊ မတွေ့လျှင် error တက်ရမည်။
2. Hoisting model — scope dict တွင် `var` variable သည် `"UNDEF"` ဖြင့် ရှိရမည်၊ function သည် ကိုယ်ထည်ဖြင့် ရှိရမည်၊ `let` variable သည် `"TDZ"` marker ဖြင့် ရှိရမည်။ TDZ marker ဖတ်လျှင် ReferenceError simulate လုပ်ရမည်။
3. ကြေညာချက် စာကြောင်း run ပြီးမှ (dict ထဲ တန်ဖိုး အစစ် ထည့်ပြီးမှ) TDZ ပြီးဆုံးကြောင်း စစ်ရမည်။
4. Var loop bug — shared binding dict တစ်ခုကို callback သုံးခု မျှသုံးပြီး loop ပြီးမှ ခေါ်လျှင် `[3, 3, 3]` ရကြောင်း၊ let loop (default argument ဖြင့် per-iteration capture) တွင် `[0, 1, 2]` ရကြောင်း စစ်ရမည်။

အဆင့်များ —

1. Chain lookup ကို loop ဖြင့် အလွှာလိုက် ရှာရမည်။
2. Read helper တွင် `"TDZ"` marker စစ်ပြီး RuntimeError ပစ်ရမည်။
3. Shared dict + lambda list ဖြင့် var bug ကို ပြရမည်။
4. `lambda j=j: j` ဖြင့် let ၏ fresh binding ကို simulate လုပ်ရမည်။

အောင်မြင်မှုကို စစ်သည့် နည်းလမ်း — `[OK] exercise_4 — hoisting, TDZ, scope chain, loop bindings passed` ပေါ်လာရမည်။ Var callbacks `[3, 3, 3]`၊ let callbacks `[0, 1, 2]`၊ TDZ read တွင် ReferenceError ဖြစ်ရမည်။
