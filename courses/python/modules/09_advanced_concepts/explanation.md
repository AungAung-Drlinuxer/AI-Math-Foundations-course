# Module 09 — Advanced Concepts (Iterator, Generator, Decorator)

ဤ module သည် `9-Advance Python Concepts` notebook သုံးခု — `9.1-Iterators.ipynb`,
`9.2-Generators.ipynb`, `9.3-Decorators.ipynb` — ကို အခြေခံပြီး ရေးသားထားသည်။
ရည်မှန်းချက်မှာ data တစ်ခုကို အစအဆုံး memory ထဲ မထည့်ဘဲ တစ်ခုချင်း ဆွဲထုတ်နည်း
(iterator, generator) နှင့် function တစ်ခု၏ အပြုအမူကို ၎င်း၏ code ကို မပြင်ဘဲ
ချဲ့ထွင်နည်း (decorator) ကို နားလည်ရန် ဖြစ်သည်။ အပိုင်းသုံးပိုင်းသည် တစ်ခုနှင့်
တစ်ခု ဆက်စပ်နေသည် — decorator သည် function ကို object အဖြစ် ကိုင်တွယ်သည်၊
generator သည် iterator protocol ကို အတိုချုံ့ ရေးသည့် နည်းလမ်း ဖြစ်သည်။
ထို့ကြောင့် အစီအစဉ်အတိုင်း ဖတ်ရန် လိုအပ်သည်။

## 0. ဤ module ကို မည်သို့ ဖတ်ရမည်

ဤစာတမ်းကို အဆင့် လေးဆင့်ဖြင့် ဖွဲ့စည်းထားသည်။ အဆင့်တစ်ခုစီသည် ရှေ့အဆင့်ကို
အခြေခံပြီး အသစ်သော အကြောင်းအရာကို ထပ်တိုးသည်။ ခေါင်းစဉ်တစ်ခုကို ကျော်ဖတ်လျှင်
နောက်အဆင့်တွင် ရှင်းလင်းချက် ပြတ်တောက်သွားနိုင်သည်။ မိမိ အခြေအနေနှင့်
ကိုက်ညီသည့် နေရာမှ စတင်ဖတ်နိုင်သည်။

| အဆင့် | အခန်း | ရရှိမည့် စွမ်းရည် | ခန့်မှန်း အချိန် |
|---|---|---|---|
| Beginner | အခန်း 2 | `for` loop ၏ အတွင်းပိုင်း အလုပ်လုပ်ပုံကို စကားလုံးဖြင့် ပြောနိုင်ခြင်း | ၂၀ မိနစ် |
| Core | အခန်း 3 | iterator class ရေးခြင်း၊ generator ရေးခြင်း၊ decorator ရေးခြင်း | ၉၀ မိနစ် |
| Advanced | အခန်း 4 | ထောင်ချောက်များ၊ ကုန်ကျစရိတ်၊ `StopIteration` ၏ အသေးစိတ် | ၆၀ မိနစ် |
| Expert | အခန်း 5 | CPython ၏ အတွင်းပိုင်း အပြုအမူ၊ တိုင်းတာခြင်း၊ production ပုံစံ | ၉၀ မိနစ် |

အခန်း 6 မှ 10 အထိတွင် နှိုင်းယှဉ်ဇယား၊ ရွေးချယ်သည့် လမ်းညွှန်၊ အမှားစာရင်း၊
ကိုယ်တိုင် စစ်ဆေးရန် မေးခွန်း နှင့် အနှစ်ချုပ် ပါဝင်သည်။ ထို အခန်းများကို
module တစ်ခုလုံး ဖတ်ပြီးမှ ပြန်ဖတ်လျှင် အကျိုးရှိသည်။ code block တိုင်းကို
Python 3.12 တွင် run ပြီး ရလဒ်ကို `# →` comment အဖြစ် ထည့်ထားသည်။
မိမိ စက်တွင် ထို ရလဒ်အတိုင်း ရမရ စမ်းသပ်ရန် လိုအပ်သည်။

## 1. ပြဿနာ — data အားလုံးကို အရင်ထုတ်လုပ်ခြင်း၏ ကုန်ကျစရိတ်

list comprehension ဖြင့် တန်ဖိုး တစ်သန်းကို ထုတ်လုပ်လျှင် တန်ဖိုးအားလုံးသည်
တစ်ပြိုင်နက် memory ထဲ ရောက်သည်။ ပထမတန်ဖိုးကို ဖတ်ရန်သာ လိုအပ်သည့်အခါတွင်
ကျန်တန်ဖိုးများအတွက် memory ကို အလဟဿ သုံးစွဲသည်။ ထို့အပြင် တန်ဖိုးအရေအတွက်
အဆုံးမရှိနိုင်သည့် အခြေအနေ (ဥပမာ sensor မှ အဆက်မပြတ် ထွက်နေသည့် တန်ဖိုး) တွင်
list တည်ဆောက်၍ မရနိုင်ပါ။ ဤအခန်းတွင် ထို ပြဿနာကို ကိန်းဂဏန်းဖြင့်
တိုင်းတာပြီး ဖြေရှင်းချက်၏ ပုံသဏ္ဌာန်ကို ကြိုတင် ကြည့်သည်။

```python
import sys
import tracemalloc


def make_list(n):
    return [i * i for i in range(n)]


def make_gen(n):
    return (i * i for i in range(n))


tracemalloc.start()
values = make_list(100_000)
current, peak_list = tracemalloc.get_traced_memory()
tracemalloc.stop()

tracemalloc.start()
stream = make_gen(100_000)
current_g, peak_gen = tracemalloc.get_traced_memory()
tracemalloc.stop()

print("values kept:", len(values))
print("list object bytes:", sys.getsizeof(values))
print("generator object bytes:", sys.getsizeof(stream))
print("traced peak list:", peak_list)
print("traced peak generator:", peak_gen)
# → values kept: 100000
# → list object bytes: 800984
# → generator object bytes: 200
# → traced peak list: 4000456
# → traced peak generator: 400
```

ဤ code သည် ရလဒ်တူသည့် တန်ဖိုးများကို နည်းလမ်းနှစ်မျိုးဖြင့် ထုတ်လုပ်သည်။
ပထမနည်းလမ်းက list တစ်ခုလုံးကို တည်ဆောက်ပြီး မှ အသုံးပြုသည်။ ဒုတိယနည်းလမ်းက
တန်ဖိုးတစ်ခုကို ထုတ်ပြီး ချက်ချင်း သုံးကာ ဖျက်ပစ်သည်။ `tracemalloc` က
ပြသည့် အမြင့်ဆုံး သုံးစွဲမှုသည် list အတွက် 4 MB ခန့် ဖြစ်ပြီး generator အတွက်
400 byte သာ ဖြစ်သည်။ အတိအကျ အချိုးကို တွက်လျှင် ဆယ်ထောင်ချီ ကွာသည်။
ဂဏန်းများသည် စက် နှင့် Python ဗားရှင်း ပေါ် အနည်းငယ် မူတည်သည်။ သို့သော်
အချိုး၏ သဘောသဘာဝ — list သည် data အရေအတွက်နှင့်အတူ တိုးသည်၊ generator သည်
မတိုးပါ — သည် ဗားရှင်း တိုင်းတွင် မှန်ကန်သည်။ `sys.getsizeof` က ကိုယ်တိုင် object ၏
size ကိုသာ ပြသည်။ ထို့ကြောင့် list ထဲ ရှိ int object တစ်ခုချင်းစီ၏ size ကို
မထည့်ထားပါ။ `tracemalloc` ကမူ ထို int များအတွက် ခွဲဝေသည့် memory ကိုပါ
ထည့်တွက်သဖြင့် ကွာခြားချက်ကို ပိုမို ရှင်းလင်းစွာ ပြသည်။

ဤသည်မှာ ဤ module တစ်ခုလုံး၏ အဓိက အကြောင်းရင်း ဖြစ်သည်။ ဖြေရှင်းချက်မှာ
တန်ဖိုးများကို ကြိုတင် မထုတ်လုပ်ဘဲ တောင်းသည့် အချိန်တွင် တစ်ခုချင်း
ထုတ်လုပ်ခြင်း ဖြစ်သည်။ ထို အယူအဆကို **lazy evaluation** ဟု ခေါ်သည်။
lazy evaluation ကို အကောင်အထည်ဖော်သည့် နည်းလမ်း နှစ်မျိုး ရှိသည် —
iterator protocol ကို ကိုယ်တိုင် ရေးခြင်း နှင့် generator ဖြင့် အလိုအလျောက်
ရေးခြင်း ဖြစ်သည်။ နှစ်ခုလုံးသည် တူညီသည့် protocol ကို အသုံးပြုသည်။
ထို့ကြောင့် `for` loop သည် မည်သည့် အရာကို ဖြတ်သန်းနေသည်ကို မခွဲခြားပါ။

နောက်ဆက်တွဲ အကျိုးဆက်တစ်ခု ရှိသည်။ lazy ဖြစ်လျှင် data ကို တစ်ကြိမ်သာ
ဖြတ်သန်းနိုင်သည်။ တန်ဖိုးကို ထုတ်လိုက်သည်နှင့် ၎င်းကို သိမ်းမထားတော့ပါ။
ထို့ကြောင့် နှစ်ကြိမ် loop လုပ်ရန် လိုအပ်သည့် အခြေအနေတွင် list ကို
ရွေးရသည်။ ဤ အပေးအယူ (trade-off) သည် ဤ module တွင် ထပ်ခါထပ်ခါ ပြန်ပေါ်လာမည်။
အခန်း 6 ၏ နှိုင်းယှဉ်ဇယားတွင် ထို အပေးအယူကို စုစည်း ပြထားသည်။

## 2. အဆင့် ၁ — Beginner: data ကို တစ်ခုချင်း ဆွဲထုတ်ခြင်း

### 2.1 စိတ်ပုံရိပ် တစ်ခု — ပုံး နှင့် ပိုက်ခေါင်း

data ကို ကိုင်တွယ်သည့် နည်းလမ်း နှစ်မျိုး ရှိသည်ဟု မှတ်ပါ။ ပထမနည်းလမ်းမှာ
**ပုံး** ဖြစ်သည်။ ရေအားလုံးကို ပုံးထဲ အရင် ခပ်ထည့်ပြီး မှ တစ်ခွက်ချင်း
ယူသည်။ list, tuple, dict စသည်တို့သည် ပုံး ဖြစ်သည်။ data အားလုံး memory ထဲ
တစ်ပြိုင်နက် ရှိသည်။ အားသာချက်မှာ မည်သည့်အချိန် မည်သည့်နေရာမှ မဆို
ပြန်ယူနိုင်ခြင်း ဖြစ်သည်။ အားနည်းချက်မှာ ပုံးပမာဏ ကြီးလာလျှင် memory လည်း
ကြီးလာခြင်း ဖြစ်သည်။

ဒုတိယနည်းလမ်းမှာ **ပိုက်ခေါင်း** ဖြစ်သည်။ ရေကို သိုလှောင်မထားဘဲ လိုသည့်
အချိန်တွင် ဖွင့်ပြီး တစ်ခွက်ချင်း ခပ်သည်။ iterator နှင့် generator သည်
ပိုက်ခေါင်း ဖြစ်သည်။ ရေတိုင်ကီ မလိုအပ်သဖြင့် memory မကြီးပါ။ သို့သော်
တစ်ခွက် ခပ်ပြီးသည့် ရေကို ပြန်မရနိုင်တော့ပါ။ ထို အချက်သည် အစပိုင်းတွင်
အလွန် ရှင်းလင်းသော်လည်း လက်တွေ့တွင် အမှား အများဆုံး ဖြစ်သည့် နေရာ
ဖြစ်သည်။

`for` loop တစ်ခု ရေးလိုက်သည့်အခါ Python သည် ဤ ပိုက်ခေါင်း နည်းလမ်းကို
အလိုအလျောက် အသုံးပြုသည်။ `for item in data:` ဟူသည် အောက်ပါ အဆင့်နှစ်ဆင့်ကို
ထပ်ခါ လုပ်ခြင်း ဖြစ်သည် —

1. `data` မှ iterator တစ်ခု ရယူသည် (`iter(data)`)။
2. ထို iterator မှ တန်ဖိုးတစ်ခု ရယူသည် (`next(it)`)။ တန်ဖိုး မရှိတော့လျှင်
   `StopIteration` ဟူသည့် အချက်ပြ ပေါ်လာပြီး loop ရပ်သည်။

### 2.2 အဆင့်ဆင့် ခြေရာခံခြင်း

အောက်ပါ code သည် `for` loop ကို ကိုယ်တိုင် ဖြေရှင်းထားသည်။ ရလဒ်သည်
`for` loop နှင့် တိတိကျကျ တူသည်။

```python
numbers = [1, 2, 3]
it = iter(numbers)

for step in range(4):
    try:
        value = next(it)
        print("step", step, "->", value)
    except StopIteration:
        print("step", step, "-> StopIteration")
# → step 0 -> 1
# → step 1 -> 2
# → step 2 -> 3
# → step 3 -> StopIteration
```

ပထမ လိုင်းတွင် `iter(numbers)` က iterator object တစ်ခု ဖန်တီးသည်။ ထို object သည်
"နောက် ဘယ်တန်ဖိုးကို ပေးရမည်" ဆိုသည့် အနေအထားကို မှတ်ထားသည်။ စတင်သည့်
အခါ အနေအထားမှာ ပထမ တန်ဖိုး၏ ရှေ့တွင် ရှိသည်။ `next(it)` ခေါ်တိုင်း တန်ဖိုး
တစ်ခု ပေးပြီး အနေအထားကို တစ်လှမ်း တိုးသည်။ စတုတ္ထ အကြိမ်တွင် တန်ဖိုး
မကျန်တော့သဖြင့် `StopIteration` ပေါ်လာသည်။ `try` က ထို အချက်ပြကို
ဖမ်းယူပြီး စာသား ထုတ်သည်။ `for` loop ထဲတွင်မူ ထို ဖမ်းယူမှုကို Python က
ကိုယ်တိုင် လုပ်ပေးသဖြင့် ကျွန်ုပ်တို့ ရေးရန် မလိုပါ။

```text
numbers = [10, 20, 30]
          ^
          index 0        next() -> 10

numbers = [10, 20, 30]
              ^
              index 1      next() -> 20

numbers = [10, 20, 30]
                  ^
                  index 2  next() -> 30

numbers = [10, 20, 30]
                      ^
                      past end   -> StopIteration
```

