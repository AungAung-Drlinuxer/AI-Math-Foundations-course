# Module 15 — Memory Management

Python တွင် object တစ်ခုကို ဖန်တီးပြီးနောက် ၎င်း၏ memory သည် မည်သည့်အချိန်တွင်
ပြန်လည် ရရှိသနည်း။ ဤ module သည် ထိုမေးခွန်းကို အဆင့်လေးဆင့်ဖြင့် ဖြေသည်။
ပထမအဆင့်တွင် အမည် (name) နှင့် object ကို ခွဲခြားသည်။ ဒုတိယအဆင့်တွင်
reference counting ဖြင့် object ပျက်သည့် အစီအစဉ်ကို လိုက်ကြည့်သည်။
တတိယအဆင့်တွင် garbage collector ၏ generation စနစ် နှင့် `__del__` ၏
ထောင်ချောက်များကို ဆွေးနွေးသည်။ စတုတ္ထအဆင့်တွင် CPython ၏ object header၊
small-object allocator နှင့် `tracemalloc` ဖြင့် တိုင်းတာခြင်းသို့ ရောက်သည်။

## 0. ဤ module ကို မည်သို့ ဖတ်ရမည်

အခန်းတစ်ခုစီသည် ရှေ့အခန်း၏ အသိဖြင့် တည်ဆောက်ထားသည်။ မိမိ အခြေအနေနှင့်
ကိုက်ညီသည့် အခန်းမှ စတင်ဖတ်နိုင်သည်၊ သို့သော် အခန်း 4 မှ 6 အထိတွင်
ပါသည့် ဂဏန်းများကို နားလည်ရန် အခန်း 2 နှင့် 3 ကို ကျော်မဖတ်သင့်ပါ။

| အဆင့် | အခန်း | ရရှိမည့် စွမ်းရည် | ခန့်မှန်း အချိန် |
|---|---|---|---|
| Beginner | အခန်း 2 | အမည် နှင့် object ကို ခွဲခြားနိုင်ခြင်း၊ `is` နှင့် `==` ကို မှန်ကန်စွာ သုံးနိုင်ခြင်း | ၂၅ မိနစ် |
| Core | အခန်း 3 | `sys.getrefcount`၊ `del`၊ cycle၊ `gc.collect()`၊ mutable default ကို ကိုင်တွယ်နိုင်ခြင်း | ၉၀ မိနစ် |
| Advanced | အခန်း 4 | generation စနစ်၊ `gc.garbage`၊ `__del__` ၏ ဘေးထွက်ဆိုးကျိုး၊ traceback cycle | ၇၅ မိနစ် |
| Expert | အခန်း 5 | object header၊ small-object allocator၊ `tracemalloc` ဖြင့် တိုင်းတာခြင်း၊ production ပုံစံ | ၉၀ မိနစ် |

အခန်း 6 မှ 10 အထိတွင် နှိုင်းယှဉ်ဇယား၊ ရွေးချယ်သည့် လမ်းညွှန်၊ အမှားစာရင်း၊
ကိုယ်တိုင် စစ်ဆေးရန် မေးခွန်း နှင့် အနှစ်ချုပ် ပါသည်။ code block တိုင်းကို
Python 3.12 တွင် run ပြီး ရလဒ်ကို `# →` comment အဖြစ် ထည့်ထားသည်။
refcount ဂဏန်းများသည် **implementation အလိုက် ကွာခြားနိုင်သည်**။ ဤစာတမ်းတွင်
ပြသည့် ဂဏန်းများသည် CPython 3.12.13 တွင် တိုင်းတာထားသည့် တန်ဖိုးများ ဖြစ်သည်။
PyPy ကဲ့သို့ အခြား implementation တွင် reference counting ကို မသုံးသဖြင့်
ထို ဂဏန်းများ လုံးဝ မတွေ့နိုင်ပါ။ ထို့ကြောင့် ဂဏန်း တစ်ခုချင်းစီကို
အလွတ်ကျက်ရန် မလိုပါ။ အရေးကြီးသည်မှာ ဂဏန်း ပြောင်းလဲသည့် **ဦးတည်ချက်**
နှင့် ထို ပြောင်းလဲမှုကို ဖြစ်စေသည့် အကြောင်းရင်း ဖြစ်သည်။

## 1. ပြဿနာ — object တစ်ခု မည်သည့်အခါ ပျက်သနည်း

Python သည် memory ကို ကိုယ်တိုင် ပြန်လွှတ်ရန် မလိုဟု သင်ကြားခဲ့ရသည်။
ထို စကားသည် အကြမ်းဖျင်း မှန်သည်။ သို့သော် မှားယွင်းစွာ နားလည်လျှင်
အောက်ပါ လက္ခဏာများ ပေါ်လာသည်။

- **memory တဖြည်းဖြည်း တိုးလာခြင်း။** ရက်ပေါင်းများစွာ run သည့် service
  တစ်ခုတွင် memory သည် တစ်နေ့လျှင် မီဂါဘိုက် အနည်းငယ် တိုးသည်။
  ရက်သတ္တပတ် အနည်းငယ်အကြာတွင် process သည် ပျက်ကျသည်။ ဤအခြေအနေကို
  **memory leak** ဟု ခေါ်သည်။
- **function တစ်ခုကို ထပ်ခါထပ်ခါ ခေါ်သည့်အခါ ရလဒ် ရောထွေးခြင်း။**
  ပထမ ခေါ်စဉ်က ရလဒ်သည် ဒုတိယ ခေါ်စဉ်တွင် ပါလာသည်။ အကြောင်းရင်းမှာ
  default argument တွင် ထည့်ထားသည့် list တစ်ခုတည်းကို အားလုံး မျှဝေ
  သုံးနေခြင်း ဖြစ်သည်။
- **ကြီးမားသည့် file ကို ဖတ်ရာတွင် memory မလုံလောက်ခြင်း။** file တစ်ခုလုံးကို
  list အဖြစ် တစ်ပြိုင်နက် ဖတ်သဖြင့် ဖိုင်အရွယ်အစား၏ ဆယ်ဆခန့် memory
  လိုအပ်သည်။
- **ဘာကြောင့် နှေးသနည်းကို မသိခြင်း။** garbage collector သည် အလုပ်များသည့်
  အခိုက်တွင် run သဖြင့် response time သည် ရံဖန်ရံခါ ခုန်တက်သည်။

ဤလက္ခဏာ လေးခုသည် မတူညီသည့် ယန္တရား နှစ်ခုမှ ဆင်းသက်လာသည်။
ပထမသည် **reference counting** ဖြစ်သည်။ object တစ်ခုကို ညွှန်ပြသည့်
reference အရေအတွက် သုည ဖြစ်သည်နှင့် memory ကို ချက်ချင်း ပြန်လွှတ်သည်။
ဒုတိယသည် **garbage collection** ဖြစ်သည်။ reference counting ဖြင့်
မဖျက်နိုင်သည့် သံသရာ (cycle) များကို ရှာဖွေ ဖျက်သည်။ ဤနှစ်ခုကို
ရောနှောထားလျှင် "Python က အားလုံးကို ရှင်းပေးသည်" ဆိုသည့် ယုံကြည်မှု
ပေါ်လာပြီး leak များ ဖြစ်ပေါ်သည်။

ပြဿနာ၏ အရွယ်အစားကို ဂဏန်းဖြင့် ကြည့်ရန် အောက်ပါ ကုဒ်ကို run ကြည့်ပါ။
`tracemalloc` သည် allocation တစ်ခုစီကို မှတ်တမ်းတင်သဖြင့် မည်သည့်အချိန်တွင်
memory တိုးသည်ကို တိတိကျကျ ပြသည်။

```python
import gc
import tracemalloc

tracemalloc.start()
registry = []
for i in range(5000):
    registry.append({"id": i, "payload": [0] * 4})

filled = tracemalloc.get_traced_memory()[0]
print(filled)
# → 1551400

registry.clear()
gc.collect()
print(tracemalloc.get_traced_memory()[0])
# → 128
tracemalloc.stop()
```

dict ငါးထောင်ကို သိမ်းထားစဉ် 1,551,400 bytes ရှိသည်။ `registry.clear()` ပြီးနောက်
128 bytes သာ ကျန်သည်။ ဆိုလိုသည်မှာ item တစ်ခုလျှင် ပျမ်းမျှ 310 bytes ခန့်
ကုန်ကျပြီး၊ ထို memory သည် ကိုးကားမှု ကုန်ဆုံးသည်နှင့် ချက်ချင်း ပြန်ရသည်
ဟု အဓိပ္ပာယ်ရသည်။ ဤဥပမာတွင် leak မရှိပါ။ `registry` သည် module အဆင့်
တွင် ဆက်လက် ရှိနေလျှင်မူ ထို 1.5 မီဂါဘိုက်သည် process ပိတ်သည်အထိ
မပြန်ရတော့ပါ။ ဤ module တွင် ထို ကွာခြားချက်ကို ဖြစ်စေသည့် အကြောင်းရင်းကို
အဆင့်လိုက် ဖော်ထုတ်မည်။
## 2. အဆင့် ၁ — Beginner: အမည် နှင့် object

### 2.1 စိတ်ပုံရိပ် — စတစ်ကာ နှင့် သေတ္တာ

Python တွင် `a = [1, 2]` ဟု ရေးသည့်အခါ ဖြစ်ပေါ်သည့် အရာသည် "သေတ္တာထဲသို့
တန်ဖိုး ထည့်ခြင်း" မဟုတ်ပါ။ ဖြစ်ပေါ်သည့် အရာနှစ်ခု ရှိသည်။

1. ညာဘက်တွင် object တစ်ခု ဖန်တီးသည်။ ထို object သည် memory ပေါ်တွင်
   နေရာတစ်ခု ယူသည်။
2. ဘယ်ဘက်တွင် အမည် `a` ကို ထို object နှင့် ချိတ်သည်။

ထို့ကြောင့် `a` သည် object ကို ကိုင်ထားသည့် "စတစ်ကာ" နှင့် တူသည်။
object ကိုယ်တိုင်သည် "သေတ္တာ" ဖြစ်သည်။ စတစ်ကာ တစ်ခုတည်းကို သေတ္တာ
တစ်ခုတည်းတွင် ကပ်နိုင်သကဲ့သို့ စတစ်ကာ နှစ်ခုကိုလည်း သေတ္တာ တစ်ခုတည်းတွင်
ကပ်နိုင်သည်။ ဤအချက်သည် ဤ module တစ်ခုလုံး၏ အခြေခံ ဖြစ်သည်။

```text
 name          object
 +----+       +----------------+
 | a  |------>| list           |
 +----+       | [1, 2]         |
              | references: 2  |
 +----+       |                |
 | b  |------>|                |
 +----+       +----------------+
```

**Figure 1 — အမည် နှစ်ခုက object တစ်ခုတည်းကို ညွှန်ပြခြင်း**

ပုံရှင်းလင်းချက်။ ဘယ်ဘက် ကော်လံတွင် အမည် နှစ်ခု ရှိသည်။ ညာဘက် ကော်လံတွင်
object တစ်ခုတည်း ရှိသည်။ မြှားနှစ်စင်းသည် ထို object တစ်ခုတည်းသို့
ဦးတည်သည်။ object ထဲတွင် `[1, 2]` ဟူသည့် တန်ဖိုး နှင့် `references: 2`
ဟူသည့် ကိုးကား အရေအတွက် ပါသည်။ ဤအရေအတွက်သည် object ကို မည်မျှ
နေရာမှ ညွှန်ပြနေသည်ကို ပြသည်။ အမည် တစ်ခု ဖျက်လျှင် မြှားတစ်စင်း
ပျက်သွားပြီး အရေအတွက်သည် တစ်ခု လျော့သည်။ မြှား နှစ်စင်းလုံး ပျက်မှ
သုည ဖြစ်သည်။ ပုံတွင် အမည် နှစ်ခုက object တစ်ခုတည်းကို ညွှန်နေသဖြင့်
`a` မှတစ်ဆင့် ပြောင်းလဲမှုတိုင်းသည် `b` တွင် မြင်ရမည် ဖြစ်သည်။

### 2.2 အဆင့်ဆင့် ခြေရာခံခြင်း

အောက်ပါ ကုဒ် လေးလိုင်းကို တစ်လိုင်းချင်း လိုက်ကြည့်ပါ။

```python
a = [1, 2]
b = a
b.append(3)
a = [9]
```

| အဆင့် | ကုဒ် | အမည် → object | object ၏ ကိုးကား အရေအတွက် |
|---|---|---|---|
| ၁ | `a = [1, 2]` | `a` → list #1 `[1, 2]` | list #1: 1 |
| ၂ | `b = a` | `a`၊ `b` → list #1 | list #1: 2 |
| ၃ | `b.append(3)` | မပြောင်း | list #1: 2 (တန်ဖိုး `[1, 2, 3]`) |
| ၄ | `a = [9]` | `a` → list #2 `[9]`၊ `b` → list #1 | list #1: 1၊ list #2: 1 |

အဆင့် ၂ တွင် list အသစ် မဖန်တီးပါ။ အမည် `b` ကို ရှိပြီးသား object နှင့်
ချိတ်ရုံသာ ဖြစ်သည်။ အဆင့် ၃ တွင် `b` မှတစ်ဆင့် ခေါ်သည့် `append` သည်
list #1 ကို ပြောင်းသည်။ `a` က ထို object ကို ညွှန်နေဆဲ ဖြစ်သဖြင့်
`a` ဖတ်လျှင်လည်း `[1, 2, 3]` ရသည်။ အဆင့် ၄ တွင် `a` ကို object အသစ်
တစ်ခုသို့ ရွှေ့လိုက်သည်။ list #1 ကို `b` တစ်ခုတည်း ကျန်သည်။
ထို့ကြောင့် list #1 သည် မပျက်သေးပါ။ `b` ကို ဖျက်မှ ပျက်မည်။

