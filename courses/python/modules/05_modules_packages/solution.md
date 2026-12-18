# Module 05 — အဖြေများ

ဤ ဖိုင်တွင် လေ့ကျင့်ခန်း တစ်ခုစီ၏ အဖြေ၊ ရှင်းလင်းချက်နှင့် မျှော်လင့်ရလဒ်ကို
ဖော်ပြထားသည်။ Code များကို Python 3.12 တွင် ကိုယ်တိုင် run ပြီး ရလဒ်များကို
စစ်ဆေးထားသည်။

## Exercise 1 — math module ဖြင့် စက်ဝိုင်း တွက်ချက်ခြင်း

```python
import math


def circle_area(radius):
    return round(math.pi * radius ** 2, 2)


def circle_circumference(radius):
    return round(2 * math.pi * radius, 2)


radius = 3
print(circle_area(radius))
print(circle_circumference(radius))
print(math.sqrt(16))

assert circle_area(3) == 28.27
assert circle_circumference(3) == 18.85
assert math.sqrt(16) == 4.0
```

မျှော်လင့်ရလဒ် —

```text
28.27
18.85
4.0
```

ရှင်းလင်းချက် — `import math` သည် module object တစ်ခုကို `math` ဟူသည့် အမည်ဖြင့်
bind လုပ်သည်။ ထို့ကြောင့် `math.pi` နှင့် `math.sqrt` ကို အသုံးပြုရသည်။
`round(..., 2)` က ဒသမ နှစ်နေရာ အထိ ဖြတ်တောက်သည်။ `radius ** 2` သည်
`radius * radius` နှင့် တူညီသည်။ ရလဒ် သုံးခုလုံးကို assert ဖြင့် စစ်ဆေးထားသည့်
အတွက် တန်ဖိုး တစ်ခု လွဲသွားလျှင် `AssertionError` ဖြစ်ပေါ်မည်။

## Exercise 2 — from-import နှင့် alias

```python
from math import hypot
import statistics as stats

values = [12, 15, 11, 20, 17]
print(stats.mean(values))
print(stats.median(values))
print(hypot(6, 8))
print(stats.__name__)

assert stats.mean(values) == 15
assert stats.median(values) == 15
assert hypot(6, 8) == 10.0
assert stats.__name__ == "statistics"
```

မျှော်လင့်ရလဒ် —

```text
15
15
10.0
statistics
```

ရှင်းလင်းချက် — `statistics` ကို `stats` အမည်ဖြင့် ခေါ်ထားသည့် အတွက်
`stats.mean` ဟု ရေးရသည်။ `from math import hypot` သည် `hypot` function ကိုသာ
လက်ရှိ namespace ထဲ ထည့်သည်။ `stats.__name__` က alias မဟုတ်ဘဲ မူရင်း အမည်
`statistics` ကို ပြသည်ကို တွေ့ရသည်။ ပျမ်းမျှတန်ဖိုးနှင့် အလယ်တန်ဖိုး နှစ်ခုလုံး
`15` ဖြစ်သည်မှာ list သည် ညီညာစွာ ဖြန့်ထားသည့် အတွက် ဖြစ်သည်။

## Exercise 3 — ကိုယ်ပိုင် module ဖန်တီးခြင်း

`temperature.py` —

```python
def celsius_to_fahrenheit(value):
    return round(value * 9 / 5 + 32, 1)


def fahrenheit_to_celsius(value):
    return round((value - 32) * 5 / 9, 1)


if __name__ == "__main__":
    print(celsius_to_fahrenheit(100))
```

Driver —

```python
import sys
import tempfile
from pathlib import Path

SOURCE = '''\
def celsius_to_fahrenheit(value):
    return round(value * 9 / 5 + 32, 1)


def fahrenheit_to_celsius(value):
    return round((value - 32) * 5 / 9, 1)


if __name__ == "__main__":
    print(celsius_to_fahrenheit(100))
'''

with tempfile.TemporaryDirectory() as tmp:
    Path(tmp, "temperature.py").write_text(SOURCE, encoding="utf-8")
    sys.path.insert(0, tmp)
    import temperature

    print(temperature.celsius_to_fahrenheit(100))
    print(temperature.fahrenheit_to_celsius(212))
    print(temperature.__name__)
    sys.path.remove(tmp)

assert temperature.celsius_to_fahrenheit(100) == 212.0
assert temperature.fahrenheit_to_celsius(212) == 100.0
```

