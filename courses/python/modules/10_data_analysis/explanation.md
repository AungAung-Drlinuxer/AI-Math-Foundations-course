# Module 10 — Data Analysis (NumPy, pandas, matplotlib, seaborn)

ဤ module သည် `10-Data Analysis With Python` notebook ခြောက်ခု — `10.1-numpy.ipynb`,
`10.2-pandas.ipynb`, `10.3-datamanipulation.ipynb`, `10.4-readdata.ipynb`,
`10.5-matplotlib.ipynb`, `10.6-seaborn.ipynb` — ကို အခြေခံပြီး ရေးသားထားသည်။
ရည်မှန်းချက်မှာ ကိန်းဂဏန်း data အများအပြားကို လျင်မြန်စွာ တွက်ချက်ခြင်း
(NumPy)၊ ဇယားပုံစံ data ကို ဖတ်/ပြင်/အုပ်စုဖွဲ့ခြင်း (pandas) နှင့် ရလဒ်ကို
ဂရပ်ဖြင့် ပြခြင်း (matplotlib, seaborn) တို့ ဖြစ်သည်။ ဤ module ပြီးဆုံးလျှင်
CSV ဖိုင်တစ်ခုကို ဖတ်၍ ကော်လံအလိုက် အနှစ်ချုပ် တွက်ချက်ပြီး ဂရပ်ဆွဲနိုင်သည့်
အဆင့်သို့ ရောက်ရှိမည် ဖြစ်သည်။

## 1. ဤ module ကို မည်သို့ ဖတ်ရမည်

ဤစာရွက်စာတမ်းကို အဆင့်လေးဆင့်ဖြင့် ဖွဲ့စည်းထားသည်။ အဆင့်တစ်ခုစီသည် ရှေ့အဆင့်၏
ဗဟုသုတကို တိုက်ရိုက် အခြေခံသည်။ ထို့ကြောင့် Beginner အခန်းကို ကျော်လျှင်
နောက်အခန်းများတွင် ဝေါဟာရ အဓိပ္ပာယ် မကိုက်ညီမှု ဖြစ်လာနိုင်သည်။ အဆင့်တစ်ခုစီတွင်
"ဤအဆင့်က ဘာ ဖြေသည်" ဆိုသည့် မေးခွန်းကို ရှေ့ဆုံးတွင် ဖော်ပြထားသည်။ ဖတ်ရှုသူသည်
ကိုယ့်အဆင့်ကို သိလျှင် ထို အခန်းမှ စ၍ ဖတ်နိုင်သည်။

| အဆင့် | အခန်း | ဖြေသည့် မေးခွန်း | ခန့်မှန်း အချိန် |
|---|---|---|---|
| 1 Beginner | `## 3` | ndarray, Series, DataFrame ဆိုသည်မှာ ဘာဖြစ်သနည်း။ list နှင့် ဘယ်လို ကွာသနည်း။ | မိနစ် ၂၀ |
| 2 Core | `## 4` | နေ့စဉ် သုံးသည့် API များ — ဖတ်၊ ရွေး၊ ပြင်၊ အုပ်စုဖွဲ့၊ ပေါင်း၊ ဆွဲ။ | နာရီ ၃ |
| 3 Advanced | `## 5` | view/copy, dtype ကူးပြောင်းမှု, NaN သဘောတရား, index alignment, ordering။ | နာရီ ၂ |
| 4 Expert | `## 6` | memory layout, timeit/tracemalloc တိုင်းတာမှု, block manager, production pipeline။ | နာရီ ၂ |

code block တစ်ခုစီကို ကိုယ်တိုင် run ကြည့်ရန် လိုအပ်သည်။ output ကို `# →`
comment အဖြစ် block အတွင်း တိုက်ရိုက် ထည့်ထားသည်။ ထို output များကို
Python 3.14, NumPy 2.5, pandas 3.1, matplotlib 3.11 ဖြင့် တိုင်းတာ ရရှိထားသည်။
pandas 2.x တွင် စာသား ကော်လံ၏ dtype ကို `object` ဟု ပြပြီး pandas 3.x တွင်
`str` ဟု ပြသည်။

NumPy, pandas, matplotlib, seaborn သည် stdlib တွင် မပါပါ။ ထို့ကြောင့် ဤ
module ၏ ဥပမာ block တိုင်းတွင် import ကို အောက်ပါပုံစံဖြင့် ကာရံထားသည်။
library မရှိလျှင် ဘာ ထည့်ရမည်ကို block ကိုယ်တိုင် ပြောသည်။

```python
try:
    import numpy as np
except ImportError:
    raise SystemExit("NumPy မရှိပါ — python3 -m pip install numpy")
print(np.__version__)
# → 2.5.5
```

ဤပုံစံသည် စာဖတ်သူ၏ စက်တွင် library မရှိလျှင် `ModuleNotFoundError` နှင့်
traceback အရှည်ကြီး မထုတ်ဘဲ တစ်လိုင်းတည်းဖြင့် ဘာ လုပ်ရမည်ကို ပြောသည်။
lab နှင့် exercise များကို လုပ်ရန် library မလိုအပ်ပါ။ ထို အပိုင်းများသည်
stdlib (`csv`, `statistics`, `collections`) ဖြင့်သာ တွက်သည်။ ဤစာရွက်စာတမ်းတွင်မူ
library ရှိသည့် စက်တွင် တိုက်ရိုက် run နိုင်သည့် ဥပမာများကို ဦးစားပေး ပြထားသည်။

## 2. ပြဿနာ — list ဖြင့် တွက်ချက်ခြင်း၏ ကန့်သတ်ချက်

Python list ဖြင့် ကိန်းတစ်သန်းကို နှစ်ဆတိုးလိုလျှင် loop ရေးရသည်။ loop
တစ်ကြိမ်စီသည် Python object တစ်ခုချင်းကို ကိုင်တွယ်သည့်အတွက် နှေးသည်။
ဤသည်မှာ ပထမ ကန့်သတ်ချက် — အမြန်နှုန်း ဖြစ်သည်။ ဒုတိယ ကန့်သတ်ချက်မှာ
list တွင် "ကော်လံ" ဟူသည့် အယူအဆ မရှိခြင်း ဖြစ်သည်။ ကော်လံအမည်ဖြင့်
ခွဲထုတ်ခြင်း၊ ကွက်လပ်တန်ဖိုး (`NaN`) ကို ခွဲခြားခြင်း၊ အုပ်စုဖွဲ့ ပျမ်းမျှ
တွက်ချက်ခြင်းတို့ကို ကိုယ်တိုင် ရေးရသည်။ တတိယ ကန့်သတ်ချက်မှာ တန်ဖိုး
တစ်ခုစီသည် သီးခြား object ဖြစ်နေခြင်း ဖြစ်သည်။ ကိန်းတစ်သန်းအတွက် object
တစ်သန်း ရှိသည်။ object တစ်ခုစီတွင် type pointer, refcount, တန်ဖိုး ပါသည်။
ထို့ကြောင့် memory သည် ကိန်း၏ အရွယ်အစားထက် များစွာ ပိုလာသည်။

NumPy သည် ကိန်းများကို သီးသန့် memory block တစ်ခုတည်းတွင် သိမ်းပြီး C
အဆင့်တွင် တွက်သည်။ pandas သည် ထို ndarray ကို အခြေခံပြီး ကော်လံအမည်
ပါသည့် ဇယားကို တည်ဆောက်သည်။ ဤကွာခြားချက်ကို အောက်ပါ code က ပြသည်။

```python
sales = [120, 90, 150, 60, 200]
total = 0
for value in sales:
    total = total + value
print(total, total / len(sales))
# → 620 124.0
```

ဤ code သည် မှန်သည်။ သို့သော် ကော်လံ အမည် မရှိ။ ကွက်လပ် တန်ဖိုး ရှိလျှင်
`total + value` သည် `TypeError` ဖြစ်မည်။ အုပ်စုဖွဲ့လိုလျှင် နောက်ထပ် dict
တစ်ခု လိုသည်။ ထို အလုပ်များကို NumPy နှင့် pandas က ပေးသည်။

```python
try:
    import numpy as np
except ImportError:
    raise SystemExit("NumPy မရှိပါ — python3 -m pip install numpy")
sales = np.array([120, 90, 150, 60, 200])
print(sales.sum(), round(float(sales.mean()), 2), sales.max())
# → 620 124.0 200
```

အမြန်နှုန်း ကွာခြားချက်ကို တိုင်းတာရန် `timeit` ကို ဤစက်တွင် run ကြည့်သည်။
ကိန်း တစ်သန်းကို နှစ်ဆတိုးသည့် အလုပ်ကို list comprehension ဖြင့် ပျမ်းမျှ
`23.30 ms` ကြာပြီး ndarray ဖြင့် `0.15 ms` ကြာသည် — အကြမ်းအားဖြင့်
အဆ `155` ကွာသည်။ ပေါင်းလဒ် တွက်လျှင်လည်း အလားတူ ကွာသည် (`sum(list)`
`5.24 ms`၊ `arr.sum()` `0.09 ms`)။ ဤကိန်းများသည် စက် အလိုက် ကွာမည်
ဖြစ်သော်လည်း အစီအစဉ် (order) သည် မပြောင်းပါ။ အကြောင်းမှာ
list သည် တန်ဖိုး တစ်ခုစီအတွက် Python bytecode ကို ပြန်လုပ်ရပြီး ndarray သည်
C loop တစ်ခုတည်းဖြင့် ပြီးသည်။

> **မှတ်ချက်။** ဤ lab ကို run သည့် စက်တွင် NumPy, pandas, matplotlib,
> seaborn မထည့်ထားပါ။ ထို့ကြောင့် `lab.py` သည် stdlib (`csv`, `statistics`,
> `collections`) ဖြင့်သာ တွက်ပြီး pandas ၏ ညီမျှသည့် ခေါ်ဆိုမှုကို ဘေးတွင်
> ဖော်ပြသည်။ ဤနည်းဖြင့် library မရှိသည့်တိုင် concept ကို လက်တွေ့ စမ်းနိုင်သည်။
> ဤစာရွက်စာတမ်း၏ ဥပမာများကို ကိုယ်တိုင် run ရန်
> `python3 -m pip install numpy pandas matplotlib seaborn` ကို အသုံးပြုနိုင်သည်။

## 3. အဆင့် ၁ — Beginner: ndarray ဆိုသည်မှာ ကိန်းတန်း တစ်တန်း

ဤအဆင့်က ဖြေသည့် မေးခွန်းမှာ "ဤ object သုံးခုက ဘာလဲ" ဖြစ်သည်။ ရှုပ်ထွေးသည့်
အချက် မလိုပါ။ ရိုးရှင်းသည့် ပုံတစ်ပုံကို ဦးစွာ မှတ်ထားရမည်။

- **ndarray** — အမျိုးအစား တူညီသည့် ကိန်းများကို ဆက်တိုက် သိမ်းထားသည့်
  သေတ္တာ တစ်ခု ဖြစ်သည်။ အတန်း/ကော်လံ ဖွဲ့စည်းမှု (shape) ပါသည်။
- **Series** — ကော်လံ တစ်ခု ဖြစ်သည်။ တန်ဖိုးတန်းတစ်ခုနှင့် အမည် (index)
  တစ်တန်း ပါသည်။
- **DataFrame** — ကော်လံ အများအပြား စုထားသည့် ဇယား တစ်ခု ဖြစ်သည်။
  ကော်လံ တစ်ခုစီသည် Series တစ်ခု ဖြစ်သည်။

list နှင့် ndarray ၏ ကွာခြားချက်ကို memory အဆင့်တွင် ကြည့်လျှင် ရှင်းသည်။
list သည် ညွှန်ပြချက် (pointer) များ၏ တန်းတစ်ခု ဖြစ်ပြီး တန်ဖိုး တစ်ခုစီသည်
memory နေရာ အသီးသီးတွင် ကျပန်း နေသည်။ ndarray သည် တန်ဖိုးများကို
တစ်ဆက်တည်း ထည့်ထားသည်။

```text
list: [p][p][p]   ndarray: [120|90|150]
       |  |  |              ^ one block
       v  v  v              8 bytes each
     120 90 150
```

**Figure 1 — list ၏ ညွှန်ပြချက် တန်းနှင့် ndarray ၏ တစ်ဆက်တည်း block**

ပုံရှင်းလင်းချက်။ ဘယ်ဘက်တွင် list တစ်ခု၏ memory ပုံစံ ရှိသည်။ ကွင်းစကွက်
တစ်ခုစီသည် pointer ဖြစ်သည်။ pointer တစ်ခုစီသည် မြှားဖြင့် ပြထားသည့် သီးခြား
object သို့ ညွှန်သည်။ ထို့ကြောင့် တန်ဖိုး သုံးခုအတွက် memory နေရာ လေးခု
(pointer တန်း တစ်ခုနှင့် object သုံးခု) လိုသည်။ ညာဘက်တွင် ndarray တစ်ခု၏
ပုံစံ ရှိသည်။ တန်ဖိုးများသည် တစ်ဆက်တည်း ရှိသည်။ ထို အတွက်ကြောင့်
`arr[1]` ကို ရှာရန် အတန်း၏ အစ နေရာနှင့် တန်ဖိုး အရွယ်အစားကို မြှောက်လိုက်ရုံ
ဖြစ်သည်။ list တွင် pointer ကို အရင် ဖတ်ပြီး ထို object သို့ လိုက်ရသည်။
ဤကွာခြားချက်သည်ပင် နောက်ပိုင်း တိုင်းတာမှုများတွင် အဆ ရာချီ ကွာရသည့်
အကြောင်း ဖြစ်သည်။

### လိုက်လံ ကြည့်ရှုခြင်း — ကိန်းလေးခု၏ ပျမ်းမျှ

အသေးဆုံး ပရိုဂရမ်တစ်ခုကို တစ်လှမ်းချင်း ကြည့်ရအောင်။ ရည်မှန်းချက်မှာ
`[120, 90, 150, 60]` ၏ ပျမ်းမျှကို ရှာခြင်း ဖြစ်သည်။

```python
sales = [120, 90, 150, 60]
print("1:", sales, len(sales))
total = 0
print("2:", total)
total = total + sales[0]
print("3:", total)
total = total + sales[1]
print("4:", total)
total = total + sales[2]
print("5:", total)
total = total + sales[3]
print("6:", total)
average = total / len(sales)
print("7:", average)
# → 1: [120, 90, 150, 60] 4
# → 2: 0
# → 3: 120
# → 4: 210
# → 5: 360
# → 6: 420
# → 7: 105.0
```

