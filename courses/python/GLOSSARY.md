# Glossary — Python Bootcamp ဝေါဟာရပေါင်းချုပ်

ဤ course တစ်ခုလုံးတွင် သုံးထားသည့် technical term များကို module အလိုက် စုစည်းထားသည်။
Term များကို English အတိုင်းထားပြီး မြန်မာလို အတိုချုပ် ရှင်းပြထားသည်။ အသေးစိတ်ကို
သက်ဆိုင်ရာ module ၏ `vocabulary.md` နှင့် `explanation.md` တွင် ဖတ်နိုင်သည်။

## Module 01 — Python အခြေခံ

| Term | မြန်မာ ရှင်းလင်းချက် | တွေ့ရသည့်နေရာ |
|---|---|---|
| **syntax** | သင်္ကေတများကို မည်သို့ စီစဉ်ရမည် ဆိုသည့် ရေးသားပုံ စည်းမျဉ်း။ ချိုးဖောက်လျှင် `SyntaxError` သို့မဟုတ် `IndentationError` ဖြစ်သည်။ | ၁။ ပြဿနာ |
| **semantics** | run ချိန်တွင် code က ဘာကို လုပ်ဆောင်မည် ဆိုသည့် အဓိပ္ပာယ်။ syntax မှန်၍ semantics မှားလျှင် error မ ထွက်ဘဲ ရလဒ် မှားသည်။ | ၁။ ပြဿနာ |
| **indentation** | block ကို ခွဲပြသည့် ဘယ်ဘက် အကွာအဝေး။ Python တွင် block ကို ပြသည့် တစ်ခုတည်းသော အမှတ်အသား ဖြစ်သည်။ space 4 ခု တစ်သမတ်တည်း သုံးရသည်။ | ၂။ Beginner |
| **block** | indentation ဖြင့် စုထားသည့် code လိုင်းအစု။ `:` ဖြင့် အဆုံးသတ်သည့် လိုင်း၏ အောက်တွင် လာသည်။ | ၂။ Beginner |
| **variable** | memory ထဲရှိ object တစ်ခုနှင့် ချိတ်ဆက်ထားသည့် အမည်။ သေတ္တာ မဟုတ်ပါ။ | ၃။ Core |
| **binding** | အမည်တစ်ခုကို object တစ်ခုနှင့် ချိတ်ဆက်သည့် လုပ်ဆောင်ချက်။ `=` ဖြင့် ပြုသည်။ | ၃။ Core |
| **dynamic typing** | datatype ကို ကြိုတင် ကြေညာရန် မလိုဘဲ run ချိန်တွင် Python က အလိုအလျောက် ဆုံးဖြတ်ခြင်း။ | ၃။ Core |
| **snake_case** | စာလုံးအားလုံး အောက်တန်းဖြင့် စကားလုံးကြား `_` ထည့်သည့် အမည်ပေးပုံစံ။ `student_count` ကဲ့သို့။ | ၂။ Beginner |
| **multiple assignment** | တစ်လိုင်းတည်းတွင် အမည်များစွာကို object များစွာနှင့် ချိတ်ခြင်း။ `x, y = 1, 2` ကဲ့သို့။ | ၃။ Core |
| **numeric promotion** | အနိမ့်အဆင့် ကိန်းနှင့် အမြင့်အဆင့် ကိန်း တွေ့လျှင် ရလဒ်သည် အမြင့်အဆင့် ဖြစ်လာခြင်း။ အစီအစဉ်မှာ `int → float → complex` ဖြစ်သည်။ | ၃။ Core |
| **immutable** | ဖန်တီးပြီးနောက် အတွင်းတန်ဖိုးကို ပြင်၍ မရသည့် object။ int, float, complex, str, bool, None အားလုံး immutable ဖြစ်သည်။ | ၃။ Core |
| **slicing** | `start:stop:step` ဖြင့် string ၏ အပိုင်းကို ဖြတ်ယူခြင်း။ `stop` အညွှန်း မပါဝင်ပါ။ | ၃။ Core |
| **operator precedence** | expression တစ်ခုတွင် operator များ လုပ်ဆောင်သည့် ဦးစားပေး အစီအစဉ်။ `2 + 3 * 4` သည် `14` ဖြစ်သည်။ | ၃။ Core |
| **floor division** | `//` ဖြင့် ရလဒ်ကို အောက်ဘက် အနီးဆုံး ကိန်းပြည့်သို့ လှည့်သည့် စားခြင်း။ `-7 // 2` သည် `-4` ဖြစ်သည်။ | ၃။ Core |
| **modulo** | `%` ဖြင့် စားလဒ်၏ အကြွင်းကို ရယူခြင်း။ အကြွင်း၏ လက္ခဏာသည် စားကိန်းကို လိုက်သည်။ | ၃။ Core |
| **short-circuit** | `and` နှင့် `or` တွင် ရလဒ် သေချာပြီးဖြစ်လျှင် ကျန် အပိုင်းကို မ run တော့ခြင်း။ | ၃။ Core |
| **identity** | `is` ဖြင့် object တူညီမှုကို စစ်ခြင်း။ တန်ဖိုးအတွက် `==`၊ `None` အတွက် `is` ကို သုံးရသည်။ | ၄။ Advanced |
| **float precision** | binary float ဖြင့် ဒသမကိန်းကို တိတိကျကျ မ ကိုယ်စားပြုနိုင်ခြင်း။ `0.1 + 0.2` သည် `0.3` နှင့် တိတိကျကျ မညီပါ။ | ၄။ Advanced |
| **Decimal** | ဆယ်အခြေခံဖြင့် တွက်သည့် ဒသမကိန်း အမျိုးအစား။ ငွေရေးကြေးရေး တွက်ချက်မှုတွင် float ထက် တိကျသည်။ | ၄။ Advanced |
| **bytecode** | compiler က source မှ ထုတ်သည့် PVM ၏ အလယ်အလတ် ညွှန်ကြားချက်စု။ flat ဖြစ်ပြီး stack machine ဖြင့် run သည်။ | ၅။ Expert |
| **refcount** | object တစ်ခုကို ညွှန်နေသည့် အရေအတွက်။ သုည ဖြစ်လျှင် object ပျက်သွားသည်။ | ၅။ Expert |
| **hash** | object တစ်ခုကို ကိုယ်စားပြုသည့် ကိန်းဂဏန်း။ တန်ဖိုး တူညီလျှင် hash လည်း တူညီရမည်။ | ၅။ Expert |
| **timeit** | run ချိန် ကုန်ကျစရိတ်ကို တိုင်းတာသည့် standard library module။ ခန့်မှန်းချက်ထက် တိုင်းတာမှုကို ယုံရသည်။ | ၅။ Expert |

## Module 02 — Control Flow

| Term | မြန်မာ ရှင်းလင်းချက် | တွေ့ရသည့်နေရာ |
|---|---|---|
| **control flow** | program ၏ ဆုံးဖြတ်ချက် (branching) နှင့် ထပ်ခါ လုပ်ဆောင်မှု (iteration) ကို ထိန်းချုပ်သည့် အခြေခံအပိုင်း။ | ၁။ ပြဿနာ |
| **branching** | အခြေအနေ မှန်/မှား အလိုက် မည်သည့် block ကို run မည် ရွေးသည့် အပိုင်း။ `if` / `elif` / `else` ဖြစ်သည်။ | ၁။ ပြဿနာ |
| **iteration** | block တစ်ခုကို အကြိမ်များစွာ run သည့် အပိုင်း။ `for` နှင့် `while` ဖြစ်သည်။ | ၁။ ပြဿနာ |
| **indentation** | Python တွင် block ကို ပြသည့် တစ်ခုတည်းသော အမှတ်အသား။ space 4 ခု သုံးရသည်။ | ၂။ Beginner (01_python_basics တွင်လည်း ကြည့်) |
| **truthiness** | တန်ဖိုးတိုင်းကို `bool` အဖြစ် အဓိပ္ပာယ် ကောက်ယူသည့် သွင်ပြင်။ သုည၊ အလွတ်၊ `None` သည် အမှား ဖြစ်သည်။ | ၃။ Core |
| **nested condition** | `if` block တစ်ခု၏ အတွင်းတွင် `if` ထပ်ထည့်ထားသည့် ပုံစံ။ အဆင့် နှစ်ခု ရှိသည့် ဆုံးဖြတ်ချက်အတွက် သင့်သည်။ | ၃။ Core |
| **guard clause** | မဖြစ်သင့်သည့် အခြေအနေကို အစတွင် စစ်ပြီး ချက်ချင်း ထွက်သည့် နည်း။ block အတွင်းပိုင်း ထပ်ခြင်းကို လျှော့သည်။ | ၃။ Core |
| **ternary expression** | `မှန်လျှင်တန်ဖိုး if အခြေအနေ else မှားလျှင်တန်ဖိုး` ပုံစံဖြင့် တန်ဖိုးတစ်ခု ပြန်သည့် expression။ | ၃။ Core |
| **iterable** | တစ်ခုချင်း ထုတ်ပေးနိုင်သည့် အရာ။ list, tuple, string, dict, set, `range`, file object စသည် ဖြစ်သည်။ | ၃။ Core |
| **range()** | `start`, `stop`, `step` သုံးခုဖြင့် ဂဏန်း အစီအစဉ်ကို ကိုယ်စားပြုသည့် object။ `stop` အညွှန်း မပါဝင်ပါ။ | ၃။ Core |
| **accumulator** | loop အတွင်း တန်ဖိုးတစ်ခုကို အဆင့်ဆင့် ပြောင်းလဲ စုစည်းသည့် variable။ ဥပမာ `total += x` ဖြစ်သည်။ | ၃။ Core |
| **break** | loop ကို ချက်ချင်း ရပ်ပြီး ကျန် ပတ်လမ်းများကို မ လုပ်တော့သည့် statement။ loop `else` ကို ကျော်စေသည်။ | ၃။ Core |
| **continue** | ဤပတ်လမ်းကို ကျော်ပြီး နောက် ပတ်လမ်းသို့ ဆက်သည့် statement။ loop `else` ကို မ ကျော်ပါ။ | ၃။ Core |
| **pass** | ဘာမှ မ လုပ်ဘဲ syntax အတွက် နေရာ ဖြည့်သည့် statement။ `continue` နှင့် မတူပါ။ | ၃။ Core |
| **loop else** | loop သည် `break` မပါဘဲ သဘာဝအတိုင်း ပြီးဆုံးလျှင် run သည့် `else` block။ "`no-break`" ဟု ဖတ်နိုင်သည်။ | ၃။ Core |
| **nested loop** | loop တစ်ခု၏ အတွင်းတွင် loop ထပ်ထည့်ထားခြင်း။ စုစုပေါင်း ပတ်လမ်းအရေအတွက်သည် နှစ်ခု၏ မြှောက်လဒ် ဖြစ်သည်။ | ၃။ Core |
| **off-by-one** | အရေအတွက် တစ်ခု လွဲခြင်း အမှား။ `range` ၏ `stop` မပါဝင်ခြင်းကြောင့် အဖြစ်အများဆုံး ဖြစ်သည်။ | ၃။ Core |
| **infinite loop** | အခြေအနေ မ ပြောင်းလဲသဖြင့် မ ရပ်တော့သည့် loop။ `Ctrl + C` ဖြင့် ရပ်နိုင်သည်။ | ၃။ Core |
| **unreachable branch** | အပေါ်ကွက်များ၏ အခြေအနေကြောင့် ဘယ်တော့မှ မ ရောက်နိုင်တော့သည့် `elif` သို့မဟုတ် `else` ကွက်။ | ၄။ Advanced |
| **short-circuit** | `and` နှင့် `or` သည် ရလဒ် သေချာလျှင် ကျန် အပိုင်းကို မ စစ်တော့ဘဲ ဆုံးဖြတ်ချက်ပေးသည့် တန်ဖိုးကို ပြန်ခြင်း။ | ၄။ Advanced (01_python_basics တွင်လည်း ကြည့်) |
| **chained comparison** | `1 < x < 10` ကဲ့သို့ နှိုင်းယှဉ်မှုများကို ဆက်ရေးခြင်း။ အလယ် တန်ဖိုးကို တစ်ကြိမ်သာ စစ်သည်။ | ၄။ Advanced |
| **bytecode** | compiler က source မှ ထုတ်သည့် ညွှန်ကြားချက်စု။ `if` သည် `COMPARE_OP` နှင့် `POP_JUMP_IF_FALSE` အဖြစ် ပေါ်သည်။ | ၅။ Expert (01_python_basics တွင်လည်း ကြည့်) |

