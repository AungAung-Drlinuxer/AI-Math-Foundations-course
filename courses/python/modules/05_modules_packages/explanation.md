# Module 05 — Modules နှင့် Packages

## 0. ဤ module ကို မည်သို့ ဖတ်ရမည်

Module တစ်ခုတည်းအတွင်း အဆင့် လေးဆင့် ခွဲထားသည်။ အဆင့်တိုင်းသည် ရှေ့အဆင့်၏
အခြေခံပေါ်တွင် တည်ဆောက်ထားသည်။ စာဖတ်သူသည် မိမိ၏ လက်ရှိ အခြေအနေကို
ဇယားထဲတွင် ရှာပြီး ထို အဆင့်မှ စတင် ဖတ်နိုင်သည်။ သို့သော် အဆင့် ၂ (Core)
သည် နေ့စဉ် အလုပ်တွင် အများဆုံး အသုံးချရသည့် အပိုင်း ဖြစ်သဖြင့် မည်သည့်
အဆင့်မှ စသည်ဖြစ်စေ အဆင့် ၂ ကို မကျော်သင့်ပါ။

| အဆင့် | မည်သူအတွက် | ရရှိမည့် စွမ်းရည် | အခန်း |
|---|---|---|---|
| ၁ — Beginner | import ကို ပထမဆုံး မြင်ဖူးသူ | module ဆိုသည်မှာ အဘယ်နည်း၊ `import` တစ်ကြောင်း ဘာလုပ်သည် | 2 |
| ၂ — Core | နေ့စဉ် code ရေးသူ | import ပုံစံ လေးမျိုး၊ standard library ကို အလုပ်ခွင်တွင် သုံးခြင်း၊ ကိုယ်ပိုင် module နှင့် package ဖန်တီးခြင်း၊ venv | 3 |
| ၃ — Advanced | project ကြီးကို ထိန်းသိမ်းသူ | `sys.path` အစီအစဉ်၊ cache၊ reload၊ circular import၊ namespace package၊ ကျောက်ဆူးများ | 4 |
| ၄ — Expert | library ရေးသူ၊ စွမ်းဆောင်ရည် တိုင်းတာသူ | finder/loader၊ `.pyc`၊ bytecode၊ `sys.modules` ၏ ကိုးကားမှု၊ import lock၊ တိုင်းတာနည်း | 5 |

ဤ module တွင် ပါဝင်သည့် ခေါင်းစဉ်များမှာ `import`၊ `from ... import`၊ `as`၊
ကိုယ်ပိုင် module ဖန်တီးခြင်း၊ `__name__ == "__main__"`၊ package နှင့်
`__init__.py`၊ standard library (`math`, `random`, `datetime`, `os`, `sys`,
`json`, `collections`, `itertools`)，`pip`၊ virtual environment နှင့်
`sys.path` ဖြစ်သည်။ ဤ စာရင်းတွင် မပါသည့် ခေါင်းစဉ်ကို ဤ module တွင် မရှာသင့်ပါ။

## 1. ပြဿနာ — code အားလုံးကို ဖိုင် တစ်ခုတည်းတွင် ရေးခြင်း

Program တစ်ခု ကြီးထွားလာသည်နှင့်အမျှ function နှင့် class ရာနှင့်ချီ ဖြစ်လာသည်။
ထို အရာအားလုံးကို `main.py` တစ်ခုတည်းတွင် ရေးထားလျှင် အောက်ပါ ပြဿနာများ
တစ်ပြိုင်နက် ပေါ်လာသည်။

- **ဖတ်ရှုရန် ခက်ခဲခြင်း** — လိုင်း သုံးထောင့်ငါးရာ ရှိသည့် ဖိုင်ထဲတွင် function
  တစ်ခုကို ရှာရန် scroll ကို အကြိမ်များစွာ ဆွဲရသည်။
- **အမည် ထပ်နေခြင်း** — မတူသည့် အပိုင်း နှစ်ခုတွင် `normalize()` ဟူသည့်
  အမည် တူသည့် function နှစ်ခု လိုအပ်လာလျှင် တစ်ခုကို အမည်ပြောင်းရသည်။
- **ပြန်လည် အသုံးချရန် မလွယ်ကူခြင်း** — အခြား project တွင် ထို function
  တစ်ခုကို ယူသုံးလိုလျှင် ဖိုင် တစ်ခုလုံးကို ကူးယူရသည်။ ထို ဖိုင်ထဲတွင်
  မလိုအပ်သည့် code များလည်း ပါလာသည်။
- **မှီခိုမှု မမြင်ရခြင်း** — မည်သည့် အပိုင်းက မည်သည့် အပိုင်းကို ခေါ်သည်ကို
  ဖတ်ရှုသူ မသိနိုင်သဖြင့် တစ်ခုကို ပြင်လိုက်သည့် အခါ ဘယ်နေရာ ပျက်မည်ကို
  ခန့်မှန်းရ ခက်သည်။

ထို့ကြောင့် code ကို အကြောင်းအရာ အလိုက် ဖိုင်များ ခွဲပြီး လိုအပ်သည့် အချိန်တွင်
ခေါ်ယူ အသုံးပြုသည့် နည်းလမ်းကို Python က ပံ့ပိုးထားသည်။ ထို ယန္တရားကို
**module system** ဟု ခေါ်သည်။

**Module** ဆိုသည်မှာ `.py` extension ပါသည့် ဖိုင် တစ်ခု ဖြစ်သည်။ ထို ဖိုင်ထဲတွင်
function၊ class နှင့် variable များ ပါဝင်နိုင်သည်။ **Package** ဆိုသည်မှာ module
များကို ထည့်သွင်း ထားသည့် directory တစ်ခု ဖြစ်ပြီး `__init__.py` ဖိုင် ပါဝင်သည်။
Package ကို အသုံးပြု၍ ဆက်စပ်သည့် module များကို အုပ်စုတစ်ခု အဖြစ် စီမံနိုင်သည်။

## 2. အဆင့် ၁ — Beginner: module သည် တံဆိပ်ကပ်ထားသည့် အသုံးအဆောင် သေတ္တာ

### 2.1 စိတ်ကူးပုံ

Module တစ်ခုကို **တံဆိပ် ကပ်ထားသည့် အသုံးအဆောင် သေတ္တာ** တစ်လုံး အဖြစ်
မြင်ပါ။ သေတ္တာ၏ အပြင်ဘက်တွင် အမည် တစ်ခု ကပ်ထားသည် — `math`၊ `json`၊
`converter`။

`import math` ဆိုသည်မှာ ထို သေတ္တာကို **ခေါ်ယူခြင်း** ဖြစ်သည်၊ ကိရိယာများကို
ကူးယူခြင်း မဟုတ်ပါ။ ခေါ်ယူပြီးနောက် ကိရိယာ တစ်ခုကို သုံးလိုလျှင်
`math.sqrt` ဟု သေတ္တာအမည်ကို အရင်ရေးပြီး ကိရိယာအမည်ကို ဆက်ရေးရသည်။

သေတ္တာကို နှစ်ကြိမ် ခေါ်ယူလျှင် သေတ္တာ နှစ်လုံး မဖြစ်ပါ။ တစ်လုံးတည်းကို
နှစ်ကြိမ် ညွှန်ပြခြင်း သာ ဖြစ်သည်။ ဤ အချက်ကို နောက်ပိုင်း တွင် အလွန်
အရေးကြီးသည့် အကျိုးဆက် အဖြစ် ပြန်တွေ့မည်။

### 2.2 အသေးဆုံး program တစ်ခု၏ အဆင့်ဆင့် အခြေအနေ

အောက်ပါ လေးလိုင်းကို လိုင်းတစ်လိုင်း စီ အလုပ်လုပ်သည့် အခါ namespace ထဲတွင်
ဘာဝင်လာသည်ကို ကြည့်ပါ။

```python
import math

radius = 3
area = math.pi * radius ** 2
print(round(area, 2))    # → 28.27
```

| အဆင့် | လုပ်ဆောင်ချက် | namespace ထဲ ရောက်လာသည့် အမည် | တန်ဖိုး |
|---|---|---|---|
| မစမီ | — | (ဗလာ) | — |
| 1 | `import math` | `math` | module object |
| 2 | `radius = 3` | `radius` | `3` |
| 3 | `area = math.pi * radius ** 2` | `area` | `28.274333882308138` |
| 4 | `print(round(area, 2))` | (အသစ် မဝင်ပါ) | မျက်နှာပြင်တွင် `28.27` |

ဤ ဇယားက ပြသည့် အဓိကအချက် နှစ်ခု ရှိသည်။ ပထမ၊ `import math` သည် `math` ဟူသည့်
**အမည် တစ်ခုတည်း** ကို namespace ထဲ ထည့်သည်၊ `sqrt` သို့မဟုတ် `pi` ကို
ထည့်သည် မဟုတ်ပါ။ ဒုတိယ၊ အဆင့် ၃ တွင် `math.` ဟု ရှေ့ဆက်ရသည့် အကြောင်းမှာ
`pi` သည် လက်ရှိ namespace ၏ အမည် မဟုတ်ဘဲ `math` သေတ္တာ အတွင်းမှ အမည်
ဖြစ်နေသောကြောင့် ဖြစ်သည်။

```text
+---------------------+          +----------------------+
| current namespace   |          | math (module object) |
+---------------------+          +----------------------+
| math  ---------------> -------> | pi    3.14159265...  |
| radius        3     |          | sqrt  <built-in>     |
| area      28.274... |          | floor <built-in>     |
+---------------------+          +----------------------+
```

**Figure 1 — namespace နှင့် module object ကြား ညွှန်ပြမှု**

ပုံရှင်းလင်းချက်။ ဘယ်ဘက် အကွက်သည် လက်ရှိ ဖိုင်၏ namespace ဖြစ်သည်။ ထို အကွက်ထဲတွင်
အမည် သုံးခု ရှိသည် — `math`၊ `radius`၊ `area`။ `math` ၏ ညာဘက်တွင် မြှားဖြင့်
ပြထားသည့် အကွက်မှာ module object ၏ အတွင်းပိုင်း ဖြစ်သည်။ ထို အကွက်ထဲတွင် `pi`၊
`sqrt`၊ `floor` စသည့် ကိရိယာများ ရှိသည်။ မြှားကို ကြည့်လျှင် `math` ဟူသည့်
အမည်သည် module object တစ်ခုလုံးကို ညွှန်ပြသည်ကို တွေ့ရသည်၊ ထို အတွင်းမှ
ကိရိယာ တစ်ခုကို ညွှန်ပြသည် မဟုတ်ပါ။ ထို့ကြောင့် `math` ကို ဖျက်လိုက်လျှင်
`math.sqrt` ဟု ရေး၍ မရတော့ပါ — ညာဘက် အကွက်တွင် ကိရိယာများ ရှိနေဆဲ
ဖြစ်သော်လည်း ဘယ်ဘက်မှ ညွှန်ပြသည့် အမည် မရှိတော့သဖြင့် ခေါ်ယူရန် လမ်း
မရှိတော့ပါ။

### 2.3 `import` တစ်ကြောင်း ဘာလုပ်သည်

```mermaid
flowchart TD
    A["import math ကို run"] --> B{"sys.modules ထဲတွင် ရှိပြီးလား"}
    B -- "ရှိသည်" --> C["cache ထဲမှ module object ကို ပြန်ယူ"]
    B -- "မရှိ" --> D["sys.path ထဲတွင် အစဉ်လိုက် ရှာ"]
    D --> E{"ဖိုင် တွေ့ပြီးလား"}
    E -- "မတွေ့" --> F["ModuleNotFoundError"]
    E -- "တွေ့သည်" --> G["module code ကို တစ်ကြိမ် execute"]
    G --> H["sys.modules ထဲ သိမ်း"]
    H --> I["အမည်ကို လက်ရှိ namespace ထဲ bind"]
    C --> I
```

**Figure 2 — import တစ်ခု ဖြစ်ပေါ်သည့် အဆင့်ဆင့် လုပ်ငန်းစဉ်**

ပုံရှင်းလင်းချက်။ ဤ ပုံသည် `import math` ဟု ရေးလိုက်သည့် အခါ Python interpreter
က လုပ်ဆောင်သည့် အစီအစဉ်ကို ပြသည်။ ပထမဆုံး အဆင့်တွင် `sys.modules` cache ကို
စစ်သည်။ ထို cache ထဲတွင် module ရှိပြီး ဖြစ်လျှင် ဖိုင် ကို ပြန်မဖတ်တော့ဘဲ
ရှိပြီးသား object ကို ပြန်ယူသည်။ မရှိလျှင် `sys.path` ထဲတွင် ပါသည့် directory
များကို အစဉ်လိုက် ရှာသည်။ ဖိုင် မတွေ့လျှင် `ModuleNotFoundError` ဖြစ်ပေါ်သည်။
ဖိုင် တွေ့လျှင် ထို ဖိုင်၏ code ကို တစ်ကြိမ်သာ execute လုပ်ပြီး module object ကို
`sys.modules` ထဲ သိမ်းသည်။ နောက်ဆုံး အဆင့်တွင် ထို object ကို လက်ရှိ
namespace ၏ အမည်တစ်ခု အဖြစ် bind လုပ်သည်။ ဤ လုပ်ငန်းစဉ်ကို နားလည်ထားလျှင်
"import လုပ်ပြီးသား ဖိုင်ကို ပြင်လိုက်သည့် အခါ ဘာကြောင့် အသစ် မဖြစ်သနည်း"
ဆိုသည့် မေးခွန်း၏ အဖြေကို ရှင်းလင်းစွာ သိနိုင်သည်။

```python
import math

print(math.sqrt(16))     # → 4.0
print(math.pi)           # → 3.141592653589793
print(math.__name__)     # → math
print(type(math))        # → <class 'module'>
```