**Figure 1 — next() ခေါ်တိုင်း ရွေ့သွားသည့် iterator ၏ အနေအထား**

ပုံရှင်းလင်းချက်။ မြှားသည် iterator လက်ရှိ ရပ်နေသည့် နေရာကို ပြသည်။
ပထမ အကွက်တွင် မြှားသည် ပထမ တန်ဖိုး `10` ၏ အောက်တွင် ရှိသဖြင့် `next()`
သည် `10` ကို ပေးသည်။ ပေးပြီးသည်နှင့် မြှားသည် ဒုတိယ တန်ဖိုး၏ အောက်သို့
ရွေ့သည်။ ထို့ကြောင့် ဒုတိယ အကြိမ် `next()` သည် `20` ကို ပေးသည်။
တတိယ အကြိမ်တွင် `30` ရသည်။ စတုတ္ထ အကြိမ်တွင် မြှားသည် list ၏ အဆုံးကို
ကျော်သွားပြီ ဖြစ်သဖြင့် ပေးရန် တန်ဖိုး မရှိတော့ပါ။ ထို အခြေအနေကို
`StopIteration` ဖြင့် အချက်ပြသည်။ ပုံတွင် အရေးကြီးသည့် အချက်မှာ မြှားသည်
နောက်သို့ ပြန်မရွေ့ခြင်း ဖြစ်သည်။ ထို့ကြောင့် iterator တစ်ခုကို တစ်ကြိမ်သာ
ဖြတ်သန်းနိုင်သည်။

### 2.3 မည်သည့်အရာက ပိုက်ခေါင်း ဖြစ်နိုင်သနည်း

list တစ်ခုတည်းသာ မဟုတ်ပါ။ string, dict, set, file object အားလုံးသည်
`iter()` ဖြင့် iterator ထုတ်နိုင်သည်။ dict မှ ထုတ်လျှင် key များကို ရသည်။
file မှ ထုတ်လျှင် တစ်ကြောင်းချင်းကို ရသည်။

```python
numbers = [1, 2, 3]
mapping = {"a": 1, "b": 2}

print(type(iter(numbers)).__name__)
print(type(iter(mapping)).__name__)
print(iter(numbers) is iter(numbers))

it = iter(numbers)
print(iter(it) is it)
# → list_iterator
# → dict_keyiterator
# → False
# → True
```

နောက်ဆုံး လိုင်း နှစ်လိုင်းသည် အရေးကြီးသည်။ list မှ `iter()` ခေါ်တိုင်း iterator
အသစ် တစ်ခု ရသည်။ ထို့ကြောင့် `iter(numbers) is iter(numbers)` သည် `False`
ဖြစ်သည်။ list သည် ပုံး ဖြစ်သဖြင့် ပိုက်ခေါင်း အသစ် တပ်လိုက်တိုင်း
အစမှ ပြန်စသည်။ သို့သော် iterator တစ်ခုကို `iter()` ခေါ်လျှင် ၎င်းကိုပင်
ပြန်ပေးသည်။ ထို့ကြောင့် `iter(it) is it` သည် `True` ဖြစ်သည်။
ဤ ဂုဏ်သတ္တိကို နားလည်ခြင်းသည် နောက်ပိုင်း class ရေးသည့် အခါတွင်
အမှား ရှောင်ရန် ကူညီသည်။

### 2.4 ကုန်သွားပြီးနောက် ဘာဖြစ်သနည်း

```python
it = iter([1, 2])

print(list(it))
print(list(it))
print(list(it))
# → [1, 2]
# → []
# → []
```

ပထမ `list(it)` သည် တန်ဖိုး နှစ်ခုလုံးကို ဆွဲထုတ်ပြီး list အသစ် တည်ဆောက်သည်။
ထို အချိန်တွင် `it` ကုန်သွားပြီ ဖြစ်သည်။ ဒုတိယ အကြိမ်တွင် ပေးရန် တန်ဖိုး
မရှိတော့သဖြင့် list အလွတ် ရသည်။ အမှား အချက်ပြ မပေါ်ပါ။ ဤသည်မှာ
အလွန် တိတ်ဆိတ်သည့် အမှား ဖြစ်သည်။ ပထမ loop က ရလဒ် မှန်သည်၊ ဒုတိယ
loop က ရလဒ် အလွတ် ဖြစ်သည်။ မည်သည့် နေရာတွင်မျှ error မပေါ်သဖြင့်
အမှားကို ရှာရန် ခက်သည်။

### 2.5 ပထမ တစ်ပတ်တွင် ဖြစ်တတ်သည့် အမှား သုံးခု

**အမှား ၁ — iterator ကို list ဟု ထင်ခြင်း။** `print(it)` လုပ်လျှင်
`<list_iterator object at 0x...>` ကဲ့သို့ ပေါ်သည်။ ၎င်းသည် data မဟုတ်ပါ။
data ကို ဖတ်သည့် ကိရိယာ ဖြစ်သည်။ တန်ဖိုးများကို ကြည့်ရန် `list(it)` ဖြင့်
အရင် ပြောင်းရသည်။ သို့သော် ထိုသို့ ပြောင်းလိုက်လျှင် iterator ကုန်သွားမည်
ဖြစ်သည်။

**အမှား ၂ — `len()` နှင့် index ကို ခေါ်ခြင်း။** `len(it)` သည်
`TypeError` ဖြစ်သည်။ `it[0]` သည်လည်း `TypeError` ဖြစ်သည်။ iterator သည်
မိမိ၏ အရှည်ကို မသိပါ။ ၎င်းသည် ရှေ့သို့သာ ရွေ့နိုင်သည်။ အရှည် လိုအပ်လျှင်
list ကို သုံးရသည်။

**အမှား ၃ — တစ်ကြိမ် ကုန်သွားသည့် iterator ကို ပြန်သုံးခြင်း။** အခန်း 2.4
တွင် ပြခဲ့သည့်အတိုင်း ဒုတိယ အကြိမ်တွင် ရလဒ် အလွတ် ရသည်။ ဖြေရှင်းချက်မှာ
iterator ကို ထပ်မံ မသုံးဘဲ `iter(data)` ကို ထပ်ခေါ်ပြီး အသစ် ဖန်တီးခြင်း
ဖြစ်သည်။ data ကိုယ်တိုင် (list, tuple) ကို သိမ်းထားလျှင် ထို နည်းလမ်းကို
အသုံးပြုနိုင်သည်။

ဤ အဆင့်တွင် အနှစ်ချုပ်ရလျှင် — iterable သည် data ရှိသည့် အရာ၊ iterator သည်
data ကို တစ်ခုချင်း ပေးသည့် အရာ၊ `StopIteration` သည် "ကုန်ပြီ" ဟူသည့်
အချက်ပြ ဖြစ်သည်။ ဤ စကားလုံး သုံးလုံးကို တိတိကျကျ ခွဲခြားနိုင်လျှင်
နောက်အဆင့်များ လွယ်ကူလာမည်။

## 3. အဆင့် ၂ — Core: protocol, generator, decorator

ဤအခန်းသည် module ၏ အလယ်အလတ် အလွှာ ဖြစ်သည်။ ဤအခန်း ပြီးဆုံးလျှင် ကိုယ်ပိုင်
iterator class ရေးနိုင်မည်၊ generator function ရေးနိုင်မည်၊ decorator ရေးနိုင်မည်။
library တစ်ခုကို ဖတ်သည့်အခါ ထို ပုံစံသုံးမျိုးကို မြင်လျှင် ဘာလုပ်နေသည်ကို
ချက်ချင်း နားလည်မည်။

### 3.1 protocol ၏ တိကျသည့် အဓိပ္ပာယ်

**iterable** ဆိုသည်မှာ `__iter__` method ကို အကောင်အထည်ဖော်ထားသည့် object
ဖြစ်သည်။ list, tuple, str, dict, set, file object အားလုံးသည် iterable ဖြစ်သည်။
**iterator** ဆိုသည်မှာ `__iter__` နှင့် `__next__` နှစ်ခုလုံးကို အကောင်အထည်ဖော်
ထားသည့် object ဖြစ်သည်။ iterator သည် လက်ရှိ ရောက်နေသည့် အနေအထားကို
မှတ်ထားပြီး `next()` ခေါ်တိုင်း နောက်တန်ဖိုးတစ်ခုကို ပြန်ပေးသည်။

ဤ အဓိပ္ပာယ်နှစ်ခုကို ခွဲခြားရန် စမ်းသပ်နည်း ရှိသည် — `__next__` မပါလျှင်
iterator မဟုတ်ပါ။ သို့သော် `__iter__` ပါလျှင် iterable ဖြစ်သည်။ iterator
တိုင်းသည် iterable လည်း ဖြစ်သည်။ အဘယ်ကြောင့်ဆိုလျှင် iterator ၏ `__iter__`
သည် `self` ကို ပြန်ပေးသည်။ ထို့ကြောင့် `for` loop သည် iterator ကို
တိုက်ရိုက် လက်ခံနိုင်သည်။

`for` loop သည် ဤ protocol ကို အလိုအလျောက် အသုံးပြုသည်။ `for item in data:`
ဟူသည် အောက်ပါ အဆင့်များနှင့် ညီသည်။

```python
numbers = [1, 2, 3]
iterator = iter(numbers)
print(type(iterator).__name__)

print(next(iterator))
print(next(iterator))
print(next(iterator))

try:
    next(iterator)
except StopIteration:
    print("no more elements")
# → list_iterator
# → 1
# → 2
# → 3
# → no more elements
```

`iter(numbers)` သည် list ကို ဖတ်နိုင်သည့် iterator object အသစ် တစ်ခု
ပြန်ပေးသည်။ `next()` သုံးကြိမ် ခေါ်ပြီးနောက် တန်ဖိုးကုန်သွားသည့်အခါ `next()` သည်
`StopIteration` exception ကို မြှင့်သည်။ `for` loop သည် ထို exception ကို
ဖမ်းပြီး loop ကို တိတ်ဆိတ်စွာ ရပ်သည်။ ထို့ကြောင့် `for` loop ထဲတွင်
`StopIteration` ကို ကိုယ်တိုင် ကိုင်တွယ်ရန် မလိုပါ။ ခေါ်သူက `next()` ကို
တိုက်ရိုက် ခေါ်သည့် အခါတွင်သာ ထို exception ကို ကိုယ်တိုင် ကိုင်တွယ်ရသည်။

string သည်လည်း iterable ဖြစ်သည်။

```python
text = "Hello"
letters = iter(text)
print(next(letters), next(letters))
print(list(letters))
# → H e
# → ['l', 'l', 'o']
```

ပထမ `next()` နှစ်ကြိမ်က `H` နှင့် `e` ကို ယူသည်။ ထို့နောက် `list(letters)` က
ကျန်သည့် စာလုံးသုံးလုံးကိုသာ ယူသည်။ ဤ ရလဒ်သည် iterator ၏ အနေအထား ဆက်လက်
ရှိနေခြင်းကို ပြသည်။ `list()` သည် "အစမှ စ" ဟု မလုပ်ပါ။ လက်ရှိ အနေအထားမှ
ဆက်သည်။ ဤ အချက်ကို နားလည်ထားလျှင် နောက်ပိုင်း pipeline များတွင်
အမှား မဖြစ်နိုင်ပါ။

### 3.2 ကိုယ်တိုင် iterator တစ်ခု ရေးခြင်း

ကိုယ်ပိုင် data အရင်းအမြစ် (sensor, database cursor, ဖိုင် parser) ရှိလျှင်
iterator class ကို ကိုယ်တိုင် ရေးရသည်။ ပုံစံမှာ ပုံသေ ဖြစ်သည် —
`__iter__` က `self` ပြန်ပေးသည်၊ `__next__` က တန်ဖိုး တစ်ခု ပြန်ပေးသည်၊
ကုန်လျှင် `StopIteration` ကို မြှင့်သည်။

```python
class Countdown:
    def __init__(self, start):
        self.current = start

    def __iter__(self):
        return self

    def __next__(self):
        if self.current <= 0:
            raise StopIteration
        value = self.current
        self.current -= 1
        return value


print(list(Countdown(3)))
print(sum(Countdown(4)))
# → [3, 2, 1]
# → 10
```

`__iter__` က `self` ကို ပြန်ပေးသည်။ ထို့ကြောင့် ဤ object ကို `for` loop ထဲ
တိုက်ရိုက် ထည့်နိုင်သည်။ `__next__` က တန်ဖိုးတစ်ခု ပြန်ပေးပြီး အတွင်းပိုင်း
အခြေအနေ (`self.current`) ကို လျှော့သည်။ အခြေအနေ ကုန်သွားလျှင်
`StopIteration` ကို မြှင့်သည်။ `list()` သည် ဤ iterator ကို အဆုံးထိ
ဆွဲထုတ်ပြီး list အဖြစ် ပြောင်းပေးသည်။ `sum()` သည်လည်း iterator တစ်ခုကို
လက်ခံသည်။ ထို့ကြောင့် `sum(Countdown(4))` သည် `4 + 3 + 2 + 1 = 10` ကို
ပေးသည်။ တန်ဖိုးများကို list အဖြစ် တစ်ခါမျှ မသိမ်းထားပါ။

`raise StopIteration` ဟူသည့် လိုင်းသည် `return` နှင့် မတူပါ။ `return` က
တန်ဖိုးတစ်ခု ပေးသည်။ `raise` က exception တစ်ခု ဖန်တီးသည်။ `for` loop နှင့်
`list()` သည် ထို exception အမျိုးအစားကို အထူး ဖမ်းယူပြီး "ကုန်ပြီ" ဟု
အနက်ဖွင့်သည်။ အခြား exception များ (ဥပမာ `ValueError`) ကိုမူ ဖမ်းမယူဘဲ
အပေါ်သို့ ပို့သည်။ ထို့ကြောင့် `__next__` ထဲတွင် အခြား အမှား ဖြစ်လျှင်
loop သည် ရပ်သွားမည် ဖြစ်သည်။

```mermaid
flowchart LR
    A[iterable: list, str, dict] -->|iter| B[iterator object]
    B -->|next| C{တန်ဖိုး ကျန်ရှိသလား}
    C -->|ရှိ| D[တန်ဖိုး ပြန်ပေး]
    D -->|next| C
    C -->|မရှိ| E[StopIteration မြှင့်]
    E -->|for loop| F[loop ရပ်]
```