ဤ block ၏ အဆင့်တစ်ခုစီတွင် ပြောင်းလဲသည့် အခြေအနေကို အောက်ပါအတိုင်း
ဖတ်ရသည်။ အဆင့် 1 တွင် list ၏ အရေအတွက်မှာ လေးခု ဖြစ်သည်။ အဆင့် 2 တွင်
`total` သည် `0` ဖြစ်သည် — ဤသည်မှာ ပေါင်းလဒ် မစခင် သုည ထားခြင်း ဖြစ်သည်။
အဆင့် 3 မှ 6 အထိ တစ်ကြိမ်လျှင် တန်ဖိုး တစ်ခု ပေါင်းထည့်သည်။ ထို့ကြောင့်
`total` သည် `120`, `210`, `360`, `420` ဟု အစဉ်လိုက် ကြီးလာသည်။ အဆင့် 7 တွင်
ပေါင်းလဒ်ကို အရေအတွက်ဖြင့် စားသည်။ ရလဒ်မှာ `105.0` ဖြစ်သည်။ ဤတွင်
အရေးကြီးသည့် အချက်နှစ်ခု ရှိသည်။ ပထမ — `total / len(sales)` သည် float
ဖြစ်သည်။ ဒုတိယ — loop ကို ကိုယ်တိုင် ရေးရသည်။ ကိန်း တစ်သန်း ဖြစ်လျှင်
လိုင်း တစ်သန်း run မည်။

ထို အလုပ်တူကို ndarray ဖြင့် တစ်လိုင်းတည်း ရေးနိုင်သည်။

```python
try:
    import numpy as np
except ImportError:
    raise SystemExit("NumPy မရှိပါ — python3 -m pip install numpy")
sales = np.array([120, 90, 150, 60])
print(sales.mean())
print(sales.sum())
print(sales.mean() * len(sales) == sales.sum())
# → 105.0
# → 420
# → True
```

နောက်ဆုံးလိုင်းသည် `True` ထုတ်သည်။ ဆိုသည်မှာ ပျမ်းမျှနှင့် အရေအတွက်ကို
မြှောက်လျှင် ပေါင်းလဒ် ပြန်ရသည်ဟု ဆိုလိုသည်။ ဤသည်မှာ ကိုယ်တိုင် loop
ရေးစရာ မလိုတော့သည့် အခြေအနေ ဖြစ်သည်။ သို့သော် ဤတွင် စတင်လေ့လာသူ
များ မှားတတ်သည့် နေရာ သုံးခု ရှိသည်။

**မှားချက် ၁ — အတန်းအရှည် မတူသည့် list ကို array အဖြစ် ပြောင်းခြင်း။**
`[[1, 2], [3]]` ကို array ဖြစ်သည်ဟု ထင်သည်။ မဖြစ်ပါ။

```python
try:
    import numpy as np
except ImportError:
    raise SystemExit("NumPy မရှိပါ — python3 -m pip install numpy")
try:
    bad = np.array([[1, 2], [3]])
except ValueError as exc:
    print("ValueError:", exc)
# → ValueError: setting an array element with a sequence. The requested array has an inhomogeneous shape after 1 dimensions. The detected shape was (2,) + inhomogeneous part.
```

**မှားချက် ၂ — ကွင်းနှစ်ခု ဆက်ခေါ်ခြင်း။** `arr[0][1]` သည် အလုပ်လုပ်သော်လည်း
2-D array တွင် `arr[0, 1]` ကို သုံးသင့်သည်။ ပထမပုံစံသည် အတန်း တစ်ခုကို
ခေါ်ပြီး ထို တန်းပေါ်တွင် ထပ် ခေါ်ခြင်း ဖြစ်သည့်အတွက် slice ဖြစ်လာလျှင်
မလိုလားသည့် ရလဒ် ထုတ်နိုင်သည်။

**မှားချက် ၃ — slice သည် မူလ array ကို မထိဟု ထင်ခြင်း။** ndarray ၏ slice
သည် view ဖြစ်သည်။ slice ကို ပြင်လျှင် မူလ array ပါ ပြောင်းသည်။ ဤအချက်ကို
Advanced အခန်းတွင် အပြည့်အစုံ ရှင်းပြမည်။ ဤနေရာတွင် "slice သည် မူလကို
မထိဟု မယူဆရ" ဟု မှတ်ထားရုံ ဖြစ်သည်။

```python
try:
    import numpy as np
except ImportError:
    raise SystemExit("NumPy မရှိပါ — python3 -m pip install numpy")
arr = np.array([1, 2, 3, 4, 5])
window = arr[1:4]
window[0] = 99
print(arr)
# → [ 1 99  3  4  5]
```

ဤ block တွင် `window` ကို ပြင်လိုက်သည်နှင့် မူလ `arr` ၏ ဒုတိယ တန်ဖိုးလည်း
`99` ဖြစ်သွားသည်။ ဤသည်မှာ view ဖြစ်ခြင်း၏ တိုက်ရိုက် သက်သေ ဖြစ်သည်။

## 4. အဆင့် ၂ — Core: နေ့စဉ် သုံးသည့် API

ဤအဆင့်က ဖြေသည့် မေးခွန်းမှာ "အလုပ်တစ်ခုကို ဘယ် function ဖြင့် လုပ်သနည်း"
ဖြစ်သည်။ function တစ်ခုစီကို run နိုင်သည့် ဥပမာ၊ output နှင့် "ဘယ်အချိန်
သုံးရမည်" ဆိုသည့် စာကြောင်း တစ်ကြောင်း တွဲပေးထားသည်။

### 4.1 ndarray တည်ဆောက်ခြင်းနှင့် attribute လေးခု

`np.array` ဖြင့် တည်ဆောက်သည့် object ကို ndarray ဟု ခေါ်သည်။ ၎င်းတွင်
အဓိက attribute လေးခု ရှိသည်။

```python
try:
    import numpy as np
except ImportError:
    raise SystemExit("NumPy မရှိပါ — python3 -m pip install numpy")
arr = np.array([[1, 2, 3], [4, 5, 6]])
print(arr.shape)
print(arr.ndim)
print(arr.size)
print(arr.dtype)
print(arr.itemsize, arr.nbytes)
# → (2, 3)
# → 2
# → 6
# → int64
# → 8 48
```

`shape` သည် အတန်း × ကော်လံ အရေအတွက်၊ `ndim` သည် အတိုင်းအတာ အရေအတွက်၊
`size` သည် စုစုပေါင်း အရေအတွက်၊ `dtype` သည် တန်ဖိုး တစ်ခုစီ၏ အမျိုးအစား
ဖြစ်သည်။ `itemsize` သည် တန်ဖိုး တစ်ခု၏ byte အရေအတွက် ဖြစ်ပြီး `nbytes`
သည် စုစုပေါင်း byte ဖြစ်သည့်အတွက် `size * itemsize == nbytes` ဖြစ်သည်။
ndarray တွင် တန်ဖိုးအားလုံး `dtype` တူရသည်။ `int64` သည် Linux/macOS တွင်
ပုံမှန် default ဖြစ်ပြီး Windows တွင် `int32` ဖြစ်နိုင်သည့်အတွက် `dtype` နှင့်
`itemsize` ကို စက်အလိုက် ကွာနိုင်သည်ဟု မှတ်ထားရမည်။ `shape` သည် tuple
ဖြစ်သည်။ 1-D array ၏ `shape` မှာ `(n,)` ဖြစ်ပြီး ကော်မာ ပါသည်။

အစဉ်လိုက် ကိန်းများ လိုလျှင် `np.arange(start, stop, step)` သည် step ဖြင့်
ပိုင်းပြီး နောက်ဆုံး တန်ဖိုးကို မထည့်ပါ။ `np.linspace(start, stop, num)` သည်
အရေအတွက်ဖြင့် ပိုင်းပြီး နောက်ဆုံး တန်ဖိုးကို ထည့်သည်။ ဤကွာခြားချက်သည်
ဂရပ် ဆွဲရန် x တန်ဖိုးများ ဖန်တီးသည့် အခါ အရေးကြီးသည်။

### 4.2 dtype နှင့် casting

array တစ်ခုလုံး၏ အမျိုးအစားကို `astype` ဖြင့် ပြောင်းသည်။

```python
try:
    import numpy as np
except ImportError:
    raise SystemExit("NumPy မရှိပါ — python3 -m pip install numpy")
ints = np.array([1, 2, 3])
print((ints + 0.5).dtype)
print(ints.astype("float32").dtype)
print((ints / 2).dtype)
print(np.array([1, 2, 3], dtype="int8").itemsize)
# → float64
# → float32
# → float64
# → 1
```

`int` နှင့် `float` ကို ပေါင်းလျှင် ရလဒ်သည် `float64` ဖြစ်သည်။ ဤသည်မှာ
NumPy ၏ dtype promotion ဖြစ်သည်။ `astype("float32")` သည် memory တစ်ဝက်
သက်သာသည် (4 byte နှင့် 8 byte)။ သို့သော် precision လျော့သည်။

### 4.3 vectorized operation

ndarray နှစ်ခုကို `+`, `-`, `*`, `/` ဖြင့် တိုက်ရိုက် တွက်နိုင်သည်။ loop
မလိုပါ။

```python
try:
    import numpy as np
except ImportError:
    raise SystemExit("NumPy မရှိပါ — python3 -m pip install numpy")
a = np.array([1, 2, 3, 4, 5])
b = np.array([10, 20, 30, 40, 50])
print(a + b)
print(a * b)
print(a / b)
print(b - a)
# → [11 22 33 44 55]
# → [ 10  40  90 160 250]
# → [0.1 0.1 0.1 0.1 0.1]
# → [ 9 18 27 36 45]
```

တွက်ချက်မှုသည် အညွှန်း တူသည့် တန်ဖိုးများကြား တစ်ခုချင်း ဖြစ်သည်။ ဤသို့
တွက်ခြင်းကို element-wise ဟု ခေါ်သည်။ ဤနေရာတွင် `*` သည် matrix မြှောက်ခြင်း
မဟုတ်ပါ။ element-wise မြှောက်ခြင်း ဖြစ်သည်။ matrix မြှောက်ခြင်းအတွက်
`@` သို့မဟုတ် `np.dot` ကို သုံးရသည်။ ဤကွာခြားချက်သည် စတင်လေ့လာသူ
အများစု လွတ်တတ်သည့် နေရာ ဖြစ်သည်။

### 4.4 broadcasting

shape မတူသည့် array နှစ်ခုကို တွက်လျှင် NumPy သည် သေးငယ်သည့် array ကို
ကြီးသည့် array ၏ shape သို့ "ကူးယူဖြန့်" သည်။

```python
try:
    import numpy as np
except ImportError:
    raise SystemExit("NumPy မရှိပါ — python3 -m pip install numpy")
matrix = np.array([[1, 2, 3], [4, 5, 6]])
row = np.array([10, 20, 30])
print(matrix + row)
col = np.array([[10], [20]])
print(matrix + col)
try:
    print(matrix + np.array([10, 20]))
except ValueError as exc:
    print("ValueError:", exc)
# → [[11 22 33]
# →  [14 25 36]]
# → [[11 12 13]
# →  [24 25 26]]
# → ValueError: operands could not be broadcast together with shapes (2,3) (2,) 
```

`row` ၏ shape သည် `(3,)` ဖြစ်သည်။ NumPy သည် ၎င်းကို အတန်းနှစ်ခုစီသို့
ပွားဖြန့်ပြီး ပေါင်းသည်။ စည်းမျဉ်းမှာ ညာဘက်မှ စပြီး အတိုင်းအတာတစ်ခုစီသည်
တူသည် သို့မဟုတ် တစ်ခုက `1` ဖြစ်ရမည်။ `(2, 3)` နှင့် `(3,)` သည် ကိုက်ညီသည်။
`(2, 3)` နှင့် `(2,)` မကိုက်ညီပါ။ အောက်ပါပုံသည် ဤစည်းမျဉ်းကို ပြသည်။

```text
A: (2,3)   B: (3,)   -> ok
   2  3       3
   |  |       |
   |  +-------+  pad left with 1
   v
   2  3
   1  3   -> 3 == 3, broadcast (2,3)

A: (2,3)   B: (2,)   -> error
   2  3       2
   v  v       x   2 != 3
```

**Figure 2 — broadcasting တွင် shape ကို ညာဘက်မှ ချိန်ညှိခြင်း**

ပုံရှင်းလင်းချက်။ အပေါ်ပိုင်းတွင် ကိုက်ညီသည့် အခြေအနေကို ပြသည်။ ဘယ်ဘက်
array ၏ shape မှာ `(2, 3)` ဖြစ်ပြီး ညာဘက် array ၏ shape မှာ `(3,)` ဖြစ်သည်။
NumPy သည် shape နှစ်ခုကို ညာဘက်စွန်းမှ စ၍ တန်းစီချိန်သည်။ ထို့ကြောင့်
ညာဘက် array တွင် အတိုင်းအတာ တစ်ခု လိုနေသည့်အတွက် ဘယ်ဘက်တွင် `1` ကို
စိတ်တွင်း ဖြည့်သည်။ ထို `1` သည် အတန်း နှစ်ခုသို့ ကူးယူဖြန့်နိုင်သည်။
ရလဒ်မှာ `(2, 3)` ဖြစ်သည်။ အောက်ပိုင်းတွင် မကိုက်ညီသည့် အခြေအနေကို ပြသည်။
ညာဘက် အတိုင်းအတာမှာ `2` ဖြစ်ပြီး ဘယ်ဘက်၏ ညာစွန်း အတိုင်းအတာမှာ `3`
ဖြစ်သည်။ နှစ်ခုလုံး `1` မဟုတ်၊ တူလည်း မဟုတ်သည့်အတွက် error ဖြစ်သည်။
ဤအခြေအနေတွင် ညာဘက် array ကို `(2, 1)` shape ဖြင့် ရေးလျှင် ကိုက်ညီသည်။
ဆိုသည်မှာ ကော်လံ vector တစ်ခုအဖြစ် ပြောင်းခြင်း ဖြစ်သည်။ အပေါ်ပါ block ၏
ဒုတိယ print သည် ထို ကော်လံ vector ကို ကော်လံ တစ်ခုစီသို့ ဖြန့်သည်။
တတိယ print တွင် shape `(2,)` သည် ညာစွန်း `3` နှင့် မကိုက်ညီသည့်အတွက်
`ValueError` ဖြစ်သည်။ error စာသားတွင် shape နှစ်ခုကို တိုက်ရိုက် ပြသည့်အတွက်
ပြဿနာ ရှာရ လွယ်သည်။