ဤ နမူနာတွင် `math` သည် module object ဖြစ်သည်။ `math.sqrt` နှင့် `math.pi` သည်
ထို object ၏ attribute များ ဖြစ်သည်။ `math.__name__` က ထို module ၏ အမည်ကို
ပြန်ပေးသည်။

Module တစ်ခုကို နှစ်ကြိမ် import လုပ်လျှင် ဖိုင် ကို နှစ်ကြိမ် ဖတ်သလား ဆိုသည်ကို
အောက်ပါ နမူနာက တိုက်ရိုက် ဖြေသည်။

```python
import sys

before = set(sys.modules)
import math
import math
gained = sorted(set(sys.modules) - before)
print(gained)                        # → ['math']
print(math is sys.modules["math"])   # → True
```

ပထမ လိုင်းက import မလုပ်မီ ရှိပြီးသား module စာရင်းကို မှတ်ထားသည်။ ထို့နောက်
`import math` ကို နှစ်ကြိမ် ရေးထားသည်။ ရလဒ်တွင် `math` ဟူသည့် အမည် တစ်ခုတည်း
သာ အသစ် ဝင်လာသည်ကို တွေ့ရသည်။

### 2.4 ပထမ ရက်သတ္တပတ်တွင် ဖြစ်တတ်သည့် အမှား သုံးမျိုး

**အမှား ၁ — အမည် မခေါ်ဘဲ ကိရိယာကို တိုက်ရိုက် သုံးခြင်း။**

```python
print(sqrt(16))
```

```
NameError: name 'sqrt' is not defined
```

`import math` က `math` ဟူသည့် အမည်ကိုသာ ထည့်သည်။ `sqrt` ကို တိုက်ရိုက်
သုံးလိုလျှင် `from math import sqrt` ဟု ရေးရသည်။ ထို ပုံစံကို အခန်း 3 တွင်
အသေးစိတ် ရှင်းမည်။

**အမှား ၂ — function အမည်ကို module အမည် အဖြစ် ထင်ခြင်း။**

```python
import math.sqrt
```

```
ModuleNotFoundError: No module named 'math.sqrt'; 'math' is not a package
```

`import` ပြီးနောက် ရေးသည့် အရာသည် **module အမည်** ဖြစ်ရသည်၊ function အမည်
မဖြစ်ရပါ။ `math.sqrt` သည် module မဟုတ်သဖြင့် ထို လိုင်း မအောင်မြင်ပါ။
Error စာသားထဲတွင် "'math' is not a package" ဟု ပါလာသည်မှာ Python က
`math` ကို package အဖြစ် ရှာကြည့်ပြီး မတွေ့သောကြောင့် ဖြစ်သည်။

**အမှား ၃ — ကိုယ်ပိုင် ဖိုင် အမည်ကို standard library အမည် နှင့် တူအောင် ပေးခြင်း။**

`random.py` ဟူသည့် ဖိုင် တစ်ခု ဖန်တီးပြီး ထို directory မှ run လျှင်
`import random` သည် ကိုယ်ပိုင် ဖိုင် ကို ဦးစွာ တွေ့သည်။ ထို အခါ standard library
၏ `random` ကို မရတော့သဖြင့် `AttributeError: module 'random' has no attribute
'randint'` ကဲ့သို့ error ဖြစ်သည်။ ဖိုင် အမည်ကို `random.py`၊ `json.py`၊
`math.py`၊ `types.py` စသည်ဖြင့် မပေးသင့်ပါ။

ဤ အဆင့်တွင် မှတ်ထားရမည့် အချက် နှစ်ခု သာ ရှိသည်။ `import` သည် module object
တစ်ခုကို အမည် တစ်ခုအဖြစ် ချိတ်သည်။ ထို module object သည် program တစ်ခုလုံးအတွက်
တစ်ခုတည်း ဖြစ်သည်။

## 3. အဆင့် ၂ — Core: နေ့စဉ် အလုပ်တွင် အသုံးချသည့် ပုံစံများ

ဤ အခန်းသည် ဤ module ၏ အလယ်တန်း ဖြစ်သည်။ ဤ အခန်းပြီးဆုံးလျှင် import ပုံစံ
လေးမျိုးကို ရည်ရွယ်ချက်နှင့် တွဲ၍ ရွေးတတ်လာမည်။

### 3.1 Import ပုံစံ လေးမျိုး

Python တွင် import ရေးသည့် ပုံစံ လေးမျိုး ရှိသည်။ တစ်မျိုးစီတွင် အကျိုးနှင့်
အန္တရာယ် ကိုယ်စီ ရှိသည်။ အဓိက ကွာခြားချက်မှာ **namespace ထဲ မည်သည့် အမည်
ဝင်လာသည်** ဆိုသည့် အချက် ဖြစ်သည်။

| ပုံစံ | ဥပမာ | namespace ထဲ ရောက်သည့် အမည် | သင့်လျော်သည့် အခြေအနေ |
|---|---|---|---|
| plain import | `import math` | `math` | module တစ်ခုလုံးကို ရှင်းလင်းစွာ ခေါ်လိုသည့် အခါ |
| from-import | `from math import sqrt` | `sqrt` | function အနည်းငယ်ကိုသာ သုံးသည့် အခါ |
| alias | `import statistics as stats` | `stats` | အမည်ရှည်ကို အတိုချုံ့လိုသည့် အခါ |
| star import | `from math import *` | `sqrt`, `pi`, … | လေ့လာရေးတွင် သာ၊ production တွင် မသင့် |

```python
from math import sqrt, pi
import statistics as stats

print(sqrt(25))                    # → 5.0
print(round(pi, 4))                # → 3.1416
data = [2, 4, 4, 6, 9]
print(stats.mean(data))            # → 5
print(stats.median(data))          # → 4
```

ဤ နမူနာတွင် `sqrt` နှင့် `pi` ကို တိုက်ရိုက် ခေါ်နိုင်သည်။ `statistics` ကို `stats`
အမည်ဖြင့် ခေါ်ထားသည့် အတွက် `stats.mean` ဟု ရေးရသည်။ Alias သည် အမည်ရှည်
သည့် library များ (`numpy` → `np`၊ `pandas` → `pd`) တွင် အလွန် အသုံးများသည်။

**Star import ကို production code တွင် မသုံးသင့်ပါ။** အကြောင်းမှာ မည်သည့် အမည်
များ ဝင်လာသည်ကို ဖတ်ရှုသူ မသိနိုင်ခြင်းနှင့် module နှစ်ခုမှ တူညီသည့် အမည်
ဝင်လာလျှင် နောက်ဆုံး import က အရင်ဟာကို ဖုံးလွှမ်းသွားခြင်းတို့ ဖြစ်နိုင်သည်။
Package တစ်ခုတွင် `__all__` သတ်မှတ်ထားလျှင် star import က ထို စာရင်းထဲမှ
အမည်များကိုသာ ယူသည်။

```python
import sys
import tempfile
from pathlib import Path

with tempfile.TemporaryDirectory() as tmp:
    package = Path(tmp, "shop2")
    package.mkdir()
    (package / "__init__.py").write_text(
        'from .pricing import with_tax\n\n__all__ = ["with_tax"]\n', encoding="utf-8"
    )
    (package / "pricing.py").write_text(
        "RATE = 0.05\n\n\ndef with_tax(price):\n"
        "    return round(price * (1 + RATE), 2)\n\n\n"
        "def _hidden(x):\n    return x\n",
        encoding="utf-8",
    )
    sys.path.insert(0, tmp)
    from shop2 import *
    print(with_tax(50))        # → 52.5
    print("_hidden" in dir())  # → False
    print("RATE" in dir())     # → False
    sys.path.remove(tmp)
```

`__all__` ထဲတွင် `with_tax` တစ်ခုတည်း ပါသဖြင့် star import ပြီးနောက် ထို အမည်
တစ်ခုတည်း ဝင်လာသည်။ `_hidden` နှင့် `RATE` သည် package ထဲတွင် ရှိသော်လည်း
လက်ရှိ namespace ထဲ မဝင်လာပါ။ ဤ နမူနာက `__all__` သည် ဖိုင်တွင်း လုံခြုံရေး
အတွက် မဟုတ်ဘဲ **အမည် ထုတ်ယူမှု စာရင်း** အတွက်သာ ဖြစ်သည်ကို ပြသည်။

### 3.2 တစ်စိတ်တစ်ပိုင်း import ၏ တိကျသည့် အဓိပ္ပာယ်

`import store.items` ဟု ရေးလျှင် namespace ထဲတွင် `items` မဝင်ပါ၊ `store` သာ
ဝင်သည်။ ဤ အချက်သည် စတင်လေ့လာသူကို အများဆုံး ရှုပ်ထွေးစေသည့် နေရာ ဖြစ်သည်။

```python
import sys
import tempfile
from pathlib import Path

with tempfile.TemporaryDirectory() as tmp:
    pkg = Path(tmp, "store")
    pkg.mkdir()
    (pkg / "__init__.py").write_text("", encoding="utf-8")
    (pkg / "items.py").write_text("COUNT = 3\n", encoding="utf-8")
    sys.path.insert(0, tmp)
    import store.items
    print(store.items.COUNT)          # → 3
    print("items" in sys.modules)     # → False
    print("store.items" in sys.modules)  # → True
    print("items" in dir())           # → False
    sys.path.remove(tmp)
```

`import store.items` သည် `store.items` ဟူသည့် module ကို execute လုပ်ပြီး ထို
module ကို `store` package object ၏ `items` attribute အဖြစ် တင်သည်။ လက်ရှိ
namespace ထဲတွင် `store` ဟူသည့် အမည် တစ်ခုတည်း ဝင်သည်။ ထို့ကြောင့်
`store.items.COUNT` ဟု ရေးရသည်။

`from store import items` ဟု ရေးလျှင် ရလဒ် ကွဲပြားသည် — ထို လိုင်းက `items`
ဟူသည့် အမည်ကို လက်ရှိ namespace ထဲ တိုက်ရိုက် ထည့်သည်။ ထို နှစ်မျိုး၏
ကွာခြားချက်ကို မှတ်ထားလျှင် `NameError` အများစုကို ရှင်းနိုင်သည်။

### 3.3 ကိုယ်ပိုင် module ဖန်တီးခြင်း နှင့် `__name__` guard

မည်သည့် `.py` ဖိုင်မဆို module တစ်ခု ဖြစ်သည်။ အောက်ပါ `converter.py` ဖိုင်ကို
ကြည့်ပါ။

```python
# converter.py
def km_to_miles(km):
    return round(km * 0.621371, 2)


if __name__ == "__main__":
    print(km_to_miles(10))
```

ဤ ဖိုင်ကို script အဖြစ် run လျှင် `6.21` ထွက်သည်။ အခြား ဖိုင်မှ import လုပ်လျှင်
ထို print သည် မပေါ်ပါ။ အကြောင်းမှာ import လုပ်သည့် အခါ module ၏ `__name__`
သည် `"converter"` ဖြစ်ပြီး script အဖြစ် run သည့် အခါတွင်သာ `"__main__"`
ဖြစ်သည်။

```python
import sys
import tempfile
from pathlib import Path

SOURCE = """\
def km_to_miles(km):
    return round(km * 0.621371, 2)


if __name__ == "__main__":
    print(km_to_miles(10))
"""

with tempfile.TemporaryDirectory() as tmp:
    Path(tmp, "converter.py").write_text(SOURCE, encoding="utf-8")
    sys.path.insert(0, tmp)
    import converter

    print(converter.km_to_miles(10))   # → 6.21
    print(converter.__name__)          # → converter
    sys.path.remove(tmp)
```

ဤ နမူနာသည် ဖိုင် တစ်ခုကို ယာယီ directory ထဲ ရေးပြီး `sys.path` ၏ ရှေ့ဆုံးတွင်
ထည့်ကာ import လုပ်သည်။ `converter.__name__` က `converter` ဟု ပြသည်ကို တွေ့ရသည်။
`"__main__"` မဟုတ်သဖြင့် guard အတွင်းရှိ print သည် မပေါ်ပါ။

`if __name__ == "__main__":` guard သည် module တစ်ခုကို နှစ်မျိုး အသုံးပြုနိုင်ရန်
ဖန်တီးပေးသည်။ တစ်မျိုးမှာ library အဖြစ် import လုပ်ခြင်း ဖြစ်ပြီး အခြား တစ်မျိုးမှာ
command line မှ တိုက်ရိုက် run ခြင်း ဖြစ်သည်။ Guard မပါလျှင် import လုပ်သည့်
အခါတိုင်း ထို ဖိုင်၏ test code သို့မဟုတ် demo code များ အလိုအလျောက် run သွားမည်
ဖြစ်သည်။

### 3.4 Script အဖြစ် run ခြင်း နှင့် `-m` ဖြင့် run ခြင်း

Module တစ်ခုကို run ရန် နည်းလမ်း နှစ်မျိုး ရှိသည်။ ဖိုင် လမ်းကြောင်းကို
တိုက်ရိုက် ပေးခြင်း (`python report/main.py`) နှင့် module အမည်ဖြင့် ပေးခြင်း
(`python -m report.main`) ဖြစ်သည်။ Package အတွင်းတွင် relative import
သုံးထားလျှင် ပထမ နည်းလမ်း မအောင်မြင်ပါ။

```python
import subprocess
import sys
import tempfile
from pathlib import Path

with tempfile.TemporaryDirectory() as tmp:
    pkg = Path(tmp, "report")
    pkg.mkdir()
    (pkg / "__init__.py").write_text("", encoding="utf-8")
    (pkg / "main.py").write_text(
        "from .fmt import line\nprint(__name__)\nprint(line(3))\n", encoding="utf-8")
    (pkg / "fmt.py").write_text("def line(n):\n    return '=' * n\n", encoding="utf-8")

    ok = subprocess.run([sys.executable, "-m", "report.main"], cwd=tmp,
                        capture_output=True, text=True)
    print(" | ".join(ok.stdout.split()))            # → __main__ | ===
    print(ok.returncode)                            # → 0

    bad = subprocess.run([sys.executable, str(pkg / "main.py")], cwd=tmp,
                         capture_output=True, text=True)
    print(bad.returncode)                           # → 1
    print(bad.stderr.strip().splitlines()[-1])
    # → ImportError: attempted relative import with no known parent package
```