```python
a = [1, 2]
b = a
b.append(3)
print(a, a is b)
# → [1, 2, 3] True
a = [9]
print(b, a)
# → [1, 2, 3] [9]
```

`a is b` က `True` ဖြစ်နေသည်ကို သတိပြုပါ။ `a = [9]` ပြီးနောက် `a is b`
သည် `False` ဖြစ်သွားသည်။ အကြောင်းမှာ `a` သည် object အသစ်ကို ညွှန်သွားခြင်း
ဖြစ်သည်၊ list #1 ကို ပြင်ခြင်း မဟုတ်ပါ။

### 2.3 `is` နှင့် `==` — မတူညီသည့် မေးခွန်း နှစ်ခု

- `a == b` သည် "တန်ဖိုး တူသလား" ကို မေးသည်။ list နှစ်ခုကို အစအဆုံး
  နှိုင်းယှဉ်သည်။
- `a is b` သည် "object တစ်ခုတည်း လား" ကို မေးသည်။ memory လိပ်စာ
  တူမတူကို ကြည့်သည်။

```python
p = [1, 2]
q = [1, 2]
print(p == q)
# → True
print(p is q)
# → False
r = p
print(p is r)
# → True
```

list နှစ်ခုသည် တန်ဖိုး တူသော်လည်း object နှစ်ခု ဖြစ်သည်။ ထို့ကြောင့်
`==` က `True`၊ `is` က `False` ပြန်သည်။ တန်ဖိုး နှိုင်းယှဉ်ရန် `is` ကို
သုံးလျှင် အမှား ဖြစ်သည်။ `is` ကို `None` နှင့် နှိုင်းယှဉ်ရာတွင်သာ
သုံးသင့်သည်။

```python
value = None
print(value is None)
# → True
print(value == None)
# → True
```

`== None` သည် အလုပ်လုပ်သော်လည်း `is None` ကို သုံးရန် စံသတ်မှတ်ထားသည်။
အကြောင်းမှာ class တစ်ခုက `__eq__` ကို ပြင်ထားလျှင် `==` ၏ ရလဒ်
မမှန်နိုင်ခြင်း ဖြစ်သည်။

### 2.4 `del` သည် အမည်ကို ဖျက်သည်၊ object ကို မဖျက်ပါ

```python
x = {"k": 1}
y = x
del x
print(y)
# → {'k': 1}
try:
    print(x)
except NameError as exc:
    print("NameError:", exc)
# → NameError: name 'x' is not defined
```

`del x` သည် အမည် `x` ကို ဖျက်သည်။ object ကို `y` က ဆက်လက် ညွှန်နေသဖြင့်
object မပျက်ပါ။ ဤအချက်ကို နားမလည်ဘဲ `del` ကို "memory ရှင်းသည့် command"
အဖြစ် သုံးလျှင် မျှော်လင့်သည့် ရလဒ် မရနိုင်ပါ။

### 2.5 ပထမ တစ်ပတ်တွင် ဖြစ်တတ်သည့် အမှား သုံးခု

**အမှား ၁ — အမည် နှစ်ခုကို object နှစ်ခု ထင်ခြင်း။**
`b = a` ပြီးနောက် `b` ကို ပြင်လျှင် `a` ပါ ပြောင်းသည်ကို အံ့ဩတတ်သည်။
ဖြေရှင်းရန် copy လိုအပ်သည်။

```python
a = [1, 2]
b = a[:]
b.append(3)
print(a, b)
# → [1, 2] [1, 2, 3]
```

`a[:]` သည် list အသစ် ဖန်တီးသည်။ သို့သော် အတွင်းထဲတွင် object များ
ရှိနေလျှင် ထို object များကို မျှဝေ သုံးနေဆဲ ဖြစ်သည်။ ထို အခြေအနေကို
အခန်း 4.8 တွင် ဆက်ဆွေးနွေးမည်။

**အမှား ၂ — တန်ဖိုး နှိုင်းယှဉ်ရန် `is` ကို သုံးခြင်း။**
`if name is "admin"` ဟု ရေးခြင်းသည် တစ်ခါတစ်ရံ အလုပ်လုပ်ပြီး
တစ်ခါတစ်ရံ မလုပ်ပါ။ string တစ်ခုတည်းကို interpreter က မျှဝေ သုံးသည်ဖြစ်စေ
မသုံးသည်ဖြစ်စေ မူတည်သည်။ `==` ကိုသာ သုံးရမည်။

**အမှား ၃ — `del` ကို memory ရှင်းသည့် နည်းလမ်း ထင်ခြင်း။**
အခန်း 2.4 တွင် တွေ့ခဲ့သည့်အတိုင်း `del` သည် အမည်ကို ဖျက်သည်။
ကြီးမားသည့် list ကို ရှင်းရန် `del big_list` ထက် `big_list.clear()` က
ပိုတိကျသည်။ အကြောင်းမှာ `clear()` သည် list ထဲရှိ item များ၏ ကိုးကားမှုကို
တိုက်ရိုက် ဖျက်သဖြင့် အခြား အမည် ကျန်နေလျှင်လည်း အတွင်းပိုင်း memory
ပြန်ရသည်။
## 3. အဆင့် ၂ — Core: reference counting နှင့် `gc`

### 3.1 reference count ဆိုသည်မှာ ဘာလဲ

CPython သည် object တိုင်းတွင် ကိန်းပြည့် တစ်ခု ထည့်ထားသည်။ ၎င်းကို
**reference count** ဟု ခေါ်သည်။ တန်ဖိုးသည် ထို object ကို ညွှန်ပြသည့်
ကိုးကား အရေအတွက် ဖြစ်သည်။ ကိုးကား တစ်ခု ဖြစ်လာတိုင်း တစ် တိုးသည်။
ကိုးကား တစ်ခု ပျက်တိုင်း တစ် လျော့သည်။ သုည ဖြစ်သည်နှင့် object ၏
memory ကို ချက်ချင်း ပြန်လွှတ်သည်။

| ဖြစ်ရပ် | သက်ရောက်မှု |
|---|---|
| `b = a` | object ၏ count +1 |
| `lst.append(a)` | +1 (list က ညွှန်သည်) |
| `d["k"] = a` | +1 |
| `f(a)` (argument အဖြစ် ပို့သည်) | ခေါ်နေစဉ် +1၊ ပြန်လျှင် -1 |
| `del a` | -1 |
| `lst.remove(a)` / `lst.clear()` | -1 (item တစ်ခုစီအတွက်) |
| အမည်ကို object အသစ်သို့ ပြန်ချိတ်သည် (`a = 5`) | ဟောင်းသည် -1၊ အသစ်သည် +1 |

```text
 refcount  type ptr     payload
 +--------+--------+-------------+
 |   2    |  list  |  [1, 2]     |
 +--------+--------+-------------+
        ^
        |
   name or container
   adds one each
```

**Figure 2 — object တစ်ခု၏ ခေါင်းစီး နှင့် ကိုးကား အရေအတွက်**

ပုံရှင်းလင်းချက်။ object တစ်ခု၏ memory သည် ခေါင်းစီး (header) နှင့်
အချက်အလက် (payload) ဟု အပိုင်း နှစ်ပိုင်း ခွဲနိုင်သည်။ ခေါင်းစီးတွင်
`refcount` နှင့် `type ptr` ဟူသည့် ကွက် နှစ်ကွက် ရှိသည်။ `refcount` က
မည်မျှ ကိုးကား ရှိသည်ကို မှတ်ထားပြီး `type ptr` က ဤ object သည် မည်သည့်
အမျိုးအစား ဖြစ်သည်ကို ညွှန်သည်။ ညာဘက်ရှိ `payload` က အမှန်တကယ်
တန်ဖိုး ဖြစ်သည်။ အောက်ရှိ မြှားက ကိုးကား တစ်ခု တိုးတိုင်း `refcount`
တစ်ခု တိုးသည်ကို ပြသည်။ ဤပုံသည် အခန်း 5.1 တွင် ပြန်လာမည်။ ထို အခါ
ကွက် တစ်ကွက်စီ၏ အရွယ်အစားကို byte ဖြင့် တွက်မည်။

### 3.2 `sys.getrefcount` ကို ဖတ်ခြင်း

```python
import sys

payload = {"k": 1}
print(sys.getrefcount(payload))
# → 2

alias = payload
print(sys.getrefcount(payload))
# → 3

del alias
print(sys.getrefcount(payload))
# → 2
```

ပထမတန်ဖိုး `2` သည် အမည် `payload` တစ်ခု နှင့် `getrefcount` ၏ argument
တို့ ဖြစ်သည်။ ထို့ကြောင့် function ကို ခေါ်သည့် အခိုက်တွင် ကိုယ်တိုင်
ကိုးကား တစ်ခု ထပ်တိုးသည်။ ဤအချက်ကို မသိဘဲ "ဘာကြောင့် ၁ မဟုတ်သနည်း"
ဟု မေးတတ်သည်။ `getrefcount` က argument ကို ယာယီ ညွှန်ပြသဖြင့်
ပြန်ပေးသည့် တန်ဖိုးသည် အမှန် counter ထက် တစ် ပိုနေသည်။ ထို့ကြောင့်
တန်ဖိုးကို တိုက်ရိုက် အဓိပ္ပာယ် မကောက်ဘဲ **ကွာခြားချက်** ကိုသာ
ကြည့်ရမည်။ အထက်ပါ ဥပမာတွင် 2 → 3 → 2 ဟု တစ် တိုး၊ တစ် လျော့သည့်
ပုံစံက အရေးကြီးသည်။

container ထဲ ထည့်လျှင်လည်း တူညီသည့် ပုံစံ ရသည်။

```python
import sys

payload = {"k": 1}
box = []
box.append(payload)
print(sys.getrefcount(payload))
# → 3
box.clear()
print(sys.getrefcount(payload))
# → 2
```

`append` သည် ကိုးကား တစ်ခု တိုးသည်။ `clear()` သည် list ထဲရှိ item အားလုံး၏
ကိုးကားမှုကို ဖျက်သည်။ ထို့ကြောင့် count ပြန်ကျသည်။ function argument
အဖြစ် ပို့သည့် အခါလည်း တူသည်။

```python
import sys

payload = {"k": 1}


def peek(obj):
    print(sys.getrefcount(obj))
    # → 3


peek(payload)
```

module အဆင့်တွင် `payload` တစ်ခု၊ function ခေါ်သည့် အခိုက် argument တစ်ခု၊
`obj` ဟူသည့် local အမည် တစ်ခု — စုစုပေါင်း သုံး ဖြစ်သည်။ ဤဥပမာက
function ခေါ်ခြင်းသည် object ကို ကူးယူခြင်း မဟုတ်ဘဲ ကိုးကား တစ်ခု
ထပ်တိုးခြင်း ဖြစ်သည်ကို ပြသည်။ ကြီးမားသည့် list ကို function တစ်ခုသို့
ပို့သည့်အခါ မိတ္တူ မဖန်တီးသဖြင့် အလျင် မကျပါ။

### 3.3 ဂဏန်းများသည် implementation အလိုက် ကွာခြားသည်

CPython တွင် ကိန်းသေငယ်များ၊ `None`၊ `True`/`False` နှင့် code block တစ်ခုတည်းတွင်
ပါသည့် string ကိန်းသေများကို မျှဝေ သုံးသည်။ ထို့ကြောင့် ကိုယ်တိုင်
ဖန်တီးသည့် object နှင့် ကိန်းသေ၏ အပြုအမူ မတူပါ။

```python
import sys

print(sys.getrefcount(1))
# → 4294967295
print(sys.getrefcount(None))
# → 4294967295
```

`4294967295` သည် `2**32 - 1` ဖြစ်သည်။ ဤတန်ဖိုးသည် တကယ့် ကိုးကား
အရေအတွက် မဟုတ်ပါ။ Python 3.12 တွင် ထို object များကို **immortal**
(မပျက်နိုင်သည့်) object အဖြစ် သတ်မှတ်ထားသဖြင့် counter ကို ဤအထူး
တန်ဖိုးဖြင့် ပိတ်ထားသည်။ ဤပြောင်းလဲမှုကို PEP 683 ဟု ခေါ်သည်။
အကျိုးမှာ ထို object များ၏ counter ကို တိုး/လျော့ လုပ်ရန် မလိုသဖြင့်
interpreter ပိုမြန်ခြင်း ဖြစ်သည်။ Python 3.11 နှင့် အောက်တွင် ထို
တန်ဖိုးများ မတွေ့နိုင်ပါ။

ကိန်းသေ မဟုတ်သည့် int နှင့် string တို့တွင်လည်း မျှဝေမှု ရှိသည်။

```python
x = 257
y = 257
print(x is y)
# → True

expected = "aaa"
joined = "".join(["a", "a", "a"])
triple = "a" * 3
print(joined is expected)
# → False
print(triple is expected)
# → True
```

တူညီသည့် ကုဒ် block တွင် ပါသည့် `257` ကိန်းသေ နှစ်ခုကို compiler က
တစ်ခုတည်း အဖြစ် ပေါင်းထားသဖြင့် `x is y` က `True` ဖြစ်သည်။ ဤအချက်သည်
"int သည် -5 မှ 256 အထိ သာ cache ဖြစ်သည်" ဆိုသည့် ရိုးရှင်းသည့်
အဆိုနှင့် မကိုက်ညီပါ။ တကယ်တမ်း ကွာခြားချက်မှာ ကိန်းသေ ပေါင်းခြင်း
(constant folding) ကြောင့် ဖြစ်သည်။ `"".join(...)` ဖြင့် တည်ဆောက်သည့်
string သည် ကိန်းသေ `"aaa"` နှင့် မတူပါ။ `"a" * 3` ကိုမူ compiler က
ကြိုတင် တွက်ထားသဖြင့် တူသည်။ ဤဥပမာ သုံးခုက `is` ကို တန်ဖိုး နှိုင်းယှဉ်ရန်
လုံးဝ မသုံးသင့်သည့် အကြောင်းရင်းကို ပြသည်။

