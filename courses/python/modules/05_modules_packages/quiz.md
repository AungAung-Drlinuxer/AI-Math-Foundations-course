# Module 05 — Quiz

မေးခွန်း ၆ ခု။ ရွေးချယ်စရာ ၄ ခုစီ။ အဖြေမှန်နှင့် ရှင်းလင်းချက်ကို အောက်တွင် ဖော်ပြထားသည်။

**မေးခွန်း 1။** အောက်ပါ code ၏ ရလဒ်ကား အဘယ်နည်း။

```python
import math

radius = 3
print(round(math.pi * radius ** 2, 2))
```

- A. 28.27
- B. 28.26
- C. 18.85
- D. 9.42

**အဖြေ — A။** `math.pi * 3 ** 2` သည် 28.274333882308138 ဖြစ်ပြီး ဒသမ နှစ်နေရာ အထိ round လုပ်သည့်အခါ 28.27 ရရှိသည်။ `18.85` သည် ပတ်လည်အနားသတ်အတွက် တန်ဖိုး ဖြစ်သည်။

**မေးခွန်း 2။** အောက်ပါ လိုင်း ပြီးဆုံးသည့်အခါ လက်ရှိ namespace ထဲ ဝင်လာသည့် အမည် မည်သည်တို့နည်း။

```python
from math import sqrt, pi
```

- A. `math` တစ်ခုတည်း
- B. `sqrt` နှင့် `pi`
- C. `pi` တစ်ခုတည်း
- D. `math` ထဲရှိ အမည် အားလုံး

**အဖြေ — B။** from-import သည် ရေးထားသည့် အမည် နှစ်ခုကိုသာ namespace ထဲ ထည့်သည်။ `math` ဟူသည့် အမည် မဝင်သဖြင့် `math.sqrt` ဟု ရေး၍ မရပါ။

**မေးခွန်း 3။** အောက်ပါ `converter.py` ကို အခြား ဖိုင်မှ `import converter` ဖြင့် ခေါ်ယူသည့်အခါ `converter.__name__` ၏ တန်ဖိုးကား အဘယ်နည်း။

```python
def km_to_miles(km):
    return round(km * 0.621371, 2)
```

- A. `"__main__"`
- B. `"converter"`
- C. `"converter.py"`
- D. `""`

**အဖြေ — B။** Import လုပ်သည့်အခါ module ၏ `__name__` သည် အမည် အတိုင်း `"converter"` ဖြစ်သည်။ `"__main__"` ဖြစ်သည်မှာ ထို ဖိုင်ကို script အဖြစ် တိုက်ရိုက် run သည့်အခါသာ ဖြစ်သည်။

**မေးခွန်း 4။** Module တစ်ခုကို `import` လိုင်းကို နှစ်ကြိမ် ရေးသည့်အခါ ထို module ၏ code သည် မည်မျှ အကြိမ် execute ဖြစ်သနည်း။

- A. နှစ်ကြိမ်
- B. တစ်ကြိမ်
- C. သုည ကြိမ်
- D. run တိုင်း မတူပါ

**အဖြေ — B။** ပထမ အကြိမ်တွင် module object ကို `sys.modules` cache ထဲ သိမ်းသည်။ ဒုတိယ အကြိမ်တွင် cache ထဲမှ object ကို ပြန်ယူသည့်အတွက် code သည် တစ်ကြိမ်သာ execute ဖြစ်သည်။

**မေးခွန်း 5။** အောက်ပါ command ကို run လျှင် ရလဒ်ကား အဘယ်နည်း။

```bash
python3 -c "import sys; print(sys.path[0] == '')"
```

- A. True
- B. False
- C. NameError
- D. `0`

**အဖြေ — A။** `-c` ဖြင့် run သည့်အခါ `sys.path[0]` သည် အလွတ် string `""` ဖြစ်ပြီး ထို string သည် လက်ရှိ အလုပ်လုပ်နေသည့် directory ကို ကိုယ်စားပြုသည်။ Script ဖိုင်ဖြင့် run လျှင်မူ script ၏ directory ဖြစ်သည်။

**မေးခွန်း 6။** Circular import တွင် ဖြစ်ပေါ်သည့် AttributeError ၏ စာသားထဲတွင် ပါဝင်သည့် အဓိက စကားလုံးကား အဘယ်နည်း။

- A. partially initialized
- B. recursively defined
- C. missing dependency
- D. duplicate module

**အဖြေ — A။** Python သည် module object ကို `sys.modules` ထဲ အရင် ထည့်ပြီး ထို့နောက် code ကို execute လုပ်သည်။ အလယ်အလတ် အခြေအနေတွင် ဖိုင်၏ အောက်ပိုင်း အမည် အချို့ မရောက်သေးသဖြင့် "partially initialized module ... has no attribute" ဟု ပြသည်။