`-m` ဖြင့် run လျှင် Python က `report` package ကို အရင် import လုပ်ပြီး ထို့နောက်
`report.main` ကို execute လုပ်သည်။ ထို အခါ module ၏ `__name__` သည်
`"__main__"` ဖြစ်လာသည်။ သို့သော် ထို module သည် package ၏ တစ်စိတ်တစ်ပိုင်း
အဖြစ် သတ်မှတ်ခံထားရသဖြင့် `from .fmt import line` ဟူသည့် relative import
အလုပ်လုပ်သည်။ ဖိုင် လမ်းကြောင်းဖြင့် တိုက်ရိုက် run လျှင် ထို module သည်
package ၏ အဖွဲ့ဝင် မဟုတ်တော့သဖြင့် relative import မရနိုင်ပါ။

### 3.5 Package ဖွဲ့စည်းမှု

Package ဆိုသည်မှာ `__init__.py` ပါသည့် directory တစ်ခု ဖြစ်သည်။ Python 3.3
နောက်ပိုင်းတွင် `__init__.py` မပါဘဲ namespace package အဖြစ် အလုပ်လုပ်နိုင်သည်။
သို့သော် ရှင်းလင်းသည့် structure အတွက် `__init__.py` ကို ထည့်သွင်းခြင်းသည်
အကောင်းဆုံး ဖြစ်သည်။

```text
shop/
├── __init__.py
├── pricing.py
└── text.py
```

```python
# shop/__init__.py
from .pricing import with_tax

__all__ = ["with_tax"]
```

```python
# shop/pricing.py
RATE = 0.05


def with_tax(price):
    return round(price * (1 + RATE), 2)
```

```python
import sys
import tempfile
from pathlib import Path

with tempfile.TemporaryDirectory() as tmp:
    package = Path(tmp, "shop")
    package.mkdir()
    (package / "__init__.py").write_text(
        'from .pricing import with_tax\n\n__all__ = ["with_tax"]\n', encoding="utf-8"
    )
    (package / "pricing.py").write_text(
        "RATE = 0.05\n\n\ndef with_tax(price):\n"
        "    return round(price * (1 + RATE), 2)\n",
        encoding="utf-8",
    )
    sys.path.insert(0, tmp)
    import shop
    from shop.pricing import with_tax

    print(shop.with_tax(200))        # → 210.0
    print(with_tax(100))             # → 105.0
    print(shop.__all__)              # → ['with_tax']
    print(shop.pricing.RATE)         # → 0.05
    print(shop.__name__)             # → shop
    sys.path.remove(tmp)
```

`from .pricing import ...` ထဲရှိ `.` သည် လက်ရှိ package ကို ရည်ညွှန်းသည့်
relative import ဖြစ်သည်။ `__init__.py` ထဲတွင် ထို သို့ ရေးထားခြင်းဖြင့်
`shop.with_tax` ဟု အတိုချုံ့ ခေါ်နိုင်သည်။ `__all__` သည် `from shop import *`
လုပ်သည့် အခါ မည်သည့် အမည်များ ထွက်သွားမည်ကို သတ်မှတ်သည်။

```mermaid
graph LR
    P["shop/ — package"] --> I["__init__.py"]
    P --> M["pricing.py — module"]
    P --> T["text.py — module"]
    I -->|"from .pricing import with_tax"| M
    I -->|"__all__ = with_tax"| A["shop.with_tax"]
    M -->|"RATE နှင့် with_tax"| A
```

**Figure 3 — package အတွင်း module များ ချိတ်ဆက်ပုံ**

ပုံရှင်းလင်းချက်။ ဤ ပုံသည် package တစ်ခု၏ အတွင်းပိုင်း ဖွဲ့စည်းမှုကို ပြသည်။
ဘယ်ဘက်ရှိ `shop/` သည် package directory ဖြစ်ပြီး အတွင်းတွင် `__init__.py`၊
`pricing.py` နှင့် `text.py` ဟူသည့် ဖိုင် သုံးခု ရှိသည်။ `__init__.py` သည် package
ကို import လုပ်သည့် အခါ အလိုအလျောက် run သည့် ဖိုင် ဖြစ်သည်။ ထို ဖိုင်ထဲရှိ
`from .pricing import with_tax` သည် relative import ဖြင့် `pricing.py` ထဲမှ
function ကို ဆွဲယူသည်။ ထို့ကြောင့် အပြင်မှ `shop.with_tax` ဟု ခေါ်နိုင်သည်။
`__all__` က `from shop import *` အတွက် ထွက်မည့် အမည် စာရင်းကို သတ်မှတ်သည်။
ညာဘက်ရှိ အကွက်သည် အပြင်မှ မြင်ရသည့် အမည်ကို ကိုယ်စားပြုသည်။ ဤ ဖွဲ့စည်းမှု
ကြောင့် module တစ်ခုစီ၏ တာဝန် ရှင်းလင်းပြီး ဖိုင် တစ်ခု ပြင်လိုက်သည့် အခါ
အခြား ဖိုင်များကို ထိခိုက်မှု နည်းသည်။

### 3.6 Standard library — `math`

Standard library ဆိုသည်မှာ Python နှင့် အတူ တွဲပါလာသည့် module များ ဖြစ်သည်။
ထည့်သွင်း ထားရန် မလိုအပ်ဘဲ တိုက်ရိုက် import လုပ်နိုင်သည်။

```python
import math

print(math.ceil(4.2), math.floor(4.8))     # → 5 4
print(math.gcd(24, 36))                    # → 12
print(math.isclose(0.1 + 0.2, 0.3))        # → True
print(round(0.1 + 0.2, 17))                # → 0.30000000000000004
print(math.inf, -math.inf)                 # → inf -inf
print(math.isnan(math.nan))                # → True
print(math.factorial(6))                   # → 720
print(math.log10(1000))                    # → 3.0
print(math.degrees(math.pi))               # → 180.0
```

`ceil` နှင့် `floor` သည် float ကို လက်ခံပြီး **int** ပြန်ပေးသည်၊ float မဟုတ်ပါ။
ထို အချက်သည် နောက်ပိုင်း type စစ်ဆေးသည့် code တွင် အရေးကြီးသည်။ `gcd` သည်
integer နှစ်ခု၏ အကြီးဆုံး ဘုံခွဲကိန်းကို ပြန်ပေးသည်။ `isclose` သည် float
နှစ်ခုကို တိကျသည့် တူညီမှု (`==`) ဖြင့် မစစ်ဘဲ ခံစားနိုင်သည့် အနီးစပ်ဆုံး
အနေအထားဖြင့် စစ်သည်။ ထို ကြောင့် `0.1 + 0.2 == 0.3` သည် `False` ဖြစ်သော်လည်း
`isclose` က `True` ပြန်ပေးသည်။

`factorial` သည် integer ကိုသာ လက်ခံသည်။ `math.inf` နှင့် `math.nan` သည်
အဆုံးအစ မရှိသည့် တန်ဖိုးနှင့် "ဂဏန်း မဟုတ်သည့်" တန်ဖိုးကို ကိုယ်စားပြုသည်။

### 3.7 Standard library — `random`

```python
import random

random.seed(7)
print([random.randint(1, 6) for _ in range(5)])   # → [3, 2, 4, 6, 1]
print(random.choice(["rock", "paper", "scissors"]))  # → rock
print(random.sample(range(1, 50), 5))             # → [35, 7, 24, 38, 4]
deck = list(range(1, 6))
random.shuffle(deck)
print(deck)                                       # → [4, 3, 1, 2, 5]
print(round(random.uniform(0, 1), 4))             # → 0.4336
print(random.randrange(0, 100, 10))               # → 10
```

`random.seed(7)` က ကျပန်း လုပ်ငန်းစဉ်ကို ပုံသေ ဖြစ်စေသည်။ ထို ကြောင့် run တိုင်း
တူညီသည့် ရလဒ် ထွက်သည်။ စမ်းသပ်မှု (test) ရေးသည့် အခါ ဤ နည်းလမ်းသည်
မရှိမဖြစ် လိုအပ်သည်။

`shuffle` သည် list ကို **နေရာတွင်တင်** ပြောင်းလဲပြီး `None` ပြန်ပေးသည်ကို
သတိထားပါ။ ထို ကြောင့် `deck = random.shuffle(deck)` ဟု ရေးလျှင် `deck` သည်
`None` ဖြစ်သွားမည်။ ဤ အမှားသည် စတင်လေ့လာသူ အတော်များများ ကြုံရသည့်
အမှား ဖြစ်သည်။ `sorted(deck)` ကမူ list အသစ် ပြန်ပေးသည်။

Global seed ကို မထိခိုက်စေဘဲ သီးခြား ကျပန်း စက်တစ်ခု လိုလျှင်
`random.Random(seed)` ကို သုံးသည်။

```python
import random

a = random.Random(11)
b = random.Random(11)
print([a.randint(1, 100) for _ in range(3)])   # → [58, 72, 100]
print([b.randint(1, 100) for _ in range(3)])   # → [58, 72, 100]
random.seed(5)
print([random.randint(1, 100) for _ in range(3)])  # → [80, 33, 95]
random.seed(5)
print([random.randint(1, 100) for _ in range(3)])  # → [80, 33, 95]
```

Instance နှစ်ခုသည် seed တူလျှင် အတိအကျ တူညီသည့် အစဉ်ကို ထုတ်သည်။ ထို အချက်က
`random.Random` သည် သီးခြား state ကို ကိုယ်ပိုင် ကိုင်ထားသည်ကို ပြသည်။

### 3.8 Standard library — `datetime`

```python
from datetime import date, datetime, timedelta, timezone

d = date(2026, 12, 6)
print(d)                                   # → 2026-12-06
print(d + timedelta(days=30))              # → 2027-01-05
print(d + timedelta(days=26))              # → 2027-01-01
print((date(2027, 1, 5) - d).days)         # → 30
print(d.weekday(), d.isoweekday())         # → 6 7
print(d.strftime("%d %b %Y"))              # → 06 Dec 2026
print(datetime(2026, 12, 6, 9, 30).strftime("%H:%M"))  # → 09:30
print(date.fromisoformat("2026-12-06"))    # → 2026-12-06
```

`date` သည် ရက်စွဲ သက်သက်၊ `datetime` သည် ရက်စွဲနှင့် အချိန် တွဲ၊ `timedelta`
သည် ကာလ တစ်ခု ဖြစ်သည်။ `timedelta(days=30)` ကို ပေါင်းသည့် အခါ လ၏ ရက်
အရေအတွက်ကို Python က အလိုအလျောက် တွက်ပေးသည် — ၂၀၂၆ ခုနှစ် ၁၂ လပိုင်း ၆ ရက်မှ
ရက် ၃၀ ပေါင်းလျှင် ဇန်နဝါရီ ၅ ရက် ဖြစ်သည်။

`weekday()` သည် တနင်္လာကို `0` ဟု သတ်မှတ်သည်၊ `isoweekday()` သည် တနင်္လာကို
`1` ဟု သတ်မှတ်သည်။ ၂၀၂၆ ခုနှစ် ၁၂ လပိုင်း ၆ ရက် သည် တနင်္ဂနွေ ဖြစ်သဖြင့်
`6` နှင့် `7` ထွက်သည်။ ဤ ကွာခြားချက်ကို မသိဘဲ ရက်သတ္တပတ် အစီအစဉ် ရေးလျှင် တစ်ရက်
လွဲသွားတတ်သည်။

`datetime.now()` ကို စမ်းသပ်မှုတွင် မသုံးသင့်ပါ။ ထို function သည် နာရီ နှင့်
အချိန်ကို မှီခိုသဖြင့် ရလဒ်သည် run တိုင်း မတူပါ။

### 3.9 Standard library — `os` နှင့် `sys`

```python
import os
import sys

print(os.name)                                # → posix
print(os.path.join("modules", "05", "lab.py"))  # → modules/05/lab.py
print(os.path.basename("/home/user/course/lab.py"))  # → lab.py
print(os.path.splitext("report.tar.gz"))      # → ('report.tar', '.gz')
print(sys.version_info[:2])                   # → (3, 12)
print(sys.argv[0].endswith(".py"))            # → True
print(sys.maxsize > 2**32)                    # → True
```