မျှော်လင့်ရလဒ် —

```text
212.0
100.0
temperature
```

ရှင်းလင်းချက် — import လုပ်သည့် အခါ `temperature.__name__` သည် `"temperature"`
ဖြစ်သည့် အတွက် guard အောက်ရှိ print မ ပေါ်ပါ။ ဖိုင်ကို `python temperature.py`
ဖြင့် တိုက်ရိုက် run လျှင် `__name__` သည် `"__main__"` ဖြစ်ပြီး `212.0` ထွက်သည်။
ဤ နှစ်မျိုး အသုံးပြုမှုကို တစ် ဖိုင်တည်းတွင် ပံ့ပိုးရန် guard ကို အသုံးပြုသည်။

## Exercise 4 — Package တည်ဆောက်ခြင်း

`units/length.py` —

```python
def km_to_miles(km):
    return round(km * 0.621371, 2)


def miles_to_km(miles):
    return round(miles / 0.621371, 2)
```

`units/weight.py` —

```python
def kg_to_pound(kg):
    return round(kg * 2.20462, 2)
```

`units/__init__.py` —

```python
from .length import km_to_miles, miles_to_km
from .weight import kg_to_pound

__all__ = ["km_to_miles", "miles_to_km", "kg_to_pound"]
```

Driver —

```python
import sys
import tempfile
from pathlib import Path

with tempfile.TemporaryDirectory() as tmp:
    package = Path(tmp, "units")
    package.mkdir()
    package.joinpath("__init__.py").write_text(
        "from .length import km_to_miles, miles_to_km\n"
        "from .weight import kg_to_pound\n\n"
        '__all__ = ["km_to_miles", "miles_to_km", "kg_to_pound"]\n',
        encoding="utf-8",
    )
    package.joinpath("length.py").write_text(
        "def km_to_miles(km):\n"
        "    return round(km * 0.621371, 2)\n\n"
        "def miles_to_km(miles):\n"
        "    return round(miles / 0.621371, 2)\n",
        encoding="utf-8",
    )
    package.joinpath("weight.py").write_text(
        "def kg_to_pound(kg):\n    return round(kg * 2.20462, 2)\n",
        encoding="utf-8",
    )

    sys.path.insert(0, tmp)
    import units
    from units.length import km_to_miles

    print(units.km_to_miles(40))
    print(units.miles_to_km(10))
    print(units.kg_to_pound(10))
    print(units.__all__)
    print(km_to_miles(40))
    sys.path.remove(tmp)

assert units.km_to_miles(40) == 24.85
assert units.__all__ == ["km_to_miles", "miles_to_km", "kg_to_pound"]
```

မျှော်လင့်ရလဒ် —

```text
24.85
16.09
22.05
['km_to_miles', 'miles_to_km', 'kg_to_pound']
24.85
```

ရှင်းလင်းချက် — `__init__.py` ထဲရှိ `from .length import ...` သည် relative import
ဖြစ်ပြီး လက်ရှိ package ထဲရှိ `length` module ကို ရည်ညွှန်းသည်။ ထို သို့
export လုပ်ထားသည့် အတွက် `units.km_to_miles` ဟု တိုက်ရိုက် ခေါ်နိုင်သည်။
`__all__` သည် `from units import *` အတွက် ထွက်မည့် အမည် စာရင်းကို သတ်မှတ်သည်။
`from units.length import km_to_miles` ကဲ့သို့ submodule မှ တိုက်ရိုက် ခေါ်ယူခြင်း
သည်လည်း အလုပ်လုပ်သည်။

## Exercise 5 — `__main__` guard ကို စမ်းသပ်ခြင်း

`report.py` —

```python
def summarize(rows):
    return sum(len(row) for row in rows)


if __name__ == "__main__":
    print(summarize(["ab", "cde"]))
```

Driver —