### 3.4 count သုည ဖြစ်သည့်အခါ — ချက်ချင်း ပြန်လွှတ်ခြင်း

```python
class Node:
    def __init__(self, name):
        self.name = name

    def __del__(self):
        print("finalize", self.name)


n = Node("solo")
del n
print("after del")
# → finalize solo
# → after del
```

`del n` လုပ်သည်နှင့် count သုည ဖြစ်သည်။ `__del__` သည် ချက်ချင်း
အလုပ်လုပ်ပြီး `finalize solo` ကို မြင်ရသည်။ ထို နောက်မှသာ `after del`
ပေါ်လာသည်။ ဤအစီအစဉ်က reference counting ၏ အဓိက ဝိသေသကို ပြသည် —
စောင့်ဆိုင်းခြင်း မရှိ၊ ချက်ချင်း ပြန်လွှတ်သည်။ ထို အစီအစဉ်ကို မှတ်ထားပါ။
အခန်း 3.7 တွင် cycle တစ်ခုအတွက် ဤအစီအစဉ် ပျက်သွားသည်ကို တွေ့မည်။

### 3.5 `del` ၏ သုံးမျိုးသော အသုံးအနှုန်း

`del` သည် နေရာ သုံးမျိုးတွင် ပေါ်နိုင်ပြီး အဓိပ္ပာယ် မတူပါ။

```python
data = [10, 20, 30]

del data[1]
print(data)
# → [10, 30]

info = {"a": 1, "b": 2}
del info["a"]
print(info)
# → {'b': 2}

temp = [1, 2]
del temp
```

- `del data[1]` — list ၏ index တစ်ခုကို ဖျက်သည်။ list ကိုယ်တိုင် မပျက်ပါ။
- `del info["a"]` — dict မှ key တစ်ခုကို ဖျက်သည်။
- `del temp` — အမည်ကို ဖျက်သည်။ object သည် အခြား ကိုးကား မရှိမှ ပျက်သည်။

ဤသုံးမျိုးကို ရောထွေးလျှင် "`del` လုပ်ပြီးတာတောင် memory မကျဘူး" ဆိုသည့်
အခြေအနေ ဖြစ်သည်။ အကြောင်းရင်းမှာ ဖျက်လိုက်သည့် အရာသည် object မဟုတ်ဘဲ
အမည် သို့မဟုတ် item ဖြစ်ခြင်း ဖြစ်သည်။

### 3.6 cyclic reference — reference counting ၏ ကန့်သတ်ချက်

object နှစ်ခုက အချင်းချင်း ညွှန်ပြလျှင် count သည် တစ်ခုချင်းစီအတွက်
အနည်းဆုံး တစ် ကျန်နေသည်။ ပြင်ပ ကိုးကား အားလုံး ပျက်သွားသော်လည်း
count သုည မဖြစ်တော့သဖြင့် reference counting တစ်ခုတည်းဖြင့်
မဖျက်နိုင်တော့ပါ။

```text
   a ----- .peer ----> b
   ^                   |
   +---- .peer --------+
```

```python
import gc


class Node:
    def __init__(self, name):
        self.name = name

    def __del__(self):
        print("finalize", self.name)


a = Node("a")
b = Node("b")
a.peer = b
b.peer = a
del a
del b
print("cycle still alive")
# → cycle still alive
print("collected:", gc.collect())
# → finalize a
# → finalize b
# → collected: 2
```

`del a` နှင့် `del b` ပြီးနောက်တွင်လည်း `finalize` မပေါ်သေးပါ။
`gc.collect()` ကို ခေါ်သည့် အခါမှ object နှစ်ခု ဖျက်ခံရပြီး `collected: 2`
ဟု ပြန်ပေးသည်။ Python 3.4 နောက်ပိုင်းတွင် `__del__` ပါသည့် cycle များကို
ပုံမှန်အတိုင်း ကောက်ယူနိုင်သည်။ ထို့ကြောင့် `gc.garbage` ထဲ မရောက်တော့ပါ။

### 3.7 `gc` module ၏ အခြေခံ function များ

| function | အလုပ်လုပ်ပုံ |
|---|---|
| `gc.collect()` | cycle ရှာဖွေမှုကို ယခု ချက်ချင်း လုပ်ဆောင်သည်။ ကောက်ယူသည့် object အရေအတွက်ကို ပြန်ပေးသည် |
| `gc.enable()` / `gc.disable()` | အလိုအလျောက် ကောက်ယူမှုကို ဖွင့်/ပိတ် လုပ်သည် |
| `gc.isenabled()` | လက်ရှိ အခြေအနေကို ပြန်ပေးသည် |
| `gc.get_count()` | generation တစ်ခုစီ၏ လက်ရှိ ကိန်းပြည့် သုံးခုကို ပြန်ပေးသည် |
| `gc.get_stats()` | generation တစ်ခုစီ၏ ကောက်ယူမှု စာရင်းအင်းကို ပြန်ပေးသည် |
| `gc.get_threshold()` | အလိုအလျောက် ကောက်ယူမှု ဖြစ်ပေါ်သည့် သတ်မှတ်ချက်ကို ပြန်ပေးသည် |
| `gc.garbage` | ဖျက်၍ မရသည့် object များ စုစည်းသည့် list |
| `gc.get_objects()` | collector က ခြေရာခံနေသည့် object အားလုံး၏ list |
| `gc.is_tracked(obj)` | ထို object ကို collector က ခြေရာခံမခြေရာခံ ပြန်ပေးသည် |

```python
import gc

print(len(gc.get_stats()))
# → 3
print(sorted(gc.get_stats()[0]))
# → ['collected', 'collections', 'uncollectable']
print(gc.get_threshold())
# → (700, 10, 10)
print(gc.is_tracked([]), gc.is_tracked(5))
# → True False
```

`get_stats()` သည် generation သုံးခု (0, 1, 2) အတွက် dict သုံးခု ပြန်ပေးသည်။
generation 0 သည် အသစ်ဆုံး object များ နေရာယူသည့် အပိုင်း ဖြစ်သည်။
`get_threshold()` ၏ တန်ဖိုး `(700, 10, 10)` ဆိုသည်မှာ generation 0 တွင်
allocation အနှုတ် အနုတ် 700 ခု ပြည့်တိုင်း ကောက်ယူမှု တစ်ကြိမ်
ဖြစ်ပေါ်သည် ဟု အဓိပ္ပာယ်ရသည်။ `gc.is_tracked` ၏ ရလဒ်က int ကဲ့သို့
ပြောင်းမရသည့် object များကို collector က မခြေရာခံသည်ကို ပြသည်။
ခြေရာမခံရသည့် object များတွင် cycle မဖြစ်နိုင်သဖြင့် စစ်ဆေးမှု
ကုန်ကျစရိတ် မရှိပါ။

### 3.8 mutable default argument

function တစ်ခု သတ်မှတ်သည့်အခါ default တန်ဖိုးကို **တစ်ကြိမ်သာ** အကဲဖြတ်သည်။
ထို တန်ဖိုးသည် function object ထဲ တွင် သိမ်းထားခံရသည်။ default သည်
`list` သို့မဟုတ် `dict` ကဲ့သို့ ပြောင်းလဲနိုင်သည့် object ဖြစ်လျှင်
function ခေါ်တိုင်း တူညီသည့် object ကို ပြန်သုံးသည်။

```python
def push(value, bucket=[]):
    bucket.append(value)
    return bucket


print(push(1))
# → [1]
print(push(2))
# → [1, 2]
print(push(3))
# → [1, 2, 3]
print(push.__defaults__)
# → ([1, 2, 3],)
```

`push(2)` သည် list အသစ် မဖန်တီးပါ။ ပထမခေါ်စဉ်က list ကို ဆက်လက်
အသုံးပြုသည်။ `__defaults__` က ထို list ကို ပြသည်။ ဤအခြေအနေကို
ရှာဖွေရ ခက်ခဲသည်၊ အကြောင်းမှာ function ကို ခေါ်သည့် နေရာတွင် မှားယွင်းမှု
မပေါ်ဘဲ ရလဒ် မှားယွင်းခြင်းသာ ဖြစ်သည်။ ဖြေရှင်းနည်းမှာ default
အဖြစ် `None` ကို သုံးပြီး function ထဲတွင် list အသစ် ဖန်တီးခြင်း ဖြစ်သည်။

```python
def push_safe(value, bucket=None):
    if bucket is None:
        bucket = []
    bucket.append(value)
    return bucket


print(push_safe(1))
# → [1]
print(push_safe(2))
# → [2]
```

`None` သည် ပြောင်းလဲမရသည့် တန်ဖိုး ဖြစ်သဖြင့် ဤပြဿနာ မဖြစ်ပေါ်ပါ။
`None` ကို အမှန်တကယ် တန်ဖိုးအဖြစ် ပို့လိုသည့် အခြေအနေ ရှိလျှင်
sentinel object တစ်ခု ဖန်တီးပြီး ခွဲခြားနိုင်သည်။

```python
_MISSING = object()


def push_exact(value, bucket=_MISSING):
    if bucket is _MISSING:
        bucket = []
    bucket.append(value)
    return bucket


print(push_exact(1), push_exact(2))
# → [1] [2]
```

`object()` ဖြင့် ဖန်တီးသည့် sentinel သည် ကမ္ဘာပေါ်တွင် တစ်ခုတည်း
ဖြစ်သဖြင့် `is` ဖြင့် စစ်ရာ၌ လုံးဝ မှားနိုင်ခြင်း မရှိပါ။ ယေဘုယျစည်းမျဉ်းမှာ
default argument တွင် mutable object ကို လုံးဝ မထားရခြင်း ဖြစ်သည်။

### 3.9 generator နှင့် memory ခြိုးခြံမှု

`list` သည် အခြေခံအရာအားလုံးကို တစ်ပြိုင်နက် memory ပေါ် တင်ထားသည်။
`generator` သည် တစ်ကြိမ်လျှင် တစ်ခုသာ ထုတ်ပေးပြီး ယခင် အခြေခံကို
မသိမ်းထားပါ။

```python
import sys


def numbers(n):
    for i in range(n):
        yield i


gen = numbers(100_000)
print(next(gen), next(gen))
# → 0 1
print(sys.getsizeof(gen))
# → 200
print(sys.getsizeof([i for i in range(1000)]))
# → 8856
print(sys.getsizeof([i for i in range(100_000)]))
# → 800984
```

generator object သည် အခြေခံ တစ်သန်း ဖြစ်စေ တစ်ထောင် ဖြစ်စေ
အရွယ်အစား 200 bytes တွင် မပြောင်းလဲပါ။ list မှာမူ အခြေခံ အရေအတွက်နှင့်အမျှ
ကြီးထွားသည်။ ဖိုင်ကြီး ဖတ်ခြင်း၊ ဒေတာ စီမံခြင်းတွင် generator ကို
သုံးခြင်းဖြင့် memory ကို သိသိသာသာ လျော့နိုင်သည်။ သို့သော် `getsizeof`
သည် object တစ်ခုတည်း၏ အရွယ်အစားကိုသာ ပြန်ပေးသည်ကို သတိပြုပါ။
list ထဲရှိ string များ၏ အရွယ်အစား မပါပါ။ ထို ကွာခြားချက်ကို
အခန်း 5.2 တွင် တိုင်းမည်။

### 3.10 `tracemalloc` ၏ အခြေခံ

ခန့်မှန်းခြင်းဖြင့် မရနိုင်ပါ။ `tracemalloc` သည် allocation တစ်ခုစီကို
မှတ်တမ်းတင်ပြီး မည်သည့် ကုဒ်လိုင်းက memory မည်မျှ ယူသည်ကို ပြသည်။

```python
import tracemalloc

tracemalloc.start()
data = [str(i) for i in range(20_000)]
current, peak = tracemalloc.get_traced_memory()
print(current > 0, peak >= current)
# → True True

snapshot = tracemalloc.take_snapshot()
for stat in snapshot.statistics("lineno")[:2]:
    print(stat.size, stat.count)
# → 1082250 20002
# → 64 2
tracemalloc.stop()
```

`get_traced_memory()` သည် လက်ရှိ အသုံးပြုနေသည့် ပမာဏ နှင့် အမြင့်ဆုံး
ပမာဏ (peak) ကို tuple အဖြစ် ပြန်ပေးသည်။ `take_snapshot()` သည် ထို
အခိုက်အတန့်၏ အခြေအနေကို ဓာတ်ပုံရိုက်ယူသည်။ `statistics("lineno")`
သည် ကုဒ်လိုင်း အလိုက် စီစဉ်ပေးသဖြင့် မည်သည့်လိုင်းက အများဆုံး
ယူသည်ကို တိုက်ရိုက် မြင်ရသည်။ ပထမလိုင်းတွင် allocation 20,002 ခု
(စာလုံး 20,000 နှင့် list ကိုယ်တိုင်) ရှိသည်။ ဒုတိယလိုင်းတွင် 64 bytes
သာ ရှိသည်။ `tracemalloc` ကို ဖွင့်ထားလျှင် အလုပ်လုပ်မှု နှေးလာနိုင်သဖြင့်
စစ်ဆေးပြီးတိုင်း `stop()` ခေါ်ရမည်။

```mermaid
stateDiagram-v2
    [*] --> Alive: object ဖန်တီးသည် (refcount = 1)
    Alive --> Alive: alias အသစ် (refcount + 1)
    Alive --> Alive: alias ဖျက်သည် (refcount - 1)
    Alive --> Freed: refcount = 0
    Alive --> Cyclic: ပြင်ပ reference ကုန်သည်၊ သို့သော် cycle ကျန်သည်
    Cyclic --> Freed: gc.collect() က ကောက်ယူသည်
    Freed --> [*]
```

