# Module 01 — လေ့ကျင့်ခန်းများ

ဤလေ့ကျင့်ခန်း ၄ ခုသည် typeof ဇယား၊ scope simulation၊ reference semantics၊ coercion ဇယားတို့ကို ကိုယ်တိုင် တွက်ချက်စစ်ဆေးခြင်း ဖြစ်သည်။ JavaScript demo များကို `code/src/` တွင် run နိုင်ပြီး Python lab (`lab.py`) တွင် သဘောတရားများကို ပြန်လည် simulate လုပ်စစ်ထားသည်။

## Exercise 1 — typeof ဇယားကို ခန့်မှန်းပြီး စစ်ခြင်း

**လိုအပ်ချက်** —

- Primitive ၇ မျိုးနှင့် object/array/function ၏ `typeof` ရလဒ်ကို ကိုယ်တိုင် ခန့်မှန်းရမည်။
- `typeof null` ၏ quirk ကို သိရမည်။
- Boolean ကို number နှင့် မရောထွေးစေရန် type စစ်သည့် အစဉ်ကို နားလည်ရမည်။

**အဆင့်များ** —

1. `code/src/types.js` ကို run ၍ `TYPEOF:` လိုင်းများကို မှတ်ရမည်။
2. Value တစ်ခုစီ၏ typeof ရလဒ်ကို ဇယားဖြင့် ရေးရမည် — string, number, boolean, null, undefined, symbol, bigint, object, array, function။
3. `typeof null` သည် `"object"` ဖြစ်ကြောင်းနှင့် ၎င်းသည် quirk ဖြစ်ကြောင်း မှတ်ရမည်။
4. Lab ၏ `js_typeof()` function တွင် boolean ကို int မတိုင်မီ စစ်ရခြင်း၏ အကြောင်းရင်းကို ရှင်းပြရမည် (Python တွင် bool သည် int ၏ subclass ဖြစ်သောကြောင့်)။
5. Array စစ်ရန် `Array.isArray()` လိုအပ်ကြောင်း ဖော်ပြရမည်။

**အောင်မြင်မှုကို စစ်သည့် နည်းလမ်း** — ဇယား၏ ရလဒ် ၁၀ ခုလုံး `types.js` ၏ တကယ် run ရလဒ်နှင့် တူရမည်။ Lab ၏ `exercise_1()` သည် case ၇ ခုကို assert ဖြင့် စစ်ပြီး `[OK] exercise_1 — typeof table passed` print ရမည်။

## Exercise 2 — Scope simulation (let/const/var)

**လိုအပ်ချက်** —

- let ၏ block scope နှင့် var ၏ function scope ကွာခြားချက်ကို ပြသရမည်။
- var loop bug နှင့် let loop ၏ မှန်ကန်မှုကို နှိုင်းယှဉ်ရမည်။
- const သည် binding ကို ကာကွယ်ပြီး object content ကို မကာကွယ်ကြောင်း ပြရမည်။

**အဆင့်များ** —

1. `code/src/variables.js` ကို run ၍ `LET-BLOCK`, `LET-OUTER`, `VAR-LOOP`, `LET-LOOP` ရလဒ်များကို မှတ်ရမည်။
2. Lab တွင် let block scope ကို Python function ဖြင့် simulate လုပ်ရမည် — outer binding နှင့် block binding သီးခြား ဖြစ်ကြောင်း ပြရမည်။
3. var loop bug ကို shared dict ဖြင့် simulate လုပ်ရမည် — callback အားလုံး နောက်ဆုံး value (3) ကို မျှသုံးကြောင်း ပြရမည်။
4. let loop ကို default argument (`lambda j=j`) ဖြင့် simulate လုပ်ရမည် — iteration တိုင်း value ကို ဖမ်းထားကြောင်း ပြရမည်။
5. const object mutation ကို dict ပြင်ခြင်းဖြင့် ပြရမည် — binding မပြောင်းဘဲ content ပြင်နိုင်ကြောင်း။