**Figure 2 — iterable မှ iterator သို့ ကူးပြောင်းခြင်း**

ပုံရှင်းလင်းချက်။ ဘယ်ဘက်ရှိ iterable သည် data ကို သိမ်းထားသည့် object ဖြစ်သည်။
`iter()` ခေါ်လိုက်သည့်အခါ ထို data ကို ဖတ်ရန် iterator object အသစ် တစ်ခု
ပေါ်လာသည်။ ထို iterator ကို `next()` ခေါ်တိုင်း တန်ဖိုးတစ်ခု ရသည်။
တန်ဖိုး ကျန်ရှိနေသရွေ့ မြှားသည် ကွင်းဆက်အတိုင်း ပြန်လည် လည်ပတ်သည်။
တန်ဖိုး ကုန်သွားသည့်အခါ `StopIteration` ကို မြှင့်ပြီး `for` loop သည်
loop ကို ရပ်လိုက်သည်။ ဤအဆင့်ငါးဆင့်ကို နားလည်လျှင် list, file, dict,
ကိုယ်တိုင်ရေးသည့် class အားလုံးကို တူညီသည့် နည်းလမ်းဖြင့် ဖြတ်သန်းနိုင်သည်။
ပုံတွင် `next` မြှား နှစ်ခု ရှိသည်ကို သတိပြုပါ။ ပထမမြှားသည် အပြင်မှ
ခေါ်သည့် `next()` ဖြစ်ပြီး ဒုတိယမြှားသည် ကွင်းဆက် အတွင်းပိုင်း ပြန်လည်
လည်ပတ်မှု ဖြစ်သည်။

### 3.3 ထောင်ချောက် — `__iter__` က `self` ပြန်ပေးခြင်း

`__iter__` က `self` ပြန်ပေးသည့် class သည် iterator တစ်ခုတည်း ဖြစ်သည်။
ထို့ကြောင့် object တစ်ခုကို နှစ်ကြိမ် ဖြတ်သန်း၍ မရပါ။

```python
class Countdown:
    def __init__(self, start):
        self.current = start

    def __iter__(self):
        return self

    def __next__(self):
        if self.current <= 0:
            raise StopIteration
        value = self.current
        self.current -= 1
        return value


timer = Countdown(3)
print(iter(timer) is timer)
print(list(timer))
print(list(timer))
# → True
# → [3, 2, 1]
# → []
```

`iter(timer) is timer` သည် `True` ဖြစ်သည်။ ထို့ကြောင့် `for` loop နှစ်ခု
တွင် ထို object ကို ထပ်သုံးလျှင် ဒုတိယ loop သည် အလွတ် ဖြစ်မည်။
အကယ်၍ object ကို ထပ်ခါ ဖြတ်သန်းနိုင်ရန် လိုအပ်လျှင် ပုံစံ နှစ်မျိုး ရှိသည် —

- **container ပုံစံ** — class က data ကို သိမ်းထားပြီး `__iter__` က iterator
  အသစ် တစ်ခုကို ဖန်တီး ပြန်ပေးသည်။ `for` loop တိုင်း အစမှ စသည်။
- **iterator ပုံစံ** — class ကိုယ်တိုင် အနေအထား ကိုင်ထားပြီး `__iter__` က
  `self` ပြန်ပေးသည်။ တစ်ကြိမ်သာ ဖြတ်သန်းနိုင်သည်။

container ပုံစံကို အောက်ပါအတိုင်း ရေးသည်။ `__iter__` ထဲတွင် `iter(self.items)`
ဟု ရေးလိုက်ခြင်းဖြင့် တောင်းသည့် အကြိမ်တိုင်း iterator အသစ် ရသည်။

```python
class History:
    def __init__(self, items):
        self.items = list(items)

    def __iter__(self):
        return iter(self.items)


log = History(["a", "b"])

print(list(log))
print(list(log))
print(iter(log) is log)
# → ['a', 'b']
# → ['a', 'b']
# → False
```

နှစ်ကြိမ်လုံးတွင် ရလဒ် တူသည်။ `iter(log) is log` သည် `False` ဖြစ်သည်။
အဘယ်ကြောင့်ဆိုလျှင် `__iter__` သည် list ၏ iterator အသစ်ကို ပြန်ပေးသည်။
ဤ ပုံစံသည် list, tuple, dict အားလုံး အသုံးပြုသည့် ပုံစံ ဖြစ်သည်။
ထို့ကြောင့် `for` loop နှစ်ခု ရေးသည့် အခါ ထို object များတွင် ပြဿနာ
မရှိပါ။ ပြဿနာသည် ကိုယ်တိုင် ရေးသည့် iterator class တွင်သာ ဖြစ်သည်။

### 3.4 generator — iterator ကို ရေးရန် ပိုမိုလွယ်ကူသည့် နည်းလမ်း

အခန်း 3.2 ၏ `Countdown` class သည် လိုင်း ဆယ့်ငါးလိုင်း ခန့် ရှည်သည်။
တူညီသည့် အလုပ်ကို generator function ဖြင့် လိုင်း ငါးလိုင်းဖြင့် ရေးနိုင်သည်။
generator ဆိုသည်မှာ `yield` keyword ပါသည့် function ဖြစ်သည်။ ထို function ကို
ခေါ်လိုက်သည့်အခါ body သည် မည်သည့်အလုပ်မျှ မလုပ်သေးဘဲ generator object ကို
သာ ပြန်ပေးသည်။ `next()` ခေါ်မှသာ body သည် ပထမ `yield` အထိ run သည်။

```python
def squares(n):
    for i in range(n):
        print("computing", i)
        yield i * i


gen = squares(4)
print(type(gen).__name__)
print(next(gen))
print(next(gen))
print(list(gen))
# → generator
# → computing 0
# → 0
# → computing 1
# → 1
# → computing 2
# → computing 3
# → [4, 9]
```

ပထမ `next(gen)` ခေါ်သည့်အခါ "computing 0" ပေါ်ပြီး `0` ရသည်။ ထို့နောက်
function သည် `yield` တွင် ခေတ္တရပ်ထားသည်။ ဒုတိယ `next(gen)` ခေါ်သည့်အခါ
ရပ်ထားသည့် နေရာမှ ဆက်လက် run သည်။ `list(gen)` သည် ကျန်တန်ဖိုးအားလုံးကို
ဆွဲထုတ်သည်။ ထို့ကြောင့် `next()` နှစ်ကြိမ် ခေါ်ပြီးနောက် ကျန်သည်မှာ `[4, 9]`
သာ ဖြစ်သည်။ function ၏ local variable အားလုံး (`i` အပါအဝင်) သည် ခေတ္တရပ်သည့်
အချိန်တွင် မပျောက်ဘဲ သိမ်းထားခံရသည်။ ဤသို့ သိမ်းထားမှုကို generator ၏
state ဟု ခေါ်သည်။

ဤ state ကို `gi_frame` ဖြင့် တိုက်ရိုက် ကြည့်နိုင်သည် (အခန်း 5 တွင် အသေးစိတ်
ပြမည်)။ ယခု အဆင့်တွင် နားလည်ရန် လိုသည်မှာ "function တစ်ခုသည် ခေတ္တရပ်ပြီး
ပြန်စနိုင်သည်" ဟူသည့် အချက် ဖြစ်သည်။ သာမန် function သည် ခေါ်လိုက်သည်နှင့်
အစမှ အဆုံး run ပြီး ပြန်ပေးသည်။ generator သည် ထို စည်းမျဉ်းကို ချိုးသည်။

```text
gen = squares(4)
+-------------------+
| frame: squares    |
| i = (unset)       |
| state: CREATED    |
+-------------------+
          | next(gen)  #1
          v
+-------------------+
| print computing 0 |
| yield 0     -> 0  |
| i = 0             |
| state: SUSPENDED  |
+-------------------+
          | next(gen)  #2
          v
+-------------------+
| resume after yield|
| print computing 1 |
| yield 1     -> 1  |
| state: SUSPENDED  |
+-------------------+
          | next(gen)  #3 #4
          v
+-------------------+
| range exhausted   |
| StopIteration     |
+-------------------+
```

**Figure 3 — next() ခေါ်မှုများ အကြား ရပ်ထားသည့် generator frame**

ပုံရှင်းလင်းချက်။ ဤပုံသည် generator ၏ frame သည် `next()` ခေါ်မှုများ
အကြား မည်သို့ ရပ်ထားသည်ကို ပြသည်။ ပထမ အကွက်တွင် `squares(4)` ကို
ခေါ်ပြီးနောက် body မစသေးဘဲ `CREATED` အခြေအနေတွင် ရှိသည်။ ပထမ `next(gen)`
ခေါ်သည့်အခါ `computing 0` ကို ပြီး `yield 0` တွင် တန်ဖိုး `0` ကို ပေး၍
`SUSPENDED` အခြေအနေသို့ ရောက်သည်။ ထို အခြေအနေတွင် `i` ၏ တန်ဖိုး `0` သည်
frame ထဲတွင် ကျန်ရှိနေသည်။ ဒုတိယ `next(gen)` ခေါ်သည့်အခါ ရပ်ထားသည့်
နေရာ၏ နောက်မှ ဆက်လုပ်သဖြင့် `computing 1` နှင့် `yield 1` ကို ရသည်။
`range(4)` ကုန်ဆုံးသည့်အခါ `StopIteration` ဖြစ်ပြီး frame ကို ဖျက်သည်။
ဤနည်းဖြင့် တန်ဖိုး အားလုံးကို memory ထဲ တစ်ပြိုင်နက် မထုတ်လုပ်ဘဲ
လိုအပ်သည့် အချိန်တွင် တစ်ခုချင်း ထုတ်လုပ်သည်။ ဤ ပုံတွင် frame ဆိုသည်မှာ
function ၏ local variable များ ထားရာ နေရာ ဖြစ်သည်။ သာမန် function ၏ frame သည်
function ပြီးဆုံးသည်နှင့် ဖျက်ခံရသည်။ generator ၏ frame သည် ခေတ္တရပ်နေသရွေ့
ရှင်သန်နေသည်။

### 3.5 lazy evaluation — ကုန်ကျစရိတ် နှင့် အကျိုးအမြတ်

generator သည် တန်ဖိုးကို "တောင်းသည့် အချိန်" တွင်သာ တွက်သည်။ ဤ သဘောတရားကို
lazy evaluation ဟု ခေါ်သည်။ ထို ဂုဏ်သတ္တိကြောင့် ထိရောက်မှု သုံးမျိုး ရသည် —

1. **memory** — တစ်ကြိမ်လျှင် တန်ဖိုး တစ်ခုသာ ရှိသည်။ data အရေအတွက်
   မည်မျှ ကြီးသည်ဖြစ်စေ memory သည် မတိုးပါ။
2. **အချိန်** — လိုအပ်သည့် တန်ဖိုးများကိုသာ တွက်သည်။ ပထမ ဆယ်ခုသာ လိုအပ်လျှင်
   ကျန် တစ်သန်းကို လုံးဝ မတွက်ပါ။
3. **အဆုံးမရှိ data** — အဆုံးမရှိ ထုတ်နိုင်သည့် အရင်းအမြစ် (sensor, network
   stream, prime number) ကို ကိုင်တွယ်နိုင်သည်။

အပေးအယူမှာ ထင်ရှားသည်။ generator ကို တစ်ကြိမ်သာ ဖြတ်သန်းနိုင်သည်။
တန်ဖိုးကို ပြန်ဖတ်လိုလျှင် ထပ်တွက်ရသည်။ တွက်ရန် ကုန်ကျစရိတ် ကြီးသည့်
တန်ဖိုးကို နှစ်ကြိမ် လိုအပ်လျှင် list က ပိုသင့်တော်သည်။ ဤ ရွေးချယ်မှုကို
အခန်း 7 တွင် ဆုံးဖြတ်ပုံစံ အဖြစ် ပြထားသည်။

generator ၏ နောက်ထပ် အကျိုးဆက်တစ်ခုမှာ ဘေးထွက်ဆိုးကျိုး (side effect)
များ၏ အစီအစဉ် ဖြစ်သည်။ ပုံတွင် `computing` စာသားသည် `next()` ခေါ်သည့်
အစီအစဉ်အတိုင်း ပေါ်သည်။ ထို အစီအစဉ်ကို ကျွန်ုပ်တို့ ထိန်းချုပ်နိုင်သည်။
ဤ ဂုဏ်သတ္တိကို debug လုပ်ရာတွင် အလွန် အသုံးဝင်သည် — မည်သည့် တန်ဖိုး
တွက်နေသည်ကို အချိန်နှင့်တစ်ပြေးညီ ကြည့်နိုင်သည်။

### 3.6 အဆုံးမရှိ generator နှင့် `itertools.islice`

အဆုံးမရှိ ထုတ်နိုင်သည့် generator တစ်ခုကို ရေးရန် `while True` ကို
အသုံးပြုသည်။ ထို generator ကို `for` loop ဖြင့် တိုက်ရိုက် ဖြတ်လျှင်
loop မရပ်တော့ပါ။ ထို့ကြောင့် အရေအတွက် ကန့်သတ်ရန် `itertools.islice` ကို
သုံးသည်။

```python
import itertools


def fib():
    a, b = 0, 1
    while True:
        yield a
        a, b = b, a + b


print(list(itertools.islice(fib(), 8)))
print(sum(itertools.islice(fib(), 10)))
# → [0, 1, 1, 2, 3, 5, 8, 13]
# → 88
```

`fib()` သည် အဆုံးမရှိ ထုတ်နိုင်သည်။ သို့သော် တန်ဖိုးကို တောင်းသည့်အခါမှ
တွက်သည်။ ထို့ကြောင့် `islice` ဖြင့် ပထမ ရှစ်ခုကို ယူပြီး ကျန်ကို လုံးဝ
မတွက်ဘဲ ရပ်နိုင်သည်။ list ဖြင့် ဤသို့ မလုပ်နိုင်ပါ။ `islice(fib(), 10)` သည်
ပထမ ဆယ်ခု၏ ပေါင်းလဒ် `88` ကို ပေးသည်။ ပထမ ဆယ်ခု ပြီးသည်နှင့်
`islice` က ရပ်လိုက်သဖြင့် ဧကာဒသမ တန်ဖိုးကို မတွက်ပါ။
`islice` သည် start, stop, step သုံးမျိုးကို လက်ခံသည်။
`islice(fib(), 2, 10, 2)` ဆိုလျှင် ဒုတိယမှ စပြီး တစ်လွှမ်းချင်း ယူသည်။
`stop` သည် မဖြစ်မနေ လိုအပ်သည် — အဆုံးမရှိ generator ကို အဆုံးထိ
ဆွဲထုတ်လျှင် loop မရပ်တော့ပါ။