## Module 03 — Data Structures (list, tuple, set, dict)

| Term | မြန်မာ ရှင်းလင်းချက် | တွေ့ရသည့်နေရာ |
|---|---|---|
| **Data structure** | တန်ဖိုး အများကို object တစ်ခုတည်းအတွင်း စုစည်းသိမ်းဆည်းပြီး index သို့မဟုတ် key ဖြင့် ပြန်လည် ရယူနိုင်သည့် ဖွဲ့စည်းပုံ | ၁။ ပြဿနာ |
| **list** | အစီအစဉ် ရှိပြီး ပြင်ဆင်နိုင်သည့် အကွက် စာရင်း၊ index ဖြင့် ရယူသည် | ၂။ Beginner |
| **index** | list အတွင်း အကွက်၏ နံပါတ်၊ သုညမှ စသည်၊ အနုတ် index သည် အဆုံးမှ ရေတွက်သည် | ၂။ Beginner |
| **slicing** | `list[start:stop:step]` ဖြင့် အပိုင်းဖြတ်ယူခြင်း၊ `stop` မပါဝင်ခြင်း | ၃။ Core — ၃.၄ (01_python_basics တွင်လည်း ကြည့်) |
| **nested list** | list အတွင်း ထပ်ထည့်ထားသည့် list၊ ဇယားကို သိမ်းရန် သုံးသည် | ၂။ Beginner — ၂.၂ |
| **append** | list ၏ အဆုံးတွင် element တစ်ခု ထပ်တိုးသည့် method၊ `extend` နှင့် မတူပါ | ၃။ Core — ၃.၁ |
| **extend** | argument ထဲမှ တန်ဖိုး တစ်ခုစီကို list သို့ ခွဲထည့်သည့် method | ၃။ Core — ၃.၁ |
| **list comprehension** | `[expr for item in iterable if cond]` ပုံစံဖြင့် list အသစ် တည်ဆောက်ခြင်း | ၃။ Core — ၃.၆ |
| **immutable** | ဖန်တီးပြီးနောက် အတွင်းတန်ဖိုးကို ပြင်၍ မရသည့် သဘော (tuple) | ၃။ Core — ၃.၉ (01_python_basics တွင်လည်း ကြည့်) |
| **unpacking** | tuple တစ်ခုကို variable အရေအတွက် တူညီအောင် ခွဲယူခြင်း၊ `*rest` ဖြင့် ကျန်သည့် တန်ဖိုးကို စုယူသည် | ၃။ Core — ၃.၉ |
| **set** | ထပ်တူတန်ဖိုး မရှိသည့် အစုအဝေး၊ index မရှိ၊ အဖွဲ့ဝင် စစ်ခြင်းကို O(1) ဖြင့် လုပ်သည် | ၃။ Core — ၃.၁၁ |
| **union / intersection / difference** | set နှစ်ခု၏ ပေါင်းစည်းခြင်း (union)၊ တူညီသည့် အပိုင်း (intersection)၊ ပထမ set တွင်သာ ရှိသည့် အပိုင်း (difference) | ၃။ Core — ၃.၁၂ |
| **dict** | key နှင့် value ကို ချိတ်ဆက်သိမ်းသည့် စုစည်းမှု၊ key ဖြင့် O(1) ရှာသည် | ၃။ Core — ၃.၁၃ |
| **dict comprehension** | `{k: v for ...}` ပုံစံဖြင့် dict အသစ် တည်ဆောက်ခြင်း | ၃။ Core — ၃.၁၅ |
| **aliasing** | object တစ်ခုတည်းကို အမည် နှစ်ခုဖြင့် ညွှန်းခြင်း၊ တစ်ခု ပြင်လျှင် ကျန်တစ်ခုပါ ပြောင်းသည် | ၄။ Advanced — ၄.၁ |
| **shallow copy / deep copy** | `copy()` နှင့် `[:]` သည် အတိမ်အနက် တစ်ဆင့်သာ ကူးသည်။ `copy.deepcopy` သည် data တစ်ခုလုံး အသစ် ဖန်တီးသည် | ၄။ Advanced — ၄.၂ |
| **hash** | immutable object မှ ကိန်းတစ်ခု တွက်ပေးသည့် လုပ်ငန်းစဉ်၊ dict နှင့် set သည် hash ကို အသုံးပြုသည် | ၄။ Advanced — ၄.၈ (01_python_basics တွင်လည်း ကြည့်) |
| **complexity (O(1) / O(n))** | အရေအတွက် တိုးလာသည့်အခါ ရှာဖွေမှု အချိန် တိုး/မတိုး ကို အတန်းအစားဖြင့် ဖော်ပြခြင်း | ၆။ နှိုင်းယှဉ်ဇယား |

## Module 04 — Functions (def, argument, lambda, map/filter)

| Term | မြန်မာ ရှင်းလင်းချက် | တွေ့ရသည့်နေရာ |
|---|---|---|
| **function** | `def` ဖြင့် သတ်မှတ်သည့်၊ အမည် နှင့် parameter နှင့် code အပိုင်း ပါဝင်သည့် တန်ဖိုး တစ်ခု | ၂။ Beginner |
| **parameter** | function သတ်မှတ်သည့် အခါ ကွင်းအတွင်း ရေးသည့် အမည် (အမည် ဖြစ်သည်) | ၂။ Beginner |
| **argument** | function ခေါ်သည့် အခါ ပေးသည့် တန်ဖိုး (တန်ဖိုး ဖြစ်သည်) | ၂။ Beginner |
| **return** | တန်ဖိုးကို ခေါ်သည့် နေရာသို့ ပို့ပြီး function ကို ရပ်စေသည့် statement၊ မပါလျှင် `None` ရသည် | ၂။ Beginner |
| **docstring** | function ၏ အလုပ်ကို ဖော်ပြသည့် `"""..."""` စာသား၊ `__doc__` တွင် သိမ်းထားသည် | ၂။ Beginner |
| **frame** | function တစ်ခု run နေစဉ် ၎င်း၏ local အမည်များ သိမ်းထားသည့် နေရာ | ၂။ Beginner |
| **default argument** | parameter တွင် တန်ဖိုး မပေးလျှင် သုံးမည့် ကြိုတင်သတ်မှတ်သည့် တန်ဖိုး | ၃။ Core — default argument |
| **keyword argument** | `အမည်=တန်ဖိုး` ပုံစံဖြင့် ခေါ်ခြင်း၊ အစီအစဉ် လိုက်နာရန် မလိုအပ် | ၃။ Core — keyword argument |
| **\*args** | positional argument အားလုံးကို tuple အဖြစ် စုယူသည့် parameter | ၃။ Core — `*args` |
| **\*\*kwargs** | keyword argument အားလုံးကို dict အဖြစ် စုယူသည့် parameter | ၃။ Core — `**kwargs` |
| **keyword-only parameter** | `*` ပြီးနောက်တွင် ရှိသည့် parameter၊ keyword ဖြင့်သာ ပေးနိုင်သည် | ၄။ Advanced — positional-only နှင့် keyword-only |
| **sentinel pattern** | mutable default ကို ရှောင်ရန် `None` ကို default ထားပြီး function အတွင်းတွင် object အသစ် ဖန်တီးသည့် ပုံစံ | ၃။ Core — ပြောင်းလဲနိုင်သည့် default |
| **scope** | အမည် တစ်ခု ရှိသည့် နေရာ၊ local၊ enclosing၊ global၊ builtin ဟူ၍ ခွဲခြားသည် | ၃။ Core — scope |
| **global** | function အတွင်းမှ module level အမည်ကို ပြင်ရန် ကြေညာသည့် keyword | ၃။ Core — scope |
| **LEGB** | အမည် ရှာသည့် အစီအစဉ် — Local၊ Enclosing၊ Global၊ Builtin | ၃။ Core — LEGB |
| **closure** | function အတွင်း ထပ်သတ်မှတ်ထားသည့် function သည် အပြင်ဘက် function ၏ local အမည်ကို မှတ်ထားနိုင်သည့် သဘော | ၃။ Core — closure |
| **nonlocal** | enclosing scope ၏ အမည်ကို ပြင်ရန် ကြေညာသည့် keyword | ၃။ Core — closure |
| **lambda** | expression တစ်ခုသာ ပါသည့် အမည်မဲ့ function၊ argument အဖြစ် ခဏ သုံးသည် | ၃။ Core — lambda |
| **map()** | element တစ်ခုစီကို function ဖြင့် ပြောင်းလဲပြီး iterator ပြန်ပေးသည့် builtin | ၃။ Core — map/filter |
| **filter()** | function က `True` ပြန်ပေးသည့် element များကိုသာ ထားသည့် builtin | ၃။ Core — map/filter |
| **sorted(key=...)** | key function ပြန်ပေးသည့် တန်ဖိုးဖြင့် စီသည့် function၊ မူရင်း list ကို မပြင်ပါ | ၃။ Core — map/filter |
| **UnboundLocalError** | function အတွင်း global အမည်ကို ဖတ်ပြီး ပြင်ရန် ကြိုးစားလျှင် ဖြစ်သည့် အမှား | ၃။ Core — UnboundLocalError |
| **pure function** | အပြင်ဘက် အခြေအနေကို မထိဘဲ အထည့်တန်ဖိုးမှ ရလဒ် ပြန်ပေးသည့် function | ၃။ Core — scope |

