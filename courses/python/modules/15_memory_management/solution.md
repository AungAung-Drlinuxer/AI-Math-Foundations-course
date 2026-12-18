# Module 15 — အဖြေများ

အောက်ပါ ကုဒ်များကို ဖိုင် တစ်ခုတည်းတွင် အစဉ်လိုက် ထည့်၍ run နိုင်သည်။
ထွက်လာသည့် ရလဒ်များကို `# →` မှတ်ချက်ဖြင့် ဖော်ပြထားသည်။

## Exercise 1 — reference count ကို တိုင်းတာခြင်း

```python
import sys


def measure():
    data = [1, 2, 3]
    base = sys.getrefcount(data)

    alias = data
    with_alias = sys.getrefcount(data)

    del alias
    after = sys.getrefcount(data)

    return with_alias - base, after - base


print(measure())      # → (1, 0)
```

**ရှင်းလင်းချက်။** `base` ကို မှတ်ထားပြီး နောက်တန်ဖိုးများကို ၎င်းနှင့်
နှိုင်းယှဉ်သည်။ alias တစ်ခု တိုးသည့်အခါ ကွာခြားချက်မှာ `1` ဖြစ်သည်။
`del alias` ပြီးနောက် ကွာခြားချက်မှာ `0` သို့ ပြန်ရောက်သည်။
တန်ဖိုး နှစ်ခုကို တိုက်ရိုက် မရေးထားသဖြင့် Python version ကွာခြားမှုကို
ခံနိုင်သည်။

## Exercise 2 — object ပြန်လွှတ်ချိန်ကို စောင့်ကြည့်ခြင်း

```python
class Resource:
    log = []

    def __init__(self, name):
        self.name = name

    def __del__(self):
        Resource.log.append(self.name)


Resource.log.clear()

item = Resource("file")
print(Resource.log)      # → []

del item
print(Resource.log)      # → ['file']
```

**ရှင်းလင်းချက်။** `log` ကို class attribute အဖြစ် ထားသဖြင့် object
မရှိတော့သည့်တိုင် မှတ်တမ်း ကျန်နေသည်။ `del item` လုပ်သည်နှင့်
reference count သုည ဖြစ်ပြီး `__del__` ချက်ချင်း အလုပ်လုပ်သည်။
ထို့ကြောင့် ဒုတိယ print တွင် `['file']` ကို မြင်ရသည်။

## Exercise 3 — cyclic reference ကို ရှာဖွေခြင်း

```python
import gc


class Pair:
    def __init__(self, name):
        self.name = name
        self.peer = None

    def __del__(self):
        print("freed", self.name)


gc.collect()

a = Pair("a")
b = Pair("b")
a.peer = b
b.peer = a

del a
del b
print("before collect")      # → before collect
print(gc.collect() >= 2)     # → True
```

```text
before collect
freed a
freed b
True
```

**ရှင်းလင်းချက်။** `before collect` ပေါ်လာချိန်တွင် `freed` မပေါ်သေးပါ။
ဆိုလိုသည်မှာ reference counting က cycle ကို မဖျက်နိုင်ခြင်း ဖြစ်သည်။
`gc.collect()` ခေါ်ပြီးနောက်မှ object နှစ်ခု ဖျက်ခံရသည်။ `freed` နှစ်ခု၏
အစီအစဉ်သည် အာမခံချက် မရှိသဖြင့် စစ်ဆေးရာတွင် အရေအတွက်ကိုသာ
အားကိုးရမည်။

## Exercise 4 — `gc` ၏ အခြေအနေကို စစ်ဆေးခြင်း

```python
import gc

print(len(gc.get_stats()))         # → 3
print(len(gc.get_threshold()))     # → 3

gc.disable()
print(gc.isenabled())              # → False

gc.enable()
print(gc.isenabled())              # → True

print(isinstance(gc.garbage, list))   # → True
```

**ရှင်းလင်းချက်။** `get_stats()` သည် generation 0၊ 1၊ 2 အတွက် dict သုံးခု
ပြန်ပေးသည်။ `get_threshold()` သည် အရေအတွက် သုံးခု ပြန်ပေးသည်။
`disable()` ပြီးနောက် အလိုအလျောက် ကောက်ယူမှု ရပ်သွားသော်လည်း
`gc.collect()` ကို ကိုယ်တိုင် ခေါ်နိုင်ဆဲ ဖြစ်သည်။ စမ်းသပ်မှု ပြီးဆုံးလျှင်
`enable()` ပြန်ခေါ်ထားရမည်။

## Exercise 5 — mutable default argument ကို ပြုပြင်ခြင်း

```python
def collect(item, basket=[]):
    basket.append(item)
    return basket


print(collect("a"), collect("b"))      # → ['a', 'b'] ['a', 'b']


def collect_safe(item, basket=None):
    if basket is None:
        basket = []
    basket.append(item)
    return basket


print(collect_safe("a"), collect_safe("b"))   # → ['a'] ['b']
```

**ရှင်းလင်းချက်။** ပထမ ဗားရှင်းတွင် default list ကို function object ထဲ
တစ်ကြိမ်သာ ဖန်တီးသည်။ ခေါ်တိုင်း တူညီသည့် list ကို ပြန်သုံးသဖြင့်
`"b"` ထည့်သည့်အခါ `"a"` ပါ ကျန်နေသည်။ ဒုတိယ ဗားရှင်းတွင် `None` ကို
အခြေခံပြီး ခေါ်တိုင်း list အသစ် ဖန်တီးသဖြင့် ရလဒ် မှန်ကန်သည်။

## Exercise 6 — `tracemalloc` ဖြင့် နှိုင်းယှဉ်ခြင်း

```python
import sys
import tracemalloc


def build(n):
    return [str(i) for i in range(n)]


tracemalloc.start()

small = build(1_000)
after_small = tracemalloc.get_traced_memory()[0]

del small
big = build(50_000)
after_big = tracemalloc.get_traced_memory()[0]

print(after_big > after_small)      # → True
tracemalloc.stop()


def counter(n):
    for i in range(n):
        yield i


print(sys.getsizeof(counter(100)) == sys.getsizeof(counter(1_000_000)))   # → True
```

**ရှင်းလင်းချက်။** `get_traced_memory()` သည် လက်ရှိ တိုက်ရိုက်
အသုံးပြုနေသည့် byte အရေအတွက်ကို ပြန်ပေးသည်။ element အရေအတွက်
တိုးလာသည်နှင့် တန်ဖိုး တိုးလာသည်။ generator နှစ်ခုမှာမူ element
အရေအတွက် ကွာခြားသော်လည်း အရွယ်အစား တူညီသည်။ ဤနှိုင်းယှဉ်မှုက
generator သည် အခြေခံများကို တစ်ပြိုင်နက် မသိမ်းထားခြင်းကို ပြသည်။