### 3.7 generator expression

list comprehension ၏ ကွင်းစုံ `[]` ကို ကွင်းလုံး `()` ဖြင့် အစားထိုးလျှင်
generator expression ရသည်။

```python
squares_list = [n * n for n in range(6)]
squares_gen = (n * n for n in range(6))

print(squares_list)
print(list(squares_gen))
print(sum(n * n for n in range(6)))
# → [0, 1, 4, 9, 16, 25]
# → [0, 1, 4, 9, 16, 25]
# → 55
```

ရလဒ်တူသည်။ ကွာခြားချက်မှာ list သည် တန်ဖိုးအားလုံးကို ချက်ချင်း တွက်ပြီး
သိမ်းသည်။ generator expression သည် တစ်ခုချင်း တွက်သည်။ `sum(n * n for n in
range(6))` ကဲ့သို့ function တစ်ခုတည်းသာ လိုသည့်အခါတွင် ကွင်းလုံးကို
တိုက်ရိုက် ထည့်နိုင်သည်။ ကွင်းနှစ်ထပ် မလိုအပ်ပါ။ သို့သော် `list(gen)` ဟု
ရေးလျှင် generator ကို အဆုံးထိ ဆွဲထုတ်သဖြင့် memory အကျိုးအမြတ်
ပျောက်သွားသည်။ ထို့ကြောင့် generator expression ကို `sum`, `max`, `min`,
`any`, `all`, `sorted`, `"".join` ကဲ့သို့ တစ်ကြိမ်တည်း စားသုံးသည့်
function များနှင့် တွဲသုံးရသည်။

generator expression တွင် ကွာခြားချက် သေးသေးလေး တစ်ခု ရှိသည်။
list comprehension သည် ကွင်းပိတ်သည့် အချိန်တွင် တန်ဖိုးအားလုံးကို တွက်ပြီး
သိမ်းသည်။ generator expression သည် object ကို ဖန်တီးရုံသာ လုပ်သည်။
ထို့ကြောင့် ကွင်းပိတ်သည့် အချိန်တွင် အမှား (ဥပမာ `ZeroDivisionError`)
မပေါ်သေးပါ။ တန်ဖိုး တောင်းသည့် အချိန်တွင်မှ ပေါ်သည်။ ဤ နေရာသည်
debug လုပ်ရာတွင် ရှုပ်ထွေးမှု ဖြစ်စေတတ်သည်။ traceback တွင် အမှား
ဖြစ်သည့် နေရာသည် generator ကို စားသုံးသည့် လိုင်း ဖြစ်နေတတ်သည်။

### 3.8 လက်တွေ့ — ဖိုင်ကြီးကို တစ်ကြောင်းချင်း ဖတ်ခြင်း

notebook ၏ `read_large_file` နမူနာသည် generator ၏ အသုံးအများဆုံး ပုံစံ
ဖြစ်သည်။

```python
import tempfile
from pathlib import Path


def read_large_file(path):
    with open(path, encoding="utf-8") as handle:
        for line in handle:
            yield line


with tempfile.TemporaryDirectory() as folder:
    path = Path(folder, "app.log")
    path.write_text("INFO start\nWARN slow\nERROR fail\n", encoding="utf-8")

    for number, line in enumerate(read_large_file(path), 1):
        print(number, line.strip())
# → 1 INFO start
# → 2 WARN slow
# → 3 ERROR fail
```

ဖိုင်တစ်ခုလုံးကို memory ထဲ မဖတ်ဘဲ တစ်ကြောင်းချင်း ဖတ်သည်။ file object
ကိုယ်တိုင်သည်လည်း iterator ဖြစ်သည်။ ထို့ကြောင့် generator သည် ဖိုင်၏
အခြေအနေကို ဆက်ခံပြီး လိုအပ်သည့်အခါမှ နောက်တစ်ကြောင်းကို ဖတ်သည်။
GB ချီသည့် log ဖိုင်ကို ဤနည်းဖြင့် ကိုင်တွယ်နိုင်သည်။ `with` block သည်
အရေးကြီးသည်။ generator ကို အဆုံးထိ မဆွဲထုတ်ဘဲ ရပ်လိုက်လျှင် ဖိုင်သည်
ပိတ်မည် မဟုတ်ပါ။ `with` က generator ပြီးဆုံးသည့်အခါ (သို့မဟုတ်
ဖျက်ခံရသည့်အခါ) ဖိုင်ကို ပိတ်ပေးသည်။ ဤ အကြောင်းကို အခန်း 4 တွင်
အသေးစိတ် ပြမည်။

### 3.9 decorator ၏ အခြေခံ — function သည် object တစ်ခု ဖြစ်ခြင်း

decorator ဆိုသည်မှာ function တစ်ခုကို argument အဖြစ် ယူပြီး function အသစ်
တစ်ခုကို ပြန်ပေးသည့် function ဖြစ်သည်။ မူလ function ၏ code ကို လုံးဝ
မပြင်ဘဲ အပြုအမူ အပိုတစ်ခု (logging, timing, cache, access control) ကို
ထပ်တိုးရန် အသုံးပြုသည်။ ဤ နည်းလမ်း အလုပ်ဖြစ်ရသည့် အကြောင်းရင်းမှာ
Python တွင် function သည် object ဖြစ်ခြင်း ဖြစ်သည်။

```python
def welcome():
    return "Welcome to the advanced python course"


alias = welcome
del welcome

print(alias())
print(alias.__name__)
# → Welcome to the advanced python course
# → welcome
```

`alias` သည် function object ကို ညွှန်ထားသည်။ `del welcome` သည် အမည်ကို
ဖျက်သည်။ object ကိုယ်တိုင်ကို မဖျက်ပါ။ အမည်တစ်ခုမှ မညွှန်တော့မှသာ object
သည် ဖျက်ခံရသည်။ function ကို variable ထဲ ထည့်နိုင်သည်၊ list ထဲ ထည့်နိုင်သည်၊
argument အဖြစ် ပို့နိုင်သည်၊ ပြန်လည် ရနိုင်သည်။ decorator သည် ဤ
စွမ်းရည် နှစ်ခု — argument အဖြစ် လက်ခံခြင်း နှင့် ပြန်ပေးခြင်း — ကိုသာ
အသုံးပြုသည်။

### 3.10 closure — အတွင်း function က အပြင် variable ကို မှတ်ထားခြင်း

အတွင်း function တစ်ခုသည် အပြင် function ၏ variable ကို မှတ်ထားနိုင်သည်။
ဤသို့ မှတ်ထားသည့် function ကို closure ဟု ခေါ်သည်။

```python
def make_greeter(message):
    def greet(name):
        return message + ", " + name

    return greet


hello = make_greeter("Hello")
hi = make_greeter("Hi")

print(hello("Aung"))
print(hi("Aung"))
print(hello.__closure__[0].cell_contents)
# → Hello, Aung
# → Hi, Aung
# → Hello
```

`make_greeter` ပြီးဆုံးသွားသည့်တိုင် `message` သည် `greet` အတွင်း
ရှိနေသည်။ `hello` နှင့် `hi` သည် `greet` function object နှစ်ခု ဖြစ်သည်။
တစ်ခုစီတွင် ကိုယ်ပိုင် `message` ရှိသည်။ `hello.__closure__` သည် cell
တစ်ခု ပါသည့် tuple ဖြစ်သည်။ ထို cell ထဲတွင် `"Hello"` ရှိသည်။
cell ဆိုသည်မှာ variable တစ်ခုကို သိမ်းသည့် သေတ္တာ ငယ် ဖြစ်သည်။
function ၏ frame ပျက်သွားသော်လည်း cell သည် ရှင်သန်နေသည်။
decorator သည် ဤ closure ကို အခြေခံသည်။ decorator ၏ `wrapper` သည်
မူလ `func` ကို cell ထဲတွင် မှတ်ထားသည်။

### 3.11 decorator ရေးခြင်း

```python
import functools


def trace(func):
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        print("call", func.__name__, args)
        result = func(*args, **kwargs)
        print("done", func.__name__, "->", result)
        return result

    return wrapper


@trace
def add(a, b):
    """add two numbers"""
    return a + b


print(add(2, 3))
print(add.__name__)
print(add.__doc__)
# → call add (2, 3)
# → done add -> 5
# → 5
# → add
# → add two numbers
```

`@trace` ဟူသည် `add = trace(add)` နှင့် တိတိကျကျ ညီသည်။ `trace` သည်
`wrapper` ကို ပြန်ပေးသည်။ ထို့ကြောင့် `add` အမည်သည် `wrapper` ကို
ညွှန်သည်။ `add(2, 3)` ခေါ်သည့်အခါ `wrapper` run ပြီး အတွင်းမှ မူလ
`add` ကို ခေါ်သည်။ `*args, **kwargs` က argument မည်မျှပါသည့် function
ကိုမဆို လက်ခံနိုင်ရန် ကူညီသည်။ `functools.wraps` သည် `__name__`, `__doc__`
စသည့် metadata ကို `wrapper` သို့ ကူးပေးသည်။ ၎င်းမပါလျှင် `add.__name__`
သည် `wrapper` ဖြစ်သွားမည်။ `functools.wraps` သည် `__wrapped__` attribute
ကိုလည်း သတ်မှတ်ပေးသည်။ ထို attribute မှတစ်ဆင့် မူလ function ကို
ပြန်ရှာနိုင်သည်။

```mermaid
flowchart TD
    A["@trace<br/>def add(a, b)"] -->|"add = trace(add)"| B[trace ခေါ်ခြင်း]
    B --> C[wrapper function ဖန်တီး]
    C --> D[add အမည်သည် wrapper ကို ညွှန်]
    D -->|"add(2, 3)"| E[wrapper run]
    E --> F[မူလ add ကို ခေါ်]
    F --> G[ရလဒ် 5 ပြန်ပေး]
    G --> H[wrapper မှ ရလဒ်ကို ဆက်ပေး]
```

**Figure 4 — decorator သည် function ကို မည်သို့ လှည့်ပတ်ခြင်း**

ပုံရှင်းလင်းချက်။ ထိပ်ရှိ `@trace` လိုင်းကို Python သည် module load သည့်
အချိန်တွင် `add = trace(add)` အဖြစ် ဖတ်သည်။ `trace` သည် မူလ `add` ကို
လက်ခံပြီး `wrapper` အသစ်တစ်ခု ဖန်တီးကာ ထိုအသစ်ကို ပြန်ပေးသည်။
ထို့ကြောင့် နောက်ပိုင်း `add(2, 3)` ခေါ်သည့်အခါ run သည်မှာ `wrapper`
ဖြစ်သည်။ `wrapper` သည် ကိုယ်ပိုင် အလုပ် (print) ကို လုပ်ပြီး မူလ `add`
ကို ခေါ်သည်။ မူလ function ၏ ရလဒ်ကို လက်ခံပြီး ပြန်ပေးသည်။ ဤအဆင့်များကို
နားလည်လျှင် decorator သည် "function ကို ဖုံးသည့် function" သာဖြစ်ကြောင်း
ရှင်းလာသည်။ မူလ function ၏ code သည် တစ်လိုင်းမျှ မပြောင်းပါ။ ပုံတွင်
အရေးကြီးသည့် အချက်မှာ အစားထိုးမှု (assignment) သည် module load သည့်
အချိန်တွင် တစ်ကြိမ်သာ ဖြစ်ခြင်း ဖြစ်သည်။ function ခေါ်တိုင်း `trace`
ပြန် run သည်မဟုတ်ပါ။ `wrapper` သာ run သည်။ ထို့ကြောင့် decorator က
တစ်ကြိမ် လုပ်သည့် အလုပ် (ဥပမာ registration, validation) နှင့်
ခေါ်တိုင်း လုပ်သည့် အလုပ် (logging, timing) ကို ခွဲခြားရမည်။

### 3.12 argument ပါသည့် decorator

`@repeat(3)` ကဲ့သို့ argument လိုလျှင် function သုံးထပ်ကို အသုံးပြုသည်။
အပြင်ဆုံးက argument ကို လက်ခံပြီး decorator ကို ပြန်ပေးသည်။

```python
import functools


def repeat(n):
    def decorator(func):
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            result = None
            for _ in range(n):
                result = func(*args, **kwargs)
            return result

        return wrapper

    return decorator


@repeat(3)
def say(message):
    print(message)
    return len(message)


print(say("hi"))
# → hi
# → hi
# → hi
# → 2
```

`@repeat(3)` ဟူသည် `say = repeat(3)(say)` ဖြစ်သည်။ `repeat(3)` သည်
`decorator` ကို ပြန်ပေးသည်။ `decorator(say)` သည် `wrapper` ကို ပြန်ပေးသည်။
ဤအဆင့်သုံးဆင့်ကို မှတ်ထားလျှင် argument ပါသည့် decorator ကို
အမှားမပါဘဲ ရေးနိုင်သည်။ ပထမ ခေါ်မှုသည် argument အတွက် ဖြစ်ပြီး
ဒုတိယ ခေါ်မှုသည် function အတွက် ဖြစ်သည်။ ကွင်းနှစ်ခု ခွဲထားခြင်းက
ဤ အဆင့်နှစ်ဆင့်ကို မြင်သာအောင် ပြသည်။

### 3.13 decorator နှစ်ခု ထပ်ခြင်း

```python
import functools


def first(func):
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        print("first: before")
        result = func(*args, **kwargs)
        print("first: after")
        return result

    return wrapper


def second(func):
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        print("second: before")
        result = func(*args, **kwargs)
        print("second: after")
        return result

    return wrapper


@first
@second
def work():
    print("work body")
    return 1


print(work())
# → first: before
# → second: before
# → work body
# → second: after
# → first: after
# → 1
```