## Module 05 — Modules နှင့် Packages

| Term | မြန်မာ ရှင်းလင်းချက် | တွေ့ရသည့်နေရာ |
|---|---|---|
| **module** | `.py` extension ပါသည့် ဖိုင် တစ်ခု။ function၊ class နှင့် variable များ ပါဝင်နိုင်သည် | 1. ပြဿနာ |
| **package** | module များကို အုပ်စုတစ်ခု အဖြစ် စီမံရန် `__init__.py` ပါသည့် directory တစ်ခု | 3. Core |
| **import** | module object တစ်ခုကို ဖန်တီးပြီး အမည် တစ်ခုအဖြစ် namespace ထဲ ချိတ်သည့် စနစ်၏ အခြေခံ | 2. Beginner |
| **from-import** | `from math import sqrt` ပုံစံ။ လိုချင်သည့် အမည်ကို လက်ရှိ namespace ထဲ တိုက်ရိုက် ထည့်သည် | 3. Core |
| **alias** | `import statistics as stats` ပုံစံ။ အမည်ရှည်ကို အတိုချုံ့ရန် သုံးသည် | 3. Core |
| **star import** | `from math import *` ပုံစံ။ မည်သည့် အမည် ဝင်သည်ကို မသိနိုင်သဖြင့် production တွင် မသုံးသင့်ပါ | 3. Core |
| **namespace** | လက်ရှိ ဖိုင် သို့မဟုတ် module တစ်ခုတွင် အမည်များ သိမ်းထားသည့် နေရာ | 2. Beginner |
| **`__name__`** | module တစ်ခု၏ အမည်ကို ပြန်ပေးသည့် attribute။ script အဖြစ် run လျှင် `"__main__"` ဖြစ်သည် | 3. Core |
| **`__main__` guard** | `if __name__ == "__main__":` ပုံစံ။ ဖိုင်ကို import လုပ်သည့်အခါ demo code များ အလိုအလျောက် run ခြင်းမှ ကာကွယ်သည် | 3. Core |
| **`__init__.py`** | package ကို import လုပ်သည့်အခါ အလိုအလျောက် run သည့် ဖိုင်။ package ၏ အမည်နေရာကို သတ်မှတ်သည် | 3. Core |
| **submodule** | package directory အတွင်းရှိ module တစ်ခု (ဥပမာ `shop.pricing`) | 3. Core |
| **`__all__`** | `from x import *` လုပ်သည့်အခါ မည်သည့် အမည်များ ထွက်မည်ကို သတ်မှတ်သည့် စာရင်း | 3. Core |
| **relative import** | `from .pricing import with_tax` ကဲ့သို့ လက်ရှိ package ကို ရည်ညွှန်းသည့် import ပုံစံ | 3. Core |
| **standard library** | Python နှင့် အတူ တွဲပါလာသည့် module များ။ ထည့်သွင်းရန် မလိုဘဲ import လုပ်နိုင်သည် | 3. Core |
| **`sys.modules`** | import လုပ်ပြီးသား module object များကို သိမ်းထားသည့် cache dict | 2. Beginner |
| **`sys.path`** | module ရှာဖွေရန် directory များ၏ အစဉ်လိုက် list။ `sys.path[0]` သည် ရှာဖွေမှု အစ ဖြစ်သည် | 4. Advanced |
| **`pip`** | standard library တွင် မပါသည့် package များကို ထည့်သွင်းသည့် ကိရိယာ | 3. Core |
| **virtual environment** | project တစ်ခုစီအတွက် dependency ကို သီးခြား ထားရန် ဖန်တီးသည့် ပတ်ဝန်းကျင် (`python -m venv .venv`) | 3. Core |
| **`requirements.txt`** | ထည့်သွင်းထားသည့် package များနှင့် version များကို ရေးထားသည့် ဖိုင် | 3. Core |
| **circular import** | ဖိုင် နှစ်ခုက တစ်ခုကို တစ်ခု import လုပ်သည့်အခါ ဖြစ်ပေါ်သည့် အခြေအနေ | 4. Advanced |
| **namespace package** | `__init__.py` မပါဘဲ import လုပ်နိုင်သည့် directory (Python 3.3 နောက်ပိုင်း) | 4. Advanced |
| **lazy import** | module တစ်ခုကို function ကို ပထမဆုံး ခေါ်သည့် အချိန်တွင်မှ import လုပ်သည့် ပုံစံ | 5. Expert |
| **`.pyc`** | import လုပ်သည့်အခါ compile လုပ်ပြီး `__pycache__` ထဲ သိမ်းထားသည့် bytecode ဖိုင် | 5. Expert |

## Module 06 — File Handling

| Term | မြန်မာ ရှင်းလင်းချက် | တွေ့ရသည့်နေရာ |
|---|---|---|
| **file** | storage ပေါ်တွင် အမည် တစ်ခု ပေးထားသည့် byte အစုအဝေး | 1. ပြဿနာ |
| **text file** | စာလုံးများကို encoding ဖြင့် byte အဖြစ် ပြောင်းသိမ်းသည့် ဖိုင် (`.txt`၊ `.csv`၊ `.json`) | 1. ပြဿနာ |
| **binary file** | byte များကို အတိအကျ သိမ်းသည့် ဖိုင်။ encoding မပါ | 1. ပြဿနာ |
| **`open()`** | ဖိုင် object တစ်ခု ပြန်ပေးသည့် function။ path၊ mode နှင့် encoding ကို လက်ခံသည် | 3. Core |
| **mode** | ဖိုင်ကို မည်သို့ အသုံးပြုမည်ကို သတ်မှတ်သည့် argument (`r`၊ `w`၊ `a`၊ `r+`၊ `rb`) | 3. Core |
| **encoding** | byte နှင့် စာလုံး အကြား ပြောင်းလဲမှု၏ စည်းမျဉ်း (`utf-8` စသည်) | 3. Core |
| **`utf-8`** | မြန်မာ စာလုံးများ အပါအဝင် အက္ခရာ အားလုံးကို ဖုံးလွှမ်းသည့် encoding | 3. Core |
| **`with` context manager** | block ပြီးဆုံးသည့်အခါ ဖိုင်ကို အလိုအလျောက် ပိတ်ပေးသည့် ပုံစံ။ `__enter__`/`__exit__` ကို သုံးသည် | 3. Core |
| **file pointer** | ဖိုင် ထဲတွင် နောက် ဖတ် သို့မဟုတ် ရေးမည့် နေရာကို ညွှန်ပြသည့် အမှတ် | 2. Beginner |
| **`tell()`** | file pointer ၏ လက်ရှိ နေရာကို ပြန်ပေးသည့် method | 2. Beginner |
| **`seek()`** | file pointer ကို သတ်မှတ်သည့် နေရာသို့ ရွှေ့သည့် method (`seek(0)`) | 3. Core |
| **`read()`** | ဖိုင် တစ်ခုလုံး သို့မဟုတ် သတ်မှတ်ထားသည့် အရေအတွက်ကို `str` အဖြစ် ဖတ်သည့် method | 3. Core |
| **`readline()`** | pointer ၏ နေရာမှ လိုင်း တစ်လိုင်း ဖတ်သည့် method | 3. Core |
| **`readlines()`** | လိုင်း အားလုံးကို `list[str]` အဖြစ် ဖတ်သည့် method | 3. Core |
| **`write()`** | string တစ်ခုကို ဖိုင် ထဲ ရေးပြီး ရေးလိုက်သည့် စာလုံး အရေအတွက်ကို ပြန်ပေးသည့် method | 2. Beginner |
| **`writelines()`** | string list တစ်ခုကို အစဉ်လိုက် ရေးသည့် method။ `\n` ကို အလိုအလျောက် မထည့်ပါ | 3. Core |
| **CSV** | comma-separated values။ ဇယားပုံစံ ဒေတာကို စာသား အဖြစ် သိမ်းသည့် format | 3. Core |
| **JSON** | dict နှင့် list ကဲ့သို့ ဖွဲ့စည်းမှုကို စာသား အဖြစ် သိမ်းသည့် format | 3. Core |
| **`pathlib.Path`** | လမ်းကြောင်းကို OS အလိုက် မှန်ကန်စွာ ကိုင်တွယ်သည့် object။ `/` operator ဖြင့် ပေါင်းသည် | 3. Core |
| **`newline=""`** | `open()` တွင် လိုင်း အဆုံးသတ် ပြောင်းလဲမှုကို ပိတ်ရန် ပေးသည့် argument (CSV တွင် မဖြစ်မနေ လိုသည်) | 3. Core |
| **mojibake** | encoding မှားဖြင့် ဖတ်သည့်အခါ စာလုံးများ အဓိပ္ပာယ် မရှိတော့ဘဲ ပျက်သွားသည့် အခြေအနေ | 3. Core |
| **buffer / `flush()`** | `write()` လုပ်သည့် ဒေတာကို disk မပို့မီ စုထားသည့် နေရာ။ `flush()` က OS ထံ ပို့သည် | 4. Advanced |
| **BOM** | `utf-8-sig` ဖြင့် ရေးသည့်အခါ ဖိုင် အစတွင် ထည့်သည့် byte သုံးခု။ မဖယ်လျှင် ပထမ column အမည်တွင် ကပ်ပါသည် | 4. Advanced |
| **atomic write** | `.tmp` ဖိုင်သို့ ရေးပြီး `os.replace()` ဖြင့် အမည် လဲသည့် ပုံစံ။ တစ်ပိုင်းတစ်စ ဖိုင် မဖြစ်စေရန် ကာကွယ်သည် | 5. Expert |