```python
import importlib.util
import subprocess
import sys
import tempfile
from pathlib import Path

SOURCE = '''\
def summarize(rows):
    return sum(len(row) for row in rows)


if __name__ == "__main__":
    print(summarize(["ab", "cde"]))
'''

with tempfile.TemporaryDirectory() as tmp:
    script = Path(tmp, "report.py")
    script.write_text(SOURCE, encoding="utf-8")

    spec = importlib.util.spec_from_file_location("report", script)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)

    result = subprocess.run(
        [sys.executable, script.name],
        cwd=tmp,
        capture_output=True,
        text=True,
        check=True,
    )

    print(f"import ရလဒ်: {module.summarize(['ab', 'cde'])}")
    print(f"script ရလဒ်: {result.stdout.strip()}")

assert module.summarize(["ab", "cde"]) == 5
assert result.stdout == "5\n"
```

မျှော်လင့်ရလဒ် —

```text
import ရလဒ်: 5
script ရလဒ်: 5
```

ရှင်းလင်းချက် — `importlib.util.spec_from_file_location` သည် ဖိုင် တစ်ခုကို
အမည် သတ်မှတ်ပြီး module အဖြစ် load လုပ်သည်။ ထို အခါ `__name__` သည် `report`
ဖြစ်သည့် အတွက် guard မ run ပါ။ `subprocess.run` က ဖိုင်ကို script အဖြစ်
run သည့် အခါ `__name__` သည် `"__main__"` ဖြစ်ပြီး print ပေါ်လာသည်။
နည်းလမ်း နှစ်မျိုး၏ ရလဒ်ကို နှိုင်းယှဉ်ခြင်းဖြင့် guard ၏ အလုပ်လုပ်ပုံကို
တိုက်ရိုက် မြင်နိုင်သည်။

## Exercise 6 — Standard library ဖြင့် ဒေတာ အနှစ်ချုပ်

```python
import json
import random
from collections import Counter
from datetime import date, timedelta
from itertools import islice

random.seed(11)
rolls = [random.randint(1, 6) for _ in range(5)]
print(rolls)

top = Counter("programming").most_common(3)
print(top)

deadline = date(2026, 1, 31) + timedelta(days=45)
print(deadline)

head = list(islice(range(100), 5))
print(head)

encoded = json.dumps({"course": "Python Bootcamp", "module": 5}, sort_keys=True)
print(encoded)
print(json.loads(encoded))

assert rolls == [4, 5, 4, 4, 5]
assert top == [("r", 2), ("g", 2), ("m", 2)]
assert deadline == date(2026, 3, 17)
assert head == [0, 1, 2, 3, 4]
assert json.loads(encoded) == {"course": "Python Bootcamp", "module": 5}
```

မျှော်လင့်ရလဒ် —

```text
[4, 5, 4, 4, 5]
[('r', 2), ('g', 2), ('m', 2)]
2026-03-17
[0, 1, 2, 3, 4]
{"course": "Python Bootcamp", "module": 5}
{'course': 'Python Bootcamp', 'module': 5}
```

ရှင်းလင်းချက် — `random.seed(11)` က ကျပန်း လုပ်ငန်းစဉ်ကို ပုံသေ ဖြစ်စေသည့်
အတွက် run တိုင်း `[4, 5, 4, 4, 5]` ထွက်သည်။ `Counter` သည် စာလုံး တစ်လုံးစီ၏
အရေအတွက်ကို ရေတွက်ပြီး `most_common(3)` က အများဆုံး သုံးခုကို ပြသည်။
`timedelta(days=45)` က ရက်စွဲအပေါ် ရက် ၄၅ ရက် ပေါင်းထည့်သည်။
`islice(range(100), 5)` က iterator ထဲမှ ပထမ ငါးခုကိုသာ ယူသည်။
`json.dumps` သည် dict ကို JSON string အဖြစ် ပြောင်းပြီး `json.loads` က
ထို string ကို dict အဖြစ် ပြန်ပြောင်းသည်။ `sort_keys=True` က key များကို
အက္ခရာ အစဉ်လိုက် စီပေးသည့် အတွက် output သည် run တိုင်း တူညီသည်။