**Figure 3 — object တစ်ခု၏ သက်တမ်း နှင့် လွှတ်လိုက်သည့် လမ်းကြောင်း နှစ်ခု**

ပုံရှင်းလင်းချက်။ ပုံသည် object တစ်ခု ဖန်တီးခံရသည့် အခိုက်မှ စ၍
memory ပြန်လည်ရရှိသည့် အခိုက်အထိ အခြေအနေများကို ပြသည်။ `Alive`
အခြေအနေတွင် alias တစ်ခု တိုးလျှင် count တိုးသည်၊ alias တစ်ခု ဖျက်လျှင်
count လျော့သည်၊ သို့သော် object သည် ဆက်လက် အသက်ရှင်နေသည်။
`Freed` သို့ ရောက်သည့် လမ်းကြောင်း နှစ်ခု ရှိသည်။ ပထမလမ်းကား
`refcount = 0` ဖြစ်သည့် အခါ ချက်ချင်း ရောက်သည်။ ဒုတိယလမ်းကား
`Cyclic` အခြေအနေ — ပြင်ပ ကိုးကား ကုန်သော်လည်း object များ အချင်းချင်း
ညွှန်ပြထားသဖြင့် count မသုညဖြစ်သည့် အခြေအနေ — ဖြစ်ပြီး `gc.collect()`
ခေါ်မှသာ `Freed` သို့ ရောက်သည်။ ဤပုံမှ cyclic reference ကို ဘာကြောင့်
သီးခြား ယန္တရား လိုအပ်သည်ကို ရှင်းလင်းစွာ ပြသည်။
## 4. အဆင့် ၃ — Advanced: generation၊ `__del__` နှင့် ထောင်ချောက်များ

### 4.1 generation သုံးဆင့် စနစ်

cycle ရှာဖွေမှုသည် object အားလုံးကို တစ်ကြိမ်လျှင် စစ်လျှင် စျေးကြီးသည်။
ထို့ကြောင့် CPython သည် object များကို **generation** သုံးဆင့် ခွဲထားသည်။
အသစ် ဖန်တီးသည့် object တိုင်းသည် generation 0 တွင် စတင်သည်။
generation 0 ကို မကြာခဏ စစ်သည်။ စစ်ဆေးမှုတွင် ရှင်ကျန်သည့် object များကို
generation 1 သို့ ရွှေ့သည်။ generation 1 ကို ပိုမို ရှားရှား စစ်သည်။
ထို့နောက် generation 2 သို့ ရွှေ့သည်။ သက်တမ်းရှည် object များကို
ထပ်ခါထပ်ခါ မစစ်ဆေးရသဖြင့် အချိန်ကုန် သက်သာသည်။

```mermaid
flowchart TD
    A["object အသစ် ဖန်တီးသည်"] --> G0["generation 0"]
    G0 -->|"allocation 700 ခု ပြည့်သည်"| C0["gen 0 ကို စစ်ဆေးသည်"]
    C0 -->|"ရှင်ကျန်သည်"| G1["generation 1"]
    C0 -->|"cycle ဖြစ်သည်"| FREE["memory ပြန်လွှတ်သည်"]
    G1 -->|"gen 1 စစ်ဆေးမှု 10 ကြိမ် ပြည့်သည်"| C1["gen 1 ကို စစ်ဆေးသည်"]
    C1 -->|"ရှင်ကျန်သည်"| G2["generation 2"]
    C1 -->|"cycle ဖြစ်သည်"| FREE
    G2 -->|"gen 2 စစ်ဆေးမှု ပြည့်သည်"| C2["gen 2 ကို စစ်ဆေးသည်"]
    C2 -->|"ရှင်ကျန်သည်"| G2
    C2 -->|"cycle ဖြစ်သည်"| FREE
```

**Figure 4 — generational garbage collection ၏ လည်ပတ်မှု**

ပုံရှင်းလင်းချက်။ Python သည် object အသစ်အားလုံးကို generation 0 တွင်
စတင် ထည့်သည်။ generation 0 သည် အကြီးမားဆုံး လှုပ်ရှားမှု ရှိသည့်
အပိုင်း ဖြစ်သဖြင့် မကြာခဏ စစ်ဆေးခံရသည်။ စစ်ဆေးမှုတွင် ရှင်ကျန်သည့်
object များကို generation 1 သို့ ရွှေ့သည်။ generation 1 ကို စစ်ဆေးမှု
ဆယ်ကြိမ် ပြည့်တိုင်း တစ်ကြိမ် စစ်သည်။ ထို့နောက် ရှင်ကျန်သူများကို
generation 2 သို့ ရွှေ့သည်။ ဤအဆင့်လိုက် စနစ်ကြောင့် သက်တမ်းရှည်
object များကို ထပ်ခါထပ်ခါ မစစ်ဆေးရသဖြင့် အချိန်ကုန် သက်သာသည်။
ပုံ၏ ညာဘက်လမ်းကြောင်းသည် cycle တွေ့သည့်အခါ memory ပြန်လွှတ်သည့်
အဆင့်ကို ပြသည်။ မြှား တစ်ခုစီပေါ်ရှိ စာသားသည် ထို အဆင့်သို့
ရောက်ရန် လိုအပ်သည့် အခြေအနေ ဖြစ်သည်။ `allocation 700 ခု` ဟူသည့်
ဂဏန်းသည် `gc.get_threshold()` ၏ ပထမတန်ဖိုး ဖြစ်သည်။ ထို ဂဏန်းကို
ပြောင်းလဲနိုင်သည်။

```python
import gc

gc.collect()
print(gc.get_count())
# → (0, 0, 0)
for _ in range(3000):
    node = {}
    node["self"] = node
    del node
print(gc.get_count()[0] > 0)
# → True
print(len(gc.get_stats()))
# → 3
```

`gc.get_count()` သည် generation တစ်ခုစီတွင် စုပုံနေသည့် allocation
အရေအတွက်ကို ပြသည်။ `(700, 10, 10)` သည် သတ်မှတ်ချက် ဖြစ်ပြီး
`get_count()` သည် လက်ရှိ တန်ဖိုး ဖြစ်သည်။ cycle 3000 ခု ဖန်တီးသည့်
အခါ collector က အလိုအလျောက် ဝင်လုပ်သဖြင့် ပထမတန်ဖိုးသည် သတ်မှတ်ချက်
အောက်တွင် ပြန်ကျသည်။

### 4.2 `gc.collect()` ၏ argument နှင့် ပြန်ပေးသည့် တန်ဖိုး

`gc.collect()` သည် ကောက်ယူခဲ့သည့် object အရေအတွက်ကို ပြန်ပေးသည်။
"ကောက်ယူသည်" ဆိုသည်မှာ cycle ဖြစ်နေသဖြင့် မလိုအပ်တော့သည့် object
များကို ရှာပြီး ဖျက်ခြင်း ဖြစ်သည်။

```python
import gc

x = {}
y = {}
x["y"] = y
y["x"] = x
del x, y
print(gc.collect() >= 2)
# → True
print(gc.collect())
# → 0
```

ပထမ ခေါ်စဉ်တွင် cycle ထဲမှ object နှစ်ခု ပါဝင်ပြီး ထို အခိုက် မလိုအပ်တော့သည့်
အခြား object များလည် ပါနိုင်သည်။ ထို့ကြောင့် ဂဏန်းသည် ၂ သို့မဟုတ်
ထိုထက် ပိုနိုင်သည်။ ဒုတိယ ခေါ်စဉ်တွင်မူ ကောက်ယူစရာ မရှိတော့သဖြင့် `0`
ပြန်သည်။ ဤအချက်သည် အရေးကြီးသည်။ `gc.collect()` ၏ ရလဒ်ကို
"memory ဘယ်လောက် ပြန်ရသည်" ဟု မကောက်ရပါ။ ဖျက်လိုက်သည့်
object အရေအတွက်သာ ဖြစ်သည်။

argument အဖြစ် generation နံပါတ် ပေးနိုင်သည်။

```python
import gc

gc.collect()
a = {}
a["self"] = a
del a
print(gc.collect(0) >= 1)
# → True
print(gc.collect(1))
# → 0
print(gc.collect(2))
# → 0
```

`gc.collect(0)` သည် generation 0 တွင်သာ ရှာသည်။ အသစ် ဖန်တီးသည့်
cycle များသည် ထို generation တွင် ရှိသဖြင့် အများအားဖြင့် ထို တစ်ခုတည်းဖြင့်
လုံလောက်သည်။ generation နံပါတ် ပေးခြင်းသည် စစ်ဆေးမှု ကုန်ကျစရိတ်ကို
ထိန်းချုပ်ရန် ဖြစ်သည်။

### 4.3 `__del__` ကို အားမကိုးရခြင်း

`__del__` သည် destructor ဖြစ်သော်လည်း Java သို့မဟုတ် C++ ၏ destructor
နှင့် မတူပါ။ အာမခံချက် သုံးခု မရှိပါ။

1. **အချိန် အာမခံချက် မရှိခြင်း။** cycle ထဲ ပါသည့် object ၏ `__del__` သည်
   `gc.collect()` ခေါ်သည့် အခါမှ လုပ်သည်။ interpreter ပိတ်ချိန်တွင်လည်း
   လုပ်နိုင်သည်။ ထို အခိုက်တွင် module အဆင့် အမည်များ တစ်ခုပြီးတစ်ခု
   ဖျက်ခံနေပြီ ဖြစ်သဖြင့် `__del__` ထဲမှ ကမ္ဘာလုံးဆိုင်ရာ အမည်ကို
   ခေါ်လျှင် `None` သို့မဟုတ် `NameError` နှင့် တွေ့နိုင်သည်။
2. **အမှား မပေါ်ခြင်း။** `__del__` ထဲမှ exception သည် program ကို
   မရပ်ပါ။ interpreter က "Exception ignored" ဟု stderr တွင် ရေးပြီး
   ဆက်သွားသည်။ ထို့ကြောင့် ချို့ယွင်းချက်ကို ရှာရ ခက်သည်။
3. **အစီအစဉ် အာမခံချက် မရှိခြင်း။** object နှစ်ခု တစ်ပြိုင်နက် ပျက်လျှင်
   မည်သည့်အရာ အရင် ပျက်မည်ကို မသိနိုင်ပါ။

```python
import contextlib
import io


class Boom:
    def __del__(self):
        raise RuntimeError("boom")


with contextlib.redirect_stderr(io.StringIO()) as captured:
    b = Boom()
    del b

print("program continues")
# → program continues
print("Exception ignored" in captured.getvalue())
# → True
```

`del b` သည် count ကို သုည ချသဖြင့် `__del__` သည် ချက်ချင်း run သည်။
exception ဖြစ်သော်လည်း `print` နှစ်ခု ဆက်လုပ် နိုင်သည်။ `captured` ထဲတွင်
"Exception ignored" ပါသည်ကို တွေ့နိုင်သည်။ ထို စာသားသည် stderr သို့
သွားသည့်အတွက် ပုံမှန် run လျှင် output နှင့် ရောနှောနေမည်။

ထို့ကြောင့် သိမ်းဆည်းမှု၊ ဖိုင် ပိတ်ခြင်း၊ connection ပြန်ပေးခြင်း ကဲ့သို့
အရေးကြီးသည့် အလုပ်များကို `__del__` တွင် မထားရပါ။ `with` statement
သို့မဟုတ် `try/finally` ကို သုံးရမည်။

```python
class Resource:
    def __init__(self):
        self.closed = False

    def close(self):
        self.closed = True

    def __enter__(self):
        return self

    def __exit__(self, exc_type, exc, tb):
        self.close()
        return False


with Resource() as res:
    pass
print(res.closed)
# → True
```

`__exit__` သည် `with` block မှ မည်သည့် လမ်းဖြင့် ထွက်သည်ဖြစ်စေ
အလုပ်လုပ်သည်။ exception ဖြစ်လျှင်လည် အလုပ်လုပ်သည်။ `__del__` တွင်
ထို အာမခံချက် မရှိပါ။

### 4.4 resurrection နှင့် `gc.garbage`

`__del__` ထဲတွင် object ကို ကိုယ်တိုင် ပြန်သက်သေစေနိုင်သည်။ ဥပမာ
`gc.garbage` ထဲ ထည့်လျှင် object သည် မပျက်တော့ပါ။ ဤအခြေအနေကို
**resurrection** ဟု ခေါ်သည်။

```python
import gc

gc.collect()
print(len(gc.garbage))
# → 0


class Res:
    def __del__(self):
        gc.garbage.append(self)


r = Res()
r.self_ref = r
del r
print(gc.collect())
# → 0
print(len(gc.garbage))
# → 1
gc.garbage.clear()
```

`gc.collect()` က `0` ပြန်သည်။ အကြောင်းမှာ object ကို ဖျက်လိုက်ခြင်း
မဟုတ်၊ `gc.garbage` ထဲ ရွှေ့လိုက်ခြင်း ဖြစ်သည်။ `gc.garbage` သည်
အလိုအလျောက် ရှင်းမပေးပါ။ ကိုယ်တိုင် `clear()` လုပ်ရမည်။ သို့မဟုတ်လျှင်
ထို list ကိုယ်တိုင် leak တစ်ခု ဖြစ်လာမည်။

Python 3.4 မတိုင်မီတွင် `__del__` ပါသည့် cycle တိုင်း `gc.garbage` ထဲ
ရောက်သည်။ PEP 442 ပြီးနောက် ထို အခြေအနေ များစွာ ပျောက်သွားသည်။
သို့သော် resurrection နှင့် `__del__` ထဲမှ exception သည် ယနေ့တိုင်
အထူး အခြေအနေ ဖြစ်သည်။