## Module 07 — Exception Handling

| Term | မြန်မာ ရှင်းလင်းချက် | တွေ့ရသည့်နေရာ |
|---|---|---|
| **Exception** | program run နေစဉ် ဖြစ်ပေါ်သည့် ချိုးဖောက်မှုကို ကိုယ်စားပြုသည့် object တစ်ခု | 2. Beginner |
| **Traceback** | error ဖြစ်သည့် ခေါ်ဆိုမှု အစီအစဉ်ကို ဖော်ပြသည့် အစီရင်ခံစာ | 2. Beginner |
| **try** | exception ဖြစ်နိုင်သည့် code ကို ဝိုင်းထားသည့် block | 3. Core |
| **except** | သီးခြား exception အမျိုးအစားကို ဖမ်းသည့် block | 3. Core |
| **else** | `try` အတွင်း exception မဖြစ်မှသာ လုပ်ဆောင်သည့် block | 3. Core |
| **finally** | exception ဖြစ်စေ မဖြစ်စေ အမြဲ လုပ်ဆောင်သည့် block | 3. Core |
| **handler** | exception တစ်ခုကို ကိုင်တွယ်သည့် `except` block | 4. Advanced |
| **raise** | exception ကို ကိုယ်တိုင် မြှင့်တင်သည့် keyword | 3. Core |
| **custom exception** | `Exception` မှ ဆင်းသက်ပြီး အပလီကေးရှင်းအတွက် ရေးသည့် error class | 3. Core |
| **exception chaining** | `raise ... from ...` ဖြင့် မူလ အကြောင်းရင်းကို ထိန်းသိမ်းခြင်း | 4. Advanced |
| **`__cause__`** | chaining တွင် မူလ exception ကို သိမ်းထားသည့် attribute | 4. Advanced |
| **`__suppress_context__`** | `raise ... from None` ဖြင့် context ကို ဖုံးကွယ်ကြောင်း ပြသည့် flag | 4. Advanced |
| **ValueError** | အမျိုးအစား မှန်သော်လည်း တန်ဖိုး မသင့်လျော်လျှင် ဖြစ်ပေါ်သည့် exception | 3. Core |
| **TypeError** | အမျိုးအစား ကိုယ်တိုင် မကိုက်ညီလျှင် ဖြစ်ပေါ်သည့် exception | 3. Core |
| **ZeroDivisionError** | သုညဖြင့် စားလျှင် ဖြစ်ပေါ်သည့် exception | 3. Core |
| **bare except** | အမျိုးအစား မဖော်ပြဘဲ အားလုံးကို ဖမ်းသည့် `except` (ရှောင်ရန်) | 5. Expert |
| **BaseException** | `KeyboardInterrupt` နှင့် `SystemExit` ပါဝင်သည့် အခြေခံဆုံး exception | 5. Expert |
| **EAFP** | အလုပ်လုပ်ကြည့်ပြီး error ကို ဖမ်းသည့် ပုံစံ (Easier to Ask Forgiveness than Permission) | 5. Expert |
| **LBYL** | အလုပ်မလုပ်မီ အခြေအနေကို စစ်သည့် ပုံစံ (Look Before You Leap) | 5. Expert |
| **`__traceback__`** | exception တွင် frame များကို ကိုင်ထားသည့် attribute | 5. Expert |

## Module 08 — Classes နှင့် Objects

| Term | မြန်မာ ရှင်းလင်းချက် | တွေ့ရသည့်နေရာ |
|---|---|---|
| **class** | object များ ဖန်တီးရန် ပုံစံ သတ်မှတ်သည့် blueprint | 2. Beginner |
| **object** | class မှ ဖန်တီးထားသည့် အရာ၊ ကိုယ်ပိုင် attribute ရှိသည် | 2. Beginner |
| **blueprint** | object ဖန်တီးရန် class ကို ရည်ညွှန်းသည့် စကားလုံး | 2. Beginner |
| **attribute** | object တွင် သိမ်းထားသည့် တန်ဖိုး (data) | 3. Core |
| **method** | class အတွင်း သတ်မှတ်ထားသည့် function (အပြုအမူ) | 3. Core |
| **`__init__`** | object ဖန်တီးချိန်တွင် attribute များ သတ်မှတ်သည့် initializer method | 3. Core |
| **self** | လက်ရှိ object ကို ရည်ညွှန်းသည့် ပထမ parameter | 3. Core |
| **instance attribute** | object တစ်ခုစီတွင် သီးခြား သိမ်းသည့် တန်ဖိုး | 3. Core |
| **class attribute** | class တစ်ခုလုံးအတွက် မျှဝေသည့် တန်ဖိုး | 3. Core |
| **inheritance** | parent class ၏ data နှင့် အပြုအမူကို child class ဆက်ခံခြင်း | 4. Advanced |
| **`super()`** | MRO အတိုင်း နောက် class ကို ခေါ်ရန် သုံးသည့် function | 4. Advanced |
| **method overriding** | child class တွင် parent ၏ method ကို ပြန်လည် သတ်မှတ်ခြင်း | 4. Advanced |
| **polymorphism** | object အမျိုးအစား မတူသည့်အခါ ခေါ်သည့် code မခွဲဘဲ တူညီစွာ ကိုင်တွယ်ခြင်း | 4. Advanced |
| **abstract base class** | `abc` ဖြင့် child များ ဖြည့်ရမည့် စာချုပ် သတ်မှတ်သည့် class | 4. Advanced |
| **`@abstractmethod`** | child များ မဖြစ်မနေ အကောင်အထည်ဖော်ရမည့် method ကို သတ်မှတ်သည့် decorator | 4. Advanced |
| **MRO** | method ရှာသည့် class အစီအစဉ် (Method Resolution Order) | 4. Advanced |
| **encapsulation** | attribute ကို `_`၊ `__` နှင့် `@property` ဖြင့် ကာကွယ်ခြင်း | 5. Expert |
| **name mangling** | `__name` ကို `_Class__name` သို့ ပြောင်းလဲသည့် ယန္တရား | 5. Expert |
| **`@property`** | attribute ဖတ်ခြင်းကို method ဖြင့် ထိန်းသည့် decorator | 5. Expert |
| **magic method** | `__str__` ကဲ့သို့ ဘာသာစကားက ကိုယ်တိုင် ခေါ်သည့် dunder method | 5. Expert |
| **operator overloading** | `+`၊ `==` ကဲ့သို့ operator များအတွက် magic method သတ်မှတ်ခြင်း | 5. Expert |
| **`__str__`** | အသုံးပြုသူ ဖတ်ရန် စာသားကို ပြန်သည့် magic method | 5. Expert |
| **`__repr__`** | developer အတွက် တိကျသည့် ကိုယ်စားပြုမှုကို ပြန်သည့် magic method | 5. Expert |

## Module 09 — Advanced Concepts (Iterator, Generator, Decorator)

