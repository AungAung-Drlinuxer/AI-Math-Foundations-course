# Module 14 — အဖြေများ

ဤဖိုင်ရှိ code များသည် `lab.py` ၏ logic နှင့် တူညီသည်။ Streamlit install
မလိုအပ်ပါ။ အပိုင်းတစ်ခုစီကို ယခင် အပိုင်း၏ code ပေါ်တွင် ဆက်တည်ဆောက်ထားသည်။

## Exercise 1 — Widget ၏ default တန်ဖိုးများ

```python
OPTIONS = ["Python", "Java", "C++", "JavaScript"]

def text_input(label, state, key):
    return state.get(key, "")

def clamp_slider(value, low, high, step=1):
    if step <= 0:
        raise ValueError("step must be positive")
    bounded = min(max(value, low), high)
    snapped = low + round((bounded - low) / step) * step
    result = min(max(snapped, low), high)
    if isinstance(result, float) and result.is_integer() and isinstance(low, int) and isinstance(high, int):
        return int(result)
    return result

def selectbox(label, options, state, key):
    if not options:
        raise ValueError("selectbox needs at least one option")
    choice = state.get(key)
    if choice in options:
        return choice, True
    return options[0], False
```

ရှင်းလင်းချက် —

- `state.get(key, "")` — key မရှိလျှင် ဒုတိယ argument ဖြစ်သည့် `""` ကို
  ပြန်ပေးသည်။ Streamlit ၏ `st.text_input` သည် မရိုက်ရသေးလျှင် `""` ပြန်သည်။
- `min(max(value, low), high)` — တန်ဖိုးကို အောက်ဘက်မှ ဖိပြီး အပေါ်ဘက်မှ
  ဖိသည်။ ဤအစီအစဉ်ကြောင့် နှစ်ဖက်လုံး ကာကွယ်မှု ရရှိသည်။
- `round((bounded - low) / step) * step` — အနီးဆုံး ဆတိုးကိန်းသို့ ချိန်သည်။
- `isinstance(result, float) and result.is_integer()` — slider သည် ကိန်းပြည့်
  အပိုင်းအခြား ဖြစ်လျှင် ကိန်းပြည့် ပြန်ပေးရန် လိုအပ်သည်။
- `selectbox` သည် `(တန်ဖိုး, မှန်ကန်မှု)` tuple ပြန်ပေးသည်။ ဒုတိယ အရာက
  widget သို့ ပေးလိုက်သည့် တန်ဖိုးကို လက်ခံနိုင်ခြင်း ရှိ/မရှိ ပြသည်။

မျှော်လင့်ရလဒ် —

```text
text_input("name", {}, "name")                 → ''
text_input("name", {"name": "Aung"}, "name")    → 'Aung'
clamp_slider(25, 0, 100)                        → 25
selectbox("language", OPTIONS, {"language": "Python"}, "language") → ('Python', True)
```

## Exercise 2 — Slider ၏ အပိုင်းအခြားနှင့် step

```python
assert clamp_slider(150, 0, 100, 5) == 100
assert clamp_slider(-10, 0, 100, 5) == 0
assert clamp_slider(23, 0, 100, 5) == 25
assert clamp_slider(22, 0, 100, 5) == 20
assert clamp_slider(1.5, 0.0, 10.0, 0.5) == 1.5
```

တွက်ချက်ပုံကို လိုက်ကြည့်ပါ —

- 23 တွင် `(23 - 0) / 5 = 4.6` ဖြစ်သည်။ `round(4.6)` သည် 5 ဖြစ်သဖြင့်
  `0 + 5 * 5 = 25` ရရှိသည်။
- 22 တွင် `22 / 5 = 4.4` ဖြစ်သည်။ `round(4.4)` သည် 4 ဖြစ်သဖြင့်
  `0 + 4 * 5 = 20` ရရှိသည်။
- 150 တွင် ပထမ အဆင့်က 100 သို့ ဖိပြီးဖြစ်သဖြင့် ရလဒ်သည် 100 ဖြစ်သည်။

မျှော်လင့်ရလဒ် —