### 4.5 `gc.set_debug` ဖြင့် ကောက်ယူမှုကို ကြည့်ခြင်း

`gc.DEBUG_SAVEALL` သည် ကောက်ယူသည့် object အားလုံးကို ဖျက်မည့်အစား
`gc.garbage` ထဲ ထည့်သည်။ ဤအခြေအနေကို စမ်းသပ်ရာတွင် သုံးသည်။

```python
import gc

gc.set_debug(gc.DEBUG_SAVEALL)
d = {}
d["self"] = d
del d
gc.collect()
print(len(gc.garbage))
# → 1
gc.set_debug(0)
gc.garbage.clear()
```

object တစ်ခု ရှိသည်ကို တွေ့ရသည်။ ထို object ကို ဖျက်လိုက်ခြင်း မဟုတ်ဘဲ
သိမ်းထားခြင်း ဖြစ်သည်။ ဤနည်းဖြင့် "မည်သည့် object များ ကောက်ခံနေသနည်း"
ကို ကုဒ်ဖြင့် စစ်နိုင်သည်။ စမ်းသပ်ပြီးတိုင်း `set_debug(0)` ဖြင့်
ပိတ်ရမည်။ မပိတ်လျှင် ထုတ်လုပ်မှု ကုဒ်တွင် memory ပိုကုန်မည်။

### 4.6 exception traceback ၏ cycle

exception object တစ်ခုသည် ၎င်း၏ traceback ကို ကိုင်ထားသည်။ traceback သည်
frame ကို ကိုင်ထားသည်။ frame သည် local variable များကို ကိုင်ထားသည်။
ထို local variable ထဲတွင် exception ကိုယ်တိုင် ပါလျှင် သံသရာ ပြည့်စုံသည်။
ထို အခြေအနေတွင် function က ပြီးဆုံးသွားသော်လည်း frame သည် memory မှ
မထွက်ပါ။

```python
import gc


def leaky():
    err = None
    try:
        1 / 0
    except ZeroDivisionError as exc:
        err = exc
    return "done"


def clean():
    try:
        1 / 0
    except ZeroDivisionError:
        pass
    return "done"


gc.collect()
print(leaky())
# → done
print(gc.collect() > 0)
# → True

gc.collect()
print(clean())
# → done
print(gc.collect() > 0)
# → False
```

`leaky` တွင် frame → `err` → exception → traceback → frame ဟု သံသရာ
ဖြစ်သည်။ function က ပြန်ပြီးနောက် ပြင်ပမှ ကိုးကား မရှိတော့သဖြင့်
`gc.collect()` က ကောက်ယူသည်။ `clean` တွင် `err` မရှိသဖြင့်
သံသရာ မဖြစ်ဘဲ count သုည ဖြစ်သည်နှင့် ပျက်သည်။ ထို့ကြောင့်
`gc.collect() > 0` က `False` ပြန်သည်။ ကွာခြားချက်မှာ ကုဒ် တစ်လိုင်း
သာ ဖြစ်သည်။

ဒုတိယ အခြေအနေမှာ သံသရာ မဟုတ်ဘဲ **ဆက်လက် ကိုင်ထားခြင်း** ဖြစ်သည်။
exception ကို list ထဲ ထည့်ထားလျှင် list ရှိနေသရွေ့ frame တစ်ခုလုံး
အသက်ရှင်နေသည်။

```python
import gc

saved = []


def store():
    try:
        1 / 0
    except ZeroDivisionError as exc:
        saved.append(exc)


store()
print(len(saved))
# → 1
del saved[:]
print(gc.collect() > 0)
# → False
```

function က ပြီးသွားသော်လည်း `len(saved)` က `1` ဖြစ်သည်။ exception
object ကို list က ကိုင်ထားသဖြင့် ပျက်ခြင်း မရှိပါ။ `del saved[:]`
ပြီးမှ count သုည ဖြစ်ပြီး refcount က ချက်ချင်း ပြန်လွှတ်သည်။
ထို အခိုက်တွင် `gc.collect()` က ကောက်ယူစရာ မတွေ့ပါ။ ဤဥပမာ နှစ်ခုက
memory ပြဿနာ တစ်ခုကို ဖြေရှင်းရန် ယန္တရား မှန်ကို ရွေးရသည်ကို ပြသည်။
သံသရာ ဖြစ်လျှင် `gc` လိုသည်။ ဆက်လက် ကိုင်ထားခြင်း ဖြစ်လျှင်
ကိုးကား ဖြတ်ရုံသာ လိုသည်။

`except ... as err` ပုံစံတွင် Python က block အဆုံးတွင် အမည် `err` ကို
ကိုယ်တိုင် ဖျက်ပေးသည်။ ဤအပြုအမူသည် သံသရာ မဖြစ်စေရန် ရည်ရွယ်သည်။
ထို့ကြောင့် `err` ကို အခြား အမည်တစ်ခုသို့ ကူးထားမှသာ သံသရာ ဖြစ်သည်။

```python
try:
    raise ValueError("x")
except ValueError as err:
    kept = err

try:
    print(err)
except NameError:
    print("name err removed")
# → name err removed
print(kept.__traceback__ is not None)
# → True
```

block အပြင်တွင် `err` မရှိတော့ပါ။ `kept` ကြောင့် object ဆက်ရှင်သည်။
ဤအချက်ကို မသိဘဲ `except ... as err:` ပြီးနောက် `err` ကို သုံးလျှင်
`NameError` တွေ့သည်။ exception ကို ရေရှည် သိမ်းလိုလျှင်
`str(err)` သို့မဟုတ် `traceback.format_exc()` ကဲ့သို့ စာသားအဖြစ်
ပြောင်းပြီး သိမ်းသင့်သည်။ စာသားသည် frame ကို မကိုင်သဖြင့်
memory လည် သက်သာသည်။

### 4.7 `gc.disable()` ၏ အန္တရာယ်

`gc.disable()` သည် အလိုအလျောက် ကောက်ယူမှုကို ပိတ်သည်။ reference
counting က ဆက်အလုပ်လုပ်သဖြင့် cycle မဟုတ်သည့် object များ ပုံမှန် ပျက်သည်။
cycle များသာ စုပုံလာသည်။ ထို စုပုံမှုသည် ချက်ချင်း မမြင်ရပါ။

```python
import gc
import tracemalloc

gc.collect()
gc.disable()
tracemalloc.start()
print(gc.isenabled())
# → False
for _ in range(2000):
    node = {}
    node["self"] = node
    del node
current = tracemalloc.get_traced_memory()[0]
print(current > 0)
# → True
gc.enable()
print(gc.collect() > 0)
# → True
print(tracemalloc.get_traced_memory()[0] < current)
# → True
tracemalloc.stop()
```

ပိတ်ထားစဉ် memory တိုးနေသည်။ `gc.enable()` နှင့် `gc.collect()` ပြီးမှ
ပြန်ကျသည်။ ထို့ကြောင့် `gc.disable()` ကို ရှည်လျားစွာ မထားရပါ။
အလျင် အတွက် ခေတ္တ ပိတ်လိုလျှင် အလုပ်တစ်ခု ပြီးတိုင်း
`gc.collect()` ကို ကိုယ်တိုင် ခေါ်ရမည်။

### 4.8 aliasing — တိမ်နှင့် နက်သော မိတ္တူ

list ၏ မိတ္တူကို ယူသည့် နည်းလမ်း သုံးမျိုး ရှိပြီး ရလဒ် မတူပါ။

```python
import copy

orig = [[1, 2], [3, 4]]
alias = orig
shallow = list(orig)
deep = copy.deepcopy(orig)

orig[0].append(99)
print(alias[0])
# → [1, 2, 99]
print(shallow[0])
# → [1, 2, 99]
print(deep[0])
# → [1, 2]
print(alias[0] is orig[0], shallow[0] is orig[0], deep[0] is orig[0])
# → True True False
```

`list(orig)` သည် အပြင်ဘက် list အသစ် ဖန်တီးသော်လည်း အတွင်းရှိ list
များကို မျှဝေ သုံးသည်။ ထို့ကြောင့် အတွင်းပိုင်း ပြောင်းလဲမှုက
မိတ္တူတွင်ပါ မြင်ရသည်။ `copy.deepcopy` သည် အဆင့်တိုင်း မိတ္တူ ဖန်တီးသည်။
deepcopy သည် နှေးပြီး memory နှစ်ဆ ကုန်သည်။ ထို့ကြောင့် လိုအပ်မှသာ
သုံးသင့်သည်။

### 4.9 ကုန်ကျစရိတ်ကို တိုင်းတာခြင်း

garbage collection သည် အခမဲ့ မဟုတ်ပါ။ သို့သော် မည်မျှ ကုန်သည်ကို
ခန့်မှန်းခြင်းဖြင့် မရနိုင်ပါ။ ဤစာရေးသူ၏ စက်တွင် object ၂၀၆,၀၀၀ ခန့်
ရှင်သန်နေသည့် heap ပေါ်တွင် `gc.collect()` တစ်ကြိမ်သည် စက္ကန့် 0.011
ခန့် ကြာသည်။ ဤဂဏန်းသည် စက်ပေါ် မူတည်သည်။

အလျင်ကို စမ်းသပ်ရာတွင် ရလဒ်သည် မျှော်လင့်ချက်နှင့် မကိုက်ညီသည်ကို
တွေ့ရသည်။ cycle ဖန်တီးသည့် loop ကို gc ဖွင့်ထားစဉ် နှင့် ပိတ်ထားစဉ်
`timeit` ဖြင့် တိုင်းလျှင် အချိုးသည် 0.98 မှ 1.10 အတွင်း ရသည်။
ဆိုလိုသည်မှာ ထို အတိုင်းအတာအတွက် ကွာခြားချက်သည် ဆူညံသံ အတွင်း
ရောနေပြီး "gc ကို ပိတ်လျှင် အမြဲ မြန်သည်" ဟူသည့် အဆိုကို
ဤစမ်းသပ်မှုက မထောက်ခံပါ။ ကွာခြားချက် ထင်ရှားလာသည်မှာ
သက်တမ်းရှည် object အရေအတွက် များပြီး generation 2 စစ်ဆေးမှု
မကြာခဏ ဖြစ်သည့် အခြေအနေတွင်သာ ဖြစ်သည်။ ထို့ကြောင့်
`gc.disable()` ကို အလျင် မြှင့်ရန် နည်းလမ်းအဖြစ် ကြိုတင် မယူဆရပါ။
မိမိ ကုဒ်တွင် တိုင်းပြီးမှ ဆုံးဖြတ်ရမည်။
## 5. အဆင့် ၄ — Expert: CPython ၏ အတွင်းပိုင်း နှင့် တိုင်းတာခြင်း

ဤအခန်းသည် "ဘာလုပ်သည်" မှ "ဘယ်လို လုပ်သည်" သို့ ကူးသည်။ ဖတ်ပြီးလျှင်
object တစ်ခု၏ byte အရေအတွက်ကို ကိုယ်တိုင် တွက်နိုင်မည်၊ allocator ၏
အလုပ်လုပ်ပုံကို နားလည်မည်၊ memory ပြဿနာကို `tracemalloc` ဖြင့်
လိုင်းအထိ ခြေရာခံနိုင်မည်။ ဤအခန်းတွင် ပြသည့် ဂဏန်းအားလုံးသည်
CPython 3.12.13 ၏ 64-bit build တွင် တိုင်းတာထားသည်။ အခြား version သို့မဟုတ်
32-bit build တွင် ကွာမည်။

### 5.1 object တစ်ခု၏ byte အရေအတွက်

CPython တွင် object တိုင်း၏ အစတွင် အကွက် နှစ်ကွက် ရှိသည်။
`ob_refcnt` (ကိုးကား အရေအတွက်) နှင့် `ob_type` (အမျိုးအစား ညွှန်း) ဖြစ်သည်။
64-bit build တွင် တစ်ကွက်လျှင် 8 bytes ဖြစ်သဖြင့် အနည်းဆုံး ခေါင်းစီးသည်
16 bytes ဖြစ်သည်။

```python
import sys

print(sys.getsizeof(object()))
# → 16
print(sys.getsizeof(0), sys.getsizeof(2**30), sys.getsizeof(2**70))
# → 28 32 36
```

`object()` သည် ခေါင်းစီး 16 bytes သာ ဖြစ်သည်။ int တွင် 28 bytes ဖြစ်သည်။
ကွာခြားချက် 12 bytes ထဲမှ 8 bytes သည် အရေအတွက် အကွက် ဖြစ်ပြီး
4 bytes သည် ဂဏန်း တစ်လုံး ဖြစ်သည်။ `2**30` သည် 32 bytes၊ `2**70` သည်
36 bytes ဖြစ်သည်။ တစ်လုံးလျှင် 4 bytes တိုးသည်ကို တွေ့ရသည်။
အကြောင်းမှာ CPython သည် int ကို 30-bit အပိုင်းများ အဖြစ် သိမ်းသည်
(64-bit build တွင် တစ်ပိုင်းလျှင် 4 bytes)။ ထို့ကြောင့် ဂဏန်း ကြီးလာလျှင်
4 bytes တိုးသည်၊ နှစ်ဆ မဖြစ်ပါ။

| object | `sys.getsizeof` |
|---|---|
| `object()` | 16 |
| `0` | 28 |
| `2**30` | 32 |
| `2**70` | 36 |
| `""` | 41 |
| `"hello"` | 46 |
| `"hello" * 2` | 51 |
| `[]` | 56 |
| `[0]` | 64 |
| `[0] * 8` | 120 |
| `()` | 40 |
| `(1, 2)` | 56 |
| `{}` | 64 |
| `{"a": 1}` | 184 |
| `set()` | 216 |
| `b"abc"` | 36 |