| Term | မြန်မာ ရှင်းလင်းချက် | တွေ့ရသည့်နေရာ |
|---|---|---|
| **iterable** | `__iter__` method ပါသည့် object ဖြစ်ပြီး `for` loop ဖြင့် ဖြတ်သန်းနိုင်သည်။ list, tuple, str, dict, set စသည်တို့ ပါဝင်သည်။ | 3. Core (02_control_flow တွင်လည်း ကြည့်) |
| **iterator** | `__iter__` နှင့် `__next__` နှစ်ခုလုံး ပါသည့် object ဖြစ်ပြီး လက်ရှိ အနေအထားကို မှတ်ထားသည်။ | 3. Core |
| **`__iter__`** | iterator ကို ပြန်ပေးသည့် method ဖြစ်ပြီး iterator တွင် `self` ကို ပြန်ပေးသည်။ | 3. Core |
| **`__next__`** | နောက်တန်ဖိုး တစ်ခုကို ပြန်ပေးသည့် method ဖြစ်ပြီး ကုန်လျှင် `StopIteration` ကို မြှင့်သည်။ | 3. Core |
| **`iter()`** | iterable မှ iterator အသစ် တစ်ခုကို ဖန်တီးပေးသည့် built-in function။ | 2. Beginner |
| **`next()`** | iterator မှ နောက်တန်ဖိုး တစ်ခုကို ဆွဲထုတ်သည့် built-in function။ | 2. Beginner |
| **StopIteration** | iterator ကုန်ဆုံးကြောင်း အချက်ပြသည့် exception ဖြစ်ပြီး `for` loop က ဖမ်းယူပြီး ရပ်သည်။ | 2. Beginner |
| **lazy evaluation** | တန်ဖိုးကို ကြိုတင် မထုတ်လုပ်ဘဲ တောင်းသည့် အချိန်တွင်မှ တစ်ခုချင်း ထုတ်လုပ်ခြင်း။ | 1. ပြဿနာ |
| **generator** | `yield` ပါသည့် function ဖြစ်ပြီး ခေါ်လိုက်လျှင် body မ run ဘဲ generator object ကို သာ ပြန်ပေးသည်။ | 3. Core |
| **`yield`** | function ကို ခေတ္တ ရပ်ပြီး တန်ဖိုးတစ်ခု ထုတ်ပေးသည့် keyword ဖြစ်ပြီး နောက်တစ်ကြိမ် ခေါ်လျှင် ရပ်ထားသည့်နေရာမှ ဆက်လုပ်သည်။ | 3. Core |
| **generator expression** | list comprehension ၏ ကွင်းစုံကို ကွင်းလုံးဖြင့် အစားထိုးရရှိသည့် တစ်ခုချင်း ထုတ်ပေးသည့် expression။ | 3. Core |
| **`itertools.islice`** | အဆုံးမရှိ generator မှ တန်ဖိုး အရေအတွက် ကန့်သတ်ပြီး ဖြတ်ယူသည့် function။ | 3. Core |
| **`yield from`** | အခြား generator တစ်ခုလုံးကို ကိုယ်စား ထုတ်ပေးပြီး ၎င်း၏ `return` တန်ဖိုးကိုပါ လက်ခံသည်။ | 4. Advanced |
| **`gi_frame`** | ရပ်ထားသည့် generator ၏ local variable များနှင့် အနေအထား ကိုင်ထားသည့် frame object။ | 5. Expert |
| **closure** | အတွင်း function တစ်ခုက အပြင် function ၏ variable ကို မှတ်ထားခြင်း။ | 3. Core (04_functions တွင်လည်း ကြည့်) |
| **decorator** | function တစ်ခုကို argument အဖြစ် ယူပြီး function အသစ် တစ်ခု ပြန်ပေးသည့် function။ | 3. Core |
| **wrapper** | decorator အတွင်းရှိ function ဖြစ်ပြီး အပိုအလုပ် လုပ်ပြီး မူလ function ကို ခေါ်သည်။ | 3. Core |
| **`functools.wraps`** | `__name__`, `__doc__` စသည့် metadata ကို wrapper သို့ ကူးပေးသည့် helper။ | 4. Advanced |
| **memoize** | argument တူသည့် ခေါ်မှုကို ထပ်မတွက်ဘဲ cache မှ ပြန်ပေးသည့် decorator ပုံစံ။ | 6. နှိုင်းယှဉ်ဇယား |
| **pipeline** | generator များကို ဆက်စပ်ပြီး တန်ဖိုးတစ်ခုသည် အဆင့်တိုင်းကို ဖြတ်သန်းစေသည့် ပုံစံ။ | 4. Advanced |

## Module 10 — Data Analysis (NumPy, pandas, matplotlib, seaborn)

| Term | မြန်မာ ရှင်းလင်းချက် | တွေ့ရသည့်နေရာ |
|---|---|---|
| **ndarray** | NumPy ၏ အခြေခံ object ဖြစ်ပြီး dtype တူညီသည့် ကိန်းများကို တစ်ဆက်တည်း memory block တစ်ခုတွင် သိမ်းထားသည်။ | 3. Beginner |
| **shape** | အတိုင်းအတာ တစ်ခုစီ၏ အရေအတွက်ကို ပြသည့် tuple ဖြစ်ပြီး `(2, 3)` ကဲ့သို့ ဖြစ်သည်။ | 3. Beginner |
| **dtype** | ndarray သို့မဟုတ် ကော်လံ တစ်ခုရှိ တန်ဖိုး တစ်ခုစီ၏ အမျိုးအစား။ | 4. Core |
| **vectorized operation** | loop မလိုဘဲ array တစ်ခုလုံးကို တစ်ပြိုင်နက် တွက်ချက်ခြင်း။ | 4. Core |
| **broadcasting** | shape မတူသည့် array နှစ်ခုကို တွက်ရာတွင် သေးငယ်သည့် array ကို ကူးယူဖြန့်သည့် စည်းမျဉ်း။ | 4. Core |
| **Boolean indexing** | boolean array ကို index အဖြစ် ပေး၍ condition ကိုက်ညီသည့် တန်ဖိုးများ ဆွဲထုတ်ခြင်း။ | 4. Core |
| **ufunc** | `np.sqrt`, `np.log` ကဲ့သို့ array တစ်ခုလုံးကို တစ်ပြိုင်နက် တွက်သည့် universal function။ | 4. Core |
| **Series** | index label ပါသည့် အတိုင်းအတာ တစ်ခုတည်း (1-D) array ဖြစ်ပြီး ဇယား၏ ကော်လံ တစ်ခုနှင့် တူသည်။ | 4. Core |
| **DataFrame** | label ပါသည့် အတိုင်းအတာ နှစ်ခု (2-D) ဇယား ဖြစ်ပြီး ကော်လံ တစ်ခုစီသည် Series ဖြစ်သည်။ | 4. Core |
| **`read_csv`** | CSV ဖိုင်ကို DataFrame အဖြစ် ဖတ်သည့် pandas function။ | 4. Core |
| **`loc` / `iloc`** | `loc` သည် label ဖြင့်၊ `iloc` သည် အနေအထား (position) ဖြင့် ဖတ်သည်။ | 4. Core |
| **NaN** | ကွက်လပ်တန်ဖိုးကို ကိုယ်စားပြုသည့် float တန်ဖိုး ဖြစ်ပြီး ၎င်းကိုယ်တိုင်နှင့် `==` ဖြင့် တူညီမှု မရှိပါ။ | 5. Advanced |
| **`isnull()` / `isna()`** | တန်ဖိုးတစ်ခုစီ ကွက်လပ် ဟုတ်/မဟုတ် စစ်သည့် method နှစ်ခု။ | 4. Core |
| **`fillna()` / `dropna()`** | ကွက်လပ်ကို သတ်မှတ်တန်ဖိုးဖြင့် ဖြည့်ခြင်းနှင့် ကွက်လပ်ပါသည့် အတန်းကို ဖျက်ခြင်း။ | 4. Core |
| **groupby** | ကော်လံတန်ဖိုးအလိုက် အုပ်စုဖွဲ့ပြီး split, apply, combine သုံးဆင့်ဖြင့် အနှစ်ချုပ်သည်။ | 4. Core |
| **`agg`** | အုပ်စုတစ်ခုစီတွင် function များစွာကို တစ်ပြိုင်နက် တွက်ပြီး DataFrame ပြန်ပေးသည်။ | 4. Core |
| **merge** | DataFrame နှစ်ခုကို key ဖြင့် ပေါင်းခြင်း ဖြစ်ပြီး `how` တွင် inner/left/right/outer ရှိသည်။ | 4. Core |
| **index alignment** | Series နှစ်ခု တွက်ရာတွင် position အလိုက် မဟုတ်ဘဲ label အလိုက် ချိန်ညှိခြင်း။ | 5. Advanced |
| **histogram** | ကိန်း အနေအထားကို bin များအလိုက် အရေအတွက် ပြသည့် ဂရပ်။ | 4. Core |
| **heatmap** | ကွက်တစ်ခုစီကို အရောင်ဖြင့် ပြသည့် seaborn ဂရပ် ဖြစ်ပြီး correlation အတွက် အသုံးများသည်။ | 4. Core |
| **`defaultdict`** | pandas မရှိလျှင် groupby ကို stdlib ဖြင့် အစားထိုး ရေးရာတွင် သုံးသည့် collection။ | 4. Core |

## Module 11 — Databases နှင့် SQLite