`os.name` သည် လည်ပတ်နေသည့် စနစ်ကို ပြသည် — Linux နှင့် macOS တွင် `posix`၊
Windows တွင် `nt` ဖြစ်သည်။ `os.path.join` သည် စနစ်အလိုက် ခြားသည့် အမှတ်
အလကား (`/` သို့မဟုတ် `\`) ကို အလိုအလျောက် ထည့်ပေးသည်။ ထို ကြောင့်
လမ်းကြောင်းကို `"a" + "/" + "b"` ဟု ကိုယ်တိုင် မဆက်သင့်ပါ။

### 3.10 Standard library — `json`

JSON သည် ဝန်ဆောင်မှု နှစ်ခု ကြား အချက်အလက် ဖလှယ်ရာတွင် အသုံးအများဆုံး
ပုံစံ ဖြစ်သည်။ Python ၏ `json` module သည် dict/list ကို JSON string အဖြစ်
ပြောင်းခြင်း (serialization) နှင့် ပြန်ဖတ်ခြင်း (deserialization) ကို ထောက်ပံ့သည်။

```python
import json

data = {"name": "course", "ok": True, "n": 3, "tags": ["py", "mm"]}
print(json.dumps(data, sort_keys=True))
# → {"n": 3, "name": "course", "ok": true, "tags": ["py", "mm"]}
print(json.dumps(data, indent=None, separators=(",", ":"), sort_keys=True))
# → {"n":3,"name":"course","ok":true,"tags":["py","mm"]}
print(json.dumps({"n": None, "f": 1.5}, sort_keys=True))   # → {"f": 1.5, "n": null}
print(json.dumps({"t": (1, 2), "k": 3}, sort_keys=True))   # → {"k": 3, "t": [1, 2]}
back = json.loads('{"n": 3, "ok": true}')
print(back)                          # → {'n': 3, 'ok': True}
print(type(back["ok"]).__name__)     # → bool
print(json.dumps("မြန်မာ"))          # → "\u1019\u103c\u1014\u103a\u1019\u102c"
print(json.dumps("မြန်မာ", ensure_ascii=False))   # → "မြန်မာ"
```

`dumps` သည် Python object ကို string ပြောင်းသည်၊ `loads` သည် string ကို
ပြန်ဖတ်သည်။ `dump` နှင့် `load` (s မပါ) တို့သည် ဖိုင် object နှင့် တိုက်ရိုက်
အလုပ်လုပ်သည်။ `sort_keys=True` က key များကို အက္ခရာ အစဉ်ဖြင့် စီသည်။
ထို အချက်သည် စမ်းသပ်မှုတွင် string နှစ်ခုကို တိုက်ရိုက် နှိုင်းယှဉ်နိုင်ရန်
အရေးကြီးသည် — မစီထားလျှင် dict ၏ အစဉ်သည် ထည့်သည့် အစဉ်အတိုင်း ဖြစ်သဖြင့်
တူညီသည့် အချက်အလက်ပင် မတူသည့် string ထွက်နိုင်သည်။

Tuple သည် JSON တွင် array အဖြစ် ပြောင်းသွားသည်ကို တွေ့ရသည် —
`(1, 2)` မှ `[1, 2]` ဖြစ်သည်။ ထို ကြောင့် `loads` ပြန်ဖတ်သည့် အခါ tuple
မဟုတ်ဘဲ list ရသည်။ `None` သည် `null` ဖြစ်သည်၊ `True` သည် `true` ဖြစ်သည်။

### 3.11 Standard library — `collections`

```python
from collections import Counter, defaultdict, deque

print(Counter("banana").most_common(2))      # → [('a', 3), ('n', 2)]
c = Counter(["a", "b", "a"])
c["c"] += 1
print(sorted(c.items()))                     # → [('a', 2), ('b', 1), ('c', 1)]
print(list(c.elements()))                    # → ['a', 'a', 'b', 'c']

d = defaultdict(list)
for word in ["apple", "avocado", "banana"]:
    d[word[0]].append(word)
print(dict(d))            # → {'a': ['apple', 'avocado'], 'b': ['banana']}
print(d["zzz"])           # → []

q = deque([1, 2, 3])
q.appendleft(0)
q.append(4)
print(list(q))            # → [0, 1, 2, 3, 4]
print(q.popleft(), list(q))  # → 0 [1, 2, 3, 4]
```

`Counter` သည် အရေအတွက် ရေတွက်ရန် ဖြစ်သည်။ `most_common(2)` က အများဆုံး
နှစ်ခုကို ပြသည်။

`defaultdict(list)` သည် မရှိသေးသည့် key ကို ခေါ်သည့် အခါ `list()` ကို
အလိုအလျောက် ဖန်တီးပေးသည်။ ထို ကြောင့် `d[key].append(...)` ဟု တိုက်ရိုက်
ရေးနိုင်သည်၊ `if key not in d:` ဟု ကြိုစစ်ရန် မလိုပါ။ သတိထားရမည့် အချက်မှာ
မရှိသည့် key ကို ဖတ်လိုက်ခြင်းဖြင့်ပင် ထို key သည် dict ထဲ ဝင်သွားသည်
ဖြစ်သည် — `d["zzz"]` က `[]` ပြန်ပေးပြီး `zzz` ကို dict ထဲ ထည့်လိုက်သည်။

`deque` သည် နှစ်ဖက်စွန်းတွင် ထည့်ခြင်း၊ ဖယ်ခြင်းကို မြန်ဆန်စွာ လုပ်နိုင်သည့်
list ကဲ့သို့ အုပ်စု ဖြစ်သည်။ list ၏ ရှေ့ဆုံးတွင် ထည့်ခြင်း (`insert(0, x)`) သည်
အခြား အခန်းများကို ရွှေ့ရသဖြင့် နှေးသည်။

### 3.12 Standard library — `itertools`

```python
from itertools import accumulate, chain, groupby, islice, count

print(list(islice(iter("abcdef"), 3)))    # → ['a', 'b', 'c']
print(list(accumulate([1, 2, 3, 4])))     # → [1, 3, 6, 10]
print(list(chain([1, 2], [3], [4, 5])))   # → [1, 2, 3, 4, 5]
rows = [("a", 1), ("a", 2), ("b", 3)]
print([(k, [v for _, v in g]) for k, g in groupby(rows, key=lambda r: r[0])])
# → [('a', [1, 2]), ('b', [3])]
print(list(islice(count(10, 5), 4)))      # → [10, 15, 20, 25]
unsorted_rows = [("a", 1), ("b", 3), ("a", 2)]
print([(k, len(list(g))) for k, g in groupby(unsorted_rows, key=lambda r: r[0])])
# → [('a', 1), ('b', 1), ('a', 1)]
```

`itertools` ၏ function အားလုံးနီးပါးသည် **lazy** ဖြစ်သည် — ရလဒ်ကို တစ်ခါတည်း
မတွက်ဘဲ တောင်းသည့် အခါ တစ်ခုချင်း ထုတ်ပေးသည်။ ထို ကြောင့် `count(10, 5)`
ကဲ့သို့ အဆုံးမရှိသည့် အစဉ်ကို ဖန်တီးနိုင်သည်။ `islice` ဖြင့် လိုသည့်
အရေအတွက်ကိုသာ ယူသည်။

`groupby` တွင် အလွန် အရေးကြီးသည့် သတိပေးချက် ရှိသည်။ ထို function သည်
**ကပ်လျက်** ရှိသည့် တူညီသည့် key များကိုသာ အုပ်စုဖွဲ့သည်။ ထို ကြောင့်
အစဉ် မစီထားသည့် ဒေတာတွင် `a` သည် အုပ်စု နှစ်ခု အဖြစ် ကွဲသွားသည်ကို
နောက်ဆုံး လိုင်းက ပြသည်။

### 3.13 `pip` နှင့် virtual environment

Standard library တွင် မပါသည့် package များကို `pip` ဖြင့် ထည့်သွင်းရသည်။
Project တစ်ခုစီအတွက် dependency ကို သီးခြား ထားရန် virtual environment ကို
အသုံးပြုသည်။

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install requests
python -m pip freeze > requirements.txt
deactivate
```

ပထမ လိုင်းက `.venv` ဟူသည့် directory ထဲတွင် သီးခြား Python ပတ်ဝန်းကျင်
တစ်ခု ဖန်တီးသည်။ ဒုတိယ လိုင်းက ထို ပတ်ဝန်းကျင်ကို activate လုပ်သည်။
ထို အချိန်မှစ၍ `python` နှင့် `pip` သည် ထို directory ထဲရှိ version များကို
သုံးသည်။ `pip freeze` က ထည့်သွင်းထားသည့် package များနှင့် version များကို
`requirements.txt` ထဲ ရေးသည်။ ထို ဖိုင်ကို repository ထဲ ထည့်ထားလျှင်
အခြား သူများ သည် `python -m pip install -r requirements.txt` ဖြင့် တူညီသည့်
ပတ်ဝန်းကျင်ကို ပြန်လည် တည်ဆောက်နိုင်သည်။

`python -m pip` ဟု ရေးခြင်းသည် `pip` ဟု တိုက်ရိုက် ရေးခြင်းထက် ပိုလုံခြုံသည်။
အကြောင်းမှာ `-m` ဖြင့် ရေးလျှင် လက်ရှိ `python` နှင့် တွဲဖက် ထားသည့် `pip`
ကို သေချာစွာ သုံးသည်။ `pip` ဟု တိုက်ရိုက် ရေးလျှင် စနစ်ထဲတွင် တခြား နေရာမှ
ထည့်ထားသည့် `pip` ကို ခေါ်မိနိုင်ပြီး package သည် မတူညီသည့် နေရာသို့
ဝင်သွားနိုင်သည်။

Virtual environment တစ်ခု ဖန်တီးပြီးနောက် အတွင်းပိုင်း ဖွဲ့စည်းမှုကို
စစ်ဆေးကြည့်နိုင်သည်။

```python
import subprocess
import sys
import tempfile
from pathlib import Path

with tempfile.TemporaryDirectory() as tmp:
    v = Path(tmp, ".venv")
    subprocess.run([sys.executable, "-m", "venv", str(v)], check=True)
    print((v / "pyvenv.cfg").exists())     # → True
    print((v / "bin" / "python").exists()) # → True
    inner = "import sys; print(sys.prefix != sys.base_prefix)"
    r = subprocess.run([str(v / "bin" / "python"), "-c", inner],
                       capture_output=True, text=True)
    print(r.stdout.strip())                # → True
    r2 = subprocess.run([str(v / "bin" / "python"), "-m", "pip", "--version"],
                        capture_output=True, text=True)
    print(r2.stdout.split(" from ")[0])    # → pip 25.0.1
```

`pyvenv.cfg` သည် ထို directory ကို virtual environment အဖြစ် သတ်မှတ်သည့်
အမှတ်အသား ဖြစ်သည်။ `bin/python` သည် base interpreter ကို ညွှန်ပြသည့်
လမ်းကြောင်း ဖြစ်သည်။ အတွင်းမှ run သည့် အခါ `sys.prefix` နှင့်
`sys.base_prefix` မတူတော့သည်ကို တွေ့ရသည် — ထို အချက်သည် လက်ရှိ
interpreter သည် သီးခြား ပတ်ဝန်းကျင်ထဲတွင် ရှိနေသည်ကို ပြသည်။

Virtual environment မသုံးဘဲ system Python ထဲ တိုက်ရိုက် ထည့်သွင်းလျှင်
project နှစ်ခု၏ version လိုအပ်ချက် ကွဲလွဲသည့် အခါ ပြဿနာ ဖြစ်ပေါ်သည်။
ဥပမာ — project A က `requests 2.28` ကို လိုအပ်ပြီး project B က `requests 2.32`
ကို လိုအပ်လျှင် system ထဲတွင် တစ်ခုတည်း ရှိနိုင်သည်။ တစ်ခုကို ထည့်လိုက်သည့်
အခါ အခြား တစ်ခု ပျက်သွားနိုင်သည်။

`requirements.txt` တွင် version ကို အတိအကျ ရေးထားခြင်း (`requests==2.32.3`)
သည် ကောင်းမွန်သည့် အလေ့အထ ဖြစ်သည်။ Version မပါဘဲ ရေးထားလျှင် နောက်တစ်ကြိမ်
ထည့်သည့် အခါ version အသစ် ဝင်လာနိုင်ပြီး ကုဒ်သည် မမျှော်လင့်ဘဲ ပြောင်းလဲသွားနိုင်သည်။

## 4. အဆင့် ၃ — Advanced: ရှာဖွေမှု အစီအစဉ်၊ cache နှင့် ကျောက်ဆူးများ

Core အဆင့်တွင် ရေးတတ်လာပြီ။ ယခု အဆင့်တွင် "ဘာကြောင့် ထို သို့ ဖြစ်သနည်း"
ဆိုသည့် မေးခွန်းများကို ဖြေမည်။

### 4.1 `sys.path` သည် ရှာဖွေမှု အစီအစဉ်

`import math` ဟု ရေးလိုက်သည့် အခါ Python သည် အောက်ပါ အစီအစဉ်အတိုင်း
လုပ်ဆောင်သည်။

1. `sys.modules` ဟုခေါ်သည့် cache ထဲတွင် ထို အမည်ဖြင့် module ရှိပြီးလား စစ်သည်။
2. မရှိလျှင် `sys.path` ထဲတွင် ပါသည့် directory များကို အစဉ်လိုက် ရှာသည်။
3. ဖိုင် တွေ့လျှင် ထို ဖိုင်၏ code ကို တစ်ကြိမ် execute လုပ်ပြီး module object
   တစ်ခု ဖန်တီးကာ `sys.modules` ထဲ သိမ်းသည်။
4. နောက်ဆုံးတွင် ထို module object ကို လက်ရှိ namespace ၏ အမည်တစ်ခု အဖြစ်
   bind လုပ်သည်။

ဤ အစီအစဉ်ကြောင့် module တစ်ခုကို နေရာ အနှံ့ import လုပ်သည့် တိုင်အောင်
module ၏ code သည် တစ်ကြိမ်သာ execute ဖြစ်သည်။ ဤ အချက်သည် အလွန်
အရေးကြီးသည်။

`sys.path` သည် ရိုးရိုး list တစ်ခု ဖြစ်သည်။ ထို ကြောင့် လိုအပ်လျှင်
`sys.path.insert(0, ...)` ဖြင့် ရှေ့ဆုံးတွင် ထည့်နိုင်သည်။ ထို list ၏
အစီအစဉ်သည် ရှာဖွေမှု အစီအစဉ် ဖြစ်သဖြင့် ထည့်သည့် နေရာက အလွန် အရေးကြီးသည်။

```python
import sys
import tempfile
from pathlib import Path

with tempfile.TemporaryDirectory() as first, tempfile.TemporaryDirectory() as second:
    Path(first, "pick.py").write_text("WHERE = 'first'\n", encoding="utf-8")
    Path(second, "pick.py").write_text("WHERE = 'second'\n", encoding="utf-8")
    sys.path.insert(0, second)
    sys.path.insert(0, first)
    import pick
    print(pick.WHERE)              # → first
    print(sys.path[0] == first)    # → True
    sys.path.remove(first)
    sys.path.remove(second)
```

ဖိုင် အမည် တူသည့် module နှစ်ခု ရှိသည့် အခါ `sys.path` ထဲတွင် ရှေ့ဆုံး ရှိသည့်
directory က အနိုင်ရသည်။ ဤ နမူနာတွင် `first` ကို နောက်ဆုံး ထည့်သဖြင့်
ထို directory က ရှေ့ဆုံး ဖြစ်နေသည်။ ဤ အစီအစဉ်ကို နားလည်ထားလျှင်
"ကျွန်ုပ်၏ `json.py` က ဘာကြောင့် standard library ကို ဖျက်သနည်း" ဆိုသည့်
မေးခွန်း၏ အဖြေကို ရပြီ ဖြစ်သည်။

`sys.path[0]` တွင် ဘာ ပါသည်ကို run သည့် နည်းလမ်းက အဆုံးအဖြတ် ပေးသည်။

```python
import subprocess
import sys
from pathlib import Path

print(sys.path[0] == str(Path(__file__).parent))   # → True
r = subprocess.run([sys.executable, "-c",
                    "import sys; print(sys.path[0] == '')"],
                   capture_output=True, text=True)
print(r.stdout.strip())      # → True
print(sys.path[1] == "")     # → False
```

ဖိုင် တစ်ခုကို `python script.py` ဖြင့် run လျှင် `sys.path[0]` သည် ထို
script ၏ directory ဖြစ်သည်။ `-c` ဖြင့် run လျှင် `sys.path[0]` သည် အလွတ်
string `""` ဖြစ်ပြီး ထို string သည် "လက်ရှိ အလုပ်လုပ်နေသည့် directory" ကို
ကိုယ်စားပြုသည်။ `-m` ဖြင့် run လျှင်လည်း ထို ပုံစံအတိုင်း ဖြစ်သည်။
ထို ကွာခြားချက်ကို သိထားလျှင် "terminal မှ run လျှင် အလုပ်လုပ်သည်၊
cron မှ run လျှင် မလုပ်ခြင်း" ကဲ့သို့ ပြဿနာကို ရှင်းနိုင်သည်။

`sys.path` ၏ ကျန်သည့် အစိတ်အပိုင်းများမှာ ပုံသေ အနေအထား ရှိသည်။
`PYTHONPATH` environment variable ထဲတွင် ရေးထားသည့် directory များ၊
standard library ၏ directory၊ ပြီးလျှင် `site-packages` directory ဖြစ်သည်။
`pip` က ထည့်သည့် package များသည် `site-packages` ထဲ ရောက်သည်။

### 4.2 `sys.modules` cache နှင့် ဖုံးလွှမ်းမှု

Cache သည် ရှာဖွေမှု ထက် ဦးစားပေးသည်။ ထို အစီအစဉ်ကို အောက်ပါ နမူနာက
ပြသည် — `sys.path` တွင် အတု `json.py` ထည့်ထားသည့် တိုင်အောင် တကယ့် `json`
ကို ဆက်ရနေသည်။

```python
import json
import sys
import tempfile
from pathlib import Path

with tempfile.TemporaryDirectory() as tmp:
    Path(tmp, "json.py").write_text("print('fake json loaded')\n", encoding="utf-8")
    sys.path.insert(0, tmp)
    print(json.dumps({"a": 1}))     # → {"a": 1}
    print("json" in sys.modules)    # → True
    sys.path.remove(tmp)
```

`json` ကို ပထမလိုင်းတွင် import လုပ်ပြီးဖြစ်သဖြင့် `sys.modules` ထဲ ရှိသည်။
နောက် လိုင်းများတွင် `sys.path` ရှေ့ဆုံးသို့ အတု ဖိုင် ထည့်ထားသော်လည်း
Python သည် cache ကို အရင် စစ်သဖြင့် အတု ဖိုင် ကို မဖတ်ပါ။ `fake json loaded`
ဟူသည့် စာသား မပေါ်သည်ကို တွေ့ရသည်။

Cache ရှိခြင်း၏ နောက်ထပ် အကျိုးဆက်ကို ကြည့်ပါ။

```python
import sys
import tempfile
from pathlib import Path

with tempfile.TemporaryDirectory() as tmp:
    Path(tmp, "shadow_demo.py").write_text(
        "print('shadow_demo executed once')\nVALUE = 1\n", encoding="utf-8")
    sys.path.insert(0, tmp)
    import shadow_demo
    import shadow_demo
    print(shadow_demo.VALUE)    # → 1
    sys.path.remove(tmp)
```

`import shadow_demo` ကို နှစ်ကြိမ် ရေးထားသော်လည်း `shadow_demo executed once`
သည် တစ်ကြိမ်သာ ပေါ်သည်။ ဒုတိယ အကြိမ်တွင် cache ထဲမှ object ကို ပြန်ယူခြင်း
သာ ဖြစ်သည်။

### 4.3 `importlib.reload` နှင့် `.pyc` ၏ အခြေအနေ

Run နေဆဲ interpreter ထဲတွင် module တစ်ခုကို ပြန်ဖတ်စေလိုလျှင်
`importlib.reload` ကို သုံးသည်။

```python
import importlib
import sys
import tempfile
from pathlib import Path

with tempfile.TemporaryDirectory() as tmp:
    p = Path(tmp, "tag_mod.py")
    p.write_text("TAG = 'v1'\n", encoding="utf-8")
    sys.path.insert(0, tmp)
    import tag_mod
    print(tag_mod.TAG)          # → v1
    p.write_text("TAG = 'version-2-longer'\n", encoding="utf-8")
    import tag_mod
    print(tag_mod.TAG)          # → v1
    importlib.reload(tag_mod)
    print(tag_mod.TAG)          # → version-2-longer
    sys.path.remove(tmp)
```

ဖိုင် ကို ပြင်ပြီး `import` ကို ထပ်ရေးသည့် တိုင်အောင် `v1` သာ ရနေသည်။
`reload` လုပ်မှသာ `version-2-longer` ရသည်။ `reload` သည် module object ကို
အသစ် မဖန်တီးပါ — ရှိပြီးသား object ၏ namespace ထဲတွင် code ကို ပြန်
execute လုပ်သည်။

`.pyc` နှင့် ပတ်သက်၍ သတိထားရမည့် အချက် ရှိသည်။ Python သည် ဖိုင်၏
မွမ်းမံချိန်နှင့် အရွယ်အစားကို နှိုင်းယှဉ်ပြီး `.pyc` ကို ပြန်သုံးမလား
ဆုံးဖြတ်သည်။ ဖိုင် နှစ်ခုသည် အရွယ်အစား တူပြီး တစ်စက္ကန့်အတွင်း ပြင်ထားလျှင်
Python က ပြောင်းလဲမှုကို လွတ်သွားနိုင်သည်။

### 4.4 Circular import

ဖိုင် နှစ်ခုက တစ်ခုကို တစ်ခု import လုပ်လျှင် ဖြစ်ပေါ်သည့် အခြေအနေကို
**circular import** ဟု ခေါ်သည်။ `a_mod.py` က `b_mod` ကို import လုပ်ပြီး
`b_mod.py` က `a_mod` ကို ပြန် import လုပ်သည့် အခါ ဖြစ်သည်။

```python
import sys
import tempfile
from pathlib import Path

A = "import b_mod\nA = 'a-value'\nprint('a finished')\n"
B = "import a_mod\nprint(a_mod.A)\nB = 'b-value'\n"

with tempfile.TemporaryDirectory() as tmp:
    Path(tmp, "a_mod.py").write_text(A, encoding="utf-8")
    Path(tmp, "b_mod.py").write_text(B, encoding="utf-8")
    sys.path.insert(0, tmp)
    try:
        import a_mod
    except AttributeError as exc:
        print(type(exc).__name__)      # → AttributeError
        print(str(exc).split(" from ")[0])
        # → partially initialized module 'a_mod' has no attribute 'A'
        #   (most likely due to a circular import)
    sys.path.remove(tmp)
```

Error စာသားထဲရှိ "partially initialized" ဟူသည့် စကားလုံးက အဓိပ္ပာယ် အရေးကြီးသည်။
Python သည် `a_mod` ကို `sys.modules` ထဲ ထည့်ပြီး ထို့နောက် code ကို execute
စသည်။ `b_mod` က `a_mod` ကို ပြန်ခေါ်သည့် အခါ Python သည် `sys.modules` ထဲမှ
**အလယ်အလတ် အခြေအနေ** ရှိ object ကို ပြန်ပေးသည်။

Traceback ကို ဖတ်သည့် အခါ ဖိုင် နှစ်ခု၏ လိုင်းနံပါတ် နှစ်ခု ပေါ်လာသည်ကို
တွေ့ရမည် — ပထမ လိုင်းက ခေါ်သည့် နေရာ၊ ဒုတိယ လိုင်းက ပြန်ခေါ်သည့် နေရာ
ဖြစ်သည်။ ထို လိုင်း နှစ်ခုကို ကြည့်လျှင် ဘယ် ဖိုင် က ဘယ် ဖိုင် ကို ခေါ်သည့်
အစီအစဉ်ကို မြင်နိုင်သည်။ Error စာသားတွင် "most likely due to a circular import"
ဟု တိုက်ရိုက် ပါလာသည့် အတွက် ရှာရ မခက်ပါ။

ဖြေရှင်းနည်း သုံးမျိုး ရှိသည်။ ပထမ၊ မျှဝေသည့် code ကို တတိယ ဖိုင်တစ်ခုသို့
ခွဲထုတ်ခြင်း ဖြစ်သည်။ ထို နည်းလမ်းက အကောင်းဆုံး ဖြစ်သည်၊ အကြောင်းမှာ
မှီခိုမှု လမ်းကြောင်း သည် တစ်လမ်းတည်း (acyclic) ဖြစ်သွားသောကြောင့် ဖြစ်သည်။
ဒုတိယ၊ လိုအပ်သည့် အချိန်တွင်မှ import လုပ်ခြင်း ဖြစ်သည် — function အတွင်းတွင်
`import` ရေးခြင်းက ထို လိုင်း မရောက်မချင်း import မဖြစ်စေပါ။

### 4.5 Namespace package

Python 3.3 နောက်ပိုင်းတွင် `__init__.py` မပါသည့် directory ကိုလည်း import
လုပ်နိုင်သည်။ ထို ပုံစံကို **namespace package** ဟု ခေါ်သည်။

```python
import sys
import tempfile
from pathlib import Path

with tempfile.TemporaryDirectory() as tmp:
    d = Path(tmp, "nsp")
    d.mkdir()
    (d / "inside.py").write_text("X = 42\n", encoding="utf-8")
    sys.path.insert(0, tmp)
    import nsp
    print(nsp.__spec__.origin)                    # → None
    print(type(nsp.__spec__.loader).__name__)     # → NamespaceLoader
    from nsp.inside import X
    print(X)                                      # → 42
    sys.path.remove(tmp)
```

`__init__.py` မပါသည့် တိုင်အောင် import လုပ်နိုင်သည်။ `__spec__.origin` က
`None` ဖြစ်နေသည်ကို တွေ့ရသည် — ထို package အတွက် ကိုယ်ပိုင် ဖိုင် တစ်ခုတည်း
မရှိသဖြင့် ဖြစ်သည်။ Loader အမည်ကလည်း `NamespaceLoader` ဖြစ်သည်။

### 4.6 import error သုံးမျိုး၏ ကွာခြားချက်

Import နှင့် ပတ်သက်သည့် error များသည် ဆင်တူသော်လည်း အကြောင်းရင်း မတူပါ။

| Error | အဓိပ္ပာယ် | ပထမဆုံး စစ်ရမည့် အရာ |
|---|---|---|
| `ModuleNotFoundError: No module named 'x'` | အမည် ဖြင့် ဖိုင် မတွေ့ခြင်း | အမည် စာလုံးပေါင်း၊ `sys.path`၊ package ထည့်ထားခြင်း |
| `ModuleNotFoundError: No module named 'a.b'; 'a' is not a package` | `a` ကို တွေ့သော်လည်း submodule မရှိခြင်း | `a` သည် ဖိုင် ဖြစ်နေသလား၊ directory ဖြစ်နေသလား |
| `ImportError: cannot import name 'y' from 'x'` | ဖိုင် တွေ့သော်လည်း ထို အမည် မရှိခြင်း | ထို module ၏ `dir()`၊ အမည် စာလုံးပေါင်း |

ပထမ မျိုးသည် ဖိုင် ကို ရှာမတွေ့ခြင်း ဖြစ်သည်။ ဒုတိယ မျိုးသည် `a` ကို
တွေ့သော်လည်း ထို `a` သည် package မဟုတ်သဖြင့် `a.b` ကို ဆက်မရှာနိုင်ခြင်း
ဖြစ်သည်။

```python
from math import sqrtt
```

```
ImportError: cannot import name 'sqrtt' from 'math' (unknown location).
Did you mean: 'sqrt'?
```

ဤ နမူနာသည် တတိယ မျိုး ဖြစ်သည်။ `math` ကို တွေ့ပြီးဖြစ်သော်လည်း `sqrtt`
ဟူသည့် အမည် မရှိပါ။ Python 3.12 က အမည် နီးစပ်သည့် အရာ ရှိလျှင်
အကြံပြုချက် ပေးသည်။ `(unknown location)` ဟု ပြသည်မှာ `math` သည် ဖိုင်
မဟုတ်ဘဲ C module ဖြစ်သောကြောင့် ဖြစ်သည်။

### 4.7 `json` ၏ ကျောက်ဆူးများ

JSON သည် ရိုးရှင်းသည့် ပုံစံ ဖြစ်သော်လည်း Python object နှင့် တိုက်ရိုက်
မကိုက်ညီသည့် နေရာ အနည်းငယ် ရှိသည်။

```python
import json

print(json.dumps({"t": (1, 2)}))          # → {"t": [1, 2]}
print(json.dumps({1: "one"}))             # → {"1": "one"}
print(json.loads('{"1": "one"}'))         # → {'1': 'one'}
print(json.dumps({"n": float("nan")}))    # → {"n": NaN}
try:
    json.dumps({"s": {1, 2}})
except TypeError as exc:
    print(type(exc).__name__)             # → TypeError
    print(str(exc))                       # → Object of type set is not JSON serializable
print(json.dumps({"e": "မြန်"}, ensure_ascii=True))  # → {"e": "\u1019\u103c\u1014\u103a"}
```

ကျောက်ဆူး လေးခု ရှိသည်။ ပထမ၊ tuple သည် array ဖြစ်သွားသဖြင့် ပြန်ဖတ်သည့်
အခါ list ရသည်။ ဒုတိယ၊ dict ၏ key သည် JSON တွင် string ဖြစ်ရသဖြင့်
integer key သည် `"1"` ဖြစ်သွားသည်။

တတိယ၊ စံ JSON တွင် `NaN` မပါပါ။ Python ၏ `json` က မူလ အနေအထားဖြင့်
`NaN` ကို ထုတ်ပေးသည်။ ထို string ကို တခြား ဘာသာစကားဖြင့် ဖတ်လျှင်
error တက်နိုင်သည်။

`ensure_ascii=True` သည် မူလ တန်ဖိုး ဖြစ်ပြီး မြန်မာ စာလုံးများကို escape
လုပ်သည်။ ထို ရလဒ်သည် မည်သည့် စနစ်တွင်မဆို ဖတ်နိုင်သည်၊ သို့သော်
လူက ဖတ်ရန် ခက်သည်။

### 4.8 `datetime` ၏ naive နှင့် aware

`datetime` တွင် timezone ပါသည့် တန်ဖိုး (aware) နှင့် မပါသည့် တန်ဖိုး (naive)
နှစ်မျိုး ရှိသည်။ ထို နှစ်မျိုးကို ရောပြီး တွက်ချက်လျှင် error တက်သည်။

```python
from datetime import date, datetime, timedelta, timezone

naive = datetime(2026, 12, 6, 9, 0)
aware = datetime(2026, 12, 6, 9, 0, tzinfo=timezone.utc)
print(naive.tzinfo is None, aware.tzinfo)     # → True UTC
sh = timezone(timedelta(hours=6, minutes=30))
print(datetime(2026, 12, 6, 9, 0, tzinfo=sh).utcoffset())   # → 6:30:00
try:
    naive - aware
except TypeError as exc:
    print(type(exc).__name__)                 # → TypeError
    print(str(exc))
    # → can't subtract offset-naive and offset-aware datetimes
```

Error စာသားသည် တိုတောင်းပြီး တိကျသည်။ ထို ကြောင့် ဤ ပြဿနာကို ရှာရ မခက်ပါ။
ခက်သည့် အပိုင်းမှာ ထို error မတက်ဘဲ တိတ်ဆိတ်စွာ မှားနေသည့် အခြေအနေ ဖြစ်သည် —
naive တန်ဖိုး နှစ်ခုကို နှိုင်းယှဉ်လျှင် error မတက်ပါ၊ သို့သော် ထို တန်ဖိုး
နှစ်ခုသည် မတူညီသည့် timezone ကို ကိုယ်စားပြုနေလျှင် ရလဒ် မှားသည်။

### 4.9 ကုန်ကျစရိတ် — cache နှင့် ရှာဖွေမှု

Import ၏ ကုန်ကျစရိတ်ကို အဆင့် နှစ်ဆင့် ခွဲနိုင်သည်။ ပထမ အဆင့်မှာ
`sys.modules` ထဲ ရှိပြီးသား module ကို ပြန်ယူခြင်း ဖြစ်သည် — ထို အဆင့်သည်
dict lookup တစ်ခုသာ ဖြစ်သဖြင့် အလွန် မြန်သည်။

| လုပ်ဆောင်ချက် | ကုန်ကျစရိတ် သဘောတရား | မှတ်ချက် |
|---|---|---|
| `sys.modules[name]` ရှာခြင်း | O(1) | dict lookup |
| `sys.path` ထဲ ဖိုင် ရှာခြင်း | O(လမ်းကြောင်း အရေအတွက်) | directory တစ်ခုစီတွင် stat ခေါ်သည် |
| `.pyc` ဖတ်ခြင်း | O(ဖိုင် အရွယ်အစား) | compile ထက် များစွာ မြန် |
| source compile ခြင်း | O(ဖိုင် အရွယ်အစား) | `.pyc` မရှိမှ ဖြစ်သည် |
| module code execute ခြင်း | O(module ထဲရှိ လုပ်ဆောင်ချက်) | module အဆင့် loop ရှိလျှင် ကြီးသည် |

ဤ ဇယားက module အဆင့်တွင် လုပ်ဆောင်ချက် များများ မရေးသင့်သည့် အကြောင်းရင်းကို
ပြသည်။ Module တစ်ခုကို import လုပ်သည့် အခါ ထို module ၏ module အဆင့် code
သည် execute ဖြစ်သည်။ ထို နေရာတွင် ဖိုင် ဖတ်ခြင်း၊ network ခေါ်ခြင်း၊
ဒေတာဘေ့စ် ချိတ်ဆက်ခြင်း စသည်ကို ရေးထားလျှင် import တစ်ခုတည်းက
စက္ကန့် များစွာ ကြာနိုင်သည်။

```mermaid
flowchart TD
    A["import shop.pricing"] --> B{"sys.modules ထဲတွင် ရှိပြီးလား"}
    B -- "ရှိသည်" --> C["object ကို ပြန်ယူ — O(1)"]
    B -- "မရှိ" --> D["sys.path[0] — script directory"]
    D --> E{"shop/ ရှိပြီးလား"}
    E -- "မရှိ" --> F["PYTHONPATH directory များ"]
    F --> G["standard library directory"]
    G --> H["site-packages"]
    H --> I["ModuleNotFoundError"]
    E -- "ရှိသည်" --> J["shop/__init__.py execute"]
    J --> K["pricing.py compile သို့မဟုတ် .pyc ဖတ်"]
    K --> L["execute ပြီး sys.modules ထဲ သိမ်း"]
    L --> M["attribute အဖြစ် bind"]
    C --> M
```

**Figure 4 — module တစ်ခု ရှာဖွေသည့် အစီအစဉ် တစ်ခုလုံး**

ပုံရှင်းလင်းချက်။ ဤ ပုံသည် `import shop.pricing` ဟူသည့် လိုင်း တစ်လိုင်းအတွက်
Python ဖြတ်သန်းသည့် လမ်းကြောင်း နှစ်ခုကို ပြသည်။ အပေါ်ဆုံး ဆုံးဖြတ်ချက်တွင်
`sys.modules` cache ကို အရင် စစ်သည်။ ထို cache ထဲ ရှိပြီးလျှင် ညာဘက်သို့
သွားပြီး dict lookup တစ်ခုတည်းဖြင့် ပြီးဆုံးသည် — ဤ လမ်းကြောင်းသည် အလွန်
မြန်သည်။ Cache ထဲ မရှိလျှင် ဘယ်ဘက်သို့ ဆင်းပြီး `sys.path` ထဲရှိ directory
များကို အစဉ်လိုက် ရှာသည်။ ပထမဆုံး စစ်သည့် နေရာမှာ `sys.path[0]` —
script ၏ directory ဖြစ်သည်။ ထို နေရာတွင် `shop/` directory မတွေ့လျှင်
`PYTHONPATH`၊ ထို့နောက် standard library၊ ထို့နောက် `site-packages` သို့
ဆက်သွားသည်။ လမ်းကြောင်း အားလုံး ကုန်သည့် တိုင်အောင် မတွေ့လျှင်
`ModuleNotFoundError` ဖြစ်သည်။ တွေ့လျှင် `__init__.py` ကို execute လုပ်ပြီး
`pricing.py` ကို compile လုပ်သည် သို့မဟုတ် ရှိပြီးသား `.pyc` ကို ဖတ်သည်။
နောက်ဆုံး အဆင့်တွင် module object ကို `sys.modules` ထဲ သိမ်းပြီး အမည်ကို
bind လုပ်သည်။ ဤ ပုံကို ကြည့်လျှင် "ဘာကြောင့် cache က ရှာဖွေမှု ထက်
ဦးစားပေးသနည်း" နှင့် "ဘာကြောင့် `sys.path[0]` က အန္တရာယ် အရှိဆုံး နေရာ
ဖြစ်သနည်း" ဆိုသည့် မေးခွန်း နှစ်ခုစလုံး၏ အဖြေကို တစ်ခါတည်း မြင်နိုင်သည်။

## 5. အဆင့် ၄ — Expert: CPython အတွင်း import သည် မည်သို့ အလုပ်လုပ်သည်

ဤ အခန်းသည် library ရေးသူ၊ စွမ်းဆောင်ရည် တိုင်းတာသူ နှင့် production ပြဿနာ
ရှာသူ အတွက် ဖြစ်သည်။ ဤ အခန်းတွင် ပါသည့် ဂဏန်း အားလုံးကို Python 3.12 ဖြင့်
ကိုယ်တိုင် run ပြီး ရရှိသည့် ရလဒ်များ ဖြစ်သည်။

### 5.1 Finder နှင့် loader — `sys.meta_path`

`sys.path` ကို ဘယ်သူ ရှာသည်ကို သိလိုလျှင် `sys.meta_path` ကို ကြည့်ရသည်။
ထို list ထဲတွင် **finder** သုံးခု ရှိသည်။

```python
import sys

print([f.__name__ for f in sys.meta_path])
# → ['BuiltinImporter', 'FrozenImporter', 'PathFinder']
import json
print(json.__spec__.loader.__class__.__name__)     # → SourceFileLoader
print(json.__file__.endswith("json/__init__.py")) # → True
print(json.__spec__.name)                         # → json
print(json.__spec__.origin is not None)           # → True
```

`BuiltinImporter` သည် C ဖြင့် ရေးထားသည့် module များ (`sys`၊ `math` ကဲ့သို့) ကို
ကိုင်တွယ်သည်။ `FrozenImporter` သည် interpreter ထဲ တိုက်ရိုက် ထည့်ထားသည့်
module များကို ကိုင်တွယ်သည်။ `PathFinder` သည် `sys.path` ထဲရှိ directory များကို
ရှာသည့် အဓိက finder ဖြစ်သည်။

`json.__spec__` သည် module တစ်ခုကို မည်သို့ ရှာတွေ့သည်ကို မှတ်တမ်းတင်သည့်
object ဖြစ်သည်။ `origin` က ဖိုင် လမ်းကြောင်း၊ `loader` က ထို ဖိုင် ကို
ဖတ်ပြီး code object ဖန်တီးသည့် object ဖြစ်သည်။ `SourceFileLoader` ဟု ပြသည်မှာ
ထို module သည် `.py` ဖိုင်မှ လာသည်ကို ပြသည်။

### 5.2 Module object ၏ အတွင်းပိုင်း

Module တစ်ခုသည် ရိုးရိုး object တစ်ခု ဖြစ်ပြီး အတွင်းတွင် dict တစ်ခု ရှိသည်။

```python
import json
import sys

d = json.__dict__
print(len(d))              # → 26
print(d["__name__"])       # → json
print("__loader__" in d)   # → True
print(type(d).__name__)    # → dict
print(sys.getsizeof(d))    # → 832
```

`json` ၏ namespace တွင် အမည် ၂၆ ခု ရှိသည်။ ထို dict ထဲတွင် `__name__`၊
`__loader__`၊ `__spec__`၊ `__file__` စသည့် အထူး အမည်များ ပါသည်။
`sys.getsizeof(d)` က ထို dict ၏ ကိုယ်ပိုင် အရွယ်အစားကို byte ဖြင့် ပြသည် —
၈၃၂ byte ဖြစ်သည်။

ဤ အချက်က module တစ်ခုကို ဖျက်ပစ်လိုလျှင် `sys.modules` ထဲမှ ဖျက်ရသည့်
အကြောင်းရင်းကို ရှင်းပြသည်။ `sys.modules` သည် module object များကို
**ခိုင်မာသည့် ကိုးကားမှု** (strong reference) ဖြင့် သိမ်းထားသည်။

```python
import sys
import types

mod = types.ModuleType("demo")
mod.X = 1
sys.modules["demo"] = mod
del mod

import demo
print(demo.X)                  # → 1
print("demo" in sys.modules)   # → True

del sys.modules["demo"]
try:
    import demo
except ModuleNotFoundError as exc:
    print(type(exc).__name__)  # → ModuleNotFoundError
```

`del mod` ဖြင့် ကိုယ်ပိုင် အမည်ကို ဖျက်ပြီးနောက်တွင်လည်း `import demo` က
object ကို ပြန်ပေးသည်၊ အကြောင်းမှာ `sys.modules` က ကိုင်ထားသောကြောင့်
ဖြစ်သည်။ `sys.modules` ထဲမှ ဖျက်လိုက်မှသာ ထို module ပျောက်သွားသည်။
နောက်တစ်ကြိမ် `import demo` လုပ်သည့် အခါ ဖိုင် မရှိသဖြင့်
`ModuleNotFoundError` တက်သည်။

```text
+----------------------+        +---------------------------+
| sys.modules (dict)   |        | module object "shop"      |
+----------------------+        +---------------------------+
| "json"  ---------------> ---> | __dict__ : { 26 entries } |
| "shop"  ---------------> -+   | __name__ : "shop"         |
| "shop.pricing" ---------> |   | __spec__ : ModuleSpec     |
+----------------------+   |   | __file__ : shop/__init__.py|
                           |   +---------------------------+
                           |              |
                           |              v
                           |   +---------------------------+
                           +-> | pricing submodule object  |
                               | __dict__ : { RATE, ... }  |
                               +---------------------------+
```

**Figure 5 — `sys.modules`၊ package object နှင့် submodule ၏ ဆက်စပ်မှု**

ပုံရှင်းလင်းချက်။ ဘယ်ဘက် အကွက်သည် `sys.modules` dict ဖြစ်သည်။ ထို dict ၏ key များသည်
module ၏ အပြည့်အစုံ အမည် ဖြစ်သည် — `json`၊ `shop`၊ `shop.pricing`။ ညာဘက်
အပေါ်ပိုင်း အကွက်သည် `shop` package object ဖြစ်ပြီး ထို object ၏ `__dict__` ထဲတွင်
`__name__`၊ `__spec__`၊ `__file__` စသည့် အထူး အမည်များ ပါသည်။ `shop` မှ
မြှားဖြင့် ညွှန်ပြထားသည့် အောက်ပိုင်း အကွက်သည် `pricing` submodule object ဖြစ်သည်။
ထို object ကို `sys.modules` က `"shop.pricing"` ဟူသည့် key ဖြင့် သီးခြား
သိမ်းထားသည်ကို ဘယ်ဘက်မှ မြှား နှစ်ခုက ပြသည်။ ထို ကြောင့် object တစ်ခုတည်းကို
လမ်းကြောင်း နှစ်ခုမှ ရောက်နိုင်သည် — `sys.modules["shop.pricing"]` နှင့်
`shop.pricing`။ ဤ ဖွဲ့စည်းမှုက `shop` ကို ဖျက်လိုက်လျှင် `pricing` object သည်
`sys.modules` ထဲတွင် ဆက်ရှိနေဆဲ ဖြစ်သည်ကို ရှင်းလင်းစွာ ပြသည်။

### 5.3 `.pyc` နှင့် bytecode cache

Import လုပ်သည့် အခါ Python သည် ဖိုင် ကို bytecode အဖြစ် compile လုပ်ပြီး
ရလဒ်ကို `__pycache__` directory ထဲ သိမ်းသည်။ နောက်တစ်ကြိမ် import လုပ်သည့်
အခါ compile ကို ပြန်မလုပ်ဘဲ ထို ဖိုင် ကို ဖတ်သည်။

```python
import importlib.util
import sys
import tempfile
from pathlib import Path

with tempfile.TemporaryDirectory() as tmp:
    Path(tmp, "pyc_mod.py").write_text("VALUE = 7\n", encoding="utf-8")
    sys.path.insert(0, tmp)
    import pyc_mod
    cache = Path(tmp, "__pycache__")
    print(sorted(p.name.split(".")[0] for p in cache.glob("*.pyc")))  # → ['pyc_mod']
    head = next(cache.glob("pyc_mod*.pyc")).read_bytes()[:4]
    print(head == importlib.util.MAGIC_NUMBER)   # → True
    print(head.hex())                            # → cb0d0d0a
    sys.path.remove(tmp)
```

`__pycache__` directory ထဲတွင် `pyc_mod.cpython-312.pyc` ကဲ့သို့ အမည် ဖြင့်
ဖိုင် တစ်ခု ပေါ်လာသည်။ အမည်ထဲတွင် interpreter ၏ version ပါသဖြင့် version
မတူသည့် Python များ က တူညီသည့် cache ကို မျှဝေ မသုံးပါ။ ဖိုင်၏ ပထမ ၄ byte
သည် magic number ဖြစ်ပြီး `cb0d0d0a` ဖြစ်သည်။ Python သည် ထို ဂဏန်းကို
ကိုယ့် version ၏ magic number နှင့် မတူလျှင် ထို `.pyc` ကို လျစ်လျူရှုသည်။

`.pyc` ဖိုင် ၏ ခေါင်းစီးတွင် magic number နောက် ၄ byte သည် flag၊ ထို့နောက်
source ဖိုင်၏ မွမ်းမံချိန် နှင့် အရွယ်အစား ပါသည်။ Python သည် import လုပ်သည့်
အခါ ထို တန်ဖိုး နှစ်ခုကို လက်ရှိ ဖိုင် နှင့် နှိုင်းယှဉ်သည်။ မတူလျှင်
`.pyc` ကို ပယ်ပြီး ပြန် compile လုပ်သည်။ ဤ နှိုင်းယှဉ်မှုသည် စက္ကန့်
အဆင့်ဖြင့်သာ ဖြစ်သဖြင့် အရွယ်အစား တူပြီး တစ်စက္ကန့်အတွင်း ပြင်ထားသည့်
ဖိုင် ကို Python က မမြင်နိုင်ပါ။

### 5.4 Bytecode ကို တိုက်ရိုက် ကြည့်ခြင်း

Module တစ်ခု import ဖြစ်သည့် အခါ ဘာ run သွားသည်ကို `dis` ဖြင့် ကြည့်နိုင်သည်။

```python
import dis

code = compile("total = 40 + 2\n", "demo.py", "exec")
print(code.co_consts)      # → (42, None)
print(code.co_filename)    # → demo.py
print(code.co_names)       # → ('total',)
dis.dis(code)
```

```
  0           0 RESUME                   0

  1           2 LOAD_CONST               0 (42)
              4 STORE_NAME               0 (total)
              6 RETURN_CONST             1 (None)
```

`compile` သည် source string ကို code object အဖြစ် ပြောင်းသည်။ `co_consts` ထဲတွင်
`42` ကို တွေ့ရသည် — `40 + 2` ကို compile အချိန်တွင် တွက်ပြီးသား ဖြစ်သည်။

### 5.5 Import lock နှင့် thread

Module တစ်ခုကို thread နှစ်ခု တစ်ပြိုင်နက် import လုပ်လျှင် ဘာဖြစ်သနည်း။
CPython တွင် import ကို ကာကွယ်သည့် lock ရှိသဖြင့် module code သည် တစ်ကြိမ်သာ
execute ဖြစ်သည်။

```python
import sys
import threading

results = []


def load():
    import fractions
    results.append(fractions)


threads = [threading.Thread(target=load) for _ in range(4)]
for t in threads:
    t.start()
for t in threads:
    t.join()

print(len(results))                        # → 4
print(len({id(r) for r in results}))       # → 1
print(results[0] is sys.modules["fractions"])  # → True
```

Thread လေးခု က import လုပ်သော်လည်း module object တစ်ခုတည်း ရသည်ကို
`len({id(r) ...})` က `1` ဟု ပြခြင်းဖြင့် တွေ့ရသည်။ `id` ကို ဤ နေရာတွင်
object တူမတူ စစ်ရန် သာ သုံးထားသည်၊ output တွင် `id` တန်ဖိုး ကို မပြပါ။
Import lock ရှိခြင်းကြောင့် module အဆင့် code သည် တစ်ကြိမ်သာ run ဖြစ်သည်။
သို့သော် ထို lock သည် module တစ်ခုတည်း အတွက်သာ ဖြစ်သည် — module အဆင့်တွင်
မျှဝေသည့် state ကို ပြင်သည့် code ရှိလျှင် ထို state ကို ကာကွယ်ရန်
သီးခြား lock လိုအပ်ဆဲ ဖြစ်သည်။

### 5.6 တိုင်းတာခြင်း — cache နှင့် cold import ၏ ကွာခြားချက်

Import ၏ ကုန်ကျစရိတ်ကို ခန့်မှန်းခြေ မဟုတ်ဘဲ တိုင်းတာနိုင်သည်။ အောက်ပါ
နမူနာတွင် cache ထဲမှ ပြန်ယူသည့် import နှင့် ဖိုင် မှ အသစ် ဖတ်သည့် import
နှစ်မျိုးကို နှိုင်းယှဉ်ထားသည်။

```python
import sys
import timeit

warm = timeit.timeit("import json", setup="import json", number=200000)
print(round(warm / 200000 * 1e6, 3))    # → 0.039

cold = timeit.timeit("sys.modules.pop('decimal', None); import decimal",
                     setup="import sys", number=300)
print(round(cold / 300 * 1e6, 1))       # → 36.7
print(len(sys.modules))                 # → 61
```

Cache ထဲမှ ပြန်ယူသည့် import တစ်ခုသည် ၀.၀၃၉ မိုက်ခရိုစက္ကန့် ဖြစ်သည်။
`.pyc` မှ ပြန်ဖတ်သည့် cold import တစ်ခုသည် ၃၆.၇ မိုက်ခရိုစက္ကန့် ဖြစ်သည် —
အကြမ်းအားဖြင့် ရာနှင့်ချီ ဆ ပိုနှေးသည်။ Module တစ်ခုကို function ထဲတွင်
ထပ်ခါထပ်ခါ import လုပ်ခြင်းသည် ပထမ အကြိမ်တွင်သာ ကုန်ကျပြီး နောက်ပိုင်း
cache lookup သာ ဖြစ်သည်ကို ဤ ဂဏန်း နှစ်ခုက ရှင်းလင်းစွာ ပြသည်။

ဤ ဂဏန်းများသည် စက် နှင့် လုပ်ဆောင်နေသည့် အခြား အလုပ်များ အလိုက် run တစ်ခုနှင့်
တစ်ခု ကွာခြားသည်။ အရေးကြီးသည့် အချက်မှာ အတိအကျ တန်ဖိုး မဟုတ်ဘဲ cache နှင့်
cold import ကြား အဆ ရာနှင့်ချီ ကွာခြားချက် ဖြစ်သည်။

### 5.7 Lazy import ပုံစံ

Module တစ်ခုကို ထို module ၏ function ကို ပထမဆုံး ခေါ်သည့် အချိန်တွင်မှ
import လုပ်သည့် ပုံစံကို **lazy import** ဟု ခေါ်သည်။

```python
import sys
import timeit

print("statistics" in sys.modules)   # → False


def mean_of(xs):
    import statistics
    return statistics.mean(xs)


print(mean_of([1, 2, 3]))            # → 2
print("statistics" in sys.modules)   # → True
cost = timeit.timeit("sys.modules.pop('statistics', None); import statistics",
                     setup="import sys", number=300)
print(round(cost / 300 * 1e6, 1))    # → 177.6
```

Function ကို မခေါ်မီ `statistics` သည် `sys.modules` ထဲ မရှိပါ။ ခေါ်ပြီးမှ
ဝင်လာသည်။

Lazy import သည် အကျိုးရှိသည့် အခြေအနေ နှစ်ခု ရှိသည်။ ပထမ၊ module ကြီး
ဖြစ်ပြီး အသုံးပြုသူ အနည်းငယ်သာ လိုအပ်သည့် အခါ ဖြစ်သည် — CLI ၏ `--export`
option ကိုသာ သုံးသည့် အခါ `openpyxl` ကဲ့သို့ package ကို မခေါ်သင့်ပါ။
ဒုတိယ၊ import လုပ်ခြင်းကိုယ်တိုင်က ဘေးထွက် သက်ရောက်မှု ရှိသည့် အခါ ဖြစ်သည် —
ဥပမာ network ချိတ်ဆက်ခြင်း၊ စက်ဝန်း ဖန်တီးခြင်း စသည်တို့ ဖြစ်သည်။

### 5.8 Production ပုံစံ — plugin registry

Package တစ်ခုထဲရှိ module များကို အလိုအလျောက် ရှာပြီး မှတ်ပုံတင်သည့် ပုံစံသည်
production တွင် အသုံးများသည်။ `pkgutil.iter_modules` က ထို အလုပ်ကို ပေးသည်။

```python
import pkgutil
import sys
import tempfile
from pathlib import Path

with tempfile.TemporaryDirectory() as tmp:
    pkg = Path(tmp, "plugins")
    pkg.mkdir()
    (pkg / "__init__.py").write_text("", encoding="utf-8")
    (pkg / "alpha.py").write_text("NAME = 'alpha'\n", encoding="utf-8")
    (pkg / "beta.py").write_text("NAME = 'beta'\n", encoding="utf-8")
    (pkg / "_shared.py").write_text("", encoding="utf-8")
    sys.path.insert(0, tmp)
    import plugins
    found = sorted(m.name for m in pkgutil.iter_modules(plugins.__path__))
    print(found)                                  # → ['_shared', 'alpha', 'beta']
    keep = [n for n in found if not n.startswith("_")]
    print(keep)                                   # → ['alpha', 'beta']
    sys.path.remove(tmp)
```

`iter_modules` သည် package ၏ directory ကို ဖတ်ပြီး module အမည်များကို
ပြန်ပေးသည်။ ထို module များကို import မလုပ်ပါ — အမည် စာရင်းကိုသာ ပေးသည်။
ထို ကြောင့် ပထမအဆင့်တွင် အမည် စာရင်း ရပြီး လိုအပ်သည့် အချိန်တွင်မှ
`importlib.import_module("plugins." + name)` ဖြင့် တစ်ခုချင်း ခေါ်နိုင်သည်။

`_` ဖြင့် စသည့် module များကို စစ်ထုတ်ခြင်းသည် အရေးကြီးသည်။

### 5.9 ကုန်သွယ်မှု ဇယား

| ရွေးချယ်မှု | အကျိုး | ကုန်ကျစရိတ် | ဘယ်အခါ |
|---|---|---|---|
| Eager import (module ထိပ်) | မှီခိုမှု ရှင်းလင်း၊ error စောစော တက် | စတင်ချိန် ကြာ | နေ့စဉ် အလုပ်၊ ကိရိယာ ငယ် |
| Lazy import (function ထဲ) | စတင်ချိန် မြန် | မှီခိုမှု ဖုံးကွယ်၊ ပထမခေါ်ချိန် နှေး | CLI ၏ option အလိုက်၊ module ကြီး |
| Module တစ်ခုတည်း | ရိုးရှင်း၊ ဖိုင် တစ်ခု | အမည် ထပ်နိုင်မှု များ | လိုင်း ၅၀၀ အောက် |
| Package | တာဝန် ခွဲထား၊ တိုးချဲ့ လွယ် | ဖိုင် များ၊ import လမ်းကြောင်း ရှည် | လိုင်း ၅၀၀ အထက် |
| venv | version လွတ်လပ် | setup တစ်ဆင့် ပို | project တိုင်း |
| system Python | setup မလို | version ပဋိပက္ခ | မသင့်ပါ |

## 6. နှိုင်းယှဉ်ဇယား

Import ပုံစံ လေးမျိုးကို namespace၊ ကုန်ကျစရိတ် နှင့် အန္တရာယ် အားဖြင့်
တစ်နေရာတည်း နှိုင်းယှဉ်ထားသည်။

| ပုံစံ | namespace ထဲ ဝင်သည့် အမည် | ခေါ်ယူပုံ | အန္တရာယ် |
|---|---|---|---|
| `import math` | `math` | `math.sqrt(16)` | အမည် ရှည် |
| `from math import sqrt` | `sqrt` | `sqrt(16)` | အမည် ထပ်နိုင်သည် |
| `import statistics as stats` | `stats` | `stats.mean(x)` | ဖတ်ရှုသူ မရင်းနှီး |
| `from math import *` | အားလုံး | `sqrt(16)` | မည်သည့် အမည် ဝင်သည်ကို မသိ |

Standard library ၏ module ရှစ်ခုကို အသုံးပြုမှု အလိုက် စုစည်းထားသည်။

| Module | အဓိက အသုံးပြုမှု | ဥပမာ function | ပြန်ပေးသည့် အမျိုးအစား |
|---|---|---|---|
| `math` | ဂဏန်းတွက်ချက်မှု | `sqrt`၊ `ceil`၊ `gcd`၊ `isclose` | float သို့မဟုတ် int |
| `random` | ကျပန်း တန်ဖိုး | `randint`၊ `choice`၊ `seed` | int၊ float၊ တန်ဖိုး |
| `datetime` | ရက်စွဲနှင့် အချိန် | `date`၊ `timedelta`၊ `strftime` | object သို့မဟုတ် string |
| `json` | JSON serialization | `dumps`၊ `loads`၊ `dump`၊ `load` | string သို့မဟုတ် object |
| `collections` | အထူး container | `Counter`၊ `defaultdict`၊ `deque` | container object |
| `itertools` | iterator ကိရိယာ | `islice`၊ `accumulate`၊ `chain` | iterator |
| `os` / `sys` | ဖိုင် စနစ်နှင့် interpreter | `getcwd`၊ `path`၊ `argv` | string၊ tuple၊ bool |
| `re` | regular expression | `search`၊ `findall`၊ `sub` | match object၊ list၊ string |

Module၊ package နှင့် namespace package သုံးမျိုးကို ဖွဲ့စည်းမှု အားဖြင့်
နှိုင်းယှဉ်ထားသည်။

| အမျိုးအစား | ဖွဲ့စည်းမှု | `__init__.py` | `__spec__.origin` | ဘယ်အခါ |
|---|---|---|---|---|
| Module | `.py` ဖိုင် တစ်ခု | မလို | ဖိုင် လမ်းကြောင်း | code အနည်းငယ် |
| Package | directory + `__init__.py` | လို | `__init__.py` လမ်းကြောင်း | code များသည် |
| Namespace package | `__init__.py` မပါသည့် directory | မလို | `None` | နေရာ များစွာတွင် ဖြန့်ထားရန် |

## 7. မည်သည့် အဆင့်ကို ဘယ်အချိန် သုံးရမည်

- ဖိုင် တစ်ခုတည်းတွင် လိုင်း ၅၀၀ အောက် ရှိလျှင် module တစ်ခုတည်းဖြင့်
  လုံလောက်သည်။ ခွဲခြင်းက အကျိုး မပေးပါ။
- Function သုံးခုမှ ငါးခုကို နေရာ အနှံ့ ခေါ်သည့် အခါ module တစ်ခု ခွဲပြီး
  `import` ဖြင့် ခေါ်သည်။ ထို အဆင့်တွင် `__name__` guard ကို ထည့်သည်။
- ဆက်စပ်သည့် module သုံးခုမှ ငါးခု ရှိလာလျှင် package အဖြစ် စုစည်းပြီး
  `__init__.py` တွင် အပြင်သို့ ထုတ်လိုသည့် အမည်များကို သတ်မှတ်သည်။
- Library တစ်ခုကို အခြား project မှ ခေါ်ယူလျှင် `pyproject.toml` ဖြင့်
  package အဖြစ် ထုပ်ပိုးသည်။ ထို အဆင့်တွင် version နှင့် dependency ကို
  စနစ်တကျ စီမံရသည်။
- စတင်ချိန် နှေးနေလျှင် ပထမ `timeit` ဖြင့် တိုင်းတာသည်။ ထို့နောက်မှ
  အနှေးဆုံး import ကို lazy သို့ ပြောင်းသည်။ မတိုင်းတာဘဲ မပြောင်းသင့်ပါ။

## 8. အမှားများ နှင့် သတိပြုရန်

- **`ModuleNotFoundError`** — အမည် မှားခြင်း၊ ဖိုင် သည် လက်ရှိ directory မဟုတ်သည့်
  နေရာတွင် ရှိခြင်း သို့မဟုတ် package မထည့်သွင်းရသေးခြင်း ကြောင့် ဖြစ်သည်။
  `sys.path` ကို စစ်ဆေးခြင်းဖြင့် စတင် ရှာဖွေနိုင်သည်။
- **ဖိုင် အမည် ထပ်နေခြင်း** — ကိုယ်ပိုင် ဖိုင်ကို `random.py` သို့မဟုတ် `json.py`
  ဟု အမည်ပေးလျှင် standard library module ကို ဖုံးလွှမ်းသွားသည်။ ထို ဖိုင်ရှိသည့်
  directory မှ run သည့် အခါ import သည် ကိုယ်ပိုင် ဖိုင် ကို ဦးစွာ တွေ့သည်။
- **Circular import** — `a.py` က `b` ကို import လုပ်ပြီး `b.py` က `a` ကို
  import လုပ်လျှင် တစ်ခုခု မပြီးမီ အခြားတစ်ခု စတင် သွားနိုင်သည်။ Function ထဲတွင်
  import လုပ်ခြင်း သို့မဟုတ် မျှဝေသည့် code ကို တတိယ ဖိုင်တွင် ခွဲထုတ်ခြင်းဖြင့်
  ဖြေရှင်းနိုင်သည်။
- **`from module import *`** — production code တွင် မသုံးသင့်ပါ။ အမည် ထပ်နေမှုကို
  ရှာရန် ခက်ခဲသည်။
- **Module ပြင်ပြီး မပြောင်းလဲခြင်း** — run နေဆဲ interpreter သည် `sys.modules`
  cache ကို သုံးသည့် အတွက် ဖိုင် ပြင်ထားသည့် အတိုင်း မမြင်နိုင်ပါ။
  Interpreter ကို ပြန်လည် စတင်ရသည်။
- **Package ထဲမှ ဖိုင် ကို တိုက်ရိုက် run ခြင်း** — relative import ပါလျှင်
  `ImportError` တက်သည်။ `python -m package.module` ဖြင့် run ရသည်။
- **naive နှင့် aware datetime ရောခြင်း** — `TypeError` တက်သည်။ ထို error မတက်ဘဲ
  တိတ်ဆိတ်စွာ မှားနိုင်သည့် အခြေအနေက ပိုအန္တရာယ် ကြီးသည်။

## 9. ကိုယ်တိုင် စစ်ဆေးရန် မေးခွန်း

1. (Beginner) `import math` နှင့် `from math import sqrt` ၏ ကွာခြားချက်ကား အဘယ်နည်း။
   *အဖြေ — ပထမပုံစံတွင် `math` ဟူသည့် အမည်သာ ဝင်ပြီး `math.sqrt` ဟု ခေါ်ရသည်။
   ဒုတိယပုံစံတွင် `sqrt` ဟူသည့် function ကို တိုက်ရိုက် ခေါ်နိုင်သည်။*
2. (Beginner) `import` ကို နှစ်ကြိမ် ရေးလျှင် module ၏ code သည် နှစ်ကြိမ် run သလား။
   *အဖြေ — နှစ်ကြိမ် မလုပ်ပါ။ ပထမ အကြိမ်တွင် `sys.modules` ထဲ သိမ်းပြီး ဒုတိယ အကြိမ်တွင်
   ထို object ကို ပြန်ယူသည်။*
3. (Core) `if __name__ == "__main__":` ကို ဘာကြောင့် ထည့်သနည်း။
   *အဖြေ — ဖိုင် ကို import လုပ်သည့် အခါ demo သို့မဟုတ် test code များ
   အလိုအလျောက် run ခြင်းမှ ကာကွယ်ရန် ဖြစ်သည်။*
4. (Core) Package တစ်ခုတွင် `__init__.py` ၏ တာဝန်ကား အဘယ်နည်း။
   *အဖြေ — package ကို import လုပ်သည့် အခါ run ပြီး package ၏ အမည်နေရာကို
   သတ်မှတ်သည်။ ထို ဖိုင်ထဲတွင် submodule များကို ပြန်လည် export လုပ်နိုင်သည်။*
5. (Core) `random.seed(7)` ကို ဘာကြောင့် သုံးသနည်း။
   *အဖြေ — ကျပန်း ရလဒ်ကို ပုံသေ ဖြစ်စေရန် ဖြစ်သည်။ စမ်းသပ်မှုတွင် run တိုင်း
   တူညီသည့် ရလဒ် ရရှိရန် လိုအပ်သည်။*
6. (Core) Virtual environment မသုံးလျှင် မည်သည့် ပြဿနာ ဖြစ်နိုင်သနည်း။
   *အဖြေ — project နှစ်ခုက တူညီသည့် package ၏ မတူညီသည့် version လိုအပ်လျှင်
   တစ်ခုကို ချိုးဖျက်နိုင်သည်။*
7. (Advanced) `sys.path[0]` သည် `python script.py` နှင့် `python -m module` တွင်
   မည်သို့ ကွာခြားသနည်း။
   *အဖြေ — ပထမပုံစံတွင် script ၏ directory ဖြစ်ပြီး ဒုတိယ ပုံစံတွင် အလွတ်
   string `""` ဖြစ်သည်။ ထို string သည် လက်ရှိ အလုပ်လုပ်နေသည့် directory ကို
   ကိုယ်စားပြုသည်။*
8. (Advanced) Circular import တွင် "partially initialized" ဟု ဘာကြောင့် ပြသနည်း။
   *အဖြေ — Python သည် module object ကို `sys.modules` ထဲ အရင် ထည့်ပြီး
   ထို့နောက် code ကို execute လုပ်သည်။ ထို အလယ်အလတ် အခြေအနေတွင် ဖိုင် ၏
   အောက်ပိုင်း လိုင်းများ မရောက်သေးသဖြင့် အမည် အချို့ မရှိသေးပါ။*
9. (Expert) Cache ထဲ ရှိသည့် import နှင့် cold import ၏ ကုန်ကျစရိတ်ကို
   မည်သို့ တိုင်းတာနိုင်သနည်း။
   *အဖြေ — `timeit` ဖြင့် တိုင်းတာသည်။ Cache အတွက် `import json` ကို ထပ်ခါ
   run သည်။ Cold အတွက် loop တစ်ခုစီတွင် `sys.modules.pop(name, None)` ကို
   အရင် ခေါ်သည်။*
10. (Expert) `sys.modules` ထဲမှ module ကို ဖျက်လိုက်လျှင် ဘာဖြစ်သနည်း။
    *အဖြေ — ထို အမည်ဖြင့် နောက် import တစ်ခု လုပ်သည့် အခါ ဖိုင် ကို ပြန်
    ရှာပြီး code ကို ပြန် execute လုပ်သည်။ ဖိုင် မရှိတော့လျှင်
    `ModuleNotFoundError` တက်သည်။*

## 10. အနှစ်ချုပ်

- `import` သည် module object တစ်ခုကို ဖန်တီးပြီး အမည် တစ်ခုအဖြစ် ချိတ်သည်။
  ထို object သည် program တစ်ခုလုံးအတွက် တစ်ခုတည်း ဖြစ်သည်။
- ရှာဖွေမှု အစီအစဉ်မှာ `sys.modules` → `sys.path[0]` → `PYTHONPATH` →
  standard library → `site-packages` ဖြစ်သည်။ Cache က အမြဲ ဦးစားပေးသည်။
- namespace ထဲ ဝင်သည့် အမည်ကို ရွေးချယ်မှုက import ပုံစံ လေးမျိုး၏
  အဓိက ကွာခြားချက် ဖြစ်သည်။ `from x import *` ကို production တွင် မသုံးသင့်ပါ။
- `__name__` guard က ဖိုင် တစ်ခုကို library အဖြစ်ရော script အဖြစ်ပါ
  နှစ်မျိုး သုံးနိုင်စေသည်။
- Package သည် `__init__.py` ပါသည့် directory ဖြစ်ပြီး relative import ဖြင့်
  အတွင်းပိုင်း ချိတ်ဆက်သည်။ `__all__` က `import *` ၏ အမည် စာရင်းကို သတ်မှတ်သည်။
- standard library သည် ထည့်သွင်းရန် မလိုဘဲ အသုံးပြုနိုင်သည့် module များ
  ဖြစ်သည်။ `math`၊ `random`၊ `datetime`၊ `os`၊ `sys`၊ `json`၊ `collections`၊
  `itertools` တို့သည် နေ့စဉ် အလုပ်တွင် အသုံးအများဆုံး ဖြစ်သည်။
- `pip` ဖြင့် ထည့်သည့် package များကို project အလိုက် ခွဲထားရန် virtual
  environment ကို အသုံးပြုသည်။ `requirements.txt` တွင် version ကို အတိအကျ
  ရေးထားခြင်းက ပြန်လည် တည်ဆောက်နိုင်မှုကို အာမခံသည်။
- CPython တွင် finder သုံးခု၊ `.pyc` cache၊ bytecode နှင့် import lock ရှိသည်။
  ထို အလွှာများကို သိထားလျှင် စတင်ချိန် နှေးခြင်း၊ ဖိုင် ပြင်ပြီး မပြောင်းခြင်း
  စသည့် ပြဿနာများကို ခန့်မှန်းမှုဖြင့် မရှာဘဲ တိုက်ရိုက် ရှင်းနိုင်သည်။