ဤသည်မှာ `work = first(second(work))` ဖြစ်သည်။ အောက်ဆုံး decorator က
အရင် အသုံးခံသည်။ ထို့ကြောင့် ခေါ်သည့်အခါ `first` ၏ wrapper က အပြင်ဆုံးတွင်
run သည်။ ရလဒ်တွင် `first: before` သည် အရင် ပေါ်ပြီး `first: after` သည်
နောက်ဆုံးတွင် ပေါ်သည်။ အလယ်တွင် `second` ၏ wrapper ရှိသည်။
အစီအစဉ်ကို မှားလျှင် logging ၏ အစီအစဉ် ပြောင်းသွားမည်။
မှတ်ရန် လွယ်သည့် နည်းမှာ "အပေါ်က decorator က အပြင်ဆုံး" ဖြစ်သည်။
အပေါ်က decorator က ပထမ စပြီး နောက်ဆုံး ပြီးသည်။

### 3.14 method ကို decorate လုပ်ခြင်း

class ၏ method ကို decorate လုပ်လျှင် `self` သည် ပထမ argument အဖြစ်
ပါလာသည်။ `*args` က `self` ကို လက်ခံသဖြင့် ထူးခြားသည့် အလုပ်
မလုပ်ရပါ။

```python
import functools


def log_call(func):
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        print("call", func.__qualname__)
        return func(*args, **kwargs)

    return wrapper


class Cart:
    def __init__(self):
        self.items = []

    @log_call
    def add(self, name, price):
        self.items.append(price)
        return sum(self.items)


cart = Cart()
print(cart.add("book", 500))
print(cart.add("pen", 100))
# → call Cart.add
# → 500
# → call Cart.add
# → 600
```

`func.__qualname__` သည် `Cart.add` ကို ပြသည်။ `__name__` က `add` ကိုသာ
ပြသည်။ class ထဲရှိ method အတွက် `__qualname__` က ပိုရှင်းသည်။
`cart.add("book", 500)` ခေါ်သည့်အခါ Python သည် `add` ကို instance method
အဖြစ် ချိတ်ဆက်သဖြင့် `wrapper(cart, "book", 500)` ဖြစ်သွားသည်။
`*args` က ထို သုံးခုလုံးကို လက်ခံပြီး မူလ method သို့ ဆက်ပို့သည်။
အကယ်၍ `wrapper(self, name, price)` ဟု ပုံသေ ရေးလျှင် class တစ်ခုတည်းအတွက်
သာ အလုပ်ဖြစ်မည်။ `*args, **kwargs` သည် ဤ ပြဿနာကို ဖြေရှင်းသည်။

## 4. အဆင့် ၃ — Advanced: ထောင်ချောက်များ နှင့် ကုန်ကျစရိတ်

Core အဆင့်တွင် ရေးနည်းကို သိပြီ ဖြစ်သည်။ ဤအဆင့်တွင် အမှား ဖြစ်တတ်သည့်
နေရာများ၊ ကုန်ကျစရိတ် နှင့် traceback တွင် မြင်ရသည့် အရာများကို ကြည့်သည်။
ဤ အခန်းရှိ ဥပမာ တစ်ခုစီသည် production code တွင် တစ်ကြိမ်မဟုတ် တစ်ကြိမ်
တွေ့ရသည့် ပုံစံ ဖြစ်သည်။

### 4.1 generator တစ်ခုကို နှစ်ကြိမ် စားသုံးခြင်း

```python
def numbers():
    for i in (1, 2, 3):
        yield i


stream = numbers()
print(sum(stream))
print(sum(stream))
print(sum(numbers()))
# → 6
# → 0
# → 6
```

ပထမ `sum` သည် `6` ရသည်။ ဒုတိယ `sum` သည် `0` ရသည်။ အမှား မပေါ်ပါ။
`sum` သည် iterator ကုန်သည်အထိ ဖတ်ပြီး ပေါင်းလဒ်ကို ပြန်ပေးသည်။
တန်ဖိုး မရှိတော့လျှင် ပေါင်းလဒ်သည် `0` ဖြစ်သည်။ ဤ အမှားကို ရှာရန်
အလွန် ခက်သည်။ အဘယ်ကြောင့်ဆိုလျှင် error မရှိဘဲ ရလဒ်သည်သာ မှားနေသည်။
တတိယ လိုင်းက `numbers()` ကို ထပ်ခေါ်သဖြင့် generator အသစ် ရပြီး `6` ကို
ပြန်ရသည်။ ဖြေရှင်းချက်မှာ generator ကို အမည်တစ်ခုတည်းဖြင့် နှစ်ကြိမ်
မသုံးဘဲ တစ်ကြိမ်လျှင် အသစ် ဖန်တီးခြင်း ဖြစ်သည်။ သို့မဟုတ် တန်ဖိုးကို
တစ်ကြိမ်တည်း စားသုံးပြီး ရလဒ်ကို သိမ်းခြင်း ဖြစ်သည်။

### 4.2 generator မှ တန်ဖိုး ပြန်ပေးခြင်း

generator တွင် `return` ကို သုံးနိုင်သည်။ `return` သည် တန်ဖိုးကို
`StopIteration` ၏ `.value` ထဲ ထည့်ပေးသည်။ `for` loop က ထို တန်ဖိုးကို
မမြင်ပါ။

```python
def find_first_even(values):
    for value in values:
        if value % 2 == 0:
            yield value
            return "stopped early"
    return "not found"


gen = find_first_even([1, 2, 3, 4])
print(next(gen))

try:
    next(gen)
except StopIteration as stop:
    print("returned:", stop.value)
# → 2
# → returned: stopped early
```

ပထမ `next(gen)` က `2` ကို ပေးသည်။ ဒုတိယ အကြိမ်တွင် `return` ကို ရောက်သဖြင့်
`StopIteration` ပေါ်ပြီး ၎င်း၏ `value` တွင် `"stopped early"` ပါသည်။
ဤ နည်းလမ်းကို `yield from` နှင့် တွဲသုံးလျှင် အလွန် အသုံးဝင်သည် (အခန်း 4.5)။
သာမန် `for` loop တွင် ထို တန်ဖိုး ပျောက်သွားသည်ကို သတိပြုပါ။ `for`
သည် `StopIteration` ကို ဖမ်းပြီး ရပ်လိုက်ရုံသာ ဖြစ်သည်။

### 4.3 `next()` ၏ ဒုတိယ argument

`next(gen, default)` ဟု ရေးလျှင် ကုန်သည့်အခါ exception မပေါ်ဘဲ `default`
ကို ပြန်ပေးသည်။

```python
def countdown(n):
    while n > 0:
        yield n
        n -= 1


gen = countdown(2)
print(next(gen, "done"))
print(next(gen, "done"))
print(next(gen, "done"))
print(next(gen, "done"))
# → 2
# → 1
# → done
# → done
```

ပထမ နှစ်ကြိမ်က တန်ဖိုး ရသည်။ တတိယ အကြိမ်တွင် generator ကုန်သဖြင့် `"done"`
ရသည်။ စတုတ္ထ အကြိမ်တွင်လည်း `"done"` ရသည်။ generator ကုန်ပြီးနောက်
`next()` ကို ထပ်ခေါ်တိုင်း `StopIteration` ပေါ်သည်။ ထို exception ကို
`default` က ဖုံးထားသည်။ ဤ ပုံစံကို "မည်သည့်အချိန် ကုန်သည်ကို ဂရုမစိုက်"
ဟူသည့် နေရာများတွင် သုံးသည်။ သို့သော် "ကုန်ပြီ" ကို ခွဲခြားသိလိုလျှင်
`default` ကို မသုံးရ။ `None` ကို တန်ဖိုးအဖြစ် ထုတ်နိုင်သည့် generator တွင်
`default=None` သည် ရှုပ်ထွေးမှု ဖြစ်စေသည်။ ထို အခြေအနေတွင် `default`
အတွက် သီးခြား sentinel object တစ်ခု ဖန်တီးရသည်။

### 4.4 ရပ်ထားသည့် generator ကို ပိတ်ခြင်း

generator ကို အဆုံးထိ မဆွဲထုတ်ဘဲ ရပ်လိုက်လျှင် ၎င်း၏ `finally` block သည်
ချက်ချင်း မကုန်ပါ။ `close()` ခေါ်မှသာ (သို့မဟုတ် object ဖျက်ခံရမှသာ)
ကုန်သည်။

```python
import inspect


def guarded():
    print("open resource")
    try:
        yield 1
        yield 2
    finally:
        print("close resource")


gen = guarded()
print(inspect.getgeneratorstate(gen))
print(next(gen))
print(inspect.getgeneratorstate(gen))
gen.close()
print(inspect.getgeneratorstate(gen))
# → GEN_CREATED
# → open resource
# → 1
# → GEN_SUSPENDED
# → close resource
# → GEN_CLOSED
```

`inspect.getgeneratorstate` သည် အခြေအနေ သုံးမျိုးကို ပြသည် — `GEN_CREATED`
(မစသေး)၊ `GEN_SUSPENDED` (ရပ်ထား)၊ `GEN_CLOSED` (ပြီးဆုံး)။ `close()` ခေါ်သည့်
အခါ generator ထဲသို့ `GeneratorExit` exception ကို ပစ်သွင်းသည်။ ထို
exception ကြောင့် `finally` block run သည်။ ထို့ကြောင့် ဖိုင်၊ ကွန်ရက် ချိတ်ဆက်မှု၊
database transaction ကဲ့သို့ အရင်းအမြစ်များကို `try/finally` ထဲတွင်
ထားရသည်။ `with` statement က `finally` ကို အလိုအလျောက် ပေးသဖြင့်
အခန်း 3.8 ၏ ဖတ်သည့် ပုံစံသည် လုံခြုံသည်။

generator ထဲတွင် exception ဖြစ်လျှင်လည်း generator ပိတ်သွားသည်။

```python
def numbers():
    yield 1
    raise ValueError("bad data")
    yield 2


gen = numbers()
print(next(gen))
try:
    next(gen)
except ValueError as error:
    print("caught:", error)
try:
    next(gen)
except StopIteration:
    print("generator is closed")
# → 1
# → caught: bad data
# → generator is closed
```

exception ပေါ်ပြီးနောက် generator ကို ထပ်ခေါ်လျှင် `StopIteration` ရသည်။
မူလ `ValueError` ကို ထပ်မပေးပါ။ ထို့ကြောင့် တစ်ကြိမ် မှားသွားသည့်
generator ကို ပြန်သုံး၍ မရပါ။ ဖြေရှင်းချက်မှာ အသစ် ဖန်တီးခြင်း ဖြစ်သည်။
`try/except` ကို generator ခေါ်သည့် နေရာတွင် ထားရသည်၊ generator ထဲတွင်
မထားရ။ အကြောင်းမှာ exception သည် `next()` ခေါ်သည့် လိုင်းတွင် ပေါ်လာခြင်း
ဖြစ်သည်။

### 4.5 `yield from` — generator ကို ကိုယ်စား လွှဲအပ်ခြင်း

`yield from` သည် အခြား iterable တစ်ခုလုံးကို ကိုယ်စား ထုတ်ပေးသည်။
loop ရေးရန် မလိုပါ။ ထို့အပြင် အတွင်း generator ၏ `return` တန်ဖိုးကိုပါ
လက်ခံပေးသည်။

```python
def inner():
    yield 1
    yield 2
    return "inner done"


def outer():
    result = yield from inner()
    print("inner returned:", result)
    yield 3


print(list(outer()))
# → inner returned: inner done
# → [1, 2, 3]
```

`list(outer())` သည် တန်ဖိုး သုံးခုလုံးကို ရသည်။ `yield from inner()` သည်
`inner` ၏ တန်ဖိုးများကို တိုက်ရိုက် ဖြတ်သန်းပေးသည်။ `inner` ပြီးဆုံးသည့်အခါ
၎င်း၏ `return` တန်ဖိုး `"inner done"` သည် `result` ထဲ ရောက်သည်။
`yield from` မပါဘဲ ရေးလျှင် `for value in inner(): yield value` ဟု ရေးရမည်။
ထို ပုံစံတွင် `return` တန်ဖိုးကို မရနိုင်ပါ။ `yield from` သည် ဤ ကွာဟချက်ကို
ဖြည့်သည်။ nested generator များကို တစ်ခုတည်းအဖြစ် ပေါင်းရာတွင်
အသုံးဝင်သည်။

### 4.6 generator expression ၏ တိုတောင်းသည့် အပြုအမူ

generator expression သည် တန်ဖိုးကို တောင်းသည့်အခါမှ တွက်သည်။ ထို့ကြောင့်
`any()` သို့မဟုတ် `all()` ကဲ့သို့ function များသည် လိုအပ်သည့် အရေအတွက်သာ
တွက်သည်။

```python
seen = []


def tracked(n):
    seen.append(n)
    return n * n


print(any(value > 20 for value in (tracked(i) for i in range(100))))
print("values produced:", len(seen))
# → True
# → values produced: 6
```

တန်ဖိုး 100 ခု ထုတ်နိုင်သည့် generator ဖြစ်သော်လည်း 6 ခုသာ တွက်ခဲ့သည်။
`0, 1, 4, 9, 16, 25` ဟူသည့် ဆဋ္ဌမ တန်ဖိုးသည် 20 ထက် ကြီးသဖြင့် `any`
က ထို နေရာတွင် ရပ်လိုက်သည်။ ကျန် 94 ခုကို လုံးဝ မတွက်ပါ။
ဤ ဂုဏ်သတ္တိကို "ပထမ ကိုက်ညီသည့် တန်ဖိုးကို ရှာခြင်း" တွင် အသုံးချသည်။
ကြီးမားသည့် log ဖိုင် သို့မဟုတ် database ရလဒ်ထဲမှ ပထမ အမှားကို ရှာရာတွင်
ဖိုင်တစ်ခုလုံးကို ဖတ်ရန် မလိုပါ။

### 4.7 pipeline — generator များကို ဆက်စပ်ခြင်း

generator တစ်ခု၏ output ကို နောက် generator တစ်ခု၏ input အဖြစ် ပေးလျှင်
pipeline ရသည်။ တန်ဖိုးတစ်ခုသည် အဆင့်တိုင်းကို ဖြတ်သန်းပြီး နောက်တစ်ခု
စတင်သည်။

```python
def read_lines(text):
    for line in text.splitlines():
        yield line


def keep_errors(lines):
    for line in lines:
        if line.startswith("ERROR"):
            yield line


def shorten(lines):
    for line in lines:
        yield line[6:]


raw = "INFO boot\nERROR disk full\nINFO tick\nERROR login failed\n"

for message in shorten(keep_errors(read_lines(raw))):
    print(message)
# → disk full
# → login failed
```