| Term | မြန်မာ ရှင်းလင်းချက် | တွေ့ရသည့်နေရာ |
|---|---|---|
| **relational table** | row နှင့် column ဖြင့် ဖွဲ့စည်းထားသည့် data သိမ်းဆည်းရာ ယူနစ်၊ column တစ်ခုစီတွင် အမျိုးအစား ရှိသည် | ၂။ Beginner |
| **column (field)** | အရာဝတ္ထု တစ်ခု၏ ဂုဏ်သတ္တိ တစ်ခုကို ကိုယ်စားပြုသည့် ဒေါင်လိုက် အပိုင်း (`INTEGER`, `TEXT`, `REAL`) | ၂။ Beginner |
| **PRIMARY KEY** | row တစ်ခုစီကို ထူးခြားစေသည့် column၊ `INTEGER PRIMARY KEY` ကို အလွတ်ထားလျှင် SQLite က အလိုအလျောက် တိုးပေးသည် | ၂။ Beginner |
| **connection** | database ချိတ်ဆက်မှုကို ကိုယ်စားပြုသည့် object၊ `commit()` နှင့် `rollback()` ကို ပိုင်ဆိုင်သည် | ၃။ Core |
| **cursor** | SQL statement ကို ပို့ပြီး ရလဒ်ကို ပြန်ယူသည့် object (`execute()`, `fetchall()`) | ၃။ Core |
| **commit()** | transaction ထဲရှိ ရေးမှုများကို disk ပေါ်တွင် တည်မြဲစေသည့် connection method | ၃။ Core |
| **rollback()** | လက်ရှိ transaction ၏ ရေးမှု အားလုံးကို ပယ်ဖျက်ပြီး မူလ အခြေအနေသို့ ပြန်ပို့သည် | ၃။ Core |
| **transaction** | ရေးမှု တစ်စုကို တစ်ခုတည်းသော ယူနစ်အဖြစ် သတ်မှတ်ခြင်း၊ အားလုံး အောင်မြင်သည် သို့မဟုတ် လုံးဝ ပျက်ပြယ်သည် | ၃။ Core |
| **executemany()** | statement တစ်ခုကို တစ်ကြိမ် prepare လုပ်ပြီး row တစ်ခုစီအတွက် ထပ် run သည့် cursor method | ၃။ Core |
| **lastrowid** | `INSERT` ပြီးနောက် နောက်ဆုံး ထည့်လိုက်သည့် row ၏ id ကို ပေးသည့် attribute | ၃။ Core |
| **rowcount** | `UPDATE`/`DELETE` တွင် ပြောင်းလဲခံရသည့် row အရေအတွက်ကို ပေးသည်၊ `SELECT` အတွက် -1 ဖြစ်သည် | ၃။ Core |
| **fetchone()** | ရလဒ် စာရင်းမှ row တစ်ခုတည်းကို ယူသည်၊ မရှိလျှင် `None` ပြန်သည် | ၃။ Core |
| **fetchall()** | ရလဒ် အားလုံးကို tuple များ၏ list အဖြစ် ယူသည်၊ ဒုတိယ အကြိမ် ခေါ်လျှင် list အလွတ် ရသည် | ၃။ Core |
| **parameterized query** | `?` placeholder နှင့် parameter tuple ဖြင့် တန်ဖိုးကို SQL စာသားနှင့် သီးခြား ပို့သည့် နည်းလမ်း | ၃။ Core |
| **SQL injection** | အသုံးပြုသူ စာသားကို SQL ထဲ တိုက်ရိုက် ပေါင်းထည့်သဖြင့် statement ၏ ဖွဲ့စည်းပုံ ပြောင်းလဲသွားသည့် အားနည်းချက် | ၃။ Core |
| **GROUP BY** | တူညီသည့် column တန်ဖိုး ရှိသည့် row များကို အုပ်စု တစ်ခုစီအဖြစ် စုစည်းသည့် SQL အပိုင်း | ၃။ Core |
| **aggregate function** | အုပ်စု တစ်ခုစီအတွက် တန်ဖိုး တစ်ခုတည်း တွက်သည့် function (`COUNT`, `SUM`, `AVG`, `MIN`, `MAX`) | ၃။ Core |
| **NULL** | "မသိသော တန်ဖိုး" ကို ကိုယ်စားပြုသည်၊ သုည သို့မဟုတ် ဗလာ စာသား မဟုတ်ပါ၊ `IS NULL` ဖြင့်သာ စစ်နိုင်သည် | ၄။ Advanced |
| **index** | column တစ်ခု၏ တန်ဖိုးများကို စီထားသည့် ဖွဲ့စည်းပုံ၊ `SCAN` ကို `SEARCH` အဖြစ် ပြောင်းပေးသည် | ၄။ Advanced (03_data_structures တွင်လည်း ကြည့်) |
| **constraint** | data ၏ မှန်ကန်မှုကို database အဆင့်တွင် ကာကွယ်သည့် သတ်မှတ်ချက် (`NOT NULL`, `UNIQUE`, `CHECK`, `FOREIGN KEY`) | ၄။ Advanced |
| **savepoint** | transaction အလယ်တွင် ရေးမှု တစ်စုကို သီးခြား ပြန်ဖျက်ရန် သတ်မှတ်သည့် အမှတ်အသား (`SAVEPOINT`, `ROLLBACK TO`) | ၄။ Advanced |
| **WAL** | write-ahead logging mode၊ ရေးသူနှင့် ဖတ်သူကို တစ်ပြိုင်နက် အလုပ်လုပ်ခွင့်ပြုသည့် journal mode (`-wal`, `-shm` ဖိုင်) | ၅။ Expert |

## Module 12 — Logging

| Term | မြန်မာ ရှင်းလင်းချက် | တွေ့ရသည့်နေရာ |
|---|---|---|
| **logging** | Python ၏ built-in module၊ ဖြစ်ရပ်တစ်ခုကို level၊ အမည်၊ အချိန်နှင့်အတူ မှတ်တမ်းတင်သည် | ၁။ ပြဿနာ |
| **logger** | ဖြစ်ရပ်ကို လက်ခံသည့် object၊ အမည် ရှိပြီး ကိုယ်ပိုင် အနိမ့်ဆုံး level ရှိသည် | ၁။ ပြဿနာ |
| **handler** | လက်ခံရရှိသည့် record ကို မည်သည့်နေရာသို့ ရေးမည်ကို ဆုံးဖြတ်သည် (terminal, ဖိုင်, network) | ၁။ ပြဿနာ (07_exceptions တွင်လည်း ကြည့်) |
| **formatter** | record ၏ field များကို စာသား တစ်လိုင်းအဖြစ် ပြောင်းသည့် object | ၁။ ပြဿနာ |
| **log level** | ဖြစ်ရပ်၏ အရေးပါမှုကို ခွဲခြားသည့် အဆင့်၊ ကိန်း ကြီးလေ အရေးပါလေ ဖြစ်သည် | ၂။ Beginner |
| **DEBUG** | ရောဂါ ရှာဖွေရန် အသေးစိတ် အချက်အလက်၊ ကိန်းတန်ဖိုး 10 | ၂။ Beginner |
| **INFO** | ပုံမှန် လုပ်ဆောင်မှု အောင်မြင်ကြောင်း အသိပေးသည့် အဆင့်၊ ကိန်းတန်ဖိုး 20 | ၂။ Beginner |
| **WARNING** | မမျှော်လင့်သည့် အခြေအနေ၊ program ဆက်လုပ်နိုင်ဆဲ၊ ကိန်းတန်ဖိုး 30 | ၂။ Beginner |
| **ERROR** | လုပ်ဆောင်ချက် တစ်ခု မအောင်မြင်ခြင်း၊ ကိန်းတန်ဖိုး 40 | ၂။ Beginner |
| **CRITICAL** | program ကိုယ်တိုင် ဆက်လုပ် မရနိုင်ခြင်း၊ ကိန်းတန်ဖိုး 50 | ၂။ Beginner |
| **basicConfig()** | root logger အတွက် handler တစ်ခုကို ဖန်တီးပေးသည့် အဆင်ပြေသည့် function၊ `force=True` ဖြင့် ပြန်တပ်နိုင်သည် | ၃။ Core |
| **StreamHandler** | မူလအားဖြင့် `sys.stderr` သို့ ရေးသည့် handler | ၃။ Core |
| **FileHandler** | ဖိုင် တစ်ခုသို့ ရေးသည့် handler (`filename`, `mode`, `encoding`, `delay`) | ၃။ Core |
| **RotatingFileHandler** | ဖိုင် အရွယ်အစား သတ်မှတ်တန်ဖိုးကို ကျော်လျှင် ဖိုင်ကို လှည့်သည့် handler | ၃။ Core |
| **backupCount** | `RotatingFileHandler` တွင် သိမ်းထားမည့် ဖိုင် အနောက်ဆုတ် အရေအတွက် | ၃။ Core |
| **propagation** | record သည် child logger မှ parent logger သို့ ဆက်တက်၍ handler တစ်ခုစီတွင် ရေးခံရသည့် လုပ်ငန်းစဉ် | ၄။ Advanced |
| **propagate** | logger ပေါ်ရှိ attribute၊ `False` သတ်မှတ်လျှင် parent သို့ ဆက် မပို့ပါ | ၄။ Advanced |
| **getLogger(__name__)** | module တစ်ခုစီအတွက် import အမည်ဖြင့် logger ခွဲယူသည့် စံပုံစံ | ၄။ Advanced |
| **lastResort** | handler မရှိသည့် logger အတွက် အရန်နေရာ၊ `WARNING` နှင့် အထက်ကို stderr သို့ ရေးသည် | ၄။ Advanced |
| **filter** | level ဖြင့် မခွဲနိုင်သည့် record များကို စစ်ထုတ်သည့် object၊ `filter()` က `False` ပြန်လျှင် ပယ်သည် | ၄။ Advanced |
| **NullHandler** | ဘာမှ မရေးသည့် handler၊ library များတွင် ထည့်ရန်ဖြစ်ပြီး `lastResort` ကို တားသည် | ၆။ နှိုင်းယှဉ်ဇယား |
| **dictConfig** | logger၊ handler၊ formatter အားလုံးကို dict တစ်ခုတည်းမှ တည်ဆောက်သည့် configuration နည်းလမ်း | ၅။ Expert |

## Module 13 — Flask ဖြင့် Web Application ရေးသားခြင်း

