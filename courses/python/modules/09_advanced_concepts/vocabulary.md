# Module 09 — Vocabulary

ဤ module တွင် သုံးထားသည့် technical term များကို English အတိုင်းထားပြီး မြန်မာလို အတိုချုပ် ရှင်းပြထားသည်။

| Term | မြန်မာ ရှင်းလင်းချက် | တွေ့ရသည့်နေရာ |
|---|---|---|
| **iterable** | `__iter__` method ပါသည့် object ဖြစ်ပြီး `for` loop ဖြင့် ဖြတ်သန်းနိုင်သည်။ list, tuple, str, dict, set စသည်တို့ ပါဝင်သည်။ | 3. Core |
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
| **closure** | အတွင်း function တစ်ခုက အပြင် function ၏ variable ကို မှတ်ထားခြင်း။ | 3. Core |
| **decorator** | function တစ်ခုကို argument အဖြစ် ယူပြီး function အသစ် တစ်ခု ပြန်ပေးသည့် function။ | 3. Core |
| **wrapper** | decorator အတွင်းရှိ function ဖြစ်ပြီး အပိုအလုပ် လုပ်ပြီး မူလ function ကို ခေါ်သည်။ | 3. Core |
| **`functools.wraps`** | `__name__`, `__doc__` စသည့် metadata ကို wrapper သို့ ကူးပေးသည့် helper။ | 4. Advanced |
| **memoize** | argument တူသည့် ခေါ်မှုကို ထပ်မတွက်ဘဲ cache မှ ပြန်ပေးသည့် decorator ပုံစံ။ | 6. နှိုင်းယှဉ်ဇယား |
| **pipeline** | generator များကို ဆက်စပ်ပြီး တန်ဖိုးတစ်ခုသည် အဆင့်တိုင်းကို ဖြတ်သန်းစေသည့် ပုံစံ။ | 4. Advanced |
