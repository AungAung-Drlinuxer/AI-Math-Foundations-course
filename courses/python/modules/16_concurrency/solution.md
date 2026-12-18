# Module 16 — အဖြေများ

အောက်ပါ ကုဒ်များကို ဖိုင် တစ်ခုတည်းတွင် ထည့်၍ run နိုင်သည်။ process
ဆိုင်ရာ အပိုင်းများကို `if __name__ == "__main__":` အောက်တွင် ထားရမည်။

## Exercise 1 — thread နှစ်ခုကို စတင်ခြင်း နှင့် `join`

```python
import threading

collected = []


def fill(tag):
    for _ in range(5):
        collected.append(tag)


t1 = threading.Thread(target=fill, args=("A",))
t2 = threading.Thread(target=fill, args=("B",))

t1.start()
t2.start()
t1.join()
t2.join()

print(len(collected), collected.count("A"), collected.count("B"))   # → 10 5 5
```

**ရှင်းလင်းချက်။** `start()` ကို ခေါ်ပြီးနောက် thread နှစ်ခု ဆက်လက်
run သည်။ `join()` နှစ်ခုက main thread ကို စောင့်စေသည်။ `join()` မခေါ်လျှင်
main thread သည် ချက်ချင်း ဆက်သွားပြီး ရလဒ်ကို မပြည့်စုံဘဲ ဖတ်မိနိုင်သည်။
ထို အခြေအနေတွင် `len(collected)` သည် ၁၀ ထက် နည်းနိုင်သည်။

## Exercise 2 — Lock ဖြင့် counter ကို ကာကွယ်ခြင်း

```python
import threading

counter = {"value": 0}
lock = threading.Lock()


def bump():
    for _ in range(25_000):
        with lock:
            counter["value"] += 1


threads = [threading.Thread(target=bump) for _ in range(4)]
for thread in threads:
    thread.start()
for thread in threads:
    thread.join()

print(counter["value"])      # → 100000
```

**ရှင်းလင်းချက်။** `with lock:` သည် block အတွင်းသို့ တစ်ကြိမ်လျှင်
thread တစ်ခုသာ ဝင်ခွင့်ပြုသည်။ ထို့ကြောင့် ဖတ်ခြင်း၊ တိုးခြင်း၊ ရေးခြင်း
အဆင့် သုံးဆင့်ကို အနှောင့်အယှက် မရှိဘဲ ပြီးစီးသည်။ Lock ကို ဖယ်ရှားလျှင်
thread နှစ်ခုက တူညီသည့် တန်ဖိုးကို ဖတ်ပြီး တစ်ခုက တိုးလိုက်သည့် ရလဒ်
ပျောက်နိုင်သည်။ ရလဒ်သည် `100000` ထက် နည်းနိုင်သည်။ သို့သော် GIL
ကြောင့် တစ်ခါတစ်ရံ မှန်ကန်သည့် ရလဒ် ထွက်နိုင်သဖြင့် ဤအမှားသည်
အချိန်ပေါ် မူတည်သည်။

## Exercise 3 — `ThreadPoolExecutor` ဖြင့် အလုပ်ခွဲခြင်း

```python
from concurrent.futures import ThreadPoolExecutor


def square(n):
    return n * n


def fail():
    raise RuntimeError("worker failed")


with ThreadPoolExecutor(max_workers=3) as pool:
    print(list(pool.map(square, range(10))))
    # → [0, 1, 4, 9, 16, 25, 36, 49, 64, 81]

with ThreadPoolExecutor(max_workers=2) as pool:
    future = pool.submit(fail)
    try:
        future.result()
    except RuntimeError as exc:
        print("caught", exc)      # → caught worker failed
```

**ရှင်းလင်းချက်။** `map()` သည် ရလဒ်များကို ထည့်သည့် အစီအစဉ်အတိုင်း
ပြန်ပေးသည်။ thread များ မည်သည့် အစီအစဉ်ဖြင့် ပြီးသည်က ရလဒ်အပေါ်
မသက်ရောက်ပါ။ `submit()` ဖြင့် ထည့်သည့် အလုပ်ထဲတွင် exception
ဖြစ်ခဲ့လျှင် ထို exception သည် worker thread တွင် ပျောက်မသွားပါ။
`future.result()` ခေါ်သည့် အခိုက်တွင် ပြန်ပေါ်လာသည်။ `with` block မှ
ထွက်သည့်အခါ thread အားလုံး ပြီးဆုံးသည်အထိ စောင့်ပေးသည်။