| Term | မြန်မာ ရှင်းလင်းချက် | တွေ့ရသည့်နေရာ |
|---|---|---|
| **Flask** | Python အတွက် micro web framework ဖြစ်သည်။ route၊ template နှင့် JSON ဟူသည့် အခြေခံ အလုပ်များကိုသာ တာဝန်ယူသည် | 1. ပြဿနာ |
| **WSGI** | Web Server Gateway Interface ဖြစ်သည်။ HTTP စာသားကို server မှ ဖတ်ပြီး `environ` dict အဖြစ် application သို့ ပေးသည့် စံ ဖြစ်သည် | 1. ပြဿနာ |
| **route** | (method, path) အတွဲကို ပြန်ပေးရမည့် function နှင့် ချိတ်ဆက်သည့် မှတ်ပုံတင်ချက် ဖြစ်သည် | 1. ပြဿနာ |
| **decorator-based routing** | `@app.route("/path")` ကဲ့သို့ decorator ဖြင့် function ကို route ဇယားထဲ မှတ်ပုံတင်သည့် နည်းလမ်း ဖြစ်သည် | 3. Core |
| **endpoint** | route ၏ function အမည် ဖြစ်ပြီး `url_for` နှင့် routing table အတွက် အသုံးပြုသည် | 3. Core |
| **request object** | လက်ရှိ request ကို ရည်ညွှန်းသည့် context local ဖြစ်သည်။ parameter အဖြစ် မလွှဲဘဲ handler ထဲတွင် တိုက်ရိုက် သုံးသည် | 3. Core |
| **request lifecycle** | request တစ်ခု အတွင်း run သည့် အဆင့် ငါးခု — routing၊ `before_request`၊ view၊ `after_request`၊ `teardown_request` ဖြစ်သည် | 4. Advanced |
| **GET** | အချက်အလက် ဖတ်သည့် method ဖြစ်သည်။ parameter များသည် URL ၏ query string တွင် ပါပြီး ထပ်ခေါ်လျှင် ရလဒ် တူညီသည် | 3. Core |
| **POST** | အချက်အလက် ပို့သည့် method ဖြစ်သည်။ parameter များသည် request body တွင် ပါပြီး ထပ်ခေါ်လျှင် ဒေတာ ထပ်တိုးနိုင်သည် | 3. Core |
| **query string** | URL ၏ `?` နောက်ပိုင်း စာသား ဖြစ်ပြီး `request.args` ဖြင့် ဖတ်သည် | 2. Beginner |
| **HTTP status code** | response ၏ ပထမလိုင်းတွင် ပါသည့် ဂဏန်း သုံးလုံး ဖြစ်သည်။ 2xx အောင်မြင်မှု၊ 4xx client အမှား၊ 5xx server အမှား ကို ပြသည် | 4. Advanced |
| **405 Method Not Allowed** | path ရှိသော်လည်း ထို method ကို ခွင့်မပြုသည့် အခါ ပြန်ပေးသည့် status ဖြစ်သည် | 4. Advanced |
| **`Allow` header** | 405 response တွင် ခွင့်ပြုသည့် method များကို ရေးသည့် header ဖြစ်သည် | 4. Advanced |
| **`request.args`** | URL ၏ query parameter များကို ဖတ်သည့် `MultiDict` ဖြစ်သည်။ တန်ဖိုးများသည် အမြဲ `str` ဖြစ်သည် | 3. Core |
| **`request.form`** | HTML form body ကို ဖတ်သည့် နေရာ ဖြစ်သည်။ `application/x-www-form-urlencoded` ပုံစံ ဖြစ်သည် | 3. Core |
| **`request.json`** | JSON body ကို `dict` အဖြစ် ဖတ်သည့် နေရာ ဖြစ်သည်။ `get_json(silent=True)` သည် exception မမြှင့်ဘဲ `None` ပြန်ပေးသည် | 3. Core |
| **Jinja2 template** | HTML ကို သီးခြားဖိုင်ထားပြီး `{{ }}`၊ `{% %}` နှင့် `{# #}` ဖြင့် ဒေတာနှင့် ပေါင်းသည့် template engine ဖြစ်သည် | 3. Core |
| **`render_template`** | template ဖိုင်ကို ဖတ်ပြီး ကွက်လပ်များကို တန်ဖိုးဖြင့် ဖြည့်ကာ HTML ထုတ်သည့် function ဖြစ်သည် | 3. Core |
| **autoescape** | `{{ }}` ထဲရှိ `<` နှင့် `>` ကဲ့သို့ စာလုံးများကို escape လုပ်သဖြင့် XSS တိုက်ခိုက်မှုကို တားသည့် အလုပ်ဖြစ်သည် | 3. Core |
| **`jsonify`** | `dict` သို့မဟုတ် `list` ကို `application/json` header ပါသည့် `Response` object အဖြစ် ပြောင်းသည် | 3. Core |
| **`url_for`** | endpoint အမည်နှင့် parameter မှ URL ကို တည်ဆောက်သည့် function ဖြစ်သည် | 4. Advanced |
| **converter** | `<int:item_id>`၊ `<float:amount>` နှင့် `<path:name>` ကဲ့သို့ URL အပိုင်းကို မည်သို့ ဖတ်မည် ဆုံးဖြတ်သည့် အပိုင်း ဖြစ်သည် | 4. Advanced |
| **`environ`** | WSGI server မှ တည်ဆောက်သည့် request dict ဖြစ်သည်။ `REQUEST_METHOD` နှင့် `PATH_INFO` ကဲ့သို့ key များ ပါသည် | 5. Expert |
| **`start_response`** | WSGI application က status နှင့် header ကို သတ်မှတ်ရန် server မှ ရရှိသည့် callback ဖြစ်သည် | 5. Expert |

## Module 14 — Streamlit ဖြင့် Data Application ဖန်တီးခြင်း

| Term | မြန်မာ ရှင်းလင်းချက် | တွေ့ရသည့်နေရာ |
|---|---|---|
| **Streamlit** | Python script တစ်ခုကို web application အဖြစ် အလိုအလျောက် ပြောင်းပေးသည့် framework ဖြစ်သည် | 1. ပြဿနာ |
| **rerun** | widget တစ်ခု ပြောင်းတိုင်း script တစ်ခုလုံး အပေါ်မှ အောက်သို့ အစမှ ပြန် run ခြင်း ဖြစ်သည် | 2. Beginner |
| **widget** | သုံးသူ ရွေးချယ်သည့် တန်ဖိုးကို ပြန်ပေးသည့် UI အစိတ်အပိုင်း ဖြစ်သည် | 3. Core |
| **`st.text_input`** | စာသား ရိုက်သည့် widget ဖြစ်သည်။ မရိုက်ရသေးလျှင် စာသားအလွတ် `""` ပြန်ပေးသည် | 3. Core |
| **`st.slider`** | အပိုင်းအခြားအတွင်း ကိန်း ရွေးသည့် widget ဖြစ်သည်။ `int` သို့မဟုတ် `float` ပြန်ပေးသည် | 3. Core |
| **`st.selectbox`** | စာရင်းမှ တစ်ခု ရွေးသည့် widget ဖြစ်သည်။ default သည် ပထမ option ဖြစ်သည် | 3. Core |
| **`st.file_uploader`** | ဖိုင် တင်သည့် widget ဖြစ်သည်။ ဖိုင် မတင်ရသေးလျှင် `None` ပြန်ပေးသည် | 3. Core |
| **`st.button`** | နှိပ်သည့် run တစ်ကြိမ်တွင်သာ `True` ဖြစ်ပြီး နောက် run တွင် `False` သို့ ပြန်ကျသည့် event widget ဖြစ်သည် | 3. Core |
| **`st.checkbox`** | ရွေးထားသည့် အခြေအနေကို ဆက်ထိန်းသည့် widget ဖြစ်သည်။ `bool` ပြန်ပေးသည် | 3. Core |
| **`st.write`** | တန်ဖိုး၏ အမျိုးအစားကို ကြည့်ပြီး စာသား၊ ဇယား၊ JSON နှင့် ပုံ စသည်ကို သင့်တင့်စွာ ပြသည့် function ဖြစ်သည် | 3. Core |
| **`st.line_chart`** | DataFrame ၏ column တစ်ခုစီကို line တစ်ကြောင်းအဖြစ် ဆွဲသည့် chart function ဖြစ်သည် | 3. Core |
| **`st.dataframe`** | ချဲ့နိုင်ပြီး စီနိုင်သည့် ဇယားအဖြစ် DataFrame ကို ပြသည့် function ဖြစ်သည် | 3. Core |
| **layout** | element များကို container အလိုက် ခွဲထားသည့် စီစဉ်မှု ဖြစ်သည် | 3. Core |
| **`st.sidebar`** | ဘေးဘက် အကန့်တွင် element များကို ရေးသည့် container ဖြစ်သည် | 3. Core |
| **`st.columns`** | စာမျက်နှာကို အလျား အပိုင်း ခွဲသည့် container ဖြစ်သည် | 3. Core |
| **session state** | `st.session_state` ဖြစ်သည်။ run တစ်ကြိမ်နှင့် တစ်ကြိမ် ကြားတွင် browser session တစ်ခုအတွက် တန်ဖိုး ထိန်းသည့် နေရာ ဖြစ်သည် | 4. Advanced |
| **`@st.cache_data`** | argument တူညီလျှင် function ကို မခေါ်ဘဲ သိမ်းထားသည့် ရလဒ်၏ မိတ္တူ အသစ်ကို ပြန်ပေးသည့် decorator ဖြစ်သည် | 4. Advanced |
| **`@st.cache_resource`** | model နှင့် connection ကဲ့သို့ ဖန်တီးရန် ကြာသည့် object တစ်ခုတည်းကို ပြန်ပေးသည့် decorator ဖြစ်သည် | 4. Advanced |
| **cache key** | function အမည်၊ code body ၏ hash နှင့် argument များမှ တည်ဆောက်သည့် ရှာဖွေရေး အမှတ်အသား ဖြစ်သည် | 4. Advanced |
| **ScriptRunner** | session တစ်ခုစီတွင် script ကို thread တစ်ခု၌ run ပြီး element စာရင်း ထုတ်သည့် runtime အစိတ်အပိုင်း ဖြစ်သည် | 5. Expert |
| **delta** | run အသစ်နှင့် အဟောင်း၏ element စာရင်းကို နှိုင်းယှဉ်ပြီး ပြောင်းလဲသည့် အပိုင်းကိုသာ browser သို့ ပို့သည့် ပုံစံ ဖြစ်သည် | 5. Expert |
| **`seek(0)`** | file object ၏ position ကို အစသို့ ပြန်ထားသည့် လုပ်ဆောင်ချက် ဖြစ်သည်။ uploader ဖိုင်ကို နှစ်ကြိမ် ဖတ်ရန် လိုသည် | 3. Core |

