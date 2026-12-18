# Module 09 — အဖြေ

## Exercise 1 — ကိုယ်ပိုင် iterator ရေးခြင်း

```python
class EvenNumbers:
    def __init__(self, limit):
        self.limit = limit
        self.current = 0

    def __iter__(self):
        return self

    def __next__(self):
        if self.current >= self.limit:
            raise StopIteration
        value = self.current
        self.current += 2
        return value


print(list(EvenNumbers(10)))
print(sum(EvenNumbers(10)))
```

`self.current` သည် iterator ၏ အနေအထားကို မှတ်ထားသည်။ `__next__` တစ်ကြိမ်
ခေါ်တိုင်း တန်ဖိုးကို ပြန်ပေးပြီး အနေအထားကို နှစ်ခုတိုးသည်။ `limit` သို့
ရောက်လျှင် `StopIteration` ကို မြှင့်သည်။ `sum()` သည် iterator အသစ် တစ်ခု
တည်ဆောက်ပြီး အဆုံးထိ ပေါင်းသည်။

မျှော်လင့်ရလဒ် —

```text
[0, 2, 4, 6, 8]
20
```

## Exercise 2 — generator ဖြင့် အစုအဖွဲ့ ခွဲခြင်း

```python
def batches(items, size):
    for start in range(0, len(items), size):
        yield items[start:start + size]


data = [1, 2, 3, 4, 5, 6, 7]
print(list(batches(data, 3)))
```

`range(0, len(items), size)` သည် အစုတစ်ခုစီ၏ စတင်သည့် index ကို ပေးသည်။
loop တစ်ကြိမ်စီတွင် sublist တစ်ခုကို `yield` လုပ်သည်။ `len(items)` ကို
သုံးသည့်အတွက် နောက်ဆုံး အစုသည် အလိုအလျောက် ငယ်သွားနိုင်သည်။ sublist
အားလုံးကို တစ်ပြိုင်နက် တည်ဆောက်ထားခြင်း မရှိပါ။

မျှော်လင့်ရလဒ် —

```text
[[1, 2, 3], [4, 5, 6], [7]]
```

## Exercise 3 — generator expression ဖြင့် ပေါင်းလဒ်

```python
total = sum(n * n for n in range(1, 31) if n % 2 == 0)
print(total)

g = (n * n for n in range(1, 31) if n % 2 == 0)
print(next(g), next(g))
```

`sum()` ထဲတွင် ကွင်းလုံးဖြင့် ရေးထားသည့်အတွက် list တစ်ခုလုံး တည်ဆောက်ခြင်း
မရှိဘဲ တန်ဖိုးတစ်ခုချင်း ပေါင်းသည်။ ထို generator expression ကို variable
သို့ ပေးလျှင် `next()` ဖြင့် ဆက်ဆွဲထုတ်နိုင်သည်။ ပထမ စုံကိန်းမှာ `2`
ဖြစ်ပြီး နှစ်ထပ်ကိန်းမှာ `4`၊ ဒုတိယမှာ `4` ဖြစ်ပြီး `16` ဖြစ်သည်။

မျှော်လင့်ရလဒ် —

```text
4960
4 16
```

## Exercise 4 — ခေါ်ခြင်းကို မှတ်တမ်းတင်သည့် decorator

```python
import functools


def log_calls(func):
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        print("call", func.__name__, args)
        result = func(*args, **kwargs)
        print("return", result)
        return result
    return wrapper


@log_calls
def multiply(a, b):
    return a * b


print(multiply(3, 4))
print(multiply.__name__)
```

`log_calls` သည် `wrapper` ကို ပြန်ပေးသည်။ `wrapper` သည် print နှစ်ကြိမ်
လုပ်ပြီး မူလ function ၏ ရလဒ်ကို ပြန်ပေးသည်။ `return` ကို မထည့်လျှင်
အပြင်ဘက်မှ `None` ရမည်။ `functools.wraps` ကြောင့် `multiply.__name__` သည်
`wrapper` မဟုတ်ဘဲ `multiply` ဖြစ်နေသည်။

မျှော်လင့်ရလဒ် —

```text
call multiply (3, 4)
return 12
12
multiply
```

## Exercise 5 — ထပ်ကြိုးစားသည့် decorator

```python
import functools


def retry(times):
    def decorator(func):
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            last = None
            for attempt in range(1, times + 1):
                try:
                    return func(*args, **kwargs)
                except ValueError as error:
                    last = error
                    print("attempt", attempt, "failed")
            raise last
        return wrapper
    return decorator


state = {"left": 2}


@retry(3)
def unstable():
    if state["left"] > 0:
        state["left"] -= 1
        raise ValueError("not ready")
    return "ok"


print(unstable())
```

`retry` သည် argument ကို လက်ခံပြီး `decorator` ကို ပြန်ပေးသည်။ `decorator`
သည် `wrapper` ကို ပြန်ပေးသည်။ `wrapper` ထဲတွင် `try` ကို loop အတွင်း
ထားသည်။ အောင်မြင်လျှင် `return` က ချက်ချင်း ပြန်ပေးသည်။ မအောင်လျှင်
နောက်ဆုံး exception ကို loop ပြီးမှ ပြန်မြှင့်သည်။

မျှော်လင့်ရလဒ် —

```text
attempt 1 failed
attempt 2 failed
ok
```

## Exercise 6 — decorator နှစ်ခု ထပ်ခြင်း

```python
import functools


def memoize(func):
    cache = {}

    @functools.wraps(func)
    def wrapper(n):
        if n not in cache:
            cache[n] = func(n)
        return cache[n]
    return wrapper


def count_calls(func):
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        wrapper.calls += 1
        return func(*args, **kwargs)
    wrapper.calls = 0
    return wrapper


@count_calls
@memoize
def slow_double(n):
    print("computing", n)
    return n * 2


print(slow_double(5), slow_double(5), slow_double(7))
print(slow_double.calls)
```

decorator နှစ်ခု ထပ်လျှင် အောက်ဆုံးက အရင် အသုံးခံသည်။ ထို့ကြောင့်
`slow_double` သည် `count_calls(memoize(slow_double))` ဖြစ်သည်။ ခေါ်တိုင်း
`count_calls` ၏ wrapper က အရင် run ပြီး `calls` ကို တိုးသည်။ ထို့နောက်
`memoize` ၏ wrapper က cache ကို စစ်သည်။ `5` ကို ဒုတိယအကြိမ် ခေါ်သည့်အခါ
`computing 5` မပေါ်တော့ပါ။ သို့သော် `calls` မှာ `3` ဖြစ်သည်။

မျှော်လင့်ရလဒ် —

```text
computing 5
computing 7
10 10 14
3
```