string သည် တစ်လုံးလျှင် 1 byte တိုးသည်။ list သည် item တစ်ခုလျှင် 8 bytes
(pointer တစ်ခု) တိုးသည်။ dict သည် ပထမ item တစ်ခုအတွက် 120 bytes ခန့်
ခုန်တက်သည်။ အကြောင်းမှာ dict သည် ကြိုတင် နေရာချထားသည့် ဇယား
နှစ်ခု (index ဇယား နှင့် entry ဇယား) ကို တစ်ပြိုင်နက် ဖန်တီးခြင်း ဖြစ်သည်။
ဤဂဏန်းများသည် ခေါင်းစီး နှင့် ဖွဲ့စည်းပုံ အကွက်များ ပါပြီး ဖြစ်သည်။
သို့သော် ညွှန်ပြခံရသည့် အရာများ မပါပါ။

### 5.2 `getsizeof` သည် တိမ်သာ ဖြစ်သည်

```python
import sys


def total_size(obj, seen=None):
    seen = set() if seen is None else seen
    if id(obj) in seen:
        return 0
    seen.add(id(obj))
    size = sys.getsizeof(obj)
    if isinstance(obj, dict):
        size += sum(total_size(k, seen) + total_size(v, seen) for k, v in obj.items())
    elif isinstance(obj, (list, tuple, set, frozenset)):
        size += sum(total_size(item, seen) for item in obj)
    return size


data = [str(i) for i in range(100)]
print(sys.getsizeof(data))
# → 920
print(total_size(data))
# → 5210
```

list ကိုယ်တိုင်သည် 920 bytes ဖြစ်သည်။ ထဲမှ string များ အားလုံး ပါလျှင်
5210 bytes ဖြစ်သည်။ ကွာခြားချက်သည် ငါးဆနီးပါး ဖြစ်သည်။ `seen` set သည်
object တစ်ခုတည်းကို နှစ်ကြိမ် မရေတွက်ရန် နှင့် သံသရာတွင် မလည်ရန်
ဖြစ်သည်။ ဤ function သည် `id()` ကို သုံးသဖြင့် object ပြန်လည် အသုံးပြု
ခံရသည့် အခြေအနေတွင် မှားနိုင်သည်။ ထို့ကြောင့် တိကျသည့် တိုင်းတာမှုအတွက်
`tracemalloc` ကို သုံးသင့်သည်။

### 5.3 refcount အကွက် နှင့် immortal object

`ob_refcnt` သည် `Py_ssize_t` အမျိုးအစား ဖြစ်သည်။ 64-bit build တွင် 8 bytes
ဖြစ်သဖြင့် ကိုးကား ၉ သန်းကျော် (2**63) အထိ မှတ်နိုင်သည်။
Python 3.12 တွင် ထို အကွက်ကို တိုး/လျော့ လုပ်ခြင်း မလိုသည့် object
အုပ်စုတစ်ခု ရှိသည်။ ၎င်းတို့ကို immortal object ဟု ခေါ်ပြီး
counter ကို `2**32 - 1` ဟု သတ်မှတ်ထားသည်။

```python
import sys

print(sys.getrefcount(1))
# → 4294967295
print(sys.getrefcount(None))
# → 4294967295
print(sys.getrefcount(1) == 2**32 - 1)
# → True
```

`2**32 - 1` သည် 4294967295 ဖြစ်သည်။ ဤတန်ဖိုးကို မြင်လျှင် ထို object သည်
immortal ဖြစ်သည်ဟု သိနိုင်သည်။ အကျိုးမှာ `1`၊ `None`၊ `True` ကဲ့သို့
အမြဲ ရှိနေသည့် object များကို ခေါ်တိုင်း counter လျော့ခြင်း၊
သုည ဖြစ်ခြင်း မဖြစ်နိုင်သဖြင့် စစ်ဆေးမှု မလိုခြင်း ဖြစ်သည်။
PEP 683 တွင် ဖော်ပြထားသည့် တိုင်းတာမှုများအရ ဤပြောင်းလဲမှုက
အလျင် အနည်းငယ် တိုးတက်မှု ပေးသည်ဟု ဆိုသည်။ 3.11 နှင့် အောက်တွင်
ဤတန်ဖိုး မပေါ်ပါ။

```python
import sys

payload = {"k": 1}
print(sys.getrefcount(payload))
# → 2
```

သာမန် object တွင် counter သည် တကယ့် အရေအတွက် ဖြစ်သည်။ ထို့ကြောင့်
ဂဏန်း နှစ်မျိုးကို ခွဲခြားဖတ်တတ်ရမည်။ `2**32 - 1` သည် "မရေတွက်ပါ"
ဟု အဓိပ္ပာယ်ရပြီး ကျန်တန်ဖိုးများသည် အမှန် အရေအတွက် ဖြစ်သည်။

### 5.4 small-object allocator (`pymalloc`)

Python သည် object ငယ်တိုင်းအတွက် operating system ကို မခေါ်ပါ။
ခေါ်လျှင် နှေးလွန်းသည်။ ထို့ကြောင့် CPython တွင် အတွင်းပိုင်း
allocator တစ်ခု ရှိသည်။ ၎င်း၏ အလုပ်လုပ်ပုံမှာ အောက်ပါအတိုင်း ဖြစ်သည်။

- တောင်းသည့် အရွယ်အစားသည် 512 bytes သို့မဟုတ် ထိုထက် ငယ်လျှင်
  allocator က ကိုယ်တိုင် ခွဲဝေသည်။ ထို့ထက် ကြီးလျှင် system allocator
  သို့ တိုက်ရိုက် ပို့သည်။
- ကွက်လပ် အရွယ်အစားများကို 16 bytes အဆင့်ဖြင့် သတ်မှတ်ထားသည်။
  ထို့ကြောင့် 17 bytes တောင်းလျှင် 32 bytes ကွက်တစ်ခု ရသည်။
- ကွက်များကို **pool** တစ်ခုတွင် 4 KiB အတိုင်း စုထားသည်။ pool တစ်ခုတွင်
  အရွယ်အစား တူသည့် ကွက် ရာနှင့်ချီ ပါနိုင်သည်။
- pool များကို **arena** ဟု ခေါ်သည့် ကြီးမားသည့် ဘလောက်ထဲ တွဲထားသည်။
  arena တစ်ခု ကုန်လျှင် အသစ် တောင်းသည်။

```text
 arena  (large block)
 +-------------------------------+
 | pool | pool | pool | pool     |
 +-------------------------------+
     |
     v
 pool = 4 KiB, cut into 16B slots
 +-----+-----+-----+-----+-----+
 | 16B | 16B | 16B | 16B | free|
 +-----+-----+-----+-----+-----+
```

**Figure 5 — pool နှင့် arena ဖြင့် ဖွဲ့စည်းထားသည့် small-object allocator**

ပုံရှင်းလင်းချက်။ အပေါ်ဆုံးတွင် arena ဟု ခေါ်သည့် ကြီးမားသည့် ဘလောက်
ရှိသည်။ ထို ဘလောက်ကို pool လေးခု ခွဲထားသည်ကို မြင်ရသည်။
တစ်ခုချင်းစီသို့ ဆင်းကြည့်လျှင် pool တစ်ခုသည် 4 KiB ဖြစ်ပြီး
အရွယ်အစား တူသည့် ကွက် (slot) များ အဖြစ် ဖြတ်ထားသည်။ ဤပုံတွင်
ကွက် တစ်ကွက်လျှင် 16 bytes ဖြစ်သည်။ ကွက် လေးကွက်ကို အသုံးပြုထားပြီး
တစ်ကွက် လွတ်နေသည်ကို `free` ဟု ပြထားသည်။ object အသစ် တစ်ခု
တောင်းလာလျှင် allocator သည် ဤ လွတ်နေသည့် ကွက်ကို ပေးသည်။
ကွက်အားလုံး ကုန်လျှင် pool အသစ် တစ်ခု ဖွင့်သည်။ pool အားလုံး ကုန်လျှင်
arena အသစ် တောင်းသည်။ ဤအဆင့်လိုက် ဖွဲ့စည်းမှုကြောင့် object ငယ်
များစွာ ဖန်တီး/ဖျက်ခြင်းသည် system call မလိုဘဲ မြန်မြန် ဖြစ်သည်။
အကျိုးဆက်မှာ object ငယ်တစ်ခုစီသည် 16 bytes အဆင့်သို့ ဝိုင်းတက်သည့်
နေရာတွင် memory အနည်းငယ် ပိုကုန်ခြင်း ဖြစ်သည်။ ဤအချက်များသည်
CPython ၏ အတွင်းပိုင်း အကောင်အထည်ဖော်မှု ဖြစ်ပြီး အာမခံချက် မဟုတ်ပါ။

### 5.5 list နှင့် dict ၏ ကြိုတင် နေရာချထားမှု

list သည် item တစ်ခု ထည့်တိုင်း memory တောင်းခြင်း မဟုတ်ပါ။
နေရာ ကုန်လျှင် ပိုကြီးသည့် နေရာ တောင်းပြီး ဟောင်းကို ကူးသည်။
ထို ကြိုတင် နေရာချထားမှုကြောင့် `append` သည် အများအားဖြင့်
O(1) ဖြစ်သည်။ ဈေးနှုန်းမှာ memory ပိုကုန်ခြင်း ဖြစ်သည်။

```python
import sys

lst = []
previous = sys.getsizeof(lst)
steps = []
for i in range(70):
    lst.append(i)
    size = sys.getsizeof(lst)
    if size != previous:
        steps.append((i + 1, size))
        previous = size
print(steps)
# → [(1, 88), (5, 120), (9, 184), (17, 248), (25, 312), (33, 376), (41, 472), (53, 568), (65, 664)]
```

item ၁ ခုတွင် အရွယ် 88 bytes ဖြစ်သည်။ ထို အရွယ်သည် item ၄ ခု ဆံ့သည်
(56 + 4×8 = 88)။ item ၅ ခုတွင် 120 bytes (8 ခု ဆံ့သည်)။ ထို့နောက် 16၊
24၊ 32၊ 40၊ 52၊ 64၊ 76 ဟု တိုးသည်။ တိုးတိုင်း နှစ်ဆ မဟုတ်ဘဲ
လက်ရှိ အရေအတွက်၏ ၁၂.၅ ရာခိုင်နှုန်းခန့် ပိုသည့် နေရာ ယူသည်။
ဤ ရာခိုင်နှုန်းသည် အလျင် နှင့် memory ကြား အပေးအယူ ဖြစ်သည်။
item ၁၀၀၀ ရှိသည့် list တွင် လွတ်နေသည့် နေရာ အနည်းငယ် အမြဲ ပါသည်။

dict တွင်လည်း အလားတူ ဖြစ်သည်။

```python
import sys

d = {}
previous = sys.getsizeof(d)
steps = []
for i in range(400):
    d[i] = i
    size = sys.getsizeof(d)
    if size != previous:
        steps.append((i + 1, size))
        previous = size
print(steps[:5])
# → [(1, 224), (6, 352), (11, 632), (22, 1168), (43, 2264)]
```

dict သည် ထည့်သည့် အရေအတွက် ၁၊ ၆၊ ၁၁၊ ၂၂၊ ၄၃ ဟု တိုးသည့် အခါတွင်
နေရာ တောင်းသည်။ အရေအတွက် တိုးတိုင်း အရွယ်အစားသည် ခန့်မှန်း
နှစ်ဆ ဖြစ်သည်။ ထို့ကြောင့် dict ကြီးတစ်ခုကို တစ်ခုချင်း ထည့်ခြင်းထက်
အစတည်းမှ သိသည့် အရေအတွက်ဖြင့် တည်ဆောက်ခြင်းက memory ပိုတိကျသည်။
### 5.6 `tracemalloc` ကို မှန်ကန်စွာ သုံးခြင်း

`tracemalloc` သည် allocation တိုင်းကို ဖမ်းယူပြီး မည်သည့် ကုဒ်လိုင်းမှ
တောင်းသည်ကို မှတ်သည်။ သုံးသည့် အစီအစဉ်မှာ သုံးဆင့် ဖြစ်သည်။

1. `tracemalloc.start(nframe)` — စတင်သည်။ `nframe` သည် မှတ်မည့်
   call stack အနက်ကို သတ်မှတ်သည်။ မပေးလျှင် 1 ဖြစ်သည်။
   function အတွင်းမှ ခေါ်သည့် နေရာကို ရှာလိုလျှင် 10 သို့မဟုတ် 25 ပေးရမည်။
2. အလုပ် လုပ်သည်။
3. `take_snapshot()` ဖြင့် ဓာတ်ပုံ ရိုက်ပြီး `compare_to` ဖြင့်
   ဓာတ်ပုံ နှစ်ခုကို နှိုင်းယှဉ်သည်။

```python
import tracemalloc

tracemalloc.start()
before = tracemalloc.take_snapshot()

churn = [bytearray(10_000) for _ in range(10)]

after = tracemalloc.take_snapshot()
top = after.compare_to(before, "lineno")[0]
print(top.size_diff, top.count_diff)
# → 100698 21

del churn
freed = sum(stat.size_diff for stat in tracemalloc.take_snapshot().compare_to(after, "lineno"))
print(freed)
# → -99400
tracemalloc.stop()
```

ပထမ နှိုင်းယှဉ်မှုတွင် bytes 100,698 နှင့် allocation 21 ခု တိုးသည်။
bytearray ၁၀ ခုအတွက် 100,000 bytes ဖြစ်ပြီး ကျန် 698 bytes သည်
list နှင့် အတွင်းပိုင်း ဖွဲ့စည်းမှု ဖြစ်သည်။ `del churn` ပြီးနောက်
စုစုပေါင်း ကွာခြားချက်သည် -99,400 bytes ဖြစ်သည်။ ဆိုလိုသည်မှာ
memory ပြန်ရပြီဟု အဓိပ္ပာယ်ရသည်။ ဤနည်းဖြင့် "ဘယ်လိုင်းက ဘယ်လောက်
တိုးသည်" ကို လိုင်းနံပါတ်ဖြင့် တိုက်ရိုက် သိနိုင်သည်။