### 4.5 universal function

`np.sqrt`, `np.exp`, `np.log`, `np.sin` စသည်တို့သည် array တစ်ခုလုံးကို
တစ်ပြိုင်နက် တွက်သည်။ ဤ function များကို ufunc ဟု ခေါ်သည်။

```python
try:
    import numpy as np
except ImportError:
    raise SystemExit("NumPy မရှိပါ — python3 -m pip install numpy")
data = np.array([1.0, 4.0, 9.0, 16.0])
print(np.sqrt(data))
print(np.log(data))
print(np.round(np.sqrt(data), 3))
print(np.abs(np.array([-3, -1, 2])))
# → [1. 2. 3. 4.]
# → [0.         1.38629436 2.19722458 2.77258872]
# → [1. 2. 3. 4.]
# → [3 1 2]
```

`np.log` သည် သဘာဝ log (base e) ဖြစ်သည်။ base 10 အတွက် `np.log10` ကို သုံးသည်။
ufunc သည် list ပေါ်တွင် တိုက်ရိုက် အလုပ်မလုပ်ပါ။ `np.sqrt([1, 4])` သည်
list ကို array အဖြစ် အလိုအလျောက် ပြောင်းသော်လည်း `math.sqrt` နှင့်
မတူပါ။ ufunc သည် NaN ကို error မပေးဘဲ ပြန်ပေးသည်။ `np.sqrt(-1)` သည်
`nan` ဖြစ်ပြီး warning သာ ထုတ်သည်။

### 4.6 စာရင်းအင်း (statistics)

```python
try:
    import numpy as np
except ImportError:
    raise SystemExit("NumPy မရှိပါ — python3 -m pip install numpy")
data = np.array([1, 2, 3, 4, 5, 6, 7, 8, 9, 10])
print(np.mean(data))
print(np.median(data))
print(np.std(data))
print(np.var(data))
print(np.percentile(data, 75))
# → 5.5
# → 5.5
# → 2.8722813232690143
# → 8.25
# → 7.75
```

`np.std` သည် မူလအားဖြင့် `ddof=0` ဖြစ်သည်။ ဆိုသည်မှာ လူဦးရေ စံလွဲ
(population standard deviation) ကို တွက်သည်။ pandas ၏ `.std()` သည်
`ddof=1` (sample) ဖြစ်သည်။ ထို့ကြောင့် data တူညီသည့်တိုင် ရလဒ် အနည်းငယ်
ကွာသည်။ ဤကွာခြားချက်ကို မသိလျှင် စစ်ဆေးမှု မအောင်နိုင်ပါ။
`np.percentile(data, 75)` သည် 75% တန်ဖိုး (တတိယ quartile) ကို ပေးသည်။
`np.median` သည် `np.percentile(data, 50)` နှင့် တူသည်။

axis ကို ပေးလျှင် အတန်း/ကော်လံ အလိုက် တွက်သည်။

```python
try:
    import numpy as np
except ImportError:
    raise SystemExit("NumPy မရှိပါ — python3 -m pip install numpy")
m = np.array([[1, 2, 3], [4, 5, 6]])
print(m.sum(axis=0))
print(m.sum(axis=1))
print(m.mean(axis=1))
# → [5 7 9]
# → [ 6 15]
# → [2. 5.]
```

`axis=0` သည် အတန်း တစ်လျှောက် ဆင်း၍ တွက်သည်။ ဆိုသည်မှာ ကော်လံ တစ်ခုစီ၏
ပေါင်းလဒ် ဖြစ်သည်။ `axis=1` သည် ကော်လံ တစ်လျှောက် ရွေ့၍ တွက်သည်။
ဆိုသည်မှာ အတန်း တစ်ခုစီ၏ ပေါင်းလဒ် ဖြစ်သည်။ ဤအဓိပ္ပာယ်ကို မှတ်ရန်
"axis သည် ပြိုကွဲသွားမည့် အတိုင်းအတာ" ဟု မှတ်နိုင်သည်။ `axis=0` ပေးလျှင်
အတန်း အတိုင်းအတာ ပျောက်သွားပြီး ကော်လံ အရေအတွက် ကျန်သည်။

normalization ဆိုသည်မှာ data ကို ပျမ်းမျှ `0`၊ စံလွဲ `1` ဖြစ်အောင်
ပြောင်းခြင်း ဖြစ်သည်။

```python
try:
    import numpy as np
except ImportError:
    raise SystemExit("NumPy မရှိပါ — python3 -m pip install numpy")
data = np.array([1, 2, 3, 4, 5])
normalized = (data - np.mean(data)) / np.std(data)
print(normalized)
print(round(float(normalized.mean()), 6))
# → [-1.41421356 -0.70710678  0.          0.70710678  1.41421356]
# → 0.0
```

### 4.7 Boolean indexing

array တစ်ခုကို condition ဖြင့် စစ်လျှင် boolean array ရသည်။ ထို boolean
array ကို index အဖြစ် ထည့်လျှင် condition နှင့် ကိုက်ညီသည့် တန်ဖိုးများ
သာ ရသည်။ condition နှစ်ခုကို ပေါင်းလျှင် `and`/`or` မဟုတ်ဘဲ `&`/`|` ကို
ကွင်းအတွင်း ထည့်ရမည်။

```python
try:
    import numpy as np
except ImportError:
    raise SystemExit("NumPy မရှိပါ — python3 -m pip install numpy")
data = np.array([1, 2, 3, 4, 5, 6, 7, 8, 9, 10])
mask = (data >= 5) & (data <= 8)
print(mask)
print(data[mask])
print(int(mask.sum()))
print(data[~(data > 8)])
# → [False False False False  True  True  True  True False False]
# → [5 6 7 8]
# → 4
# → [1 2 3 4 5 6 7 8]
```

`mask` သည် `True`/`False` ရှိသည့် array ဖြစ်သည်။ `mask.sum()` သည် `True`
အရေအတွက် ကို ပေးသည်။ ဤသည်မှာ "condition နှင့် ကိုက်ညီသည့် အရေအတွက်"
ကို ရှာသည့် အမြန်ဆုံး နည်းလမ်း ဖြစ်သည်။ `~` သည် NOT ဖြစ်သည်။
ကွင်း မထည့်လျှင် အော်ပရေတာ အစီအစဉ် (precedence) ကြောင့် အဓိပ္ပာယ်
ပြောင်းသည်။ `data >= 5 & data <= 8` သည် မှားသည်။ `&` သည် `>=` ထက်
အရင် တွက်ခံရသည်။ ထို့ကြောင့် ကွင်းကို အမြဲ ထည့်ရမည်။

### 4.8 pandas Series

Series ဆိုသည်မှာ အတိုင်းအတာ တစ်ခုတည်း (1-D) ရှိသည့်၊ index label ပါသည့်
array ဖြစ်သည်။ ဇယား၏ ကော်လံ တစ်ခုနှင့် တူသည်။

```python
try:
    import pandas as pd
except ImportError:
    raise SystemExit("pandas မရှိပါ — python3 -m pip install pandas")
series = pd.Series([1, 2, 3, 4, 5])
print(series)
print(series.index.tolist())
print(series.mean(), series.sum(), series.max())
# → 0    1
# → 1    2
# → 2    3
# → 3    4
# → 4    5
# → dtype: int64
# → [0, 1, 2, 3, 4]
# → 3.0 15 5
```

ဘယ်ဘက်ရှိ ကိန်းများသည် index ဖြစ်သည်။ index ကို ကိုယ်တိုင် သတ်မှတ်နိုင်သည်။

```python
try:
    import pandas as pd
except ImportError:
    raise SystemExit("pandas မရှိပါ — python3 -m pip install pandas")
series = pd.Series([10, 20, 30], index=["a", "b", "c"])
print(series)
print(series["b"])
print(series.loc["c"], series.iloc[0])
# → a    10
# → b    20
# → c    30
# → dtype: int64
# → 20
# → 30 10
```

`series["b"]` သည် label ဖြင့် ဖတ်သည်။ `loc` သည်လည်း label ဖြင့် ဖတ်သည်။
`iloc[0]` သည် အနေအထား (position) ဖြင့် ဖတ်သည်။ ဤဥပမာတွင် label `"c"` သည်
position `2` ဖြစ်သည်။ ထို့ကြောင့် `series.loc["c"]` နှင့် `series.iloc[2]` သည်
တူသည်။ label နှင့် position မတူသည့် အခြေအနေကို နောက်ပိုင်း အခန်းများတွင်
ပြမည်။

dict ဖြင့် တည်ဆောက်လျှင် key သည် index ဖြစ်လာသည်။ Series တွင် တန်ဖိုး
အားလုံး dtype တူသည်။ `series.mean()`, `series.sum()`, `series.max()` ကဲ့သို့
method များဖြင့် တိုက်ရိုက် တွက်နိုင်သည်။ `series + 10` ကဲ့သို့ ပေါင်းလျှင်
တန်ဖိုး တစ်ခုစီသို့ ပေါင်းသည်။ index ကို ထိခိုက်မှု မရှိပါ။

```python
try:
    import pandas as pd
except ImportError:
    raise SystemExit("pandas မရှိပါ — python3 -m pip install pandas")
s1 = pd.Series([1, 2, 3], index=["a", "b", "c"])
s2 = pd.Series([10, 20, 30], index=["b", "c", "d"])
print(s1 + s2)
print((s1 + s2).isna().sum())
# → a     NaN
# → b    12.0
# → c    23.0
# → d     NaN
# → dtype: float64
# → 2
```

ရလဒ်တွင် index လေးခု ပါသည်။ `a` နှင့် `d` တွင် တစ်ဖက်ဖက် တန်ဖိုး မရှိသည့်အတွက်
`NaN` ဖြစ်သည်။ ဤသည်မှာ index alignment ဖြစ်သည်။ Series နှစ်ခုကို ပေါင်းလျှင်
pandas သည် position အလိုက် မပေါင်းပါ။ label အလိုက် ချိန်ညှိပြီး ပေါင်းသည်။
ဤအချက်သည် list နှင့် အကြီးမားဆုံး ကွာခြားချက် ဖြစ်သည်။ မသိလျှင် "ပေါင်းလဒ်
မှားနေသည်" ဟု ထင်ရသည်။

### 4.9 DataFrame

DataFrame ဆိုသည်မှာ အတိုင်းအတာ နှစ်ခု (2-D) ရှိသည့် ဇယား ဖြစ်သည်။
အတန်း (index) နှင့် ကော်လံ (columns) နှစ်ခုလုံးတွင် label ရှိသည်။ ကော်လံ
တစ်ခုစီသည် dtype မတူနိုင်ပါ။ ထို့ကြောင့် DataFrame ကို "Series များ၏
အစုအဖွဲ့" ဟု နားလည်နိုင်သည်။

```python
try:
    import pandas as pd
except ImportError:
    raise SystemExit("pandas မရှိပါ — python3 -m pip install pandas")
data = {
    "Name": ["Krish", "John", "Jack"],
    "Age": [25, 30, 45],
    "City": ["Bangalore", "New York", "Florida"],
}
df = pd.DataFrame(data)
print(df)
print(df.shape, list(df.columns), df.index.tolist())
# →     Name  Age       City
# → 0  Krish   25  Bangalore
# → 1   John   30   New York
# → 2   Jack   45    Florida
# → (3, 3) ['Name', 'Age', 'City'] [0, 1, 2]
```

dict ၏ key သည် ကော်လံအမည် ဖြစ်လာသည်။ list of dict ဖြင့်လည်း တည်ဆောက်နိုင်သည်။
ထို အခြေအနေတွင် dict တစ်ခုစီသည် အတန်းတစ်ခု ဖြစ်သည်။

`shape` သည် `(3, 3)` ဖြစ်သည်။ ဆိုသည်မှာ အတန်း သုံးခု၊ ကော်လံ သုံးခု ဖြစ်သည်။
`columns` သည် ကော်လံအမည်များ၏ index ဖြစ်သည်။ `index` သည် အတန်း label များ
ဖြစ်သည်။ `df.columns` ကို list အဖြစ် ပြောင်းရန် `list(...)` ကို သုံးသည်။

```mermaid
flowchart TD
    A["DataFrame<br/>shape (3, 3)"] --> B["index<br/>0, 1, 2"]
    A --> C["column Name<br/>dtype str"]
    A --> D["column Age<br/>dtype int64"]
    A --> E["column City<br/>dtype str"]
    C --> F["Series<br/>index + value"]
    D --> F
    E --> F
    F --> G["df['Age'] → Series"]
    F --> H["df[['Age']] → DataFrame"]
```

**Figure 3 — DataFrame ၏ ဖွဲ့စည်းပုံနှင့် Series ဆက်စပ်မှု**

ပုံရှင်းလင်းချက်။ ထိပ်ရှိ DataFrame သည် အတန်းနှင့် ကော်လံ နှစ်ခုလုံးတွင်
label ရှိသည့် ဇယား ဖြစ်သည်။ ဘယ်ဘက်ခွဲက အတန်း index ကို ပြသည်။ ညာဘက်ခွဲ
က ကော်လံ တစ်ခုစီကို ပြသည်။ ကော်လံ တစ်ခုစီတွင် ကိုယ်ပိုင် dtype ရှိသည်။
`Name` နှင့် `City` သည် စာသား ဖြစ်သည့်အတွက် pandas 3.x တွင် `str`၊ pandas
2.x တွင် `object` ဖြစ်သည်။ `Age` သည် ကိန်း ဖြစ်သည့်အတွက် `int64` ဖြစ်သည်။
ကော်လံ တစ်ခုကို ဆွဲထုတ်လျှင် Series ရသည်။ `df['Age']` သည် Series ဖြစ်ပြီး
`df[['Age']]` သည် ကွင်းနှစ်ထပ်ဖြစ်သည့်အတွက် DataFrame ပြန်ရသည်။ ဤကွာခြားချက်
သည် စတင်လေ့လာသူ အများဆုံး မှားသည့် နေရာ ဖြစ်သည်။ `df['Age']` တွင်
`to_csv` မရှိသလို `shape` မှာ `(3,)` ဖြစ်သည်။ `df[['Age']]` ၏ `shape` မှာ
`(3, 1)` ဖြစ်သည်။

### 4.10 ဖတ်ခြင်းနှင့် စစ်ဆေးခြင်း