အဆင့်သုံးဆင့် ရှိသည်။ `read_lines` က စာသားကို ကြောင်းခွဲသည်။ `keep_errors`
က `ERROR` ဖြင့် စသည့် ကြောင်းများကိုသာ ဆက်ပို့သည်။ `shorten` က ပထမ
ခြောက်လုံး (`ERROR `) ကို ဖြတ်သည်။ တန်ဖိုး တစ်ခုသည် အဆင့်တိုင်းကို
တစ်ခုချင်း ဖြတ်သည်။ `INFO` ကြောင်းများသည် ဒုတိယ အဆင့်တွင် ရပ်သွားသဖြင့်
တတိယ အဆင့်သို့ မရောက်ပါ။ ဤ ပုံစံသည် Unix pipe (`cat log | grep ERROR | cut`)
နှင့် တူသည်။

```mermaid
flowchart LR
    A[raw text] -->|read_lines| B[line]
    B -->|keep_errors| C{ERROR ဖြင့် စသလား}
    C -->|ဟုတ်| D[shorten]
    C -->|မဟုတ်| E[ဖျက်]
    D -->|yield| F[ပေါ် ထုတ်]
    F -->|next| B
```

**Figure 5 — generator သုံးခုဖြင့် တည်ဆောက်သည့် lazy pipeline**

ပုံရှင်းလင်းချက်။ ဘယ်ဘက်မှ စာသားသည် ပထမ generator သို့ ဝင်သည်။
ထို generator က ကြောင်းတစ်ကြောင်းကို ထုတ်ပြီး ဒုတိယ generator သို့
ပို့သည်။ ဒုတိယ generator က `ERROR` ဖြင့် မစလျှင် ထို ကြောင်းကို လွှင့်ပစ်
ပြီး ပထမ generator မှ နောက်တစ်ကြောင်းကို တောင်းသည်။ ထို့ကြောင့်
`INFO` ကြောင်းများသည် တတိယ အဆင့်သို့ လုံးဝ မရောက်ပါ။ ကိုက်ညီသည့်
ကြောင်းသည် တတိယ အဆင့်သို့ ရောက်ပြီး ပေါ် ထွက်သည်။ ထို့နောက်
ပြန်လည် လည်ပတ်သည်။ အရေးကြီးသည့် အချက်မှာ အဆင့်တိုင်းသည် တစ်ကြိမ်လျှင်
တန်ဖိုး တစ်ခုသာ ကိုင်ထားခြင်း ဖြစ်သည်။ ဖိုင်တစ်ခုလုံးကို memory ထဲ
တင်ရန် မလိုပါ။ အဆင့် တစ်ခု ထပ်တိုးလျှင် memory မတိုးပါ၊ အချိန်
အနည်းငယ် သာ တိုးသည်။

### 4.8 decorator နှင့် metadata ဆုံးရှုံးမှု

```python
import functools


def plain_trace(func):
    def wrapper(*args, **kwargs):
        return func(*args, **kwargs)

    return wrapper


def wraps_trace(func):
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        return func(*args, **kwargs)

    return wrapper


@plain_trace
def total(a, b=0):
    """sum two numbers"""
    return a + b


@wraps_trace
def other(a, b=0):
    """sum two numbers"""
    return a + b


print(total.__name__, total.__doc__)
print(other.__name__, other.__doc__)
print(other.__wrapped__.__name__)
# → wrapper None
# → other sum two numbers
# → other
```

`wraps` မပါသည့် `total` တွင် `__name__` သည် `wrapper` ဖြစ်ပြီး `__doc__`
သည် `None` ဖြစ်သည်။ ထို function ကို traceback တွင် မြင်လျှင်
`wrapper` ဟု ပေါ်မည်။ function ဆယ်ခုကို decorate လုပ်ထားလျှင်
traceback တွင် `wrapper` ဆယ်ခု ပေါ်မည်။ မည်သည့် နေရာမှာ မှားသည်ကို
ရှာရန် ခက်သည်။ `wraps` ပါသည့် `other` တွင် metadata အားလုံး မှန်သည်။
`__wrapped__` က မူလ function ကို ညွှန်သည်။ `inspect.signature` သည်
`__wrapped__` ကို အသုံးပြုသဖြင့် မူလ signature ကို ပြန်ပေးသည်။
ထို့ကြောင့် `help()` နှင့် documentation generator များသည် မှန်ကန်သည့်
အချက်အလက်ကို ရသည်။

### 4.9 wrapper တွင် `return` မေ့ခြင်း

```python
import functools


def broken_trace(func):
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        print("calling", func.__name__)
        func(*args, **kwargs)

    return wrapper


@broken_trace
def multiply(a, b):
    return a * b


print(multiply(3, 4))
# → calling multiply
# → None
```

`wrapper` သည် မူလ function ၏ ရလဒ်ကို မပြန်ပေးပါ။ ထို့ကြောင့် ခေါ်သူသည်
`None` ရသည်။ ဤ အမှားသည် အလွန် တိတ်ဆိတ်သည်။ error မပေါ်ပါ။
မူလ function က `print` ဖြင့် ရလဒ်ကို ထုတ်ပြလျှင် ရလဒ် မှန်သည်ဟု
ထင်ရသည်။ သို့သော် ပြန်ရသည့် တန်ဖိုးသည် `None` ဖြစ်သည်။ `return` ကို
`try/finally` ထဲတွင် ထားလျှင် ဤ အမှား မဖြစ်နိုင်ပါ။

### 4.10 wrapper ၏ signature မကိုက်ညီခြင်း

```python
import functools


def bad_logger(func):
    @functools.wraps(func)
    def wrapper(arg):
        print("calling", func.__name__)
        return func(arg)

    return wrapper


@bad_logger
def double(a):
    return a * 2


print(double(4))
try:
    print(double(a=4))
except TypeError as error:
    print("TypeError:", error)
# → calling double
# → 8
# → TypeError: double() got an unexpected keyword argument 'a'
```

`double(4)` သည် အလုပ်ဖြစ်သည်။ `double(a=4)` သည် မဖြစ်ပါ။ အကြောင်းမှာ
`wrapper` ၏ parameter အမည်သည် `arg` ဖြစ်ပြီး ခေါ်သူက `a` ဟု သုံးသည်။
`functools.wraps` သည် `__name__` ကို ကူးပေးသော်လည်း signature ကို
မပြောင်းပါ။ ထို့ကြောင့် error စာသားတွင် `double()` ဟု ပေါ်သည့်တိုင်
အမှန်တကယ် ငြင်းပယ်သည်မှာ `wrapper` ဖြစ်သည်။ ဖြေရှင်းချက်မှာ
`*args, **kwargs` ကို အမြဲ သုံးခြင်း ဖြစ်သည်။

### 4.11 traceback တွင် wrapper frame ပေါ်လာခြင်း

decorator သည် failure တစ်ခု၏ traceback ကို frame တစ်ခု ထပ်တိုးသည်။
ထို frame ကို နားမလည်လျှင် အမှား ရှာရန် ခက်သည်။

```python
import functools
import traceback


def trace(func):
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        return func(*args, **kwargs)

    return wrapper


@trace
def divide(a, b):
    return a / b


try:
    divide(1, 0)
except ZeroDivisionError as error:
    frames = [frame.name for frame in traceback.extract_tb(error.__traceback__)]
    print(frames)
    print(type(error).__name__, error)
# → ['<module>', 'wrapper', 'divide']
# → ZeroDivisionError division by zero
```

frame သုံးခု ပေါ်သည် — ခေါ်သည့် module၊ `wrapper` နှင့် မူလ `divide`။
`wrapper` သည် အလယ်တွင် ရှိသည်။ ထို frame သည် အမှား မဖြစ်စေပါ။
သို့သော် traceback တွင် ပါလာသဖြင့် ဖတ်သူသည် မူလ function ကို
ချက်ချင်း မမြင်နိုင်ပါ။ decorator နှစ်ခု ထပ်လျှင် `wrapper` frame
နှစ်ခု ပေါ်မည်။ `functools.wraps` က `__qualname__` ကို ကူးပေးသဖြင့်
ထို frame များတွင် မူလ function ၏ အမည် ပေါ်သည်။ ထို အချက်ကြောင့်
traceback ဖတ်ရန် ပိုလွယ်သည်။ `wraps` မပါလျှင် frame နှစ်ခုလုံးတွင်
`wrapper` ဟု ပေါ်မည်။

### 4.12 logging နှင့် timing decorator

```python
import functools
import time

CALLS = []
SPENT = []


def timing(func):
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        started = time.perf_counter()
        try:
            return func(*args, **kwargs)
        finally:
            SPENT.append(time.perf_counter() - started)
            CALLS.append(func.__name__)

    return wrapper


@timing
def slow_sum(n):
    return sum(range(n))


print(slow_sum(10))
print(slow_sum(20))
print("recorded calls:", CALLS)
print("all durations are non-negative:", all(d >= 0 for d in SPENT))
# → 45
# → 190
# → recorded calls: ['slow_sum', 'slow_sum']
# → all durations are non-negative: True
```

ဤ decorator သည် အချိန်ကို တိုင်းသည်။ သို့သော် တိုင်းသည့် ရလဒ်ကို
မထုတ်ပြပါ။ ထို ရလဒ်သည် run တစ်ခုနှင့် တစ်ခု မတူသဖြင့် စာမေးပွဲ
ကဲ့သို့ နေရာများတွင် မသင့်တော်ပါ။ ဤ code က ပြသည်မှာ အချိန်တိုင်းခြင်း၏
ပုံစံ ဖြစ်သည် — `perf_counter` ဖြင့် စတင်၊ `finally` ထဲတွင် ကွာခြားချက်ကို
မှတ်။ `finally` ကို သုံးခြင်းက မူလ function က exception မြှင့်သည့်
အခါတွင်လည်း အချိန်ကို မှတ်စေသည်။ `return` ကို `try` ထဲတွင် ထားခြင်းက
ရလဒ်ကို မပျောက်စေပါ။ production တွင် ထို စာရင်းများကို `logging`
သို့မဟုတ် metrics system သို့ ပို့သည်။ စာမေးပွဲ သို့မဟုတ် စမ်းသပ်မှုတွင်
အချိန်အစား အရေအတွက် (counter) ကို တိုင်းလျှင် ရလဒ်သည် တည်ငြိမ်သည်။

### 4.13 closure ၏ နောက်ကျသည့် ချိတ်ဆက်မှု

closure သည် variable ၏ တန်ဖိုးကို မှတ်သည်မဟုတ်။ variable ၏ cell ကို
မှတ်သည်။ ထို့ကြောင့် loop ထဲတွင် function ဖန်တီးလျှင် အလွန်လွယ်ကူစွာ
အမှား ဖြစ်သည်။

```python
funcs = []
for i in range(3):
    funcs.append(lambda: i)
print([f() for f in funcs])

funcs2 = []
for i in range(3):
    funcs2.append(lambda i=i: i)
print([f() for f in funcs2])
# → [2, 2, 2]
# → [0, 1, 2]
```

ပထမ ရလဒ်သည် `[2, 2, 2]` ဖြစ်သည်။ function သုံးခုလုံးသည် `i` ၏ cell
တစ်ခုတည်းကို ညွှန်ထားသည်။ loop ပြီးဆုံးသည့်အခါ `i` ၏ တန်ဖိုးသည် `2`
ဖြစ်သည်။ ထို့ကြောင့် ခေါ်သည့် အချိန်တွင် သုံးခုလုံး `2` ကို ပြန်ပေးသည်။
ဒုတိယ နည်းလမ်းတွင် `lambda i=i: i` ဟု ရေးသဖြင့် တန်ဖိုးကို default
argument အဖြစ် ချက်ချင်း သိမ်းသည်။ default argument သည် function
ဖန်တီးသည့် အချိန်တွင် တန်ဖိုး တစ်ခါတည်း ရသည်။ ထို့ကြောင့် ရလဒ်မှန်သည်။
decorator ရေးသည့် အခါတွင်လည်း ဤ သဘောတရားကို သတိထားရသည်။
`wrapper` ထဲတွင် loop variable ကို တိုက်ရိုက် မသုံးဘဲ parameter အဖြစ်
လွှဲပေးရသည်။

## 5. အဆင့် ၄ — Expert: CPython ၏ အတွင်းပိုင်း နှင့် တိုင်းတာခြင်း

ဤအခန်းသည် "ဘာလုပ်သည်" မှ "ဘယ်လို လုပ်သည်" သို့ ကူးသည်။ ဤအခန်းကို
ဖတ်ပြီးလျှင် generator ၏ ကုန်ကျစရိတ်ကို ကိုယ်တိုင် တိုင်းတာနိုင်မည်၊
traceback နှင့် debugger တွင် မြင်ရသည့် frame များကို ဖတ်နိုင်မည်၊
production ပုံစံ တစ်ခုကို အစအဆုံး ရေးနိုင်မည်။

### 5.1 bytecode — generator function သည် သီးခြား အမျိုးအစား ဖြစ်ခြင်း

Python သည် source code ကို bytecode အဖြစ် ပြောင်းပြီး မှ run သည်။
`yield` ပါသည့် function ၏ bytecode သည် သာမန် function နှင့် မတူပါ။

```python
import dis


def normal(n):
    return n * 2


def gen(n):
    yield n * 2


print("normal:", [step.opname for step in dis.get_instructions(normal)])
print("generator:", [step.opname for step in dis.get_instructions(gen)])
# → normal: ['RESUME', 'LOAD_FAST', 'LOAD_CONST', 'BINARY_OP', 'RETURN_VALUE']
# → generator: ['RETURN_GENERATOR', 'POP_TOP', 'RESUME', 'LOAD_FAST', 'LOAD_CONST', 'BINARY_OP', 'YIELD_VALUE', 'RESUME', 'POP_TOP', 'RETURN_CONST', 'CALL_INTRINSIC_1', 'RERAISE']
```

