# Module 07 — Quiz

မေးခွန်း ၆ ခု။ ရွေးချယ်စရာ ၄ ခုစီ။ အဖြေမှန်နှင့် ရှင်းလင်းချက်ကို အောက်တွင် ဖော်ပြထားသည်။

**မေးခွန်း 1။** `int("abc")` နှင့် `int(None)` ကို ခေါ်ဆိုလျှင် မည်သည့် exception များ ဖြစ်ပေါ်သနည်း။

- A. `int("abc")` → `TypeError`၊ `int(None)` → `ValueError`
- B. `int("abc")` → `ValueError`၊ `int(None)` → `TypeError`
- C. နှစ်ခုလုံး `ValueError` ဖြစ်ပေါ်သည်
- D. နှစ်ခုလုံး `TypeError` ဖြစ်ပေါ်သည်

**အဖြေ — B။** `int("abc")` တွင် အမျိုးအစား မှန်သော်လည်း တန်ဖိုး မသင့်လျော်သဖြင့် `ValueError` ဖြစ်သည်။ `int(None)` တွင် အမျိုးအစား ကိုယ်တိုင် မကိုက်ညီသဖြင့် `TypeError` ဖြစ်သည်။

**မေးခွန်း 2။** exception ကို `except` က ဖမ်းမိလျှင် program ၏ အပြုအမူသည် မည်သို့ ဖြစ်သနည်း။

- A. traceback ကို ပြပြီး ချက်ချင်း ရပ်သည်
- B. `try` block ကို အစမှ ပြန်လည် စတင်သည်
- C. `finally` block ကို ကျော်လွှားသည်
- D. ဖမ်းသည့် နေရာမှ ဆက်လက် run သည်

**အဖြေ — D။** `except` က ဖမ်းမိလျှင် program မရပ်ဘဲ ဖမ်းသည့် နေရာမှ ဆက်လက် လုပ်ဆောင်သည်။ မည်သူမျှ မဖမ်းလျှင်သာ traceback ပြပြီး ရပ်သည်။

**မေးခွန်း 3။** `try` block အတွင်း exception မဖြစ်ပေါ်လျှင် မည်သည့် block များ လုပ်ဆောင်သနည်း။

- A. `except` သာ လုပ်ဆောင်သည်
- B. `else` သာ လုပ်ဆောင်ပြီး `finally` မလုပ်ဆောင်ပါ
- C. `else` နှင့် `finally` နှစ်ခုလုံး လုပ်ဆောင်သည်
- D. မည်သည့် block မျှ မလုပ်ဆောင်ပါ

**အဖြေ — C။** `try` အတွင်း exception မဖြစ်လျှင် `else` သို့ ရောက်သည်။ `finally` သည် မည်သည့် အခြေအနေတွင်မဆို အမြဲ လုပ်ဆောင်သဖြင့် နှစ်ခုလုံး လုပ်ဆောင်သည်။ `divide(10, 4)` သည် `['try', 'else', 'finally']` ကို ပြန်သည်။

**မေးခွန်း 4။** lab.py ၏ `divide(1, 0)` သည် မည်သည့် တန်ဖိုးကို ပြန်သနည်း။

- A. `(None, ['try', 'except:ZeroDivisionError', 'finally'])`
- B. `(0, ['try', 'finally'])`
- C. `(None, ['try', 'finally'])`
- D. `(float('inf'), ['try', 'else', 'finally'])`

**အဖြေ — A။** သုညဖြင့် စားလျှင် `ZeroDivisionError` ဖြစ်ပြီး `stages` ထဲ `except:ZeroDivisionError` ကို ထည့်ကာ `value` ကို `None` ထားသည်။ `finally` သည် အမြဲ လုပ်ဆောင်သဖြင့် စာရင်းအဆုံးတွင် ပါဝင်သည်။

**မေးခွန်း 5။** `raise X from Y` သည် မူလ exception `Y` ကို မည်သည့်နေရာ သိမ်းထားသနည်း။

- A. `X.__context__` တွင်သာ သိမ်းထားသည်
- B. `Y.__cause__` တွင် သိမ်းထားသည်
- C. `X.__cause__` တွင် သိမ်းထားပြီး `X.__suppress_context__` ကို `True` သတ်မှတ်သည်
- D. မည်သည့်နေရာမျှ မသိမ်းဘဲ traceback မှ ဖျက်လိုက်သည်

**အဖြေ — C။** `raise ... from exc` သည် မူလ exception ကို အသစ်၏ `__cause__` တွင် သိမ်းထားသည်။ `load_level("x")` တွင် `exc.__cause__` သည် `ValueError` ဖြစ်ပြီး `__suppress_context__` သည် `True` ဖြစ်သည်။

**မေးခွန်း 6။** `except BaseException:` နှင့် `except Exception:` ကွာခြားချက်သည် မည်သည့် အချက် ဖြစ်သနည်း။

- A. နှစ်ခုလုံး လုံးဝ တူညီသည်
- B. `BaseException` သည် `KeyboardInterrupt` နှင့် `SystemExit` ကိုပါ ဖမ်းသဖြင့် အသုံးပြုသူ ရပ်ရန် ကြိုးစားခြင်းကို တားဆီးနိုင်သည်
- C. `Exception` သည် `BaseException` ထက် ပိုမို ကျယ်ပြန့်သည်
- D. `BaseException` သည် `ValueError` ကို မဖမ်းနိုင်ပါ

**အဖြေ — B။** `KeyboardInterrupt` နှင့် `SystemExit` သည် `BaseException` ၏ ဆင်းသက်မှုများ ဖြစ်ပြီး `Exception` ၏ ဆင်းသက်မှု မဟုတ်ပါ။ ထို့ကြောင့် `except BaseException:` သည် ထို နှစ်ခုကို ဖမ်းမိပြီး အသုံးပြုသူ၏ ရပ်ခြင်းကို ဟန့်တားမိသည်။