`pd.read_csv("file.csv")` သည် CSV ကို DataFrame အဖြစ် ဖတ်သည်။ ပထမအတန်းကို
ကော်လံအမည် အဖြစ် အလိုအလျောက် ယူသည်။ ကွက်လပ်တန်ဖိုးကို `NaN` အဖြစ်
သတ်မှတ်သည်။ အောက်ပါ ဥပမာသည် `sales.csv` ကို stdlib `csv` ဖြင့် အရင်
ရေးပြီး pandas ဖြင့် ပြန်ဖတ်သည်။ ဤနည်းဖြင့် ဖိုင် မလိုဘဲ ကိုယ်တိုင် run နိုင်သည်။

```python
import csv
try:
    import pandas as pd
except ImportError:
    raise SystemExit("pandas မရှိပါ — python3 -m pip install pandas")

ROWS = [
    ["region", "product", "units", "price"],
    ["East", "Widget", "10", "2.5"],
    ["West", "Widget", "5", "2.5"],
    ["East", "Gadget", "3", "10.0"],
    ["North", "Widget", "1", "2.5"],
    ["West", "Gadget", "9", "10.0"],
    ["East", "Widget", "2", "2.5"],
    ["North", "Gadget", "", "10.0"],
    ["South", "Widget", "8", "2.5"],
    ["West", "Widget", "6", "2.5"],
    ["East", "Gadget", "5", "10.0"],
    ["North", "Widget", "3", "2.5"],
    ["South", "Gadget", "2", "10.0"],
]
with open("sales.csv", "w", newline="", encoding="utf-8") as fh:
    csv.writer(fh).writerows(ROWS)

df = pd.read_csv("sales.csv")
print(df.shape)
print(df.head(3))
print(df.dtypes)
# → (12, 4)
# →   region product  units  price
# → 0   East  Widget   10.0    2.5
# → 1   West  Widget    5.0    2.5
# → 2   East  Gadget    3.0   10.0
# → region         str
# → product        str
# → units      float64
# → price      float64
# → dtype: object
```

`shape` သည် (အတန်း, ကော်လံ) ဖြစ်သည်။ `head`/`tail` သည် ပထမ/နောက်ဆုံး
အတန်းများကို ပြသည်။ `dtypes` သည် ကော်လံတစ်ခုစီ၏ အမျိုးအစားကို ပြသည်။
`describe()` သည် ကိန်း ကော်လံများအတွက် count, mean, std, min, 25%, 50%,
75%, max ကို ပြသည်။ `info()` သည် ကော်လံအမည်၊ မကွက်လပ် တန်ဖိုး အရေအတွက်နှင့်
memory အသုံးပြုမှုကို ပြသည်။

```python
try:
    import pandas as pd
except ImportError:
    raise SystemExit("pandas မရှိပါ — python3 -m pip install pandas")
df = pd.read_csv("sales.csv")   # 4.10 block က ဖန်တီးထားသည့် ဖိုင်
df.info()
print(df.describe().round(2))
# → <class 'pandas.DataFrame'>
# → RangeIndex: 12 entries, 0 to 11
# → Data columns (total 4 columns):
# →  #   Column   Non-Null Count  Dtype  
# → ---  ------   --------------  -----  
# →  0   region   12 non-null     str    
# →  1   product  12 non-null     str    
# →  2   units    11 non-null     float64
# →  3   price    12 non-null     float64
# → dtypes: float64(2), str(2)
# → memory usage: 516.0 bytes
# →        units  price
# → count  11.00  12.00
# → mean    4.91   5.62
# → std     3.05   3.86
# → min     1.00   2.50
# → 25%     2.50   2.50
# → 50%     5.00   2.50
# → 75%     7.00  10.00
# → max    10.00  10.00
```

`info()` ၏ count ကော်လံသည် မကွက်လပ် တန်ဖိုး အရေအတွက် ဖြစ်သည်။ `units` တွင်
`12` မဟုတ်ဘဲ `11` ဖြစ်နေလျှင် ကွက်လပ် တစ်ခု ရှိသည်ဟု ဆိုလိုသည်။ ထို
ကွက်လပ်ကို `NaN` အဖြစ် pandas က ဖတ်ထားသည်။ `describe()` သည် ကိန်း
ကော်လံ နှစ်ခု (`units`, `price`) ကိုသာ ထည့်တွက်သည်။ `region` နှင့် `product`
ကဲ့သို့ စာသား ကော်လံများကို ချန်လှပ်သည်။ `describe(include="all")` ပေးလျှင်
စာသား ကော်လံများအတွက် count, unique, top, freq ကို ပြသည်။

### 4.11 ကော်လံ ရွေးချယ်ခြင်း — `loc` နှင့် `iloc`

`df["Age"]` သည် ကော်လံအမည်ဖြင့် Series ကို ဆွဲထုတ်သည်။ `loc` သည်
label ဖြင့်၊ `iloc` သည် ကိန်း အနေအထား (position) ဖြင့် ဖတ်သည်။

```python
try:
    import pandas as pd
except ImportError:
    raise SystemExit("pandas မရှိပါ — python3 -m pip install pandas")
df = pd.read_csv("sales.csv")
print(df.loc[0])
print(df.iloc[0])
print(df.at[2, "units"])
print(df.iat[2, 2])
print(df.loc[0:2, ["region", "units"]])
# → region       East
# → product    Widget
# → units        10.0
# → price         2.5
# → Name: 0, dtype: object
# → region       East
# → product    Widget
# → units        10.0
# → price         2.5
# → Name: 0, dtype: object
# → 3.0
# → 3.0
# →   region  units
# → 0   East   10.0
# → 1   West    5.0
# → 2   East    3.0
```

`loc`/`at` သည် label ကို ကြည့်သည်။ `iloc`/`iat` သည် အစဉ်လိုက် အနေအထားကို
ကြည့်သည်။ index ကို ပြောင်းထားလျှင် ဤနှစ်ခု ကွာသွားသည်။ `at`/`iat` သည်
တန်ဖိုးတစ်ခုတည်းအတွက် `loc`/`iloc` ထက် မြန်သည်။ `df.loc[0:2]` သည်
label ဖြင့် ဖြစ်သည့်အတွက် နောက်ဆုံး `2` ပါ ပါသည်။ `df.iloc[0:2]` သည်
position ဖြစ်သည့်အတွက် `2` မပါပါ။ ဤကွာခြားချက်သည် Python slice နှင့်
မတူသည့် အချက် ဖြစ်သည်။ `loc` သည် slice အဆုံးကို ပါ ထည့်သည်။

`df2 = df.set_index("product")` ဟု ရေးလျှင် `loc` ၏ label သည် ထုတ်ကုန်အမည်
ဖြစ်လာသည်။ `product` တွင် တန်ဖိုး ထပ်နေသည့်အတွက်
`df2.loc["Gadget", "units"]` သည် Series တစ်ခု (အတန်း လေးခု) ပြန်ပေးသည် —
label တစ်ခုတည်းကို မဟုတ်ဘဲ အုပ်စုတစ်ခုလုံးကို ပြန်ပေးခြင်း ဖြစ်သည်။
`df.loc[df["region"] == "East", ["units", "price"]]` ကဲ့သို့ boolean mask ဖြင့်
အတန်း စစ်ထုတ်နိုင်သည်။

### 4.12 ကော်လံ ထည့်/ပြောင်း/ဖျက်

```python
try:
    import pandas as pd
except ImportError:
    raise SystemExit("pandas မရှိပါ — python3 -m pip install pandas")
df = pd.read_csv("sales.csv")
df["revenue"] = df["units"] * df["price"]
df["units"] = df["units"].fillna(0).astype(int)
df = df.rename(columns={"price": "unit_price"})
df = df.drop(columns=["product"])
print(df.head(3))
print(list(df.columns))
# →   region  units  unit_price  revenue
# → 0   East     10         2.5     25.0
# → 1   West      5         2.5     12.5
# → 2   East      3        10.0     30.0
# → ['region', 'units', 'unit_price', 'revenue']
```

ကော်လံအသစ် တစ်ခုကို list ဖြင့် ပေးနိုင်သည်။ ရှိပြီးသား ကော်လံကို ကော်လံ
တစ်ခုလုံးအတွက် vectorized ဖြင့် ပြင်နိုင်သည်။ `drop` တွင် `axis=1` က
ကော်လံကို ဖျက်သည်ဟု ဆိုလိုသည်။ `axis=0` (default) က အတန်းကို ဖျက်သည်။
`df.drop("product", axis=1)` နှင့် `df.drop(columns=["product"])` သည်
အတူတူ ဖြစ်သည်။ `inplace=True` ပေးလျှင် မူလ DataFrame ကို တိုက်ရိုက် ပြင်သည်။
သို့သော် `inplace=True` သည် ပြန်ပေးသည့် တန်ဖိုးကို `None` ဖြစ်စေသည်။

အတန်း ဖျက်လိုလျှင် `df.drop(index=[0, 1])` ဟု ရေးသည်။ `len(df)` သည် အတန်း
အရေအတွက် ဖြစ်ပြီး `df.shape[0]` နှင့် တူသည်။

### 4.13 ကွက်လပ်တန်ဖိုး (missing value)

```python
try:
    import pandas as pd
except ImportError:
    raise SystemExit("pandas မရှိပါ — python3 -m pip install pandas")
df = pd.read_csv("sales.csv")
print(df.isnull().any())
print(df.isnull().sum())
print(int(df["units"].isna().sum()))
# → region     False
# → product    False
# → units       True
# → price      False
# → dtype: bool
# → region     0
# → product    0
# → units      1
# → price      0
# → dtype: int64
# → 1
```

`isnull()` သည် တန်ဖိုးတစ်ခုစီ ကွက်လပ်ဟုတ်မဟုတ် စစ်သည်။ `any()` က
ကော်လံတစ်ခုစီတွင် ကွက်လပ် ရှိ/မရှိ ပြသည်။ `sum()` က ကော်လံတစ်ခုစီ၏
ကွက်လပ် အရေအတွက်ကို ပြသည်။ `isna()` သည် `isnull()` ၏ အမည်တူ ဖြစ်သည်။
`True` သည် `1` ဖြစ်သည့်အတွက် `sum()` က အရေအတွက် ဖြစ်လာသည်။

```python
try:
    import pandas as pd
except ImportError:
    raise SystemExit("pandas မရှိပါ — python3 -m pip install pandas")
df = pd.read_csv("sales.csv")
filled = df["units"].fillna(df["units"].mean())
print(round(float(df["units"].mean()), 4))
print(round(float(filled.mean()), 4))
print(df["units"].fillna(0).head(8).tolist())
print(df.dropna().shape)
# → 4.9091
# → 4.9091
# → [10.0, 5.0, 3.0, 1.0, 9.0, 2.0, 0.0, 8.0]
# → (11, 4)
```

`fillna(value)` က ကွက်လပ်ကို သတ်မှတ်တန်ဖိုးဖြင့် ဖြည့်သည်။
`fillna(df["units"].mean())` ကဲ့သို့ ပျမ်းမျှဖြင့် ဖြည့်ခြင်းသည်
အသုံးအများဆုံး နည်းလမ်း ဖြစ်သည်။ pandas ၏ `mean()` သည် `NaN` ကို
အလိုအလျောက် ချန်လှပ်သည်။ ထို့ကြောင့် ကွက်လပ်များကို သုညဟု မရေတွက်ပါ။
အထက်ပါ ဥပမာတွင် `mean()` ကို ဖြည့်ပြီးနောက် ပြန်တွက်လျှင် ပျမ်းမျှ မပြောင်းပါ။
ဤသည်မှာ ပျမ်းမျှဖြင့် ဖြည့်ခြင်း၏ အဓိပ္ပာယ် ဖြစ်သည်။ `dropna()` သည်
ကွက်လပ် ပါသည့် အတန်းကို ဖျက်သည်။ အတန်း ၁၂ ခုမှ ၁၁ ခု ကျန်သည်။
`dropna(subset=["units"])` ပေးလျှင် ထို ကော်လံတည်း ကွက်လပ်ဖြစ်မှ ဖျက်သည်။

`df["Value"].apply(lambda x: x * 2)` ကဲ့သို့ `apply` ဖြင့် တန်ဖိုးတစ်ခုချင်းကို
function ဖြင့် ပြောင်းနိုင်သည်။ `astype(int)` ဖြင့် dtype ကို ပြောင်းနိုင်သည်။
ဤ module ၏ lab တွင် ထို အလုပ်များကို stdlib ဖြင့် ကိုယ်တိုင် ရေးသည်။

```python
try:
    import pandas as pd
except ImportError:
    raise SystemExit("pandas မရှိပါ — python3 -m pip install pandas")
df = pd.read_csv("sales.csv")
print(df["units"].dropna().apply(lambda x: x * 2).head(4).tolist())
print(df["units"].astype("float64").dtype)
print(df["region"].str.upper().head(3).tolist())
# → [20.0, 10.0, 6.0, 2.0]
# → float64
# → ['EAST', 'WEST', 'EAST']
```

### 4.14 groupby — split, apply, combine

`groupby` သည် အတန်းများကို ကော်လံတစ်ခု (သို့) တစ်ခုထက်ပိုသည့် တန်ဖိုးအလိုက်
အုပ်စုဖွဲ့ပြီး အုပ်စုတစ်ခုစီတွင် function တစ်ခု ကျင့်သုံးသည်။ အဆင့်သုံးဆင့်
ရှိသည် — ခွဲခြင်း (split)၊ function ကျင့်သုံးခြင်း (apply)၊ ပြန်ပေါင်းခြင်း
(combine)။

```python
try:
    import pandas as pd
except ImportError:
    raise SystemExit("pandas မရှိပါ — python3 -m pip install pandas")
df = pd.read_csv("sales.csv")
print(df.groupby("region")["units"].mean().round(3))
print(df.groupby(["region", "product"])["units"].sum())
# → region
# → East     5.000
# → North    2.000
# → South    5.000
# → West     6.667
# → Name: units, dtype: float64
# → region  product
# → East    Gadget      8.0
# →         Widget     12.0
# → North   Gadget      0.0
# →         Widget      4.0
# → South   Gadget      2.0
# →         Widget      8.0
# → West    Gadget      9.0
# →         Widget     11.0
# → Name: units, dtype: float64
```