ပထမ လိုင်းတွင် `RESUME` ဖြင့် စပြီး `RETURN_VALUE` ဖြင့် ဆုံးသည်။
ဒုတိယ လိုင်းတွင် `RETURN_GENERATOR` ဖြင့် စသည်။ ထို instruction က
function ကို ခေါ်သည့် အခါ body ကို မ run ဘဲ generator object ကို
ဖန်တီးပြီး ပြန်ပေးသည်။ ထို့ကြောင့် `squares(4)` ခေါ်သည့် အခါ
"computing" စာသား မပေါ်ခြင်း ဖြစ်သည်။ ထို object ကို `next()` ခေါ်မှ
`RESUME` မှ စပြီး body ကို run သည်။ `YIELD_VALUE` instruction သည်
တန်ဖိုးကို ထုတ်ပြီး frame ကို ခေတ္တ ရပ်သည်။ နောက် `RESUME` က
ထို နေရာမှ ဆက်ရန် ဖြစ်သည်။ ဤ instruction နှစ်ခုကို မြင်လျှင်
generator ၏ "ရပ်ပြီး ပြန်စ" သည့် အပြုအမူသည် bytecode အဆင့်တွင်
ဘယ်လို အကောင်အထည်ဖော်သည်ကို သိနိုင်သည်။

### 5.2 frame ၏ အတွင်းပိုင်း

generator object သည် frame object တစ်ခုကို ကိုင်ထားသည်။ frame ထဲတွင်
local variable များ၊ လက်ရှိ instruction ၏ နေရာ နှင့် လုပ်ဆောင်နေသည့်
အခြေအနေ ရှိသည်။

```python
def squares(n):
    for i in range(n):
        yield i * i


gen = squares(5)
print("before first next:", gen.gi_frame.f_lasti, gen.gi_running)
print(next(gen))
print("locals:", dict(gen.gi_frame.f_locals))
print("last instruction index:", gen.gi_frame.f_lasti)
print(next(gen))
print("locals:", dict(gen.gi_frame.f_locals))
# → before first next: 0 False
# → 0
# → locals: {'n': 5, 'i': 0}
# → last instruction index: 42
# → 1
# → locals: {'n': 5, 'i': 1}
```

`gi_frame` သည် frame object ဖြစ်သည်။ `f_lasti` သည် နောက်ဆုံး run ခဲ့သည့်
bytecode instruction ၏ index ဖြစ်သည်။ `next()` တစ်ကြိမ် ခေါ်တိုင်း ထို
index ပြောင်းသည်။ `f_locals` သည် လက်ရှိ local variable များကို ပြသည်။
ပထမ `next` ပြီးနောက် `i` သည် `0` ဖြစ်သည်။ ဒုတိယ `next` ပြီးနောက် `1`
ဖြစ်သည်။ `n` သည် မပြောင်းပါ။ ဤ နှစ်ခုသည် frame ထဲတွင် ရှင်သန်နေသည်။
`gi_running` သည် generator ကို လက်ရှိ run နေစဉ် `True` ဖြစ်သည်။
ပြင်ပတွင် ကြည့်လျှင် အမြဲ `False` ဖြစ်သည်။ ထို attribute ကို
generator ကို ကိုယ်တိုင် ပြန်ခေါ်သည့် အခြေအနေ (recursive) ကို ရှာရာတွင်
သုံးသည်။ generator ကို ကိုယ်တိုင် ထဲမှ ထပ်ခေါ်လျှင် `ValueError` ပေါ်သည်။

```python
def one():
    yield 1


gen = one()
list(gen)
print(gen.gi_frame is None)
# → True
```

ကုန်သွားသည့် generator ၏ `gi_frame` သည် `None` ဖြစ်သည်။ CPython သည်
frame ကို ဖျက်လိုက်သည်။ ထို့ကြောင့် ကုန်သွားသည့် generator သည်
memory မကိုင်ထားတော့ပါ။ သို့သော် **ရပ်ထားသည့်** generator သည်
frame တစ်ခုလုံးကို ကိုင်ထားသည်။ generator တစ်ထောင်ကို ဖန်တီးပြီး
တစ်ခုချင်းစီမှ တစ်ခုသာ ဆွဲထုတ်ထားလျှင် frame တစ်ထောင် ရှင်သန်နေမည်။
ဤသည် generator ကို memory ချွေတာရန် သုံးသည့် အခါ တွေ့ရသည့်
ဆန့်ကျင်ဘက် အခြေအနေ ဖြစ်သည်။

### 5.3 memory တိုင်းတာခြင်း

```python
import sys
import tracemalloc


def report(label, factory):
    tracemalloc.start()
    data = factory()
    current, peak = tracemalloc.get_traced_memory()
    tracemalloc.stop()
    print(label, "object bytes", sys.getsizeof(data), "peak traced", peak)


report("list 1000", lambda: [i * i for i in range(1_000)])
report("list 10000", lambda: [i * i for i in range(10_000)])
report("list 100000", lambda: [i * i for i in range(100_000)])
report("gen 100000", lambda: (i * i for i in range(100_000)))
# → list 1000 object bytes 8856 peak traced 40328
# → list 10000 object bytes 85176 peak traced 404648
# → list 100000 object bytes 800984 peak traced 4000456
# → gen 100000 object bytes 200 peak traced 400
```

list ၏ အရေအတွက် ဆယ်ဆ တိုးတိုင်း memory သည်လည်း ဆယ်ဆ ခန့် တိုးသည်။
`sys.getsizeof` က ပြသည့် ဂဏန်းသည် pointer များအတွက် ဖြစ်သည်။
`tracemalloc` က ပြသည့် ဂဏန်းသည် int object တစ်ခုချင်းစီအတွက်ပါ
ထည့်တွက်သဖြင့် ပိုကြီးသည်။ generator ၏ ဂဏန်းသည် အရေအတွက်
မည်မျှဖြစ်စေ မပြောင်းပါ။ ဤ ကွာခြားချက်သည် အခန်း 1 ၏ ဇယားကို
အတည်ပြုသည်။ တိုင်းတာသည့် အခါ `tracemalloc.stop()` ကို မမေ့ရ။
မရပ်လျှင် memory တိုင်းတာမှုသည် ဆက်လက် run နေမည်။

### 5.4 အလျင် — တိုင်းတာသည့် ကိန်းဂဏန်း

memory တွင် generator က အနိုင်ရသည်။ အလျင်တွင်မူ အခြေအနေ ပေါ် မူတည်သည်။
တူညီသည့် စက်တစ်ခုတွင် `sum` ဖြင့် တစ်သန်း ပေါင်းသည့် အလုပ်ကို
`timeit` ဖြင့် သုံးကြိမ် တိုင်းလျှင် list comprehension အတွက် စက္ကန့် 0.198
နှင့် generator expression အတွက် 0.133 ရသည်။ ဆိုလိုသည်မှာ ဤ အလုပ်တွင်
generator က ၃၃ ရာခိုင်နှုန်း ခန့် ပိုမြန်သည်။ အကြောင်းမှာ list ကို
တည်ဆောက်ခြင်း နှင့် ဖျက်ခြင်း ကုန်ကျစရိတ် မပါခြင်း ဖြစ်သည်။
သို့သော် တန်ဖိုးများကို နှစ်ကြိမ် သုံးရန် လိုအပ်လျှင် list က
အများကြီး ပိုမြန်သည်။ ဒုတိယ အကြိမ်တွင် generator ကို အသစ်
ဖန်တီးရသည်။ ထို အလုပ်သည် ပထမ အကြိမ် နှင့် တူညီသည်။ list ကမူ
သိမ်းထားသည့် တန်ဖိုးကို ပြန်ဖတ်ရုံသာ ဖြစ်သည်။

ဤ ကိန်းဂဏန်းများသည် စက်ပေါ် မူတည်သည်။ အရေးကြီးသည်မှာ ဂဏန်း
မဟုတ်ဘဲ နည်းလမ်း ဖြစ်သည် — မိမိ စက်တွင် မိမိ တိုင်းရသည်။
`timeit` ကို function တစ်ခုလုံး အစား အတိုဆုံး အလုပ်အပေါ် သုံးရသည်။
တိုင်းတာသည့် အလုပ်သည် အလွန် မြန်လျှင် `number` ကို တိုးရသည်။
နှစ်ကြိမ် တိုင်းသည့် ရလဒ်သည် ၅ ရာခိုင်နှုန်း ခန့် ကွာတတ်သဖြင့်
ကွာခြားချက် ငါးရာခိုင်နှုန်းအောက်ကို မယုံရ။

### 5.5 decorator ၏ object ဖွဲ့စည်းပုံ

```text
globals
+----------------------+
| add -----> wrapper   |
| trace ---> trace     |
+----------------------+
             |
             v
wrapper function object
+----------------------+
| code: wrapper body   |
| cell 0 ---> add      |
|  (original function) |
+----------------------+
             |
             v
original add function object
+----------------------+
| code: return a + b   |
| __wrapped__: (none)  |
+----------------------+
```

**Figure 6 — decorate ပြီးနောက် function object များ၏ ဆက်စပ်မှု**

ပုံရှင်းလင်းချက်။ ထိပ်ရှိ အကွက်သည် module ၏ အမည်များ ထားရာ နေရာ ဖြစ်သည်။
`add` ဟူသည့် အမည်သည် မူလ function ကို မညွှန်တော့ပါ။ `wrapper` ကို
ညွှန်သည်။ မူလ function သည် ပျောက်မသွားပါ။ `wrapper` ၏ closure cell ထဲတွင်
ရှိနေသည်။ ထို့ကြောင့် မူလ function ကို ခေါ်နိုင်ဆဲ ဖြစ်သည်။ `wrapper` ကို
ခေါ်တိုင်း ထို cell မှ မူလ function ကို ယူပြီး ခေါ်သည်။ `trace` ဟူသည့်
အမည်သည်လည်း ကျန်ရှိနေသည်။ ထို့ကြောင့် function အသစ်တစ်ခုကို
`trace` ဖြင့် ထပ်ပြီး decorate လုပ်နိုင်သည်။ ဤ ဖွဲ့စည်းပုံကို နားလည်လျှင်
decorator ကို ဖျက်ရန် နည်းလမ်း နှစ်မျိုး ရှိသည်ကို သိနိုင်သည် —
`add.__wrapped__` ကို ပြန်ယူခြင်း သို့မဟုတ် မူလ function ကို အမည်
အသစ်ဖြင့် သိမ်းထားခြင်း ဖြစ်သည်။

### 5.6 production ပုံစံ — log ကို lazy ဖြင့် စီမံခြင်း

```python
def log_stream(text):
    for line in text.splitlines():
        yield line


def parse(lines):
    for line in lines:
        level, _, message = line.partition(" ")
        yield level, message


stats = {"ERROR": 0, "WARN": 0, "INFO": 0}

raw = "INFO boot\nWARN slow\nERROR disk full\nERROR login failed\n"

for level, message in parse(log_stream(raw)):
    stats[level] = stats.get(level, 0) + 1
    if level == "ERROR":
        print("notify:", message)

print("counts:", stats)
# → notify: disk full
# → notify: login failed
# → counts: {'ERROR': 2, 'WARN': 1, 'INFO': 1}
```

ဤ ပုံစံသည် production တွင် အသုံးအများဆုံး ဖြစ်သည်။ ဖိုင်ကို ကြောင်းခွဲသည့်
အဆင့်၊ ခွဲခြမ်းစိတ်ဖြာသည့် အဆင့် နှင့် စုစည်းသည့် အဆင့် သုံးဆင့် ရှိသည်။
အဆင့်တိုင်းသည် generator ဖြစ်သဖြင့် ဖိုင်တစ်ခုလုံးကို memory ထဲ
မတင်ရပါ။ 10 GB log ဖိုင်ကို ဤ code ဖြင့် ကိုင်တွယ်နိုင်သည်။
အဆင့်တစ်ခုကို ပြင်လိုလျှင် ထို generator တစ်ခုကိုသာ ပြင်ရသည်။
အခြား အဆင့်များသည် မပြောင်းပါ။ ဤ ခွဲထားမှုသည် စမ်းသပ်ရန်
လည်း လွယ်သည် — အဆင့်တိုင်းကို သီးခြား စမ်းနိုင်သည်။
`stats` သည် တစ်ခုတည်းသော သိမ်းဆည်းမှု ဖြစ်သည်။ ထို သိမ်းဆည်းမှု
အရေအတွက်သည် log အရေအတွက်နှင့် မတိုးပါ။ အကြောင်းမှာ key သုံးခုသာ
ရှိခြင်း ဖြစ်သည်။ ဤ ဂုဏ်သတ္တိ — memory သည် input ၏ အရေအတွက်နှင့်
မတိုးခြင်း — သည် lazy pipeline ၏ အဓိက အကျိုးအမြတ် ဖြစ်သည်။

### 5.7 GIL နှင့် generator ၏ ကန့်သတ်ချက်

generator သည် တစ်ကြိမ်လျှင် တစ်ခုသာ ထုတ်သဖြင့် thread များအကြား
မျှဝေရန် မသင့်တော်ပါ။ generator တစ်ခုကို thread နှစ်ခုက တစ်ပြိုင်နက်
`next()` ခေါ်လျှင် `ValueError` ပေါ်နိုင်သည်။ GIL ရှိသော်လည်း
`next()` ခေါ်မှုသည် atomic မဟုတ်ပါ။ ထို့ကြောင့် generator တစ်ခုကို
thread တစ်ခုတည်းမှ ပိုင်ဆိုင်ရသည်။ thread အများအပြား လိုအပ်လျှင်
thread တစ်ခုစီအတွက် generator အသစ် ဖန်တီးရသည်။ ထို အခြေအနေတွင်
input ကို thread တစ်ခုစီ သီးခြား ဖတ်ရမည်။ ဤ ကန့်သတ်ချက်သည်
iterator protocol ၏ သဘာဝမှ ဆင်းသက်လာသည် — အနေအထား တစ်ခုတည်းကို
တစ်ကြိမ်လျှင် တစ်ခုသာ ပြောင်းနိုင်သည်။

## 6. နှိုင်းယှဉ်ဇယား

ပထမ ဇယားသည် data ကို ကိုင်တွယ်သည့် နည်းလမ်းများကို နှိုင်းယှဉ်သည်။
ဒုတိယ ဇယားသည် decorator နှင့် ပတ်သက်သည့် ရွေးချယ်မှုများကို ပြသည်။