## Exercise 4 — `multiprocessing.Pool` ဖြင့် ပေါင်းခြင်း

```python
import multiprocessing


def square(n):
    return n * n


if __name__ == "__main__":
    with multiprocessing.Pool(processes=2) as pool:
        parts = pool.map(square, range(1, 101))

    total = sum(parts)
    print(total)                                   # → 338350
    print(total == sum(n * n for n in range(1, 101)))   # → True
```

**ရှင်းလင်းချက်။** `pool.map()` သည် ကိန်း ၁၀၀ ကို worker process နှစ်ခုသို့
ခွဲဝေပေးသည်။ ရလဒ်များ ပြန်ရောက်သည့်အခါ မူလ အစီအစဉ်အတိုင်း
စီစဉ်ထားသည်။ ပေါင်းလဒ်မှာ `338350` ဖြစ်သည်။ ဤတန်ဖိုးကို generator
ဖြင့် တွက်သည့် တန်ဖိုးနှင့် နှိုင်းယှဉ်ခြင်းဖြင့် ရလဒ် မှန်ကန်ကြောင်း
အတည်ပြုသည်။ `if __name__ == "__main__":` guard သည် spawn platform
တွင် မရှိမဖြစ် လိုအပ်သည်။

## Exercise 5 — process များ သီးခြား ဖြစ်ခြင်းကို စစ်ဆေးခြင်း

```python
import multiprocessing
import os


def identify(n):
    return n, os.getpid()


if __name__ == "__main__":
    with multiprocessing.Pool(processes=2) as pool:
        pairs = pool.map(identify, range(5))

    print([n for n, _ in pairs])                            # → [0, 1, 2, 3, 4]
    print(all(pid != os.getpid() for _, pid in pairs))      # → True
```

**ရှင်းလင်းချက်။** worker တစ်ခုစီသည် process သီးခြား ဖြစ်သဖြင့်
`os.getpid()` သည် main process ၏ pid နှင့် မတူပါ။ ထို့ကြောင့်
`all(...)` ၏ ရလဒ်မှာ `True` ဖြစ်သည်။ pid များကို တိုက်ရိုက် print
မလုပ်သဖြင့် run တိုင်း output တူညီသည်။ ရလဒ် အစီအစဉ်ကိုလည်း
စစ်ဆေးထားသဖြင့် `map()` ၏ အစီအစဉ် အာမခံချက်ကို အတည်ပြုသည်။

## Exercise 6 — အစဉ်လိုက် နှင့် တစ်ပြိုင်နက် အချိန်ကို နှိုင်းယှဉ်ခြင်း

```python
import time
from concurrent.futures import ThreadPoolExecutor


def pause(_):
    time.sleep(0.1)
    return 1


start = time.perf_counter()
sequential = sum(pause(i) for i in range(4))
middle = time.perf_counter()

with ThreadPoolExecutor(max_workers=4) as pool:
    parallel = sum(pool.map(pause, range(4)))
end = time.perf_counter()

print(sequential, parallel)                          # → 4 4
print(f"faster={(end - middle) < (middle - start) * 0.6}")   # → faster=True
```

**ရှင်းလင်းချက်။** အလုပ် လေးခုက `time.sleep` ဖြင့် စက္ကန့် ၀.၁ စီ စောင့်သည်။
အစဉ်လိုက် run လျှင် စုစုပေါင်း စက္ကန့် ၀.၄ ခန့် ကြာသည်။ thread လေးခုဖြင့်
တစ်ပြိုင်နက် run လျှင် စက္ကန့် ၀.၁ ခန့်သာ ကြာသည်။ timing တန်ဖိုးများကို
print မလုပ်ဘဲ နှိုင်းယှဉ်ချက် ရလဒ်ကိုသာ ပြသဖြင့် output သည် run တိုင်း
တူညီသည်။ process pool ဖြင့် စမ်းသပ်လျှင်လည် ဤအလုပ်သည် စောင့်ဆိုင်းမှု
သာ ဖြစ်သဖြင့် အလားတူ အမြန်နှုန်း ရရှိသည်။ သို့သော် process ဖန်တီးမှု
ကုန်ကျမှု ပါဝင်သဖြင့် thread ထက် အနည်းငယ် နှေးနိုင်သည်။