**အောင်မြင်မှုကို စစ်သည့် နည်းလမ်း** — var loop ရလဒ် `[3, 3, 3]`၊ let loop ရလဒ် `[0, 1, 2]` ဖြစ်ရမည်။ Outer=10, block=99 ဖြစ်ရမည်။ Const object ၏ retries=5 ဖြစ်ရမည်။ Lab ၏ `exercise_2()` သည် `[OK] exercise_2 — scope simulation passed` print ရမည်။

## Exercise 3 — Reference semantics နှင့် primitive immutability

**လိုအပ်ချက်** —

- Object assignment သည် reference ကူးခြင်း ဖြစ်ကြောင်း ပြရမည်။
- Content တူသော်လည်း object သီးခြား ဖြစ်ကြောင်း (`===` false) ပြရမည်။
- Primitive သည် immutable ဖြစ်ကြောင်း ပြရမည်။
- Deep copy ဖြင့် reference ဖြတ်တောက်နိုင်ကြောင်း ပြရမည်။

**အဆင့်များ** —

1. `code/src/types.js` ၏ `REFERENCE`, `REFERENCE-DISTINCT`, `PRIMITIVE` လိုင်းများကို မှတ်ရမည်။
2. Lab တွင် `a = {"count": 1}; b = a; b["count"] = 2` လုပ်ပြီး `a["count"]` လည်း 2 ဖြစ်ကြောင်း assert ဖြင့် စစ်ရမည်။
3. `a is b` true ဖြစ်ပြီး `a is c` (content တူသည့် သီးခြား object) false ဖြစ်ကြောင်း စစ်ရမည်။
4. String ၏ `.upper()` သည် value အသစ် ပြန်ပေးပြီး မူရင်း မပြောင်းကြောင်း ပြရမည်။
5. `copy.deepcopy()` ဖြင့် deep copy လုပ်ပြီး ပြင်လျှင် မူရင်း မထိကြောင်း စစ်ရမည် (JavaScript ၏ `structuredClone` နှင့် တူညီသည့် သဘောတရား)။

**အောင်မြင်မှုကို စစ်သည့် နည်းလမ်း** — `a.count=2, b.count=2, a is b -> True`၊ `a is c -> False`၊ original `'immutable'` မပြောင်း၊ deep copy ပြင်လျှင် a.count=2 ဆက်ဖြစ်ရမည်။ Lab ၏ `exercise_3()` သည် `[OK] exercise_3 — reference semantics passed` print ရမည်။

## Exercise 4 — Coercion ဇယားတွက်ပြီး calculator checkpoint

**လိုအပ်ချက်** —

- `+`, `-`, `==`, `===`, truthiness ၏ coercion စည်းမျဉ်းကို ကိုယ်တိုင် တွက်ရမည်။
- Validation ဖြင့် type မှားသည့် input ကို ငြင်းပယ်တတ်ရမည်။
- JSON payload ၏ string number ကို explicit ပြောင်းတတ်ရမည်။

**အဆင့်များ** —

1. `code/src/operators.js` ကို run ၍ coercion ရလဒ်များကို မှတ်ရမည်။
2. Lab တွင် `js_plus`, `js_minus`, `js_loose_eq`, `js_truthy` function များ ရေးရမည် — string ပါလျှင် `+` သည် concatenation၊ `-` သည် number conversion လုပ်ကြောင်း။
3. `"3" + 4 = "34"`, `3 + 4 = 7`, `"3" - 4 = -1` ကို assert ဖြင့် စစ်ရမည်။
4. `1 == "1"` true (loose)၊ `1 === "1"` false (strict) ကို နှိုင်းယှဉ်ရမည်။
5. `code/src/calculator.js` ကို run ၍ `validateNumber` က string/boolean ကို ငြင်းပယ်ကြောင်းနှင့် `Number(payload.a)` ဖြင့် explicit ပြောင်းကြောင်း စစ်ရမည်။

**အောင်မြင်မှုကို စစ်သည့် နည်းလမ်း** — Coercion ဇယား၏ ရလဒ်များ `operators.js` နှင့် တူရမည်။ Calculator သည် `ADD: 7`, `REJECTED: a must be a number, got string`, `CONVERTED: 7`, `CALCULATOR-OK` print ရမည်။ Lab ၏ `exercise_4()` သည် `[OK] exercise_4 — coercion table passed` print ရမည်။