| အချက် | list | iterator | generator | generator expression |
|---|---|---|---|---|
| တန်ဖိုးအားလုံး memory ထဲ | ရှိ | မရှိ (တစ်ခုချင်း) | မရှိ | မရှိ |
| ထပ်ခါ ဖြတ်သန်းနိုင်ခြင်း | နိုင် | မနိုင် | မနိုင် | မနိုင် |
| `len()` နှင့် index | ရ | မ | မ | မ |
| အဆုံးမရှိ data | မ | ရ | ရ | ရ |
| ရေးရန် လိုသည့် code | အနည်းဆုံး | `__iter__`/`__next__` | `yield` | ကွင်းလုံး |
| ရပ်ပြီး ပြန်စနိုင်ခြင်း | မသက်ဆိုင် | ကိုယ်တိုင် ရေးရ | အလိုအလျောက် | အလိုအလျောက် |
| သင့်တော်သည့် အခြေအနေ | ထပ်ခါ လိုအပ်လျှင် | protocol ကို ထိန်းချုပ်လျှင် | အဆင့်များ ပါလျှင် | တစ်ကြိမ် ပေါင်းလျှင် |

ဒုတိယ ဇယားသည် "ဘယ်အခါ ဘယ်ဟာ" ကို ဆုံးဖြတ်ရန် ကူညီသည်။

| လိုအပ်ချက် | ရွေးရမည့် နည်းလမ်း | အကြောင်းရင်း |
|---|---|---|
| တန်ဖိုးများကို နှစ်ကြိမ် ဖတ်ရန် | list | generator ကုန်သွားလျှင် ပြန်မရ |
| အရေအတွက် မသိနိုင်သည့် data | generator | memory မတိုး |
| အဆုံးမရှိ အရင်းအမြစ် | generator + `islice` | ကန့်သတ်မှသာ ရပ် |
| ကိုယ်ပိုင် အနေအထား ထိန်းရန် | iterator class | `__next__` ကို ကိုယ်တိုင် ရေး |
| function အပြုအမူ ထပ်တိုးရန် | decorator | မူလ code မပြင်ရ |
| function ခေါ်မှု မှတ်တမ်း | logging decorator | နေရာတိုင်း မရေးရ |
| ရလဒ် ပြန်သုံးရန် | cache decorator | တွက်ချက်မှု ချွေတာ |

decorator သည် ဤဇယားနှင့် သီးခြား အယူအဆ ဖြစ်သည်။ iterator/generator က
data စီးဆင်းမှုကို ထိန်းသည်။ decorator က function ၏ အပြုအမူကို ထိန်းသည်။
နှစ်ခုကို ပေါင်းလျှင် generator ကို ခေါ်သည့် function တွင် timing decorator
တပ်နိုင်သည်။ ထို အခြေအနေတွင် timing သည် generator ကို ဖန်တီးသည့်
အချိန်ကိုသာ တိုင်းသည်၊ တန်ဖိုး တစ်ခုချင်း ထုတ်သည့် အချိန်ကို မတိုင်းပါ။
ဤ အချက်သည် အလွန် အရေးကြီးသည်။ generator function ကို decorate လုပ်လျှင်
`wrapper` သည် generator object ကို ပြန်ပေးရုံသာ ဖြစ်သည်။ body က
မစသေးပါ။ ထို့ကြောင့် အချိန်တိုင်းခြင်းကို တန်ဖိုး တစ်ခုချင်း ထုတ်သည့်
နေရာတွင် ထားရသည်။

## 7. မည်သည့် အဆင့်ကို ဘယ်အချိန် သုံးရမည်

- **list ကို ရွေးပါ** — တန်ဖိုးများကို နှစ်ကြိမ် သုံးရန် လိုအပ်လျှင်၊
  အရေအတွက် သေးငယ်လျှင် (ထောင်ဂဏန်း အောက်)၊ `len()` နှင့် index
  လိုအပ်လျှင်၊ နောက်မှ ပြင်ရန် လိုအပ်လျှင်။
- **generator expression ကို ရွေးပါ** — တစ်ကြိမ်တည်း ပေါင်း၊ စစ်၊ ရှာရန်
  လိုအပ်လျှင်။ `sum`, `any`, `max` စသည်နှင့် တွဲသုံးလျှင် အများဆုံး
  အကျိုးရှိသည်။
- **generator function ကို ရွေးပါ** — အဆင့် နှစ်ဆင့် သို့မဟုတ် ထို့ထက်
  ပိုသည့် လုပ်ငန်းစဉ် ရှိလျှင်၊ ဖိုင် သို့မဟုတ် ကွန်ရက်မှ တစ်ကြောင်းချင်း
  ဖတ်လျှင်၊ debug လုပ်ရန် `yield` နေရာများ လိုအပ်လျှင်။
- **iterator class ကို ရွေးပါ** — အနေအထားကို ကိုယ်တိုင် ထိန်းရလျှင်၊
  ပြန်လည် စတင်နိုင်သည့် စက်ဝန်း လိုအပ်လျှင်၊ generator ဖြင့်
  ရေးရန် ခက်သည့် အခြေအနေ စက်များ ရှိလျှင်။
- **decorator ကို ရွေးပါ** — တူညီသည့် အလုပ်ကို function များစွာတွင်
  ထပ်ခါ ရေးနေရလျှင်၊ မူလ function ကို မပြင်လိုလျှင်၊ အလုပ်ကို
  ဖွင့်ပိတ် လုပ်နိုင်ရန် လိုအပ်လျှင်။
- **decorator ကို မရွေးပါ** — ခေါ်မှု တစ်ခုတည်းအတွက်သာ ဖြစ်လျှင်၊
  သို့မဟုတ် ရိုးရိုး function ခေါ်မှုဖြင့် ရှင်းရှင်းလင်းလင်း ရေးနိုင်လျှင်။
  decorator သည် traceback ကို ရှည်စေသည်။

## 8. အမှားများ နှင့် သတိပြုရန်

- **iterator ကို နှစ်ကြိမ် loop လုပ်ခြင်း။** ပထမအကြိမ် ကုန်ဆုံးပြီးနောက်
  ဒုတိယအကြိမ်တွင် တန်ဖိုး မရတော့ပါ။ generator ကို function အတွင်း ထပ်ခေါ်ပြီး
  အသစ် ဖန်တီးရမည်။
- **generator ကို index ဖြင့် ဖတ်ခြင်း။** `gen[0]` သည် `TypeError` ဖြစ်သည်။
  လိုအပ်လျှင် `list(gen)` ဖြင့် အရင်ပြောင်းရမည်။ သို့သော် ထိုသို့ပြောင်းလျှင်
  memory သက်သာမှု ပျောက်သည်။
- **wrapper တွင် `return` မထည့်ခြင်း။** `wrapper` က မူလ function ၏ ရလဒ်ကို
  မပြန်ပေးလျှင် ခေါ်သူသည် `None` ရမည်။ ဤအမှားသည် အလွန်တိတ်ဆိတ်စွာ
  ဖြစ်တတ်သည်။
- **`functools.wraps` မသုံးခြင်း။** `__name__` နှင့် `__doc__` ပျောက်သည်။
  traceback နှင့် `help()` တွင် `wrapper` ဟု ပေါ်လာသည်။ debug လုပ်ရန် ခက်သည်။
- **argument ပါသည့် decorator ကို ကွင်းမပါဘဲ သုံးခြင်း။** `@repeat` သည်
  function တစ်ခုလုံးကို argument အဖြစ် ယူသွားမည်။ `@repeat(3)` ဟု
  ကွင်းနှင့် ရေးရမည်။
- **`yield` ပါသည့် function ကို ရိုးရိုး function ဟု ထင်ခြင်း။** ခေါ်လိုက်လျှင်
  body မ run ပါ။ ထို့ကြောင့် ခေါ်သည့်နေရာတွင် print ထည့်၍ စမ်းသပ်လျှင်
  ရလဒ် မပေါ်လျှင် generator ဖြစ်နေသည်ဟု သိနိုင်သည်။
- **`StopIteration` ကို generator ထဲတွင် ကိုယ်တိုင် မြှင့်ခြင်း။** Python 3.7
  (PEP 479) မှ စပြီး generator ထဲမှ မြှင့်သည့် `StopIteration` ကို Python က
  `RuntimeError` အဖြစ် ပြောင်းလဲသည်။ generator မှ ပြန်ရန် `return` ကို
  သုံးရသည်။
- **ရပ်ထားသည့် generator များကို မပိတ်ခြင်း။** frame တစ်ခုစီသည်
  memory ကို ကိုင်ထားသည်။ အရင်းအမြစ် (ဖိုင်၊ ချိတ်ဆက်မှု) ကို
  `try/finally` သို့မဟုတ် `with` ဖြင့် ပိတ်ရသည်။
- **generator ကို thread များအကြား မျှဝေခြင်း။** `next()` ခေါ်မှုသည်
  atomic မဟုတ်ပါ။ thread တစ်ခုတည်းမှ ပိုင်ဆိုင်ရသည်။
- **decorator ကို module load တွင် အလုပ်လုပ်စေခြင်း။** decorator ၏
  အပြင်ဘက် body သည် import သည့် အချိန်တွင် run သည်။ ထို နေရာတွင်
  ဖိုင် ဖွင့်ခြင်း၊ ကွန်ရက် ခေါ်ခြင်း မလုပ်ရ။

## 9. ကိုယ်တိုင် စစ်ဆေးရန် မေးခွန်း

1. (Beginner) `for` loop တစ်ခုသည် အတွင်းပိုင်းတွင် မည်သည့် function နှစ်ခုကို
   ခေါ်သနည်း။
   *အဖြေ: `iter()` ဖြင့် iterator ယူပြီး `next()` ဖြင့် တန်ဖိုးတစ်ခုချင်း ယူသည်။*
2. (Beginner) iterator တစ်ခုကို နှစ်ကြိမ် loop လုပ်လျှင် ဒုတိယအကြိမ်တွင်
   ဘာဖြစ်သနည်း။
   *အဖြေ: တန်ဖိုး မရတော့ဘဲ loop သည် ချက်ချင်း ပြီးဆုံးသည်။*
3. (Core) `@deco` ဟူသည့် လိုင်းသည် မည်သည့် code နှင့် ညီသနည်း။
   *အဖြေ: `func = deco(func)` နှင့် ညီသည်။*
4. (Core) generator function တစ်ခုကို ခေါ်လိုက်သည့်အခါ body သည်
   မည်သည့်အချိန်တွင် run သနည်း။
   *အဖြေ: ပထမ `next()` ခေါ်သည့်အချိန်တွင် ပထမ `yield` အထိ run သည်။*
5. (Core) `functools.wraps` မသုံးလျှင် မည်သည့် ပြဿနာ ဖြစ်သနည်း။
   *အဖြေ: မူလ function ၏ `__name__` နှင့် `__doc__` ပျောက်ပြီး `wrapper` ဟု
   ပြောင်းသွားသည်။ traceback ဖတ်ရန် ခက်သည်။*
6. (Advanced) generator ကုန်သွားပြီးနောက် `next(gen)` ကို ထပ်ခေါ်လျှင်
   ဘာဖြစ်သနည်း။ `next(gen, 0)` ကမူ ဘာဖြစ်သနည်း။
   *အဖြေ: ပထမက `StopIteration` မြှင့်သည်။ ဒုတိယက `0` ကို ပြန်ပေးသည်။*
7. (Advanced) `yield from` သည် ရိုးရိုး `for ... yield` နှင့် ဘာကွာသနည်း။
   *အဖြေ: အတွင်း generator ၏ `return` တန်ဖိုးကို လက်ခံပေးသည်။*
8. (Advanced) decorator နှစ်ခု ထပ်ထားလျှင် မည်သည့် အစီအစဉ်ဖြင့်
   run သနည်း။
   *အဖြေ: အောက်ဆုံး decorator က အရင် အသုံးခံသည်။ ခေါ်သည့်အခါ
   အပေါ်ဆုံး decorator ၏ wrapper က အပြင်ဆုံးတွင် run သည်။*
9. (Expert) ရပ်ထားသည့် generator တစ်ခုသည် memory ကို ဘာကြောင့်
   ကိုင်ထားသနည်း။
   *အဖြေ: ၎င်း၏ frame သည် local variable များနှင့် instruction အနေအထားကို
   ဆက်လက် သိမ်းထားသဖြင့် ဖြစ်သည်။*
10. (Expert) `sum` အတွက် generator expression သည် list comprehension ထက်
    ဘာကြောင့် မြန်နိုင်သနည်း။
    *အဖြေ: list တည်ဆောက်ခြင်း နှင့် ဖျက်ခြင်း ကုန်ကျစရိတ် မပါသဖြင့် ဖြစ်သည်။*

## 10. အနှစ်ချုပ်

iterator protocol သည် အခြေခံဆုံး အလွှာ ဖြစ်သည်။ `__iter__` က iterator
ပေးသည်၊ `__next__` က တန်ဖိုး ပေးသည်၊ `StopIteration` က ကုန်ကြောင်း
ပြသည်။ `for` loop သည် ဤ protocol ကို အလိုအလျောက် အသုံးပြုသည်။
generator သည် ထို protocol ကို လိုင်း အနည်းငယ်ဖြင့် ရေးသည့် နည်းလမ်း
ဖြစ်သည်။ `yield` သည် function ကို ခေတ္တ ရပ်ပြီး ပြန်စနိုင်စေသည်။
frame သည် ထို ရပ်နေသည့် အချိန်တွင် ရှင်သန်နေသည်။

decorator သည် function object ၏ ဂုဏ်သတ္တိ — အမည်တစ်ခုမှ ညွှန်နိုင်ခြင်း၊
argument အဖြစ် ပို့နိုင်ခြင်း၊ ပြန်ပေးနိုင်ခြင်း — ကို အသုံးပြုသည်။
`@deco` သည် `func = deco(func)` ဖြစ်သည်။ `wrapper` သည် closure ဖြင့်
မူလ function ကို မှတ်ထားသည်။ `functools.wraps` သည် metadata ကို
ကာကွယ်သည်။

အဆင့် လေးဆင့်ကို ပြန်ကြည့်လျှင် — Beginner က "ပုံး နှင့် ပိုက်ခေါင်း"
ဟူသည့် ပုံရိပ်ကို ပေးသည်။ Core က ရေးနည်းကို ပေးသည်။ Advanced က
ထောင်ချောက်များကို ပြသည်။ Expert က အတွင်းပိုင်း နှင့် တိုင်းတာနည်းကို
ပေးသည်။ ဤ module ပြီးဆုံးလျှင် ကိုယ်ပိုင် lazy pipeline တစ်ခုကို
အစအဆုံး ရေးနိုင်မည်၊ ၎င်းကို decorator ဖြင့် စောင့်ကြည့်နိုင်မည်၊
memory ကို တိုင်းတာပြီး ဆုံးဖြတ်ချက် ချနိုင်မည်။