ပထမလိုင်းသည် ဒေသတစ်ခုစီ၏ ပျမ်းမျှ `units` ကို ပြသည်။ ဒုတိယလိုင်းသည်
ဒေသနှင့် ထုတ်ကုန် ပေါင်းစပ်မှုတစ်ခုစီ၏ ပေါင်းလဒ်ကို ပြသည်။ ရလဒ်၏ index သည်
အုပ်စုဖွဲ့သည့် ကော်လံ ဖြစ်လာသည်။ ထို့ကြောင့် ရလဒ်သည် အတန်း label သာမက
အဆင့်နှစ်ဆင့် (MultiIndex) ပါလာသည်။ `NaN` ပါသည့် အတန်းကို pandas သည်
ပျမ်းမျှ တွက်ရာတွင် ချန်လှပ်သည်။ ထို့ကြောင့် `North` ၏ ပျမ်းမျှသည် အတန်း
နှစ်ခုကိုသာ အခြေခံသည်။ အုပ်စုတစ်ခုလုံး ကွက်လပ်ဖြစ်လျှင် ပေါင်းလဒ်သည်
`0.0` ဖြစ်သည်ကို `North`/`Gadget` တွင် တွေ့ရသည်။

```python
try:
    import pandas as pd
except ImportError:
    raise SystemExit("pandas မရှိပါ — python3 -m pip install pandas")
df = pd.read_csv("sales.csv")
print(df.groupby("region")["units"].agg(["mean", "sum", "count"]))
print(df.groupby("region")["units"].agg(total="sum", avg="mean"))
# →             mean   sum  count
# → region                       
# → East    5.000000  20.0      4
# → North   2.000000   4.0      2
# → South   5.000000  10.0      2
# → West    6.666667  20.0      3
# →         total       avg
# → region                 
# → East     20.0  5.000000
# → North     4.0  2.000000
# → South    10.0  5.000000
# → West     20.0  6.666667
```

`agg` သည် function များစွာကို တစ်ပြိုင်နက် တွက်ပြီး DataFrame အသစ် တစ်ခု
ပြန်ပေးသည်။ `count` သည် မကွက်လပ် တန်ဖိုး အရေအတွက် ဖြစ်သည်။ `size` သည်
ကွက်လပ်ပါ အရေအတွက် ဖြစ်သည်။ ဤကွာခြားချက်ကို သတိထားရသည်။ ဒုတိယလိုင်းသည်
named aggregation ဖြစ်သည်။ `total="sum"` ဟု ရေးလျှင် output ကော်လံအမည်ကို
`total` ဟု ကိုယ်တိုင် သတ်မှတ်ခြင်း ဖြစ်သည်။ pandas သည် keyword အမည်ကို
ကော်လံအမည် အဖြစ် ယူပြီး တန်ဖိုးကို function အမည် အဖြစ် ဖတ်သည်။

`as_index=False` ပေးလျှင် အုပ်စုဖွဲ့သည့် ကော်လံသည် index အဖြစ် မ ကျန်ဘဲ
ပုံမှန် ကော်လံ အဖြစ် ကျန်သည်။ `reset_index()` သည်လည်း အလားတူ ရလဒ် ပေးသည်။
ဤနှစ်ခုကို သုံးခြင်းဖြင့် ရလဒ်ကို နောက်ထပ် DataFrame တစ်ခုနှင့် ပေါင်းရ
လွယ်သည်။ MultiIndex ပါ ရလဒ်ကို `merge` လုပ်ရာတွင် key မတွေ့သည့် ပြဿနာ
များလာသည့်အတွက် `reset_index()` ကို အများအားဖြင့် ခေါ်ရသည်။

```mermaid
flowchart LR
    A["CSV / Excel / JSON"] -->|read_csv| B["DataFrame"]
    B -->|isnull, fillna| C["သန့်ရှင်းသည့် DataFrame"]
    C -->|groupby().mean| D["အုပ်စုလိုက် ရလဒ်"]
    C -->|merge| E["ဇယားနှစ်ခု ပေါင်းစပ်"]
    D -->|plt.bar / sns.barplot| F["ဂရပ်"]
    E -->|sns.heatmap| F
    F -->|savefig| G["ပုံဖိုင် PNG"]
```

**Figure 4 — data မှ ဂရပ်အထိ လုပ်ငန်းစဉ်**

ပုံရှင်းလင်းချက်။ လုပ်ငန်းစဉ်သည် ဖိုင်ဖတ်ခြင်းမှ စသည်။ `read_csv` သည်
ဖိုင်ကို DataFrame အဖြစ် ပြောင်းသည်။ ထို့နောက် `isnull` ဖြင့် ကွက်လပ်ကို
ရှာပြီး `fillna` ဖြင့် ဖြည့်သည်။ ဤအဆင့်ကို မလုပ်လျှင် အုပ်စုဖွဲ့ တွက်ချက်မှု
ရလဒ် မှားနိုင်သည်။ သန့်ရှင်းပြီးသည့် DataFrame ကို `groupby().mean` ဖြင့်
အုပ်စုလိုက် အနှစ်ချုပ်သည် သို့မဟုတ် အခြား ဇယားတစ်ခုနှင့် `merge` ဖြင့်
ပေါင်းသည်။ နောက်ဆုံးအဆင့်တွင် ရလဒ်ကို ဘား၊ မျဉ်း၊ heatmap စသည့်
ဂရပ်အဖြစ် ပြပြီး `savefig` ဖြင့် ပုံဖိုင် သိမ်းသည်။ မြှားတစ်ခုစီသည်
ကော်လံတစ်ခု (သို့) အတန်းတစ်ခု ပြောင်းလဲသွားသည့် အဆင့်တစ်ခု ဖြစ်သည်။
ဘယ်ဘက် လမ်းကြောင်းသည် "အုပ်စုဖွဲ့ တွက်ချက်မှု" လမ်း၊ ညာဘက် လမ်းကြောင်းသည်
"ဇယား ပေါင်းစပ်မှု" လမ်း ဖြစ်သည်။ နှစ်လမ်းလုံးသည် ဂရပ် အဆင့်တွင်
ပြန်ဆုံသည်။

### 4.15 merge — DataFrame နှစ်ခု ပေါင်းခြင်း

```python
try:
    import pandas as pd
except ImportError:
    raise SystemExit("pandas မရှိပါ — python3 -m pip install pandas")
df1 = pd.DataFrame({"Key": ["A", "B", "C"], "Value1": [1, 2, 3]})
df2 = pd.DataFrame({"Key": ["A", "B", "D"], "Value2": [4, 5, 6]})
print(pd.merge(df1, df2, on="Key", how="inner"))
print(pd.merge(df1, df2, on="Key", how="outer").shape)
# →   Key  Value1  Value2
# → 0   A       1       4
# → 1   B       2       5
# → (4, 3)
```

`how` သည် ဘယ်အတန်းများကို ထိန်းမည်ကို ဆုံးဖြတ်သည်။

| how | ရလဒ် | ဤနမူနာတွင် |
|---|---|---|
| `inner` | နှစ်ဖက်လုံးတွင် ရှိသည့် key | A, B |
| `left` | ဘယ်ဖက် key အားလုံး | A, B, C |
| `right` | ညာဖက် key အားလုံး | A, B, D |
| `outer` | နှစ်ဖက်စလုံး၏ key အားလုံး | A, B, C, D |

ညာဖက်တွင် မတွေ့သည့် key အတွက် ကော်လံတန်ဖိုးများသည် `NaN` ဖြစ်လာသည်။
`inner` တွင် C နှင့် D နှစ်ခုလုံး ပျောက်သည်။ `outer` တွင် အတန်း လေးခု
ဖြစ်လာပြီး C ၏ `Value2` နှင့် D ၏ `Value1` သည် `NaN` ဖြစ်သည်။

လက်တွေ့ အသုံးများသည့် ပုံစံမှာ အုပ်စုလိုက် ရလဒ်ကို အခြား ဇယား
(ဥပမာ — ဒေသတစ်ခုစီ၏ မန်နေဂျာ စာရင်း) နှင့် ပေါင်းခြင်း ဖြစ်သည်။
`how="left"` ကို သုံးလျှင် ဘယ်ဖက် အတန်း အားလုံး ကျန်ပြီး ညာဖက်တွင်
မတွေ့သည့် အတန်းများ၏ ကော်လံတန်ဖိုးများသည် `NaN` ဖြစ်လာသည်။

### 4.16 matplotlib — မျဉ်း၊ ဘား၊ histogram၊ scatter

matplotlib သည် အခြေခံ ဂရပ် library ဖြစ်သည်။ `plt.plot` သည် မျဉ်း၊
`plt.bar` သည် ဘား၊ `plt.hist` သည် histogram၊ `plt.scatter` သည် အစက်ပြန့်
ပြသည်။ `plt.subplot(2, 2, 1)` ဖြင့် ဂရပ် လေးခုကို တစ်ပုံတည်းတွင် ထည့်နိုင်သည်။ ဂရပ် object ၏ တန်ဖိုးများကို print ဖြင့်
စစ်သည်။

```python
try:
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
except ImportError:
    raise SystemExit("matplotlib မရှိပါ — python3 -m pip install matplotlib")

months = ["Jan", "Feb", "Mar", "Apr"]
sales = [120, 150, 90, 200]
fig, ax = plt.subplots(figsize=(4, 3))
ax.plot(months, sales, marker="o", label="sales")
ax.set_xlabel("month")
ax.set_ylabel("units")
ax.set_title("Monthly sales")
ax.legend()
fig.savefig("line.png")
print(ax.get_title(), ax.get_xlabel(), ax.get_ylabel())
print(ax.lines[0].get_ydata().tolist())
print([t.get_text() for t in ax.get_xticklabels()])
# → Monthly sales month units
# → [120, 150, 90, 200]
# → ['Jan', 'Feb', 'Mar', 'Apr']
```

`ax.lines` တွင် မျဉ်း object တစ်ခု ရှိသည်။ `get_ydata()` သည် y တန်ဖိုးများကို
ပြန်ပေးသည်။ `savefig` သည် ဖိုင်အဖြစ် သိမ်းသည်။ `Agg` backend ကို သုံးခြင်းသည်
မျက်နှာပြင် (display) မလိုဘဲ ဖိုင် ထုတ်နိုင်သည်။ server ပေါ်တွင် run သည့်
အခါ ဤ backend ကို မဖြစ်မနေ သုံးရသည်။ မသုံးလျှင် `TclError` သို့မဟုတ်
backend နှင့် ဆိုင်သည့် error ဖြစ်နိုင်သည်။

```python
try:
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
except ImportError:
    raise SystemExit("matplotlib မရှိပါ — python3 -m pip install matplotlib")
fig, ax = plt.subplots()
ax.bar(["Widget", "Gadget"], [30, 12], color=["tab:blue", "tab:orange"])
print(len(ax.patches))
print([float(p.get_height()) for p in ax.patches])
print([t.get_text() for t in ax.get_xticklabels()])
# → 2
# → [30.0, 12.0]
# → ['Widget', 'Gadget']
```

`ax.patches` တွင် ဘား တစ်ခုစီ ရှိသည်။ `get_height()` သည် ဘား၏ အမြင့်ကို
ပြန်ပေးသည့်အတွက် ထည့်လိုက်သည့် တန်ဖိုးနှင့် တိုက်စစ်နိုင်သည်။ ဘား ဂရပ်ကို
အမျိုးအစား တစ်ခုစီ၏ စုစုပေါင်း နှိုင်းယှဉ်ရန် သုံးသည်။

```python
try:
    import numpy as np
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
except ImportError:
    raise SystemExit("numpy/matplotlib မရှိပါ — python3 -m pip install numpy matplotlib")
values = np.array([2, 3, 3, 4, 4, 4, 5, 6, 7, 9])
counts, edges = np.histogram(values, bins=4)
print(counts.tolist())
print(edges.tolist())
fig, ax = plt.subplots()
ax.hist(values, bins=4, edgecolor="black")
print(len(ax.patches))
# → [3, 4, 2, 1]
# → [2.0, 3.75, 5.5, 7.25, 9.0]
# → 4
```

`np.histogram` သည် bin တစ်ခုစီတွင် ကျသည့် အရေအတွက်နှင့် bin အနားသတ်
တန်ဖိုးများကို ပြန်ပေးသည်။ `ax.hist` သည် ထို အလုပ်ကို ကိုယ်တိုင် လုပ်ပြီး
ဘား (`patch`) တစ်ခုစီ ဆွဲသည်။ ထို့ကြောင့် `len(ax.patches)` သည် bin
အရေအတွက်နှင့် တူသည်။ histogram သည် ကိန်း အနေအထား (distribution) ကို
ကြည့်ရန် သုံးသည်။

```python
try:
    import numpy as np
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
except ImportError:
    raise SystemExit("numpy/matplotlib မရှိပါ — python3 -m pip install numpy matplotlib")
x = np.array([1, 2, 3, 4, 5, 6])
y = np.array([2, 4, 5, 4, 5, 7])
fig, ax = plt.subplots()
ax.scatter(x, y, s=40)
ax.set_xlabel("x")
ax.set_ylabel("y")
offsets = ax.collections[0].get_offsets()
print(len(offsets), offsets[0].tolist(), offsets[-1].tolist())
print(round(float(np.corrcoef(x, y)[0, 1]), 4))
# → 6 [1.0, 2.0] [6.0, 7.0]
# → 0.8783
```

`ax.collections[0]` သည် scatter ၏ အစက်အစုကို ကိုင်ထားသည်။ `get_offsets()`
သည် အစက် တစ်ခုစီ၏ (x, y) ကို ပြန်ပေးသည်။ `np.corrcoef` သည် ဆက်စပ်မှု
ကိန်း (correlation) ကို တွက်သည်။ `1` နှင့် နီးလျှင် အတူတကွ ကြီး/ငယ်
ဖြစ်သည်ဟု ဆိုလိုသည်။

### 4.17 seaborn — distribution နှင့် heatmap

seaborn သည် matplotlib ကို အခြေခံပြီး DataFrame နှင့် တိုက်ရိုက်
အလုပ်လုပ်သည်။ `sns.scatterplot(x=..., y=..., data=df)`, `sns.barplot`,
`sns.boxplot`, `sns.violinplot`, `sns.histplot(kde=True)`, `sns.kdeplot`,
`sns.pairplot`, `sns.heatmap(corr, annot=True, cmap="coolwarm")` တို့သည်
အသုံးများသည်။ seaborn 0.13 တွင် `sns.barplot(estimator="sum")` ဖြင့်
ဘား၏ အမြင့်ကို ပေါင်းလဒ်ဖြင့် တွက်နိုင်ပြီး `errorbar=None` ဖြင့်
error bar ကို ပိတ်နိုင်သည်။