```text
clamp_slider(150, 0, 100, 5)      → 100
clamp_slider(-10, 0, 100, 5)      → 0
clamp_slider(23, 0, 100, 5)       → 25
clamp_slider(22, 0, 100, 5)       → 20
clamp_slider(1.5, 0.0, 10.0, 0.5) → 1.5
clamp_slider(5, 0, 10, 0)         → ValueError
```

## Exercise 3 — Selectbox ၏ ရွေးချယ်မှု စစ်ဆေးခြင်း

```python
choice, valid = selectbox("language", OPTIONS, {"language": "Rust"}, "language")
assert choice == "Python" and valid is False

choice, valid = selectbox("language", OPTIONS, {}, "language")
assert choice == "Python" and valid is False

choice, valid = selectbox("language", OPTIONS, {"language": "C++"}, "language")
assert choice == "C++" and valid is True
```

`state` ထဲတွင် စာရင်း ပြင်ပ တန်ဖိုး ရှိနေနိုင်သည့် အကြောင်းမှာ စာရင်း
ကို code ပြောင်းလိုက်သည့် အခါ သိမ်းထားသည့် တန်ဖိုးသည် ခေတ်မမီတော့ခြင်း
ဖြစ်သည်။ Streamlit သည် ထို အခြေအနေတွင် သတိပေးချက် ပြပြီး ပထမ option ကို
သုံးသည်။ ဤ function က ထို အပြုအမူကို ပြန်လည် ဖော်ပြသည်။

မျှော်လင့်ရလဒ် —

```text
selectbox(..., {"language": "Rust"}, ...) → ('Python', False)
selectbox(..., {}, ...)                   → ('Python', False)
selectbox(..., {"language": "C++"}, ...)  → ('C++', True)
selectbox(..., [], ...)                   → ValueError
```

## Exercise 4 — Script ပြန်လည် run ခြင်းနှင့် state

```python
class Script:
    def __init__(self):
        self.runs = 0
        self.state = {}

    def run(self, changes=None):
        self.runs += 1
        for key, value in (changes or {}).items():
            self.state[key] = value

        rendered = []
        rendered.append(f"Your age is {clamp_slider(self.state.get('age', 25), 0, 100)}.")
        chosen, _ = selectbox("language", OPTIONS, self.state, "language")
        rendered.append(f"You selected {chosen}.")
        name = text_input("name", self.state, "name")
        if name:
            rendered.append(f"Hello, {name}")
        return rendered
```

- `self.runs += 1` — script ကို တစ်ကြိမ် run တိုင်း အရေအတွက် တိုးသည်။
  ဤအချက်က Streamlit ၏ "အပေါ်မှ အောက်သို့ ပြန် run" ပုံစံကို ပြသည်။
- `for key, value in (changes or {}).items()` — widget အပြောင်းအလဲများကို
  state ထဲ ရေးသည်။ မပါသည့် key သည် ယခင် တန်ဖိုး အတိုင်း ကျန်သည်။
- `self.state.get('age', 25)` — state တွင် မရှိသေးလျှင် default 25 ဖြစ်သည်။
- body သည် run တိုင်း အစမှ ပြန် ဆောင်ရွက်သဖြင့် `rendered` သည်
  ယခင် run ၏ output မပါဘဲ အသစ် ဖန်တီးသည်။

မျှော်လင့်ရလဒ် —

```text
run()                                  → ['Your age is 25.', 'You selected Python.']
run({"age": 120, "language": "Java"})  → ['Your age is 100.', 'You selected Java.']
run({"name": "Aung"})                  → ['Your age is 100.', 'You selected Java.', 'Hello, Aung']
runs                                   → 3
state                                  → {'age': 120, 'language': 'Java', 'name': 'Aung'}
```

## Exercise 5 — Cache ဖြင့် ထပ်တူ တွက်ချက်မှု ရှောင်ခြင်း

```python
class CachedLoader:
    def __init__(self):
        self.calls = 0

    def load(self, rows):
        if not hasattr(self, "_store"):
            self._store = {}
        key = len(rows)
        if key not in self._store:
            self.calls += 1
            self._store[key] = {
                "rows": rows,
                "mean_age": column_mean(rows, "Age"),
            }
        return self._store[key]
```