`compare_to` ၏ ဒုတိယ argument သည် စီစဉ်သည့် နည်းလမ်း ဖြစ်သည်။
`"lineno"` သည် လိုင်းအလိုက်၊ `"traceback"` သည် ခေါ်သည့် လမ်းကြောင်း
အလိုက်၊ `"filename"` သည် ဖိုင်အလိုက် ဖြစ်သည်။ `"traceback"` ကို
သုံးလျှင် `tracemalloc.start(25)` ဖြင့် အနက်ကို ကြိုတင် သတ်မှတ်ရမည်။

framework နှင့် library များ၏ allocation များက ရလဒ်ကို ဖုံးလွှမ်းနိုင်သည်။
ထို အခါ filter ဖြင့် ဖယ်နိုင်သည်။

```python
import tracemalloc

tracemalloc.start()
rows = [str(i) for i in range(1000)]
snap = tracemalloc.take_snapshot()
mine = snap.filter_traces([
    tracemalloc.Filter(False, tracemalloc.__file__),
])
print(len(mine.statistics("lineno")) > 0)
# → True
tracemalloc.stop()
```

`Filter(False, path)` သည် ထို ဖိုင်မှ allocation များကို ဖယ်သည်။
`True` ပေးလျှင် ထို ဖိုင်တစ်ခုတည်းကိုသာ ထားသည်။ ဤနည်းဖြင့်
ကိုယ့် ကုဒ်မှ allocation ကိုသာ ကြည့်နိုင်သည်။

`tracemalloc` သည် အခမဲ့ မဟုတ်ပါ။ ဤစာရေးသူ၏ စက်တွင် string 20,000
ခု ဖန်တီးသည့် အလုပ်ကို `timeit` ဖြင့် တိုင်းလျှင် ပုံမှန် 0.00077
စက္ကန့်၊ `tracemalloc` ဖွင့်ထားစဉ် 0.01223 စက္ကန့် ရသည်။
ဆိုလိုသည်မှာ ၁၆ ဆခန့် နှေးသည်။ ထို့ကြောင့် `tracemalloc` ကို
ထုတ်လုပ်မှုတွင် အမြဲ ဖွင့်မထားရပါ။ စမ်းသပ်မှု၊ benchmark နှင့်
ပြဿနာ ရှာသည့် အခါတွင်သာ ဖွင့်ပြီး ပြီးတိုင်း `stop()` ခေါ်ရမည်။

`get_traced_memory()` သည် `(current, peak)` ကို ပြန်ပေးသည်။
`peak` သည် စတင်သည့် အခိုက်မှ ယခုအထိ အမြင့်ဆုံး တန်ဖိုး ဖြစ်သည်။
`stop()` ပြီးနောက် ခေါ်လျှင် `(0, 0)` ရသည်။ ထို အချက်ကို သိထားလျှင်
"တိုင်းတာမှု မရတော့ဘူး" ဆိုသည့် အခြေအနေကို ရှင်းနိုင်သည်။

### 5.7 မည်သည့် ကိရိယာက မည်သည့် မေးခွန်းကို ဖြေသနည်း

| ကိရိယာ | ဖြေနိုင်သည့် မေးခွန်း | ကုန်ကျစရိတ် |
|---|---|---|
| `sys.getsizeof(obj)` | ဤ object တစ်ခုတည်း ဘယ်လောက် ကြီးသနည်း | အလွန် နည်း |
| ကိုယ်တိုင်ရေးသည့် deep size | ဤ သစ်ပင် တစ်ခုလုံး ဘယ်လောက် ကြီးသနည်း | နည်း (သို့သော် မှားနိုင်သည်) |
| `tracemalloc` | မည်သည့် လိုင်းက ဘယ်လောက် တောင်းသနည်း၊ အချိန်နှင့်အမျှ ဘယ်လို ပြောင်းသနည်း | မြင့် (အလျင် ၁၀ ဆကျော် ကျ) |
| `gc.get_objects()` | လက်ရှိ ရှင်နေသည့် tracked object မည်မျှ ရှိသနည်း | အလယ်အလတ် |
| `gc.get_referrers(obj)` | ဤ object ကို ဘယ်သူ ကိုင်ထားသနည်း | အလယ်အလတ်၊ သတိထားရမည် |
| `timeit` | ဤ ကုဒ်က ဘယ်လောက် မြန်သနည်း | နည်း |

`gc.get_referrers` ကို သတိထားရသည်။ ၎င်းသည် ကိုးကား ရှာရန် object
အားလုံးကို ဖြတ်ကြည့်သဖြင့် နှေးသည်။ ထို့အပြင် ရလဒ်ထဲတွင်
`get_referrers` ကိုယ်တိုင် ဖန်တီးသည့် ယာယီ list ပါလာနိုင်သည်။
ထို့ကြောင့် ရလဒ်ကို စစ်ရန် လိုသည်။

```python
import gc

payload = {"k": 1}


def holder():
    local = {"ref": payload}
    return len(local)


holder()
kinds = sorted({type(ref).__name__ for ref in gc.get_referrers(payload)})
print(kinds)
# → ['dict']
```

ဤနေရာတွင် dict တစ်ခုသာ ကိုင်ထားသည်ဟု ပြသည်။ အမှန်တကယ်
`payload` ကို ကိုင်ထားသည့် dict မှာ ယာယီ dict ဖြစ်ပြီး function
ပြီးသည်နှင့် ပျက်သွားသည်။ module အဆင့် အမည်ကိုမူ frame က
ကိုင်ထားသဖြင့် ရလဒ်ထဲ မပါပါ။ ဤအချက်က ကိရိယာ၏ ကန့်သတ်ချက်ကို
ပြသည်။

### 5.8 production ပုံစံ — ကန့်သတ်ထားသည့် cache

ရှည်လျားစွာ run သည့် service တွင် အဖြစ်များဆုံး leak မှာ
ကန့်သတ်ချက် မရှိသည့် cache ဖြစ်သည်။ အောက်ပါ function နှစ်မျိုးက
ထို ကွာခြားချက်ကို ပြသည်။

```python
import tracemalloc


def serve(n, limit):
    cache = {}
    for i in range(n):
        cache[i] = {"id": i, "body": "x" * 50}
        if limit is not None and len(cache) > limit:
            cache.pop(next(iter(cache)))
    return cache


tracemalloc.start()
unbounded = serve(2000, None)
print(tracemalloc.get_traced_memory()[0])
# → 496112
del unbounded
tracemalloc.stop()

tracemalloc.start()
bounded = serve(2000, 200)
print(tracemalloc.get_traced_memory()[0])
# → 47176
print(len(bounded))
# → 200
del bounded
tracemalloc.stop()
```

တောင်းခံမှု ၂,၀၀၀ ကို ကန့်သတ်ချက် မရှိဘဲ သိမ်းလျှင် 496,112 bytes
ဖြစ်သည်။ ကန့်သတ်ချက် ၂၀၀ ဖြင့် သိမ်းလျှင် 47,176 bytes ဖြစ်သည်။
ဆယ်ဆကျော် ကွာသည်။ `next(iter(cache))` သည် dict တွင် ပထမ
ထည့်ခဲ့သည့် key ကို ပြန်ပေးသဖြင့် အဟောင်းဆုံး ကို ဖယ်ခြင်း
(FIFO) ဖြစ်သည်။ Python 3.7 မှစ၍ dict သည် ထည့်သည့် အစီအစဉ်ကို
ထိန်းထားသဖြင့် ဤနည်းက အားကိုးနိုင်သည်။

```mermaid
flowchart LR
    A["ပြဿနာ: memory တိုးနေသည်"] --> B["tracemalloc.start()"]
    B --> C["သံသယ ဖြစ်သည့် အလုပ်ကို run"]
    C --> D["snapshot နှစ်ခု နှိုင်းယှဉ်"]
    D --> E["လိုင်း အလိုက် တိုးသည့် bytes ကြည့်"]
    E --> F{"သံသရာ ဖြစ်သလား"}
    F -->|"ဟုတ်သည်"| G["gc.collect() နှင့် __del__ စစ်"]
    F -->|"မဟုတ်"| H["ကိုးကား ကိုင်ထားသည့် နေရာ ရှာ"]
    H --> I["ကန့်သတ်ချက် သတ်မှတ် / ကိုးကား ဖြတ်"]
    G --> I
    I --> J["ပြန် တိုင်း၊ ကွာခြားချက် အတည်ပြု"]
```

**Figure 6 — memory တိုးလာသည့် ပြဿနာကို ရှာသည့် အစီအစဉ်**

ပုံရှင်းလင်းချက်။ ပုံသည် ဘယ်မှ စ၍ ဘယ်လို ဆုံးဖြတ်သည်ကို ပြသည်။
ပထမအဆင့်တွင် `tracemalloc` ကို ဖွင့်သည်။ ထို့နောက် သံသယ ရှိသည့်
အလုပ်ကို run ပြီး ဓာတ်ပုံ နှစ်ခု ရိုက်သည်။ တတိယအဆင့်တွင် ဓာတ်ပုံ
နှစ်ခုကို နှိုင်းယှဉ်ပြီး မည်သည့် လိုင်းက မည်မျှ တိုးသည်ကို ကြည့်သည်။
ထို့နောက် မေးခွန်း တစ်ခု မေးသည် — "သံသရာ ဖြစ်သလား"။ ဟုတ်လျှင်
`gc` နှင့် `__del__` ကို စစ်ရမည်။ မဟုတ်လျှင် တစ်နေရာရာက
ကိုးကား ကိုင်ထားခြင်း ဖြစ်သဖြင့် ထို နေရာကို ရှာရမည်။ နောက်ဆုံးတွင်
ကန့်သတ်ချက် သတ်မှတ်ခြင်း သို့မဟုတ် ကိုးကား ဖြတ်ခြင်းဖြင့် ပြင်ပြီး
ပြန် တိုင်းကာ အတည်ပြုရသည်။ ဤအစီအစဉ်တွင် အဆင့် တစ်ဆင့်ကိုမျှ
ကျော်၍ မရပါ။ အကြောင်းမှာ "ဖြေရှင်းချက်" သည် ပြဿနာ အမျိုးအစားပေါ်
မူတည်သဖြင့် ဖြစ်သည်။

memory နှင့် အလျင် ကြား အပေးအယူကို အောက်ပါဇယားတွင် စုစည်းထားသည်။

| ရွေးချယ်မှု | memory | အလျင် | ဘယ်အခါ |
|---|---|---|---|
| generator | နည်း (ကိန်းသေ) | တစ်ကြိမ်သာ ဖတ်လျှင် မြန် | ဖိုင်/stream ကြီး |
| list | များ | ပြန်ဖတ်လျှင် မြန် | နှစ်ကြိမ် အထက် သုံးလျှင် |
| `dict` cache ကန့်သတ်ချက်ပါ | အလယ်အလတ် | မြန် | service တွင် |
| `deepcopy` | နှစ်ဆ | နှေး | လိုအပ်မှသာ |
| `gc.disable()` | ပိုများ (cycle) | တိုင်းပြီးမှ | အလွန်ရှားသည် |

ဤဇယားတွင် အရေးကြီးသည့် အချက်မှာ "အမြဲ မှန်သည်" ဆိုသည့် ရွေးချယ်မှု
မရှိခြင်း ဖြစ်သည်။ မိမိ အလုပ်တွင် တိုင်းပြီးမှ ဆုံးဖြတ်ရမည်။
## 6. နှိုင်းယှဉ်ဇယား

အောက်ပါ ဇယားများသည် ဤ module တွင် ဆွေးနွေးခဲ့သည့် ယန္တရားများကို
တစ်နေရာတည်းတွင် နှိုင်းယှဉ်ထားသည်။ ပထမ ဇယားသည် ယန္တရား တစ်ခုစီက
ဘာကို ဖြေရှင်းသည်ကို ပြသည်။

| ယန္တရား | ဘယ်အခါ အလုပ်လုပ်သည် | ဖြေရှင်းနိုင်သည့် ပြဿနာ | ကန့်သတ်ချက် |
|---|---|---|---|
| reference counting | ကိုးကား ပြောင်းတိုင်း | သာမန် object ပြန်လွှတ်ခြင်း | သံသရာ ကို မဖျက်နိုင် |
| garbage collection | သတ်မှတ်ချက် ပြည့်လျှင် သို့မဟုတ် `gc.collect()` | သံသရာ ဖျက်ခြင်း | အချိန်ကုန်သည် |
| `tracemalloc` | ကိုယ်တိုင် ဖွင့်သည့်အခါ | မည်သည့်နေရာက ယူသည်ကို ရှာခြင်း | run အမြန်နှုန်း ကျသည် |
| generator | အခြေခံ တစ်ခုချင်း ထုတ်သည့်အခါ | အခြေခံ အများအပြား သိမ်းခြင်း | တစ်ကြိမ်သာ ဖတ်နိုင် |
| `with` / `try/finally` | block မှ ထွက်သည့်အခါ | ဖိုင်၊ connection ပိတ်ခြင်း | ကိုယ်တိုင် ရေးရသည် |

reference counting နှင့် garbage collection ကို ခွဲခြားသည့် ဇယား —