```python
try:
    import matplotlib
    matplotlib.use("Agg")
    import seaborn as sns
    import pandas as pd
except ImportError:
    raise SystemExit("seaborn မရှိပါ — python3 -m pip install seaborn matplotlib")

df = pd.read_csv("sales.csv")
ax = sns.histplot(data=df, x="units", bins=5)
print(len(ax.patches))
print(ax.get_xlabel())
# → 5
# → units
```

`histplot` သည် histogram ကို DataFrame ကော်လံအမည်ဖြင့် တိုက်ရိုက် ဆွဲသည်။
`bins=5` ပေးလျှင် ဘား ငါးခု ရပြီး `kde=True` ပေးလျှင် ဖြန့်ဝေမှု မျဉ်းကို
ထပ်ဆွဲသည်။

```python
try:
    import matplotlib
    matplotlib.use("Agg")
    import seaborn as sns
    import pandas as pd
except ImportError:
    raise SystemExit("seaborn မရှိပါ — python3 -m pip install seaborn matplotlib")

df = pd.read_csv("sales.csv")
num = df[["units", "price"]].dropna()
num["revenue"] = num["units"] * num["price"]
corr = num.corr().round(3)
print(corr)
ax = sns.heatmap(corr, annot=True, cmap="coolwarm", vmin=-1, vmax=1)
print(len(ax.texts))
# →          units  price  revenue
# → units    1.000 -0.041    0.552
# → price   -0.041  1.000    0.698
# → revenue  0.552  0.698    1.000
# → 9
```

`df.corr()` သည် ကိန်း ကော်လံများကြား Pearson correlation ကို တွက်သည်။
ရလဒ်သည် ကွက်လပ် (square) DataFrame ဖြစ်ပြီး ထောင့်ဖြတ်မျဉ်းတွင် `1.0`
ဖြစ်သည်။ `heatmap` သည် ထို ကွက်တစ်ခုစီကို အရောင်ဖြင့် ပြသည်။
`annot=True` ပေးလျှင် တန်ဖိုးကို ကွက်ထဲ ရေးသည်။ ထို့ကြောင့် `ax.texts` ၏
အရေအတွက်သည် ကွက် အရေအတွက် (`3 × 3 = 9`) နှင့် တူသည်။ `vmin`/`vmax`
ပေးခြင်းဖြင့် အရောင် အတိုင်းအတာကို သတ်မှတ်သည်။ မပေးလျှင် ဒေတာ၏
အနိမ့်ဆုံး/အမြင့်ဆုံးဖြင့် အလိုအလျောက် သတ်မှတ်သည်။

### 4.18 pandas မရှိလျှင် — stdlib ဖြင့် ညီမျှစွာ တွက်ချက်ခြင်း

`lab.py` သည် pandas မလိုအပ်ဘဲ တူညီသည့် ရလဒ်ကို ထုတ်သည်။ ညီမျှချက်များမှာ
အောက်ပါအတိုင်း ဖြစ်သည်။

| pandas / NumPy | stdlib ညီမျှချက် |
|---|---|
| `pd.read_csv(path)` | `csv.DictReader(open(path))` |
| `df.isnull().sum()` | column တစ်ခုစီတွင် `None` ရေတွက်ခြင်း |
| `df["Sales"].mean()` | `statistics.mean(values)` |
| `np.std(data)` (ddof=0) | `statistics.pstdev(values)` |
| `df["Sales"].std()` (ddof=1) | `statistics.stdev(values)` |
| `df.groupby("k")["v"].mean()` | `defaultdict(list)` ဖြင့် အုပ်စုဖွဲ့ပြီး mean |
| `df.groupby(["a","b"])["v"].sum()` | key ကို tuple ထားသည့် `defaultdict(float)` |
| `df.groupby("k")["v"].agg([...])` | အုပ်စုတစ်ခုစီတွင် function များ ခေါ်ခြင်း |
| `pd.merge(a, b, on="k", how="inner")` | key ကို dict ဖြင့် ချိတ်ပြီး စစ်ထုတ်ခြင်း |
| `plt.hist(x, bins=5)` | အတိုင်းအတာ တွက်၍ manual binning |

အောက်ပါ code သည် `sales.csv` ကို stdlib ဖြင့် ဖတ်ပြီး pandas ၏
`groupby("region")["units"].mean()` နှင့် ညီသည့် ရလဒ်ကို ထုတ်သည်။

```python
import csv
import statistics
from collections import defaultdict

rows = []
with open("sales.csv", newline="", encoding="utf-8") as fh:
    for row in csv.DictReader(fh):
        rows.append(row)

buckets = defaultdict(list)
missing = 0
for row in rows:
    raw = row["units"]
    if raw == "":
        missing += 1
        continue
    buckets[row["region"]].append(float(raw))

means = {key: round(statistics.mean(values), 3) for key, values in buckets.items()}
print(len(rows), missing)
print(dict(sorted(means.items())))
# → 12 1
# → {'East': 5.0, 'North': 2.0, 'South': 5.0, 'West': 6.667}
```

`DictReader` သည် ပထမအတန်းကို key အဖြစ် ယူသည်။ တန်ဖိုးများသည် string
ဖြစ်သည့်အတွက် `float()` ဖြင့် ပြောင်းရသည်။ pandas သည် dtype ကို ကိုယ်တိုင်
ခန့်မှန်းပေးသော်လည်း stdlib တွင် ကိုယ်တိုင် ပြောင်းရသည်။ `missing` ကို
ကိုယ်တိုင် ရေတွက်ရသည်။ pandas တွင် `df["units"].isna().sum()` က ထို
အလုပ်ကို လုပ်ပေးသည်။

`statistics.stdev` သည် `ddof=1`၊ `statistics.pstdev` သည် `ddof=0` ဖြစ်သည်။
`np.std` သည် `pstdev` နှင့် တူပြီး `df["units"].std()` သည် `stdev` နှင့် တူသည်။
ဤကွာခြားချက်ကို မသိလျှင် "တန်ဖိုး အနည်းငယ် မတူသည်" ဟု ထင်ရပြီး အမှန်တကယ်
မှာ မတူညီသည့် ဖော်မြူလာ နှစ်ခု ဖြစ်သည်။

```python
import csv
from collections import defaultdict

rows = list(csv.DictReader(open("sales.csv", newline="", encoding="utf-8")))
pairs = defaultdict(float)
for r in rows:
    if r["units"] == "":
        continue
    pairs[(r["region"], r["product"])] += float(r["units"])
for key in sorted(pairs):
    print(key, pairs[key])
# → ('East', 'Gadget') 8.0
# → ('East', 'Widget') 12.0
# → ('North', 'Widget') 4.0
# → ('South', 'Gadget') 2.0
# → ('South', 'Widget') 8.0
# → ('West', 'Gadget') 9.0
# → ('West', 'Widget') 11.0
```

tuple ကို key အဖြစ် သုံးနိုင်သည့်အတွက် အုပ်စုနှစ်ခု (region, product) ကို
dict တစ်ခုတည်းဖြင့် ကိုင်တွယ်နိုင်သည်။ ဤသည်မှာ pandas ၏ MultiIndex နှင့်
ညီသည်။ ကွာခြားချက်မှာ pandas တွင် ရလဒ်သည် DataFrame ဖြစ်ပြီး ဤတွင်
dict ဖြစ်သည်။ histogram ကဲ့သို့ binning ကို stdlib ဖြင့် ရေးလျှင် အနိမ့်ဆုံး
တန်ဖိုးမှ စ၍ bin အကျယ်ကို တွက်ပြီး အညွှန်း တစ်ခုစီကို တွက်ရသည်။
`np.histogram` နှင့် `plt.hist` သည် ထို အလုပ်ကို C အဆင့်တွင် လုပ်ပေးသည်။
အစွန်း တန်ဖိုး တိတိကျကျ ကျသည့် အခါ အညွှန်း ကျော်လွန်မှု (`IndexError`)
ဖြစ်နိုင်သည့်အတွက် ကိုယ်တိုင် ရေးလျှင် အညွှန်းကို ကန့်သတ်ရသည်။

## 5. အဆင့် ၃ — Advanced: အစွန်း အခြေအနေ နှင့် ကုန်ကျစရိတ်

ဤအဆင့်က ဖြေသည့် မေးခွန်းမှာ "ဤ code သည် ဘယ်အခါ မှားသနည်း၊ ဘာကြောင့်
မှားသနည်း" ဖြစ်သည်။ Core အခန်း၏ ဥပမာများသည် သန့်ရှင်းသည့် data ဖြင့်
အလုပ်လုပ်သည်။ လက်တွေ့ data တွင် ကွက်လပ်၊ dtype မတူမှု၊ index ထပ်နေမှု
စသည်တို့ ပါလာသည်။

### 5.1 view နှင့် copy

ndarray ၏ slice သည် **view** ဖြစ်သည်။ memory အသစ် မခွဲပါ။ ထို့ကြောင့် slice
ကို ပြင်လျှင် မူလ array ပါ ပြောင်းသည်။ `base` attribute က ထို ဆက်စပ်မှုကို
ပြသည်။

```python
try:
    import numpy as np
except ImportError:
    raise SystemExit("NumPy မရှိပါ — python3 -m pip install numpy")
arr = np.arange(10)
view = arr[2:6]
view[0] = -1
print(arr.tolist())
print(view.base is arr)
safe = arr[2:6].copy()
safe[0] = -99
print(arr.tolist())
print(safe.base is None)
# → [0, 1, -1, 3, 4, 5, 6, 7, 8, 9]
# → True
# → [0, 1, -1, 3, 4, 5, 6, 7, 8, 9]
# → True
```

`view.base is arr` သည် `True` ဖြစ်သည်။ `copy()` ဖြင့် ခွဲထားသည့် array ၏
`base` မှာ `None` ဖြစ်သည်။ **boolean indexing နှင့် fancy indexing သည်
view မဟုတ်ပါ။** `arr[arr > 5]` သည် copy အသစ် ဖန်တီးသည့်အတွက်
`arr[arr > 5][0] = 0` ဟု ရေးလျှင် မူလ array မပြောင်းပါ။

`mask = arr > 5` ဖြင့် mask ကို သီးခြား သိမ်းပြီး `arr[mask] = 0` ဟု
ရေးလျှင် မူလ array ပြောင်းသည်။ ထို့ကြောင့် "ပြင်လိုလျှင် mask ကို တိုက်ရိုက်
index အဖြစ် ပေးရမည်" ဟု မှတ်ထားရသည်။

### 5.2 dtype ကူးပြောင်းမှု ထောင်ချောက်

`int8` သည် `-128` မှ `127` အထိ သာ ဆံ့သည်။ ကျော်လျှင် overflow ဖြစ်ပြီး
error မပေးဘဲ လှည့်ပတ် (wrap) သွားသည်။

```python
try:
    import numpy as np
except ImportError:
    raise SystemExit("NumPy မရှိပါ — python3 -m pip install numpy")
small = np.array([120, 127], dtype="int8")
print((small + 1).tolist())
print((small + 1).dtype)
big = np.array([120, 127], dtype="int64")
print((big + 1).tolist())
# → [121, -128]
# → int8
# → [121, 128]
```

`127 + 1` သည် `-128` ဖြစ်သွားသည်။ ဤသည်မှာ C ၏ integer overflow ဖြစ်သည်။
NumPy သည် ဤအခြေအနေတွင် warning မပေးပါ။ ထို့ကြောင့် ကိန်း အနည်းငယ်သာ
ပါသည့် data အတွက် `int8`/`int16` ကို သုံးလျှင် အန္တရာယ် ရှိသည်။
သို့သော် memory သက်သာမှုသည် အကျိုးရှိသည်။ `int16` သည် `int64` ၏
လေးပုံတစ်ပုံ ဖြစ်သည်။

pandas တွင် `NaN` ပါသည့် float ကော်လံကို `astype(int)` ဖြင့် ပြောင်းလျှင်
error ဖြစ်သည်။

```python
try:
    import pandas as pd
except ImportError:
    raise SystemExit("pandas မရှိပါ — python3 -m pip install pandas")
df = pd.read_csv("sales.csv")
try:
    df["units"].astype(int)
except ValueError as exc:
    print(type(exc).__name__, "→", exc)
print(df["units"].fillna(0).astype(int).head(3).tolist())
print(df["units"].astype("Int64").tolist())
# → IntCastingNaNError → Cannot convert non-finite values (NA or inf) to integer. Replace or remove non-finite values or cast to an integer type that supports these values (e.g. 'Int64')
# → [10, 5, 3]
# → [10, 5, 3, 1, 9, 2, <NA>, 8, 6, 5, 3, 2]
```

error စာသားတွင် "non-finite values" ဟု ပြသည်။ `NaN` သည် finite မဟုတ်ပါ။
ဖြေရှင်းနည်း နှစ်ခု ရှိသည် — `fillna` ဖြင့် အရင် ဖြည့်ခြင်း၊ သို့မဟုတ်
`Int64` (စာလုံးကြီး I) ကဲ့သို့ nullable dtype ကို သုံးခြင်း။ `Int64` သည်
`<NA>` ကို ခွင့်ပြုသည်။ ထို့ကြောင့် `astype(int)` မဟုတ်ဘဲ `astype("Int64")`
ဖြစ်သည်။

ကော်လံ တစ်ခုတွင် ကိန်းနှင့် စာသား ရောနေလျှင် dtype သည် `object` ဖြစ်လာပြီး
ပေါင်းခြင်း၊ ပျမ်းမျှ တွက်ခြင်း မလုပ်နိုင်တော့ပါ။

```python
try:
    import pandas as pd
except ImportError:
    raise SystemExit("pandas မရှိပါ — python3 -m pip install pandas")
mixed = pd.Series([1, 2, "3"])
print(mixed.dtype)
print(pd.to_numeric(mixed, errors="coerce").tolist())
print(pd.to_numeric(mixed, errors="coerce").dtype)
# → object
# → [1, 2, 3]
# → int64
```

`pd.to_numeric` သည် စာသားကို ကိန်းအဖြစ် ပြောင်းသည်။ `errors="coerce"` ပေးလျှင်
မပြောင်းနိုင်သည့် တန်ဖိုးကို `NaN` ဖြစ်စေသည်။ `errors="raise"` ပေးလျှင် error
ပေးသည်။ CSV ဖတ်ပြီးနောက် "ကိန်း ကော်လံ ဖြစ်သင့်သည်" ဟု သံသယ ရှိလျှင်
ဤ function ကို အရင် စမ်းရသည်။

### 5.3 NaN ၏ သဘောတရား