- `key = len(rows)` — ဤနေရာတွင် cache key ကို row အရေအတွက်ဖြင့်
  ကိုယ်စားပြုသည်။ ဤသည်မှာ ရိုးရှင်းသည့် သရုပ်ပြ ဖြစ်သည်။ အမှန်တကယ်
  `@st.cache_data` သည် argument အားလုံးကို hash လုပ်ပြီး key ဖန်တီးသည်။
  ထို့ကြောင့် ဒေတာ တူညီသော်လည်း row အရေအတွက် တူညီသည့် မတူသည့် ဒေတာ
  နှစ်ခုကို ဤ ရိုးရှင်းသည့် key က မခွဲခြားနိုင်ပါ။
- `self.calls += 1` — cache မတွေ့မှသာ တိုးသည်။ ထို့ကြောင့် `calls` သည်
  တကယ် တွက်ချက်သည့် အကြိမ်အရေအတွက် ဖြစ်သည်။
- `return self._store[key]` — မိတ္တူ မဟုတ်ဘဲ သိမ်းထားသည့် object ကိုသာ
  ပြန်ပေးသဖြင့် `first is second` စစ်ဆေးမှု အောင်သည်။

မျှော်လင့်ရလဒ် —

```text
loader.load(rows)             → calls = 1, mean_age = 31.75
loader.load(rows)             → calls = 1, object တူညီသည်
loader.load(rows[:2])         → calls = 2, mean_age = 26.0
```

`(28 + 24 + 35 + 40) / 4 = 127 / 4 = 31.75` ဖြစ်သည်။
`rows[:2]` တွင် `(28 + 24) / 2 = 26.0` ဖြစ်သည်။

## Exercise 6 — File uploader မှ CSV နှင့် chart series

```python
import csv
import io

def load_rows(text):
    return list(csv.DictReader(io.StringIO(text)))

def column_mean(rows, column):
    values = [float(row[column]) for row in rows]
    if not values:
        return 0.0
    return sum(values) / len(values)
```

- `io.StringIO(text)` — စာသားကို ဖိုင် ကဲ့သို့ ပြုမူသည့် object အဖြစ်
  ပြောင်းသည်။ `csv.DictReader` သည် ဖိုင် object ကို မျှော်လင့်သဖြင့် လိုအပ်သည်။
  `st.file_uploader` သည် အမှန်တကယ် ဖိုင် object ပြန်ပေးသဖြင့် ထို နေရာတွင်
  တိုက်ရိုက် ပေးနိုင်သည်။
- `csv.DictReader` သည် ပထမ လိုင်းကို header အဖြစ် ယူသည်။ header ၏
  ပထမ အမည်သည် အလွတ် ဖြစ်သဖြင့် index column ၏ key သည် `""` ဖြစ်သည်။
- `float(row[column])` — CSV မှ ရသည့် တန်ဖိုးသည် စာသား ဖြစ်သဖြင့်
  တွက်ချက်ရန် ကိန်းသို့ ပြောင်းရသည်။
- `values` အလွတ် ဖြစ်လျှင် 0.0 ပြန်ပေးသဖြင့် သုညဖြင့် စားခြင်း မဖြစ်ပါ။

မျှော်လင့်ရလဒ် —

```text
len(load_rows(text))        → 4
rows[0]["Name"]             → 'John'
rows[3]["City"]             → 'Houston'
ages                        → [28, 24, 35, 40]
max(ages), min(ages)        → 40, 24
column_mean(rows, "Age")    → 31.75
မတူသည့် city အရေအတွက်       → 4
load_rows("")               → []
```

## ပေါင်းစပ် စမ်းသပ်ခြင်း

```text
python3 modules/14_streamlit/lab.py
# → [OK] EX_1 ... [OK] EX_6
# → [PASS] All 6/6 exercises passed successfully.
```

exercise တစ်ခုစီသည် object အသစ် (`Script()`၊ `CachedLoader()`) ဖြင့်
စမ်းသပ်သဖြင့် ယခင် exercise ၏ state က နောက်တစ်ခုကို မထိခိုက်ပါ။