| မေးခွန်း | reference counting | garbage collection |
|---|---|---|
| ဘယ်အခါ လုပ်သနည်း | count သုည ဖြစ်သည့် အခိုက် | သတ်မှတ်ချက် ပြည့်သည့် အခိုက် |
| ဘယ်လောက် မြန်သနည်း | ချက်ချင်း | နောက်ကျနိုင်သည် |
| ဘာကို မဖျက်နိုင်သနည်း | သံသရာ | — (သံသရာကို ဖျက်သည်) |
| ကုန်ကျစရိတ် | object တိုင်းတွင် counter ၈ bytes | စစ်ဆေးမှု တစ်ကြိမ်လျှင် မည်မျှ နှေးသည် |
| ထိန်းချုပ်နိုင်ခြင်း | မရ | `gc.enable()` / `disable()` / `collect()` |

memory ပြဿနာ အမျိုးအစား နှင့် ဖြေရှင်းနည်း —

| လက္ခဏာ | အများအားဖြင့် အကြောင်းရင်း | ဖြေရှင်းနည်း |
|---|---|---|
| တဖြည်းဖြည်း တိုးသည်၊ ဘယ်တော့မှ မကျ | ကန့်သတ်ချက် မရှိသည့် cache / list | ကန့်သတ်ချက်၊ ကိုးကား ဖြတ် |
| `del` ပြီးတာတောင် မကျ | အခြား အမည် သို့မဟုတ် container က ကိုင်ထားသည် | `gc.get_referrers` ဖြင့် ရှာ |
| သံသရာ ဖြစ်နေသည် | object နှစ်ခု အချင်းချင်း ညွှန်သည် | `gc.collect()` |
| `__del__` မလုပ်ဘဲ ပျောက်သည် | သံသရာ ထဲ ပါသည် | `with` သို့မဟုတ် `finally` |
| `peak` မြင့်ပြီး `current` နည်း | တစ်ကြိမ် ကြီးမားစွာ တောင်းသည် | အပိုင်းလိုက် ဖတ်၊ generator |

## 7. မည်သည့် အဆင့်ကို ဘယ်အချိန် သုံးရမည်

အဆင့် တစ်ခုစီသည် မေးခွန်း အမျိုးအစား တစ်မျိုးအတွက် ရည်ရွယ်ထားသည်။
မိမိ ရင်ဆိုင်နေသည့် လက္ခဏာကို ရှာပြီး ထို အဆင့်သို့ တိုက်ရိုက် ခုန်နိုင်သည်။

- **Beginner အဆင့်ကို ဘယ်အခါ။** `b = a` ပြီးနောက် ရလဒ် မမျှော်လင့်ဘဲ
  ပြောင်းနေလျှင်၊ `is` နှင့် `==` ကို ရောနေလျှင်။ ဤအဆင့်က
  နေ့စဉ် ရေးသည့် ကုဒ် ၉၀ ရာခိုင်နှုန်းအတွက် လုံလောက်သည်။
- **Core အဆင့်ကို ဘယ်အခါ။** `sys.getrefcount` ဖြင့် စစ်ရန် လိုလျှင်၊
  cycle ရှိသည်ဟု သံသယ ရှိလျှင်၊ function ၏ default argument ကြောင့်
  ရလဒ် ရောထွေးလျှင်။
- **Advanced အဆင့်ကို ဘယ်အခါ။** service က ရက်/လ ပေါင်းများစွာ run လျှင်၊
  `__del__` ဖြင့် ရှင်းသည့် ကုဒ် ရှိလျှင်၊ exception ကို သိမ်းထားသည့်
  ကုဒ် ရှိလျှင်။
- **Expert အဆင့်ကို ဘယ်အခါ။** memory ပြဿနာကို ဂဏန်းဖြင့် သက်သေပြရန်
  လိုလျှင်၊ library တစ်ခု ရေးလျှင်၊ container အရွယ်အစားက
  အရေးပါလာလျှင်။

အများအားဖြင့် လူတိုင်းသည် အဆင့် ၁ နှင့် ၂ ကို လိုအပ်သည်။ အဆင့် ၃ နှင့် ၄ ကို
ပြဿနာ ပေါ်လာမှ ပြန်ဖတ်လျှင် လုံလောက်သည်။

## 8. အမှားများ နှင့် သတိပြုရန်

1. **`__del__` ကို အလုပ်များ မလုပ်ခိုင်းရ။** destructor သည် မည်သည့်အချိန်
   အလုပ်လုပ်မည်ကို အာမခံချက် မရှိပါ။ interpreter ပိတ်ချိန်တွင်လည်း
   အလုပ်လုပ်နိုင်သည်။ ထို အခိုက်တွင် ကမ္ဘာလုံးဆိုင်ရာ အမည်များ
   ဖျက်ခံနေပြီ ဖြစ်နိုင်သည်။ အရေးကြီးသည့် သိမ်းဆည်းမှုကို `__del__` တွင်
   မထားရ။ `with` statement သို့မဟုတ် `try/finally` ကို သုံးရမည်။
2. **`gc.disable()` ကို ရှည်လျားစွာ မထားရ။** သံသရာများ စုပုံလာပြီး
   memory တိုးလာမည်။ ပိတ်ထားလျှင် အလုပ်တစ်ခု ပြီးတိုင်း `gc.collect()`
   ကို ကိုယ်တိုင် ခေါ်ရမည်။
3. **`sys.getrefcount` ၏ တန်ဖိုးကို တိုက်ရိုက် မနှိုင်းယှဉ်ရ။** build အလိုက်
   တစ် ကွာနိုင်သည်။ `2**32 - 1` သည် immortal ၏ အမှတ်အသား ဖြစ်သည်။
   `1`၊ `None`၊ `True` တို့တွင် ထို တန်ဖိုး ရသည်။
4. **ကြီးမားသည့် list ကို ဖျက်ရန် `del` ကို အားကိုးခြင်း။** container ထဲ
   အခြား ကိုးကား ကျန်နေလျှင် memory မပြန်ရပါ။ `clear()` က
   အတွင်းပိုင်း ကိုးကားမှုကို တိုက်ရိုက် ဖျက်သည်။
5. **`tracemalloc` ကို မပိတ်ဘဲ ထားခြင်း။** ထုတ်လုပ်မှု ကုဒ်တွင် ဖွင့်ထား
   လျှင် အလုပ်လုပ်မှု ၁၀ ဆကျော် နှေးလာမည်။
6. **`gc.collect()` ကို အလျင် ဖြေရှင်းနည်း ထင်ခြင်း။** ၎င်းသည်
   သံသရာ ရှာရန် heap တစ်ခုလုံးကို ဖြတ်သည်။ မလိုအပ်ဘဲ ခေါ်လျှင်
   ပိုနှေးသည်။
7. **default argument တွင် mutable object ထားခြင်း။** `__defaults__` ကို
   စစ်လျှင် တွေ့နိုင်သည်။ `None` သို့မဟုတ် sentinel ကို သုံးရမည်။
8. **exception object ကို ရေရှည် သိမ်းခြင်း။** traceback မှတစ်ဆင့်
   frame တစ်ခုလုံး ဆက်ရှင်သည်။ စာသားအဖြစ် ပြောင်းပြီး သိမ်းရမည်။
9. **`gc.garbage` ကို ကိုယ်တိုင် ရှင်းရန် မေ့ခြင်း။** ၎င်းသည်
   အလိုအလျောက် မရှင်းပါ။ list ကိုယ်တိုင် leak တစ်ခု ဖြစ်လာသည်။
10. **`getsizeof` ကို တိမ်တွင် အားကိုးခြင်း။** ၎င်းသည် object တစ်ခုတည်း၏
    အရွယ်အစား ဖြစ်သည်။ အတွင်းထဲရှိ string များ မပါပါ။

## 9. ကိုယ်တိုင် စစ်ဆေးရန် မေးခွန်း

**1. (Beginner) `b = a` ပြီးနောက် `b` ကို ပြင်လျှင် `a` ပါ ပြောင်းသနည်း။**
object တစ်ခုတည်းကို အမည် နှစ်ခု ကိုင်ထားလျှင် ပြောင်းသည်။ list၊ dict
ကဲ့သို့ ပြောင်းလဲနိုင်သည့် object တွင် မြင်ရမည်။ int၊ str ကဲ့သို့
ပြောင်းမရသည့် object တွင် `b = b + 1` သည် object အသစ် ဖန်တီးသဖြင့်
`a` မပြောင်းပါ။

**2. (Beginner) `is` နှင့် `==` ကို ဘယ်အခါ သုံးသနည်း။**
`is` ကို `None`၊ sentinel နှင့် "object တစ်ခုတည်းလား" စစ်ရာတွင် သုံးသည်။
တန်ဖိုး နှိုင်းယှဉ်ရန် `==` ကို သုံးသည်။

**3. (Core) `sys.getrefcount(x)` က `2` ပြန်သည်ကို ဘယ်လို ဖတ်မည်နည်း။**
တကယ့် counter သည် ၁ ဖြစ်သည်။ function ကိုယ်တိုင် ကိုးကား တစ်ခု
ထပ်တိုးသဖြင့် ၂ ရသည်။ ထို့ကြောင့် ကွာခြားချက်ကိုသာ ကြည့်ရမည်။

**4. (Core) `del x` သည် memory ကို ချက်ချင်း ပြန်ပေးသနည်း။**
အခြား ကိုးကား မကျန်လျှင် ပြန်ပေးသည်။ အခြား ကိုးကား ကျန်နေလျှင်
counter လျော့ရုံသာ ဖြစ်သည်။

**5. (Core) သံသရာတစ်ခုကို `gc.collect()` မခေါ်ဘဲ ဖျက်နိုင်သနည်း။**
မဖျက်နိုင်ပါ။ counter သည် သုည မဖြစ်နိုင်သဖြင့် gc က ကောက်ယူရသည်။
သို့သော် အလိုအလျောက် သတ်မှတ်ချက် ပြည့်လျှင် gc ကိုယ်တိုင် ခေါ်ပေးသည်။

**6. (Core) mutable default argument ကို ဘယ်လို ရှာမည်နည်း။**
function ၏ `__defaults__` ကို ကြည့်သည်။ ထို tuple ထဲတွင် list သို့မဟုတ်
dict ပါလျှင် အန္တရာယ် ရှိသည်။ ကုဒ် စစ်သည့် ကိရိယာများကလည်း
ဤပုံစံကို ဖမ်းသည်။

**7. (Core) `tracemalloc` နှင့် `gc` က ဘာကွာသနည်း။**
`gc` သည် object များကို ဖျက်ရန် ဖြစ်သည်။ `tracemalloc` သည် memory
အသုံးပြုမှုကို တိုင်းတာရန် ဖြစ်သည်။ တစ်ခုက သန့်ရှင်းရေး၊
တစ်ခုက စစ်ဆေးရေး ဖြစ်သည်။

**8. (Advanced) `__del__` ထဲမှ exception ဖြစ်လျှင် ဘာဖြစ်သနည်း။**
program မရပ်ပါ။ interpreter က "Exception ignored" ဟု stderr တွင်
ရေးပြီး ဆက်သွားသည်။ ထို့ကြောင့် ချို့ယွင်းချက်ကို သတိမထားမိနိုင်။

**9. (Advanced) `except ... as e` ပြီးနောက် `e` ကို သုံးလျှင် ဘာဖြစ်သနည်း။**
`NameError` တွေ့သည်။ Python က block အဆုံးတွင် ထို အမည်ကို
ကိုယ်တိုင် ဖျက်သဖြင့် ဖြစ်သည်။ ထို အပြုအမူသည် traceback သံသရာကို
ဖြတ်ရန် ဖြစ်သည်။

**10. (Expert) `sys.getrefcount(1)` က ဂဏန်း ကြီးတစ်ခု ပြန်သည်မှာ ဘာလဲ။**
Python 3.12 တွင် `1` သည် immortal object ဖြစ်သည်။ counter ကို
`2**32 - 1` ဟု ပိတ်ထားသဖြင့် ထို ဂဏန်း ရသည်။ ဤတန်ဖိုးကို
ကိုးကား အရေအတွက် အဖြစ် မကောက်ရပါ။

## 10. အနှစ်ချုပ်

- Python တွင် object တိုင်း၏ အစတွင် `refcount` နှင့် type pointer ရှိသည်။
  count သုည ဖြစ်သည်နှင့် memory ချက်ချင်း ပြန်ရသည်။
- `sys.getrefcount` သည် အမှန် counter ထက် တစ် ပိုပြသည်။ ဂဏန်းသည်
  version အလိုက် ကွာနိုင်သဖြင့် ကွာခြားချက်ကိုသာ ကြည့်ရမည်။
- သံသရာ ဖြစ်နေသည့် object များကို reference counting က မဖျက်နိုင်ပါ။
  `gc` က generation သုံးဆင့်ဖြင့် ရှာပြီး ဖျက်သည်။
- `__del__` သည် အချိန် အာမခံချက် မရှိသည့် finalizer ဖြစ်သည်။
  အရေးကြီးသည့် ရှင်းလင်းရေးကို `with` သို့မဟုတ် `finally` တွင် ထားရမည်။
- mutable default argument သည် function ခေါ်တိုင်း object တစ်ခုတည်းကို
  ပြန်သုံးသည်။ `None` သို့မဟုတ် sentinel ဖြင့် ဖြေရှင်းသည်။
- generator သည် memory ကို ကိန်းသေ အတိုင်း ထိန်းထားသည်။ list သည်
  အရေအတွက်နှင့်အမျှ ကြီးထွားသည်။
- ခန့်မှန်းခြင်းဖြင့် memory ပြဿနာကို မဖြေနိုင်ပါ။ `tracemalloc` ဖြင့်
  လိုင်းအလိုက် တိုင်းပြီး ဓာတ်ပုံ နှစ်ခု နှိုင်းယှဉ်ရမည်။
- တိုင်းတာမှု တိုင်းတွင် ကုန်ကျစရိတ် ရှိသည်။ `tracemalloc` က
  အလျင်ကို ၁၀ ဆကျော် ကျဆင်းစေနိုင်သဖြင့် လိုအပ်သည့် အခါတွင်သာ
  ဖွင့်ရမည်။