`NaN` သည် "ကိန်း မဟုတ်" ဟု အဓိပ္ပာယ် ရသည့် float တန်ဖိုး ဖြစ်သည်။
`np.nan == np.nan` သည် `False` ဖြစ်သည်။ ထို့ကြောင့် NaN ကို စစ်ရန် `==` ကို
မသုံးရပါ။ `pd.isna` သို့မဟုတ် `np.isnan` ကို သုံးရသည်။

```python
try:
    import pandas as pd
    import numpy as np
except ImportError:
    raise SystemExit("pandas မရှိပါ — python3 -m pip install pandas")
s = pd.Series([1.0, np.nan, 3.0])
print(s.sum(), s.mean(), s.min(), s.count(), len(s))
print(s.isna().tolist())
print(pd.Series([np.nan, np.nan]).sum())
print(pd.Series([np.nan, np.nan]).min())
# → 4.0 2.0 1.0 2 3
# → [False, True, False]
# → 0.0
# → nan
```

`sum` သည် `NaN` ကို ချန်လှပ်သည်။ ထို့ကြောင့် `sum` သည် `4.0` ဖြစ်သည်။
သို့သော် **အားလုံး NaN ဖြစ်လျှင် `sum` သည် `0.0`** ပြန်ပေးသည်။ `min`/`max`/
`mean` ကဲ့သို့ တွက်ချက်မှုများကမူ `nan` ပြန်ပေးသည်။ `count` သည် မကွက်လပ်
အရေအတွက် (`2`) ဖြစ်ပြီး `len` သည် စုစုပေါင်း (`3`) ဖြစ်သည်။ ဤကွာခြားချက်ကို
အစီရင်ခံစာ တွက်ရာတွင် မှားတတ်သည်။ "ပေါင်းလဒ် သုည" နှင့် "ပေါင်းလဒ်
မသိ" သည် မတူပါ။

```python
try:
    import pandas as pd
    import numpy as np
except ImportError:
    raise SystemExit("pandas မရှိပါ — python3 -m pip install pandas")
s2 = pd.Series([1.0, np.nan, np.nan, 4.0])
print(s2.ffill().tolist())
print(s2.bfill().tolist())
print(s2.interpolate().tolist())
print(s2.fillna(s2.median()).tolist())
# → [1.0, 1.0, 1.0, 4.0]
# → [1.0, 4.0, 4.0, 4.0]
# → [1.0, 2.0, 3.0, 4.0]
# → [1.0, 2.5, 2.5, 4.0]
```

`ffill` သည် ရှေ့တန်ဖိုးကို ဆွဲယူသည်။ `bfill` သည် နောက်တန်ဖိုးကို ဆွဲယူသည်။
`interpolate` သည် မျဉ်းဖြောင့် ခန့်မှန်းသည်။ `median` ဖြင့် ဖြည့်ခြင်းသည်
အစွန်းပိုင်း တန်ဖိုး (outlier) ရှိသည့် data အတွက် `mean` ထက် ပိုသင့်တင့်သည်။
ဤနည်းလမ်း အားလုံးသည် "ခန့်မှန်းချက်" ဖြစ်ပြီး မူလ တန်ဖိုး မဟုတ်ပါ။

### 5.4 index alignment နှင့် ထပ်နေသည့် index

Series နှစ်ခု ပေါင်းလျှင် label အလိုက် ချိန်ညှိသည်ကို Core အခန်းတွင် ပြခဲ့သည်။
index ထပ်နေလျှင် ရလဒ်သည် ပိုရှုပ်သည်။

```python
try:
    import pandas as pd
except ImportError:
    raise SystemExit("pandas မရှိပါ — python3 -m pip install pandas")
s = pd.Series([1, 2, 3], index=["a", "a", "b"])
print(s.loc["a"].tolist())
try:
    s.reindex(["a", "b", "c"])
except ValueError as exc:
    print(type(exc).__name__, "→", exc)
t = pd.Series([1, 2, 3], index=["a", "b", "c"])
print(t.reindex(["a", "b", "d"]).tolist())
print(s.reset_index(drop=True).tolist())
# → [1, 2]
# → ValueError → cannot reindex on an axis with duplicate labels
# → [1.0, 2.0, nan]
# → [1, 2, 3]
```

`s.loc["a"]` သည် အတန်း နှစ်ခု ပြန်ပေးသည်။ ထို့ကြောင့် ရလဒ်သည် scalar
မဟုတ်ဘဲ Series ဖြစ်သည်။ label ထပ်နေသည့် index တွင် `reindex` ကို ခေါ်လျှင်
pandas သည် `ValueError` ပေးသည် — မည်သည့် အတန်းကို ရွေးရမည်ကို
မဆုံးဖြတ်နိုင်ပါ။ label မထပ်သည့် Series တွင် `reindex` သည် တောင်းဆိုသည့်
label မရှိလျှင် `NaN` ဖြည့်သည်။ `reset_index(drop=True)` သည် label ကို
ဖျက်ပြီး `0..n-1` ဖြင့် အစားထိုးသည်။ merge မလုပ်ခင် ဤအလုပ်ကို လုပ်ထားလျှင်
"key ထပ်" ပြဿနာ အများစု ပျောက်သည်။

### 5.5 chained assignment နှင့် Copy-on-Write

pandas 3.0 မှစ၍ Copy-on-Write သည် အမြဲ ဖွင့်ထားသည်။ ထို့ကြောင့်
`df[mask]["col"] = value` ကဲ့သို့ ကွင်းနှစ်ဆင့် ရေးခြင်း (chained assignment)
သည် **မူလ DataFrame ကို မပြောင်းပါ**။ pandas သည် သတိပေးချက်
(`ChainedAssignmentError`) ထုတ်သည်။

`df[df["a"] > 1]["b"] = 0` သည် ဘာ မှ မပြောင်းပါ။ `df.loc[df["a"] > 1, "b"] = 0`
ကဲ့သို့ `loc` ဖြင့် တစ်လှမ်းတည်း ရေးမှသာ ပြောင်းသည်။ ဤသည်မှာ pandas 3 ၏
အရေးကြီးဆုံး အပြောင်းအလဲ ဖြစ်သည်။ ဟောင်းသည့် code များတွင် chained
assignment ရှိနေလျှင် တိတ်ဆိတ်စွာ အလုပ်မလုပ်တော့ပါ။

### 5.6 groupby ၏ အစီအစဉ် နှင့် ကုန်ကျစရိတ်

groupby သည် မူလအားဖြင့် အုပ်စုများကို key အလိုက် စီသည်။ `sort=False`
ပေးလျှင် ပထမ တွေ့သည့် အစီအစဉ်အတိုင်း ထားသည်။

```text
split            sum     combine
 East 10,3,2,5    20
 West 5,9,6       20      East  20
 North 1,3         4  --> North  4
 South 8,2        10      South 10
                          West  20
```

**Figure 5 — groupby ၏ သုံးဆင့် — split, apply, combine**

ပုံရှင်းလင်းချက်။ ပထမကော်လံတွင် အတန်းများကို `region` တန်ဖိုးအလိုက်
အုပ်စု လေးခုအဖြစ် ခွဲထားသည်။ ဤအဆင့်တွင် data ကို ရွှေ့ခြင်း မရှိပါ။
အတန်း တစ်ခုစီသည် မည်သည့် အုပ်စုတွင် ပါသည်ကို မှတ်ထားရုံ ဖြစ်သည်။
ဒုတိယကော်လံတွင် အုပ်စုတစ်ခုစီ၏ တန်ဖိုးများကို `sum` ဖြင့် ပေါင်းသည်။
`East` သည် အတန်း လေးခု ရှိပြီး ပေါင်းလဒ်မှာ `20` ဖြစ်သည်။ `North` တွင်
ကွက်လပ် တစ်ခု ပါသည့်အတွက် အတန်း နှစ်ခုကိုသာ ပေါင်းသည်။ တတိယကော်လံတွင်
ရလဒ် လေးခုကို အုပ်စု key အလိုက် စီပြီး ဇယားတစ်ခု ပြန်တည်ဆောက်သည်။
ဤအဆင့်သည် "combine" ဖြစ်သည်။ ရလဒ်၏ index သည် အုပ်စု key ဖြစ်လာသည်ကို
ပုံက ပြသည်။ အုပ်စု အရေအတွက် များလာလျှင် ဤအဆင့်သုံးဆင့်သည် dict
တစ်ခုဖြင့် အုပ်စုဖွဲ့ခြင်းနှင့် တူညီသည်။ ကွာခြားချက်မှာ pandas သည်
ကော်လံ dtype နှင့် index ကို ထိန်းသိမ်းပေးခြင်း ဖြစ်သည်။

ကုန်ကျစရိတ် အနေဖြင့် groupby သည် အတန်း တစ်ခုစီကို တစ်ကြိမ် ဖတ်ပြီး
hash table တွင် ထည့်သည်။ ထို့ကြောင့် O(n) ဖြစ်သည်။ အုပ်စု အရေအတွက် k
အတွက် memory သည် O(k) ဖြစ်သည်။ စီခြင်း (`sort=True`) ကို ဖွင့်ထားလျှင်
O(k log k) ထပ်တိုးသည်။ အတန်း သန်းချီ ရှိလျှင် `sort=False` ပေးခြင်းဖြင့်
အချိန် အနည်းငယ် သက်သာသည်။

### 5.7 merge ၏ ထောင်ချောက် သုံးခု

```python
try:
    import pandas as pd
except ImportError:
    raise SystemExit("pandas မရှိပါ — python3 -m pip install pandas")
a = pd.DataFrame({"k": [1, 2], "v": [1, 2]})
b = pd.DataFrame({"k": ["1", "2"], "w": [3, 4]})
try:
    pd.merge(a, b, on="k")
except ValueError as exc:
    print(type(exc).__name__, "→", str(exc).split(".")[0])
x = pd.DataFrame({"k": ["A", "A"], "v": [1, 2]})
y = pd.DataFrame({"k": ["A", "A", "A"], "w": [1, 2, 3]})
print(pd.merge(x, y, on="k").shape)
try:
    pd.merge(x, y, on="k", validate="one_to_one")
except Exception as exc:
    print(type(exc).__name__, "→", str(exc).splitlines()[0])
# → ValueError → You are trying to merge on int64 and str columns for key 'k'
# → (6, 3)
# → MergeError → Merge keys are not unique in either left or right dataset; not a one-to-one merge.
```

ပထမ ထောင်ချောက်မှာ key ၏ dtype မတူခြင်း ဖြစ်သည်။ တစ်ဖက်တွင် `int64`၊
အခြားတစ်ဖက်တွင် `str` ဖြစ်လျှင် pandas သည် error ပေးသည်။ ဤသည်မှာ
ကောင်းသည့် အပြုအမူ ဖြစ်သည်။ မပေးလျှင် တိတ်ဆိတ်စွာ အတန်း သုည ရလာမည်။
CSV ဖတ်ပြီးနောက် key ကော်လံကို `astype(str)` ဖြင့် ညှိထားခြင်းသည်
လက်တွေ့ အကောင်းဆုံး နည်းလမ်း ဖြစ်သည်။ ဒုတိယ ထောင်ချောက်မှာ key ထပ်ခြင်း
ဖြစ်သည်။ ဘယ်ဖက် နှစ်ခု၊ ညာဖက် သုံးခု ဖြစ်လျှင် ရလဒ်သည် အတန်း ခြောက်ခု
ဖြစ်လာသည် (`2 × 3`)။ ဤသည်မှာ cartesian ပွားခြင်း ဖြစ်သည်။ အတန်း
သန်းချီ ရှိသည့် ဇယားတွင် ဤအခြေအနေသည် memory ကို ဖောင်းပွစေသည်။
တတိယ ထောင်ချောက်ကို `validate` ဖြင့် ကာကွယ်သည်။
`validate="one_to_one"` ပေးလျှင် key ထပ်နေသည်ကို တွေ့သည်နှင့် error ပေးသည်။
`"many_to_one"`၊ `"one_to_many"` စသည်လည် ရှိသည်။ production code တွင်
`validate` ကို ထည့်ထားခြင်းသည် အကောင်းဆုံး လေ့လာရည်ညွှန်း ဖြစ်သည်။

### 5.8 loc/iloc ၏ အစွန်း အခြေအနေ

```python
try:
    import pandas as pd
except ImportError:
    raise SystemExit("pandas မရှိပါ — python3 -m pip install pandas")
df = pd.read_csv("sales.csv")
print(df.iloc[-1].tolist()[:2])
print(df.loc[0:1].shape, df.iloc[0:1].shape)
try:
    df["Unit"]
except KeyError as exc:
    print("KeyError:", exc)
try:
    df.iloc[99]
except IndexError as exc:
    print("IndexError:", exc)
# → ['South', 'Gadget']
# → (2, 4) (1, 4)
# → KeyError: 'Unit'
# → IndexError: single positional indexer is out-of-bounds
```

`iloc[-1]` သည် နောက်ဆုံး အတန်းကို ပေးသည် (Python list နှင့် တူသည်)။
`loc` သည် slice အဆုံးကို ပါ ထည့်သည့်အတွက် `df.loc[0:1]` တွင် အတန်း နှစ်ခု
ပါသည်။ `iloc[0:1]` တွင် တစ်ခု သာ ပါသည်။ `KeyError` သည် ကော်လံအမည်
မတွေ့သည့် အခါ ဖြစ်ပြီး စာသားတွင် အမည်ကို တိုက်ရိုက် ပြသည်။
`IndexError` သည် အတန်း အရေအတွက် ကျော်လွန်သည့် အခါ ဖြစ်သည်။
`"single positional indexer is out-of-bounds"` ဟု ပြသည့်အတွက် `iloc` နှင့်
ဆိုင်သည်ကို ချက်ချင်း သိနိုင်သည်။

## 6. အဆင့် ၄ — Expert: memory, တိုင်းတာမှု နှင့် production

ဤအဆင့်က ဖြေသည့် မေးခွန်းမှာ "ဤ library က တွင်းအတွင်း ဘယ်လို အလုပ်လုပ်သနည်း၊
ဘယ်အချိန် ရွေးချယ်မှု မှားသနည်း" ဖြစ်သည်။ ဤအခန်း၏ ကိန်းဂဏန်း အားလုံးကို
ဤစက်တွင် `timeit` နှင့် `tracemalloc` ဖြင့် တိုက်ရိုက် တိုင်းထားသည်။

### 6.1 buffer, strides နှင့် contiguity

