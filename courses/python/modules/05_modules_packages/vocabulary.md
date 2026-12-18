# Module 05 — Vocabulary

ဤ module တွင် သုံးထားသည့် technical term များကို English အတိုင်းထားပြီး မြန်မာလို အတိုချုပ် ရှင်းပြထားသည်။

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