## Module 15 — Memory Management

| Term | မြန်မာ ရှင်းလင်းချက် | တွေ့ရသည့်နေရာ |
|---|---|---|
| **object** | memory ပေါ်တွင် တည်ရှိပြီး အမည်များက ညွှန်ပြသည့် တန်ဖိုး၊ သေတ္တာ နှင့် တူသည် | 2. Beginner (08_classes_objects တွင်လည်း ကြည့်) |
| **name** | object တစ်ခုကို ချိတ်ဆက်ထားသည့် အမည်၊ စတစ်ကာ နှင့် တူသည် | 2. Beginner |
| **reference count** | object တစ်ခုကို ညွှန်ပြသည့် ကိုးကား အရေအတွက်၊ သုည ဖြစ်လျှင် memory ပြန်လွှတ်သည် | 3. Core |
| **reference counting** | count သုည ဖြစ်သည်နှင့် object ကို ချက်ချင်း ပြန်လွှတ်သည့် ယန္တရား | 3. Core |
| **garbage collection** | reference counting ဖြင့် မဖျက်နိုင်သည့် သံသရာများကို ရှာဖွေ ဖျက်သည့် ယန္တရား | 3. Core |
| **sys.getrefcount** | object ၏ ကိုးကား အရေအတွက်ကို ပြန်ပေးသည့် function၊ ကိုယ်တိုင် တစ် ထပ်တိုးသဖြင့် တန်ဖိုး တစ် ပိုသည် | 3. Core |
| **del** | အမည်၊ index သို့မဟုတ် key ကို ဖျက်သည်၊ object ကို တိုက်ရိုက် မဖျက်ပါ | 2. Beginner |
| **cyclic reference** | object နှစ်ခု အချင်းချင်း ညွှန်ပြသဖြင့် count သုည မဖြစ်တော့သည့် သံသရာ | 3. Core |
| **gc.collect()** | သံသရာ ရှာဖွေမှုကို ယခု ချက်ချင်း လုပ်ပြီး ကောက်ယူသည့် object အရေအတွက် ပြန်ပေးသည် | 3. Core |
| **generation** | gc သည် object များကို အသက်အလိုက် ခွဲထားသည့် အဆင့် သုံးဆင့် (0၊ 1၊ 2) | 4. Advanced |
| **gc.garbage** | ဖျက်၍ မရသည့် object များ စုစည်းသည့် list၊ အလိုအလျောက် မရှင်းပါ | 4. Advanced |
| **resurrection** | __del__ ထဲတွင် object ကို gc.garbage ထဲ ထည့်၍ ပြန်သက်သေစေခြင်း | 4. Advanced |
| **__del__** | object ပျက်သည့် အခါ ခေါ်သည့် finalizer၊ အချိန် အာမခံချက် မရှိ | 4. Advanced |
| **mutable default argument** | default အဖြစ် ထားသည့် list သို့မဟုတ် dict ကို function ခေါ်တိုင်း ပြန်သုံးသဖြင့် ရလဒ် ရောထွေးခြင်း | 3. Core |
| **__defaults__** | function ၏ default တန်ဖိုးများကို ပြသည့် attribute၊ mutable default ကို ရှာရန် သုံးသည် | 3. Core |
| **sentinel object** | object() ဖြင့် ဖန်တီးသည့် တစ်ခုတည်း ဖြစ်သည့် အမှတ်အသား၊ mutable default ကို ရှောင် ရန် သုံးသည် | 3. Core |
| **generator** | အခြေခံ တစ်ခုချင်း ထုတ်ပေးသဖြင့် memory ကို ကိန်းသေ ထိန်းထားသည့် object | 3. Core (09_advanced_concepts တွင်လည်း ကြည့်) |
| **tracemalloc** | allocation တစ်ခုစီကို မှတ်တမ်းတင်ပြီး မည်သည့် ကုဒ်လိုင်းက memory ယူသည်ကို ပြသည့် ကိရိယာ | 5. Expert |
| **memory leak** | ကိုးကား မလိုတော့သည့် object များ ဆက်ရှင်နေသဖြင့် memory တဖြည်းဖြည်း တိုးလာခြင်း | 1. ပြဿနာ |
| **immortal object** | Python 3.12 တွင် counter ကို ပိတ်ထားသည့် object၊ 1၊ None၊ True စသည် | 5. Expert |
| **pymalloc** | 512 bytes အောက် object ငယ်များကို pool နှင့် arena ဖြင့် ခွဲဝေသည့် small-object allocator | 5. Expert |
| **sys.getsizeof** | object တစ်ခုတည်း၏ byte အရေအတွက်ကို ပြန်ပေးသည်၊ အတွင်းပိုင်း string များ မပါ | 5. Expert |
| **deepcopy** | အဆင့်တိုင်း မိတ္တူ ဖန်တီးသည့် copy၊ shallow copy သည် အတွင်းပိုင်းကို မျှဝေ သုံးသည် | 4. Advanced |

## Module 16 — Multithreading နှင့် Multiprocessing

| Term | မြန်မာ ရှင်းလင်းချက် | တွေ့ရသည့်နေရာ |
|---|---|---|
| **thread** | process တစ်ခုအတွင်း memory ကို မျှဝေပြီး GIL ကိုလည်း မျှဝေသည့် အလုပ်လုပ်သည့် လမ်းကြောင်း၊ concurrency ကို ပေးသည် | 2. Beginner |
| **process** | memory နှင့် GIL သီးခြား ရှိသည့် အလုပ်လုပ်သည့် အရာ၊ parallelism ကို ပေးသည် | 2. Beginner |
| **concurrency** | အလုပ်များကို အချိန်တစ်ခုတည်းတွင် စီမံခန့်ခွဲခြင်း၊ တစ်ကြိမ်လျှင် တစ်ခုသာ အမှန် run သည် | 1. ပြဿနာ |
| **parallelism** | အလုပ်များကို CPU core တစ်ခုစီတွင် တကယ် တစ်ပြိုင်နက် run ခြင်း | 1. ပြဿနာ |
| **GIL** | Global Interpreter Lock၊ CPython တွင် bytecode ကို တစ်ကြိမ်လျှင် thread တစ်ခုသာ run ခွင့်ပြုသည့် lock | 4. Advanced |
| **I/O-bound** | ဖိုင်၊ ကွန်ရက်၊ database စောင့်ဆိုင်းမှု များသည့် အလုပ်၊ thread သင့်တော်သည် | 1. ပြဿနာ |
| **CPU-bound** | ဂဏန်း တွက်ချက်မှု၊ ဒေတာ စီမံမှု များသည့် အလုပ်၊ process သင့်တော်သည် | 1. ပြဿနာ |
| **race condition** | thread များ shared state ကို တစ်ပြိုင်နက် ပြင်သဖြင့် ရလဒ် မှားခြင်း | 3. Core |
| **Lock** | with block အတွင်း ကုဒ်ကို တစ်ကြိမ်လျှင် thread တစ်ခုသာ ဝင်ခွင့်ပြုသည့် ကာကွယ်မှု | 3. Core |
| **RLock** | thread တစ်ခုတည်း ထပ်ခါ ရယူနိုင်သည့် lock၊ သာမန် Lock ကို ထပ်ရယူလျှင် deadlock ဖြစ်သည် | 2. Beginner |
| **deadlock** | thread နှစ်ခုက lock နှစ်ခုကို ဆန့်ကျင်ဘက် အစီအစဉ်ဖြင့် ရယူသဖြင့် နှစ်ခုလုံး ရပ်နေခြင်း | 4. Advanced |
| **threading.Thread** | target နှင့် args ဖြင့် thread object ဖန်တီးသည့် class | 3. Core |
| **join()** | ခေါ်သူ thread ကို ခေါ်ခံရသည့် thread ပြီးသည်အထိ ရပ်စောင့်စေသည်၊ တန်ဖိုး မပြန်ပါ | 3. Core |
| **daemon thread** | main thread ပြီးသည်နှင့် အလုပ်လယ်တွင် ရပ်သွားသည့် thread | 2. Beginner |
| **shared state** | thread များ တစ်ပြိုင်နက် ပြင်နိုင်သည့် မျှဝေ variable၊ Lock လိုအပ်သည် | 3. Core |
| **nondeterminism** | thread များ၏ ရောနှောမှု အစီအစဉ်ကို ကြိုတင် မသိနိုင်ခြင်း | 2. Beginner |
| **threading.Barrier** | thread N ခု မရောက်မချင်း ရောက်ပြီးသည့် thread ကို ရပ်စောင့်စေသည့် ကိရိယာ | 3. Core |
| **ThreadPoolExecutor** | thread အစုကို ဖန်တီးပြီး အလုပ်များကို တန်းစီ ခွဲပေးသည့် class | 3. Core |
| **Future** | နောက်မှ ရမည့် ရလဒ်ကို ကိုယ်စားပြုသည့် object၊ result() နှင့် done() ပါသည် | 3. Core |
| **multiprocessing.Pool** | process အစုကို ဖန်တီးပြီး map ဖြင့် အလုပ်ခွဲပေးသည်၊ ရလဒ် အစီအစဉ် မပြောင်းပါ | 3. Core |
| **ProcessPoolExecutor** | concurrent.futures ၏ process အစုဗားရှင်း၊ Future API ပေးသည် | 3. Core |
| **pickle** | process များအကြား ပို့သည့် object ကို byte အဖြစ် ပြောင်းသည့် လုပ်ငန်းစဉ်၊ ကုန်ကျစရိတ် ရှိသည် | 4. Advanced |
| **switch interval** | thread တစ်ခုက GIL ကို မည်မျှ ကြာကြာ ကိုင်ထားနိုင်သည်ကို သတ်မှတ်သည့် တန်ဖိုး | 5. Expert |