ndarray သည် တစ်ခုတည်းသော memory buffer တစ်ခုကို ကိုင်ထားသည်။ အတန်း/ကော်လံ
အညွှန်းကို `strides` ဖြင့် တွက်သည်။ `strides` သည် အတိုင်းအတာ တစ်ခုစီတွင်
တစ်လှမ်း ရွှေ့လျှင် ဘယ် byte ရွေ့ရမည်ကို ပြသည်။

```python
try:
    import numpy as np
except ImportError:
    raise SystemExit("NumPy မရှိပါ — python3 -m pip install numpy")
a = np.arange(6).reshape(2, 3)
print(a.tolist())
print(a.strides, a.itemsize, a.flags["C_CONTIGUOUS"])
print(a.T.tolist())
print(a.T.strides, a.T.flags["C_CONTIGUOUS"], a.T.base is a)
# → [[0, 1, 2], [3, 4, 5]]
# → (24, 8) 8 True
# → [[0, 3], [1, 4], [2, 5]]
# → (8, 24) False False
```

`a` ၏ strides မှာ `(24, 8)` ဖြစ်သည်။ `int64` သည် 8 byte ဖြစ်သည့်အတွက်
ကော်လံ တစ်ခု ရွှေ့လျှင် 8 byte၊ အတန်း တစ်ခု ရွှေ့လျှင် `3 × 8 = 24` byte
ရွေ့သည်။ transpose လုပ်လျှင် data ကို ရွှေ့ခြင်း မရှိပါ။ strides ကို
`(8, 24)` ဟု လဲလိုက်ရုံ ဖြစ်သည်။ ထို့ကြောင့် `a.T` သည် view ဖြစ်ပြီး
C-contiguous မဟုတ်တော့ပါ။ ဆက်တိုက် မဟုတ်သည့် array တွင် C loop သည်
memory ကို ခုန်ခုန် ဖတ်ရသည့်အတွက် နှေးသည်။ `np.ascontiguousarray(a.T)`
ဖြင့် မိတ္တူ အသစ် ဖန်တီးလျှင် ပြန်မြန်လာသည်။

### 6.2 တိုင်းတာမှု — memory နှင့် အမြန်နှုန်း

`tracemalloc` ဖြင့် တိုင်းလျှင် ကိန်း တစ်သန်းအတွက် list သည် peak `40.4 MB`
ဖြစ်ပြီး `int64` ndarray သည် `8.0 MB` ဖြစ်သည် — အဆ ငါးခု ကွာသည်။
list တွင် တန်ဖိုး တစ်ခုစီအတွက် object header နှင့် pointer ပါသည့်အတွက် ဖြစ်သည်။
pandas သည် dtype တူသည့် ကော်လံများကို block တစ်ခုတည်းတွင် စုသိမ်းသည်
(BlockManager)။ `memory_usage(deep=True)` ဖြင့် စာသား ကော်လံ၏ အမှန် memory
ကို ကြည့်ရသည်။

pandas သည် အမြဲ ပိုမြန်သည်ဟု ဆိုနိုင်မည် မဟုတ်ပါ။ အတန်း အနည်းငယ်သာ
ရှိလျှင် pandas ၏ object ဖန်တီးမှု ကုန်ကျစရိတ်က ကြီးသည်။ အတန်း ၁၂ ခုရှိ
`sales.csv` တွင် `groupby("region")["units"].sum()` သည် `102.7 µs` ကြာပြီး
`defaultdict(float)` ဖြင့် ကိုယ်တိုင် ရေးသည့် loop သည် `11.6 µs` ကြာသည်။
အတန်း ၂၀၀,၀၀၀ ရှိ ဒေတာတွင် အတန်းလိုက် ကွာခြားချက် ပြောင်းသွားသည် —
groupby သည် `1.8 ms`၊ loop သည် `7.0 ms` ဖြစ်သည်။ ဆိုသည်မှာ အတန်း
အရေအတွက် တစ်သိန်းခန့်တွင် လမ်းကြောင်း လဲသွားသည်။ `df["v"].sum()` သည်
`0.06 ms` ဖြစ်ပြီး Python ၏ `sum()` သည် `1.0 ms` ဖြစ်သည်။

| အလုပ် | pandas / NumPy | stdlib | ရွေးချယ်ရမည့် အခြေအနေ |
|---|---|---|---|
| column တစ်ခု ပေါင်းခြင်း | `s.sum()` | `sum(list)` | အတန်း များလျှင် pandas |
| အုပ်စုဖွဲ့ ပေါင်းခြင်း | `groupby().sum()` | `defaultdict` loop | အတန်း ၁ သိန်း အထက် pandas |
| CSV ဖတ်ခြင်း | `read_csv` | `csv.DictReader` | ကော်လံ ရွေးချယ်မှု၊ dtype လိုအပ်လျှင် pandas |
| ကွက်လပ် ကိုင်တွယ်ခြင်း | `isna`, `fillna` | ကိုယ်တိုင် စစ်ခြင်း | ကွက်လပ် ရှိလျှင် pandas |
| ဂရပ် ဆွဲခြင်း | `matplotlib` | မရှိပါ | ဂရပ် လိုအပ်လျှင် မဖြစ်မနေ library |

### 6.3 production ပုံစံ — chunked read နှင့် အုပ်စု စုစည်းမှု

ဖိုင် ကြီး (GB ချီ) ကို memory ထဲ တစ်ခါတည်း မဖတ်နိုင်ပါ။ `chunksize` ပေးလျှင်
`read_csv` သည် အတန်း အုပ်စု တစ်ခုစီကို DataFrame အဖြစ် အလှည့်ကျ ပေးသည်။

```python
try:
    import pandas as pd
except ImportError:
    raise SystemExit("pandas မရှိပါ — python3 -m pip install pandas")
totals = {}
chunks = 0
for chunk in pd.read_csv("sales.csv", usecols=["region", "units"],
                         dtype={"region": "str", "units": "float64"},
                         chunksize=5):
    chunks += 1
    for key, value in chunk.groupby("region")["units"].sum().items():
        totals[key] = totals.get(key, 0.0) + value
print(chunks)
print({k: round(v, 3) for k, v in sorted(totals.items())})
# → 3
# → {'East': 20.0, 'North': 4.0, 'South': 10.0, 'West': 20.0}
```

ရလဒ်သည် တစ်ခါတည်း ဖတ်သည့် `groupby(...).sum()` နှင့် တူသည်။ `usecols` ဖြင့်
မလိုအပ်သည့် ကော်လံကို မ ဖတ်ခြင်း၊ `dtype` ကို ကြိုတင် သတ်မှတ်ခြင်း၊
chunk တွင် မပါသည့် အုပ်စု မပျောက်စေရန် `totals.get(key, 0.0)` ဖြင့်
စုစည်းခြင်း တို့ကို သတိထားရသည်။

## 7. နှိုင်းယှဉ်ဇယား

| အချက် | ndarray | Series | DataFrame |
|---|---|---|---|
| အတိုင်းအတာ | တစ်ခု သို့ တစ်ခုထက် ပို | တစ်ခု | နှစ်ခု |
| label | မရှိ (ကိန်း အညွှန်း သာ) | index ရှိ | index နှင့် columns ရှိ |
| dtype | တစ်မျိုးတည်း | တစ်မျိုးတည်း | ကော်လံ အလိုက် ကွာ |
| ကွက်လပ် | `np.nan` ဖြင့် ကိုယ်တိုင် | `NaN` ကို သိ | `NaN` ကို သိ |
| အဓိက အသုံး | ကိန်း အစုအဝေး | ကော်လံ တစ်ခု | ဇယား |

## 8. မည်သည့် အဆင့်ကို ဘယ်အချိန် သုံးရမည်

- နေ့စဉ် အလုပ်တွင် Core အခန်း၏ လမ်းကြောင်းအတိုင်း လုပ်ရသည် —
  `read_csv` → `isnull`/`fillna` → `groupby`/`agg` → `to_csv` (သို့) ဂရပ်။
- error တက်လျှင် Advanced အခန်းကို ပြန်ဖတ်ရသည်။ dtype မတူမှု၊ index ထပ်
  နေမှု၊ view/copy ပြဿနာ သုံးခုသည် error အများစု၏ အရင်းအမြစ် ဖြစ်သည်။
- ဖိုင် ကြီး၊ memory ကန့်သတ်ချက် (သို့) အမြန်နှုန်း ပြဿနာ ရှိလျှင် Expert
  အခန်း၏ chunked read နှင့် တိုင်းတာမှု နည်းလမ်းကို သုံးရသည်။

## 9. အမှားများ နှင့် သတိပြုရန်

- **`df["Age"]` နှင့် `df[["Age"]]` ကို မခွဲခြားခြင်း။** ပထမက Series၊
  ဒုတိယက DataFrame ဖြစ်သည်။ Series တွင် `to_csv` မရှိပါ။
- **`loc` နှင့် `iloc` ကို ရောနှောခြင်း။** `loc` သည် label၊ `iloc` သည်
  position ဖြစ်သည်။ `loc` ၏ slice သည် အဆုံးကို ပါ ထည့်သည်။
- **ကွက်လပ်ကို မကိုင်တွယ်ဘဲ တွက်ခြင်း။** `mean()` က ချန်လှပ်သော်လည်း
  အားလုံး ကွက်လပ်ဖြစ်လျှင် `sum()` သည် `0` ပြန်ပေးသည်။
- **`inplace=True` နှင့် ပြန်ပေးသည့် တန်ဖိုးကို ရောခြင်း။**
  `df = df.drop(..., inplace=True)` လျှင် `df` သည် `None` ဖြစ်သွားသည်။
- **CSV ကို dtype မသတ်မှတ်ဘဲ ဖတ်ခြင်း။** ကွက်လပ် ပါလျှင် ကိန်း ကော်လံသည်
  `float64` ဖြစ်လာပြီး `astype(int)` လုပ်လျှင် error ဖြစ်သည်။

## 10. ကိုယ်တိုင် စစ်ဆေးရန် မေးခွန်း

1. **(Beginner)** ndarray ၏ `shape` နှင့် `size` ကွာခြားချက်ကို ပြောပါ။
   *အဖြေ:* `shape` သည် အတိုင်းအတာတစ်ခုစီ၏ အရေအတွက် ဖြစ်သည်။ `size` သည်
   စုစုပေါင်း တန်ဖိုး အရေအတွက် ဖြစ်သည်။ `(2, 3)` ၏ `size` မှာ `6` ဖြစ်သည်။*
2. **(Beginner)** Series နှင့် DataFrame ၏ ကွာခြားချက်ကို ပြောပါ။
   *အဖြေ:* Series သည် အတိုင်းအတာ တစ်ခု၊ DataFrame သည် အတိုင်းအတာ နှစ်ခု
   ရှိသည်။ DataFrame ၏ ကော်လံတစ်ခုသည် Series ဖြစ်သည်။*
3. **(Core)** `df.groupby("Region")["Sales"].mean()` သည် ဘာကို ပြန်ပေးသနည်း။
   *အဖြေ:* ဒေသတစ်ခုစီ၏ ပျမ်းမျှ `Sales` ပါသည့် Series ကို ပြန်ပေးသည်။
   index သည် ဒေသအမည် ဖြစ်သည်။*
4. **(Core)** `how="outer"` merge တွင် ဘာဖြစ်သနည်း။
   *အဖြေ:* နှစ်ဖက်စလုံး၏ key အားလုံး ပါသည်။ မတွေ့သည့် ဖက်တွင် `NaN`
   ဖြည့်သည်။*
5. **(Core)** pandas မရှိလျှင် အုပ်စုလိုက် ပျမ်းမျှကို မည်သို့ တွက်နိုင်သနည်း။
   *အဖြေ:* `defaultdict(list)` ဖြင့် အုပ်စုဖွဲ့ပြီး `statistics.mean` ဖြင့်
   အုပ်စုတစ်ခုစီ၏ ပျမ်းမျှကို တွက်နိုင်သည်။*
6. **(Advanced)** `arr[1:4]` ကို ပြင်လျှင် `arr` ပြောင်းသနည်း။ `arr[arr > 2]`
   ကို ပြင်လျှင် ဘာဖြစ်သနည်း။
   *အဖြေ:* ပထမသည် view ဖြစ်သည့်အတွက် `arr` ပြောင်းသည်။ ဒုတိယသည် copy
   ဖြစ်သည့်အတွက် `arr` မ ပြောင်းပါ။*
7. **(Advanced)** key နှစ်ခုလုံးတွင် ထပ်နေလျှင် merge ရလဒ်သည် ဘာဖြစ်သနည်း။
   *အဖြေ:* အတန်းများ ပွားလာသည် (cartesian)။ ဘယ်ဖက် ၂ ခု၊ ညာဖက် ၃ ခု ဖြစ်လျှင်
   အတန်း ၆ ခု ရသည်။*
8. **(Expert)** အတန်း ၁၂ ခုတွင် `groupby` ထက် `defaultdict` က ပိုမြန်သည်။
   အဘယ်ကြောင့်နည်း။ *အဖြေ:* pandas သည် object ဖန်တီးမှု နှင့် index စီစဉ်မှုအတွက်
   ကုန်ကျစရိတ် ရှိသည်။ အတန်း နည်းလျှင် ထို ကုန်ကျစရိတ်က ကြီးသည်။*

## 11. အနှစ်ချုပ်

- ndarray သည် dtype တူညီသည့် ကိန်းများကို တစ်ခုတည်းသော memory block တွင်
  သိမ်းသည်။ ထို့ကြောင့် vectorized တွက်ချက်မှုသည် C အဆင့်တွင် ပြီးသည်။
- Series သည် index ပါသည့် ကော်လံ တစ်ခု၊ DataFrame သည် ဇယား ဖြစ်ပြီး
  `df["c"]` နှင့် `df[["c"]]` ကို ခွဲခြားရသည်။ groupby သည် split, apply,
  combine သုံးဆင့် ဖြစ်သည်။
- ကွက်လပ် တန်ဖိုးကို `isnull`/`isna` ဖြင့် ရှာပြီး `fillna`/`dropna` ဖြင့်
  ကိုင်တွယ်သည်။ ဂရပ်အတွက် matplotlib နှင့် seaborn ကို သုံးပြီး server တွင်
  `Agg` backend လိုသည်။
- library မရှိလျှင် `csv`, `statistics`, `defaultdict` ဖြင့် တူညီသည့်
  ရလဒ်ကို ရနိုင်သည်။ ကွက်လပ် ကိုင်တွယ်မှုကို ကိုယ်တိုင် ရေးရသည်။
