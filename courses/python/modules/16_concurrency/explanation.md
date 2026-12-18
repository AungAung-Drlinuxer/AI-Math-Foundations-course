# Module 16 — Multithreading နှင့် Multiprocessing

ဤ module သည် `16-Multithreading and Multiprocessing` folder အတွင်းရှိ script များကို
အခြေခံပြီး ရေးသားထားသည်။ ရည်မှန်းချက်မှာ program တစ်ခုက အလုပ်များကို တစ်ပြိုင်နက်
လုပ်ဆောင်နည်း နှစ်မျိုး — thread နှင့် process — ကို နားလည်ရန် ဖြစ်သည်။
နည်းလမ်း နှစ်မျိုးသည် တူညီသည့် ပန်းတိုင်ကို မျှော်သည်။ သို့သော် အတွင်းပိုင်း
အလုပ်လုပ်ပုံ လုံးဝ မတူသဖြင့် မှန်ကန်သည့် အလုပ်အမျိုးအစားတွင် မှန်ကန်သည့်
နည်းလမ်းကို ရွေးရသည်။ ရွေးချယ်မှုကို အဆုံးအဖြတ်ပေးသည့် အရာမှာ **GIL**
(Global Interpreter Lock) ဖြစ်သည်။

ဤစာတမ်းတွင် ပါဝင်သည့် ကိန်းဂဏန်း တိုင်းကို Python 3.12 ဖြင့် ကိုယ်တိုင် run ပြီး
ရလဒ်ကို `# →` comment အဖြစ် ထည့်ထားသည်။ အချိန် တိုင်းတာမှုများသည် စက်၏
core အရေအတွက်၊ ပြိုင်တူ run နေသည့် အခြား program များ နှင့် CPU အပူချိန်ပေါ်
မူတည်သဖြင့် စာဖတ်သူ၏ စက်တွင် အနည်းငယ် ကွာမည်။ ထို့ကြောင့် တိုင်းတာမှု
ဥပမာ တိုင်းတွင် အတိအကျ မီလီစက္ကန့် မဟုတ်ဘဲ **အချိုး** သို့မဟုတ် **အခြေအနေ
မှန်/မှား** ကို print လုပ်ထားသည်။ ထို အခြေအနေများသည် စက် တစ်ခုတည်းတွင်
run တိုင်း တူညီသည်။

## 0. ဤ module ကို မည်သို့ ဖတ်ရမည်

ဤစာတမ်းကို အဆင့် လေးဆင့်ဖြင့် ဖွဲ့စည်းထားသည်။ အဆင့်တစ်ခုစီသည် ရှေ့အဆင့်၏
အသုံးအနှုန်းများကို အခြေခံပြီး အသစ်သော အကြောင်းအရာကို ထပ်တိုးသည်။
Beginner အဆင့်ကို မဖတ်ဘဲ Core အဆင့်မှ စတင်လျှင် "အစီအစဉ် မသေချာခြင်း"
ဆိုသည့် အချက်ကို လွတ်သွားမည်။ ထို အချက်သည် နောက်ပိုင်း race condition
အခန်းတစ်ခုလုံး၏ အခြေခံ ဖြစ်သည်။

| အဆင့် | အခန်း | ရရှိမည့် စွမ်းရည် | ခန့်မှန်း အချိန် |
|---|---|---|---|
| Beginner | အခန်း 2 | thread နှစ်ခု ဖန်တီးပြီး ရလဒ် စုစည်းနိုင်ခြင်း၊ အစီအစဉ် မသေချာသည့် အကြောင်း ရှင်းပြနိုင်ခြင်း | ၂၅ မိနစ် |
| Core | အခန်း 3 | `Thread`၊ `join`၊ `Lock`၊ `ThreadPoolExecutor`၊ `Process`၊ `Pool.map` ကို နေ့စဉ် အလုပ်တွင် သုံးနိုင်ခြင်း | ၁၀၀ မိနစ် |
| Advanced | အခန်း 4 | GIL ၏ သက်ရောက်မှု တိုင်းတာခြင်း၊ race ကို ပြန်လည် ဖန်တီးခြင်း၊ deadlock နှင့် ကုန်ကျစရိတ် ခွဲခြမ်းခြင်း | ၇၀ မိနစ် |
| Expert | အခန်း 5 | GIL လွှတ်သည့် အချက်များ၊ switch interval၊ process start method၊ chunking၊ production ပုံစံ | ၉၀ မိနစ် |

အခန်း 6 မှ 10 အထိတွင် နှိုင်းယှဉ်ဇယား၊ ရွေးချယ်သည့် လမ်းညွှန်၊ အမှားစာရင်း၊
ကိုယ်တိုင် စစ်ဆေးရန် မေးခွန်း နှင့် အနှစ်ချုပ် ပါဝင်သည်။ ထို အခန်းများကို
တစ်ခုလုံး ဖတ်ပြီးမှ ပြန်ဖတ်ရန် သင့်တော်သည်။ code block တိုင်းကို မိမိ စက်တွင်
run ကြည့်ရန် လိုအပ်သည်။ concurrency ၏ အမှားများသည် ဖတ်ရုံဖြင့် မမြင်နိုင်ဘဲ
run မှသာ ပေါ်လာသည့် အမှားများ ဖြစ်သည်။

## 1. ပြဿနာ — အလုပ်များကို တစ်ပြိုင်နက် လုပ်ခြင်း

program တစ်ခုတွင် အလုပ် လေးခု ရှိပြီး တစ်ခုစီသည် ကွန်ရက် ပြန်ကြားချက်ကို
စက္ကန့် တစ်ခုစီ စောင့်ရသည်ဟု ဆိုပါစို့။ ပုံမှန် အတိုင်း အစဉ်လိုက် run လျှင်
စက္ကန့် လေးခု ကြာမည်။ အလုပ်များကို တစ်ပြိုင်နက် စတင်နိုင်လျှင် စက္ကန့်
တစ်ခုခန့်သာ ကြာမည်။ ဤကွာခြားချက်သည် ဤ module ၏ အဓိကအကြောင်းအရာ
ဖြစ်သည်။

သို့သော် တစ်ပြိုင်နက် လုပ်ခြင်းသည် အမြဲတမ်း အမြန်မဖြစ်ပါ။ အလုပ်၏
သဘောသဘာဝအပေါ် မူတည်သည်။

- **I/O-bound** — ဖိုင် ဖတ်ခြင်း၊ ကွန်ရက် စောင့်ခြင်း၊ database မှ
  ပြန်ကြားချက် စောင့်ခြင်း။ ဤအလုပ်များတွင် CPU သည် အားလပ်နေသည်။
  စောင့်ဆိုင်းမှုကို ထပ်ဆင့်လုပ်နိုင်လျှင် အလွန် အကျိုးရှိသည်။
- **CPU-bound** — ဂဏန်း တွက်ချက်ခြင်း၊ ဒေတာ စီမံခြင်း၊ ပုံ ပြောင်းလဲခြင်း။
  ဤအလုပ်များတွင် CPU ကို အပြည့် အသုံးပြုနေသည်။ core အများအပြား
  လိုအပ်သည်။

ဤ ခွဲခြားမှုကို နားလည်ရန် အချိန် တိုင်းတာမှု နှစ်မျိုးကို ခွဲရသည်။

- **wall time** (နာရီထိုး အချိန်) — နာရီဖြင့် ကြည့်လျှင် ကုန်သည့် အချိန်။
  အပြင်မှ ကြည့်သူ မြင်သည့် အချိန် ဖြစ်သည်။
- **CPU time** — ထို အချိန်အတွင်း CPU က အမှန်တကယ် တွက်ချက်ခဲ့သည့် အချိန်။

ကွန်ရက် စောင့်သည့် အလုပ်တစ်ခုတွင် wall time သည် စက္ကန့် တစ်ခု ဖြစ်ပြီး
CPU time သည် မီလီစက္ကန့် အနည်းငယ်သာ ဖြစ်သည်။ ကွာဟမှု ကြီးမားသည်။
CPU-bound အလုပ်တွင် မူ ဤ ကိန်းနှစ်ခု နီးကပ်သည်။ ဤ module တွင် ဖြေရှင်းရမည့်
ပြဿနာမှာ — wall time ကို လျှော့ချရန် လမ်းကြောင်း နှစ်ခု ရှိပြီး မည်သည့်
အလုပ်အတွက် မည်သည့် လမ်းကြောင်း မှန်သည်ကို ဆုံးဖြတ်ခြင်း ဖြစ်သည်။

လမ်းကြောင်း နှစ်ခုမှာ အောက်ပါအတိုင်း ဖြစ်သည်။

- **concurrency** — အလုပ်များကို အချိန်တစ်ခုတည်းတွင် စီမံခန့်ခွဲခြင်း။
  အလုပ်တစ်ခု စောင့်နေစဉ် အခြားအလုပ်ကို ဆက်လုပ်သည်။ တစ်ကြိမ်လျှင်
  တစ်ခုသာ အမှန်တကယ် run နိုင်သည်။
- **parallelism** — အလုပ်များကို တကယ် တစ်ပြိုင်နက် run ခြင်း။
  CPU core တစ်ခုစီတွင် အလုပ်တစ်ခု run သည်။

```text
+---------- one core ----------+
| A: [run][wait][run][wait]    |
| B: [wait][run][wait][run]    |
| wall = A + B, no speed-up    |
+------------------------------+

+--------- two cores ----------+
| core 1: [##### A #####]      |
| core 2: [##### B #####]      |
| wall = max(A, B), ~2x        |
+------------------------------+
```

**Figure 1 — core တစ်ခုတွင် လက်လှည့်ခြင်း နှင့် core နှစ်ခုတွင် တကယ် ပြိုင်ခြင်း**

ပုံရှင်းလင်းချက်။ အပေါ် ပုံတွင် core တစ်ခုတည်း ရှိသည်။ `A` နှင့် `B` သည်
အလှည့်ကျ run သည်။ `A` စောင့်နေသည့် အပိုင်းတွင် `B` ကို run ခွင့်ပေးသည်။
ထို့ကြောင့် စောင့်ချိန်ကို အသုံးချသည်။ သို့သော် စုစုပေါင်း wall time သည်
အလုပ် နှစ်ခု၏ အချိန်ပေါင်းနှင့် ညီသည်။ အလုပ်သည် ပိုမြန်မလာပါ။ အောက် ပုံတွင်
core နှစ်ခု ရှိသည်။ `A` နှင့် `B` သည် တကယ် တစ်ပြိုင်နက် run သဖြင့် wall time
သည် အရှည်ဆုံး အလုပ်တစ်ခု၏ အချိန်သာ ဖြစ်သည်။ အလုပ်နှစ်ခု ဖြစ်လျှင် အမြန်နှုန်း
နှစ်ဆ ခန့် ရသည်။ သတိထားရန် အချက်မှာ — ပုံ နှစ်ခုလုံးတွင် အလုပ် အရေအတွက်
တူသည်။ ကွာခြားသည်မှာ core အရေအတွက် ဖြစ်သည်။ thread သည် ပထမ ပုံကို
ဖန်တီးပေးသည်။ process သည် ဒုတိယ ပုံကို ဖန်တီးပေးသည်။

thread သည် concurrency ကို ပေးသည်။ process သည် parallelism ကို ပေးသည်။
ဤအချက်ကို နားလည်ခြင်းသည် မည်သည့် ကိရိယာကို ရွေးရမည်ကို
ဆုံးဖြတ်ရန် အခြေခံ ဖြစ်သည်။ နောက်ပိုင်း အခန်းများတွင် ဤ ပုံကို အခြေခံပြီး
စည်းမျဉ်း တစ်ခုတည်း ကို ထပ်ခါ ထပ်ခါ တွေ့ရမည် — စောင့်ဆိုင်းမှု များလျှင်
thread၊ တွက်ချက်မှု များလျှင် process။

## 2. အဆင့် ၁ — Beginner: အလုပ်သမား နှစ်ဦး

### 2.1 စိတ်ပုံရိပ် တစ်ခု — စားပွဲ လေးလုံး နှင့် စားပွဲထိုး တစ်ဦး

စားသောက်ဆိုင် တစ်ခုတွင် စားပွဲ လေးလုံး ရှိပြီး စားပွဲထိုး တစ်ဦး သာ ရှိသည်ဟု
မှတ်ပါ။ သူသည် မှာယူမှု ယူပြီး မီးဖိုသို့ ပို့ကာ အစားအစာ မထွက်မချင်း
ရပ်စောင့်နေလျှင် စားပွဲ လေးလုံးအတွက် အချိန် လေးဆ ကုန်မည်။ စောင့်နေစဉ်
နောက် စားပွဲသို့ သွားလျှင် မှာယူမှု လေးခုကို မိနစ်ပိုင်းအတွင်း ပြီးစီးနိုင်သည်။
ဤသည်မှာ **concurrency** ဖြစ်သည်။ စားပွဲထိုး တစ်ဦးတည်း ဖြစ်သည်။
တစ်ချိန်တည်းတွင် နေရာ နှစ်ခု၌ မရှိနိုင်ပါ။ သို့သော် စောင့်ချိန်ကို
အလဟဿ မဖြုန်းတီးပါ။

မီးဖိုက အစားအစာ လေးခုကို တစ်ချိန်တည်း ချက်နိုင်လျှင် ပိုမြန်မည်။ ထို
အခြေအနေတွင် စားပွဲထိုး နှင့် မီးဖိုသည် တကယ် တစ်ပြိုင်နက် အလုပ်လုပ်သည်။
ဤသည်မှာ **parallelism** ဖြစ်သည်။ program တွင် စားပွဲထိုး သည် thread ဖြစ်သည်။
ကိုယ်ပိုင် မီးဖို၊ ကိုယ်ပိုင် ပန်းကန်ခွက် ရှိသည့် ဆိုင်ခန်း နှစ်ခု သည်
process နှစ်ခု ဖြစ်သည်။ တစ်ခုက ပျက်စီးလျှင် အခြားတစ်ခု ဆက်လုပ် နိုင်သည်။
သို့သော် ပစ္စည်း မျှဝေရန် ခက်သည်။

### 2.2 အလုပ်သမား နှစ်ဦး — thread နှစ်ခု run ခြင်း

အောက်ပါ code သည် thread နှစ်ခု ဖန်တီးပြီး တစ်ခုစီက ကိုယ်ပိုင် အမှတ်စဉ်
သုံးခုကို မှတ်တမ်းတင်သည်။

```python
import threading

records = []


def worker(tag):
    for step in range(3):
        records.append((tag, step))


threads = [threading.Thread(target=worker, args=(tag,), name=f"worker-{tag}")
           for tag in ("A", "B")]
for thread in threads:
    thread.start()
for thread in threads:
    thread.join()

print("records:", len(records))
for tag in ("A", "B"):
    print(tag, "steps:", [step for owner, step in records if owner == tag])
print("still running:", sum(t.is_alive() for t in threads))
print("threads alive now:", threading.active_count())
# → records: 6
# → A steps: [0, 1, 2]
# → B steps: [0, 1, 2]
# → still running: 0
# → threads alive now: 1
```

`threading.Thread(target=..., args=...)` သည် thread object တစ်ခု ဖန်တီးသည်။
ထို အချိန်တွင် အလုပ် မစသေးပါ။ `start()` ခေါ်မှသာ operating system က
thread အသစ် တစ်ခု ဖန်တီးပြီး `worker` ကို run စေသည်။ `join()` သည် ထို
thread ပြီးဆုံးသည်အထိ ခေါ်သူ (main thread) ကို ရပ်စောင့်စေသည်။

ရလဒ်တွင် အရေးကြီးသည့် အချက် သုံးခု ရှိသည်။ ပထမ — `records` တွင် မှတ်တမ်း
ခြောက်ခု ရှိသည်။ thread တစ်ခုစီက သုံးခု စီ ထည့်သည်။ ဒုတိယ — thread တစ်ခုစီ၏
ကိုယ်ပိုင် အမှတ်စဉ်များ (`0, 1, 2`) သည် အစီအစဉ် မပျက်ပါ။ code ထဲတွင်
ရေးထားသည့် အစီအစဉ်အတိုင်း run သည်။ တတိယ — `records` ထဲတွင် `A` နှင့် `B` ၏
မှတ်တမ်းများ ရောနှောနေသည့် အစီအစဉ်ကို မည်သူမျှ မမှန်းဆနိုင်ပါ။
ဤစာတမ်းတွင် `A` ၏ သုံးခုလုံး အရင် ရောက်နိုင်သည်။ `A, B, A, B, A, B` ဟု
လှည့်ကျ ရောက်နိုင်သည်။ `B, B, B, A, A, A` ဟု ဖြစ်နိုင်သည်။ သုံးမျိုးလုံး
မှန်ကန်သည်။ မည်သည့် အစီအစဉ် ရမည်ကို ကြိုတင် မသိနိုင်ခြင်းကို
**nondeterminism** ဟု ခေါ်သည်။

`threading.active_count()` သည် လက်ရှိ run နေသည့် thread အရေအတွက် ကို
ပြန်ပေးသည်။ `join()` ပြီးနောက် တန်ဖိုးမှာ `1` ဖြစ်သည် — ကျန်သည်မှာ main
thread တစ်ခုတည်း ဖြစ်သည်။ ဤ ကိန်းသည် thread များ ရပ်သွားခြင်းကို
စစ်ဆေးရန် အလွယ်ဆုံး နည်းလမ်း ဖြစ်သည်။
### 2.3 thread ၏ သက်တမ်း

thread တစ်ခုသည် အခြေအနေ အနည်းငယ်ကို ဖြတ်သန်းသည်။ ထို အခြေအနေများကို
မြင်ရန် `is_alive()` ကို သုံးသည်။

```python
import threading

gate = threading.Event()


def waiter():
    gate.wait()


thread = threading.Thread(target=waiter, name="waiter")
print("before start:", thread.is_alive())
thread.start()
print("after start :", thread.is_alive())
gate.set()
thread.join()
print("after join  :", thread.is_alive())
print("name:", thread.name, "ident set:", thread.ident is not None)
print("daemon:", thread.daemon)
# → before start: False
# → after start : True
# → after join  : False
# → name: waiter ident set: True
# → daemon: False
```

ဤ code တွင် `waiter` သည် `gate` ပေါ်တွင် ရပ်စောင့်နေသည်။ `Event` ကို
အသုံးပြုသည့် ရည်ရွယ်ချက်မှာ thread အခြေအနေကို စမ်းသပ်နေစဉ် အလုပ်မပြီးစေရန်
ဖြစ်သည်။ `sleep()` ကို သုံးလျှင် စက် နှေးသည့် အခါ အလုပ်ပြီးသွားနိုင်သဖြင့်
ရလဒ် မတည်ငြိမ်နိုင်သည်။ `Event` ဖြင့်မူ အချိန်နှင့် မဆိုင်ဘဲ အစီအစဉ်
တိတိကျကျ ဖြစ်သည်။

အခြေအနေ တစ်ခုစီတွင် ဖြစ်ပျက်သည့် အရာများမှာ အောက်ပါအတိုင်း ဖြစ်သည်။

| အခြေအနေ | `is_alive()` | `ident` | အဓိပ္ပာယ် |
|---|---|---|---|
| ဖန်တီးပြီး မစသေး | `False` | `None` | object ရှိသည်၊ OS thread မရှိသေး |
| `start()` ပြီး | `True` | ကိန်းတစ်ခု | OS thread ရှိသည်၊ run နေသည် သို့မဟုတ် စောင့်နေသည် |
| `join()` ပြီး | `False` | မပြောင်း | thread ပြီးဆုံးသည်၊ တန်ဖိုး ပြန်မရနိုင်တော့ |

`ident` သည် OS ပေးသည့် thread အမှတ်အသား ဖြစ်သည်။ run တိုင်း ပြောင်းသည်။
ထို့ကြောင့် မှတ်တမ်းတွင် `ident` ကို print မလုပ်သင့်ပါ — ရလဒ် မတည်ငြိမ်သည်။
`name` ကမူ ကိုယ်တိုင် သတ်မှတ်နိုင်သဖြင့် မှတ်တမ်းအတွက် ပိုသင့်တော်သည်။
log တွင် thread အမည် ပါလျှင် မည်သည့် thread က မည်သည့် လုပ်ငန်းကို လုပ်ခဲ့သည်
ကို ပြန်လည် ခြေရာခံနိုင်သည်။

`daemon` တန်ဖိုးသည် အရေးကြီးသည်။ `daemon=True` ဖြစ်လျှင် ထို thread သည်
main thread ပြီးဆုံးသည်နှင့် အလုပ်လယ်တွင် ရပ်သွားမည်။ `join()` မခေါ်လျှင်
ထို thread ၏ ရလဒ် မပြည့်စုံနိုင်ပါ။ daemon thread ကို နောက်ခံ တိုင်းတာမှု၊
heartbeat ကဲ့သို့ အလုပ်များအတွက် သုံးသည်။ ရလဒ် လိုအပ်သည့် အလုပ်အတွက်
မသုံးသင့်ပါ။

### 2.4 ပထမ တစ်ပတ်တွင် ဖြစ်တတ်သည့် အမှား သုံးခု

**အမှား ၁ — `args` တွင် comma မေ့ခြင်း။** `args` သည် tuple ဖြစ်ရမည်။
တစ်ခုတည်းသော argument ဖြစ်လျှင်ပင် `args=(i,)` ဟု comma ထည့်ရမည်။
မထည့်လျှင် `(i)` သည် int ဖြစ်ပြီး thread ထဲတွင် အမှား ဖြစ်သည်။
အမှား သည် main thread တွင် မပေါ်သဖြင့် ရှာရ ခက်သည်။

```python
import threading

caught = []
threading.excepthook = lambda args: caught.append(f"{type(args.exc_value).__name__}: {args.exc_value}")


def work(n):
    return n


wrong = threading.Thread(target=work, args=(5))       # no trailing comma: args is the int 5
wrong.start()
wrong.join()

right = threading.Thread(target=work, args=(5,))
right.start()
right.join()

print("what the main thread saw:", caught)
print("correct thread finished:", right.is_alive() is False)

lock = threading.Lock()
rlock = threading.RLock()
print("plain lock first acquire:", lock.acquire())
print("reentrant lock twice    :", rlock.acquire(), rlock.acquire())
rlock.release()
rlock.release()
lock.release()
print("plain lock free again:", lock.locked() is False)
# → what the main thread saw: ['TypeError: __main__.work() argument after * must be an iterable, not int']
# → correct thread finished: True
# → plain lock first acquire: True
# → reentrant lock twice    : True True
# → plain lock free again: True
```

ပထမ thread သည် `start()` လုပ်သည့် အခါ အမှား မတက်ပါ။ `run()` ထဲ ရောက်မှ
`self._target(*self._args)` က int ကို ဖြန့်ခွဲရန် ကြိုးစားပြီး `TypeError`
တက်သည်။ ထို အမှား သည် main thread သို့ မရောက်ဘဲ thread ထဲတွင် ပြီးဆုံးသည်။
`threading.excepthook` ကို သတ်မှတ်ထားလျှင် ထို အမှားကို ဖမ်းယူနိုင်သည်။
`excepthook` မသတ်မှတ်လျှင် Python သည် traceback ကို stderr တွင် print လုပ်သည်။
ထို အချက်သည် နောက်ပိုင်း အခန်း 4.7 တွင် ပြန်ပေါ်လာမည်။

ဤ code တွင် ဒုတိယ အပိုင်းက `Lock` နှင့် `RLock` ၏ ကွာခြားချက်ကို ပြသည်။
`Lock` ကို နှစ်ကြိမ် ရယူလျှင် deadlock ဖြစ်သည် — ထို့ကြောင့် ဤ ဥပမာတွင်
တစ်ကြိမ်သာ ရယူသည်။ `RLock` ကို မူ တစ်ကြိမ်တည်း thread က ထပ်ခါ ရယူနိုင်သည်။
လိုအပ်သည့် အရေအတွက် `release()` ခေါ်မှ အပြည့် လွှတ်သည်။
`lock.locked()` သည် လက်ရှိ သိမ်းထားခြင်း ရှိ/မရှိ ကို ပြန်ပေးသည်။

**အမှား ၂ — `join()` မေ့ခြင်း။** `join()` မခေါ်ဘဲ ရလဒ်ကို ဖတ်လျှင် thread
မပြီးသေးသဖြင့် ရလဒ် မပြည့်စုံနိုင်သည်။ ဤ အမှားသည် တစ်ခါတစ်ရံ မှန်ပြီး
တစ်ခါတစ်ရံ မှားသဖြင့် စမ်းသပ်မှု တွင် မိမိ စက်တွင် မပေါ်နိုင်ပါ။
thread များ အားလုံးကို `join()` လုပ်ပြီးမှ ရလဒ်ကို ဖတ်ရမည်။

**အမှား ၃ — အစီအစဉ်ကို မှန်းဆခြင်း။** `print` လုပ်သည့် အစီအစဉ်ကို
ကြည့်ပြီး "ဤ အတိုင်း အမြဲ ဖြစ်သည်" ဟု မှတ်ယူခြင်း ဖြစ်သည်။ အစီအစဉ်သည်
run တိုင်း ပြောင်းနိုင်သည်။ ရလဒ်ကို အစီအစဉ်အပေါ် မမှီခိုစေရန် `sorted()`
သို့မဟုတ် key ဖြင့် စုစည်းရမည်။ ဤစာတမ်းတွင် print လုပ်သည့် ရလဒ် တိုင်းကို
အစီအစဉ် မမှီခိုသည့် ပုံစံဖြင့် ရေးထားသည်။

## 3. အဆင့် ၂ — Core: နေ့စဉ် အသုံးပြုသည့် ကိရိယာများ

### 3.1 `threading.Thread` ၏ အစိတ်အပိုင်းများ

`Thread` တွင် အသုံးများသည့် parameter များမှာ အောက်ပါအတိုင်း ဖြစ်သည်။

- `target` — run လိုသည့် function။
- `args` — target သို့ ပို့မည့် positional argument tuple။
- `kwargs` — keyword argument dict။
- `name` — log တွင် မြင်ရမည့် အမည်။ မပေးလျှင် `Thread-N` ဖြစ်သည်။
- `daemon` — main thread နှင့် အတူ ရပ်မည် ရှိ/မရှိ။

`start()` ကို thread တစ်ခုလျှင် တစ်ကြိမ်သာ ခေါ်နိုင်သည်။ နှစ်ကြိမ် ခေါ်လျှင်
`RuntimeError: threads can only be started once` တက်သည်။ thread တစ်ခု ပြီးသွားလျှင်
ထို object ကို ပြန်မစနိုင်ပါ။ အလုပ် ထပ်လုပ်ရန် object အသစ် ဖန်တီးရမည်။
ဤ ကန့်သတ်ချက်သည် thread pool များ ဘာကြောင့် လိုအပ်သည်ကို ရှင်းပြသည် —
object အသစ် ဖန်တီးခြင်း ကုန်ကျစရိတ်ကို ရှောင်ရန် thread များကို ပြန်သုံးသည်။

`kwargs` ဖြင့် keyword argument ပို့နိုင်သည်။ target ၏ default တန်ဖိုးများသည်
သာမန် function ခေါ်ခြင်း အတိုင်း အလုပ်လုပ်သည်။

### 3.2 `join()` ၏ တိကျသည့် အဓိပ္ပာယ်

`join()` သည် ခေါ်သူ thread ကို ရပ်စောင့်စေသည်။ ခေါ်ခံရသည့် thread ကို
မရပ်စေပါ။ ဤ ကွာချက်သည် အရေးကြီးသည်။ thread များ အားလုံးကို တစ်ခုချင်း
`join()` လုပ်သည့် အစီအစဉ်သည် ရလဒ်အပေါ် သက်ရောက်မှု မရှိပါ။
ပထမ thread ကို `join()` လုပ်နေစဉ် ကျန် thread များ ဆက်လက် run နေသည်။

`join(timeout=...)` ဖြင့် အများဆုံး စောင့်မည့် အချိန်ကို သတ်မှတ်နိုင်သည်။
အချိန် ကုန်လျှင် `join()` က ပြန်လာသည်။ thread မပြီးသေးလျှင် `is_alive()`
သည် `True` ဖြစ်နေမည်။ `join()` သည် ဘာ တန်ဖိုးမှ မပြန်ပေးပါ (`None`)။
ထို့ကြောင့် `result = thread.join()` ဟု ရေးလျှင် `result` သည် `None` ဖြစ်သည်။
ရလဒ် လိုအပ်လျှင် thread ထဲမှ list သို့မဟုတ် dict ထဲ ထည့်ပြီး `join()` ပြီးမှ
ဖတ်ရမည်။

`join()` မခေါ်ဘဲ program ပြီးဆုံးလျှင် ဘာဖြစ်သနည်း။ non-daemon thread များ
ရှိနေသေးလျှင် Python သည် ထို thread များ ပြီးဆုံးသည်အထိ စောင့်သည်။
daemon thread များ ဖြစ်လျှင် မစောင့်ဘဲ ရပ်သည်။ ထို့ကြောင့် `join()` မေ့ခြင်း၏
အန္တရာယ်သည် non-daemon thread တွင် အလုပ်မပြီးခြင်း မဟုတ်ဘဲ ရလဒ်ကို
အချိန်မတိုင်မီ ဖတ်ခြင်း ဖြစ်သည်။
### 3.3 shared state — thread များ မျှဝေသည့် memory

thread များသည် process တစ်ခုတည်း၏ memory ကို မျှဝေသည်။ ထို့ကြောင့်
global variable တစ်ခုကို thread များ တစ်ပြိုင်နက် ပြင်လျှင် ရလဒ် မှားနိုင်သည်။
ဤအခြေအနေကို **race condition** ဟု ခေါ်သည်။

ပထမဦးစွာ ဘာ လုံခြုံသည် ကို သိရမည်။ `list.append()`၊ `dict` ထဲ
key အသစ် ထည့်ခြင်း၊ `queue` ထဲ ထည့်ခြင်း — ဤ လုပ်ဆောင်ချက်များသည်
bytecode တစ်ခုတည်း (သို့မဟုတ် အနည်းငယ်) ဖြင့် ပြီးသည်။ GIL ကြောင့်
bytecode တစ်ခုစီသည် တစ်ကြိမ်လျှင် thread တစ်ခုသာ run သဖြင့် ထို
လုပ်ဆောင်ချက်များ ကြားတွင် အခြား thread ဝင်မလာနိုင်ပါ။ ထို့ကြောင့်
`results.append(tag)` သည် လုံခြုံသည်။

သို့သော် `count += 1` သည် bytecode တစ်ခုတည်း မဟုတ်ပါ။ လုပ်ဆောင်ချက်
သုံးခု ရှိသည် — တန်ဖိုးကို ဖတ်ခြင်း၊ တစ်ခု တိုးခြင်း၊ ပြန်ရေးခြင်း။
ထို အဆင့်များ ကြားတွင် GIL က thread ကို လက်လွှဲနိုင်သည်။ thread
နှစ်ခုက တစ်ပြိုင်နက် ဖတ်လျှင် တစ်ခုက တိုးလိုက်သည့် တန်ဖိုးကို အခြားတစ်ခုက
မမြင်ရဘဲ ပျောက်ဆုံးနိုင်သည်။

```text
+------- counter race, no lock -------+
| A: [read 5]-------------[write 6]   |
| B:     [read 5]---------[write 6]   |
| both wrote 6 -> one increment lost  |
+-------------------------------------+
```

**Figure 2 — `count += 1` ကို thread နှစ်ခု တစ်ပြိုင်နက် လုပ်သည့် အခါ ဖြစ်ပေါ်သည့်
ဆုံးရှုံးမှု**

ပုံရှင်းလင်းချက်။ မြှား အစီအစဉ်သည် အချိန် ဖြစ်သည်။ ဘယ်ဘက်မှ ညာသို့
ဖတ်ရသည်။ `A` သည် ပထမ တန်ဖိုး `5` ကို ဖတ်သည်။ ထို့နောက် `A` သည်
တွက်ချက်မှု မပြီးမီ GIL က `B` ကို လက်လွှဲသည်။ `B` ကလည်း `5` ကို
ဖတ်သည်။ ထို အချိန်တွင် `A` သည် `6` ကို ရေးပြီးသား ဖြစ်နိုင်သည်။
သို့သော် `B` ၏ လက် ထဲတွင် ရှိသည့် တန်ဖိုးမှာ ဖတ်ခဲ့သည့် `5` ဖြစ်သဖြင့်
`B` ကလည်း `6` ကို ရေးသည်။ ရလဒ်မှာ `7` ဖြစ်သင့်သည့် နေရာတွင် `6`
ဖြစ်သည်။ တိုးမှု တစ်ခု ပျောက်သည်။ ပုံတွင် အနီ မရှိသဖြင့် မည်သည့်
အဆင့်တွင် ပျောက်သည်ကို စာသားဖြင့် ဖော်ပြထားသည် — ဖတ်ခြင်း နှင့်
ရေးခြင်း ကြားတွင် ဖြစ်သည်။ ဤ ပုံသည် အခန်း 4.1 ၏ GIL ပုံ နှင့်
အတူ ဤ module ၏ အဓိက သတိပေးချက် နှစ်ခု ဖြစ်သည်။

### 3.4 race ကို ပြန်လည် ဖန်တီးခြင်း

race condition သည် အချိန်ပေါ် မူတည်သဖြင့် ပုံမှန် run လျှင် မပေါ်နိုင်ပါ။
ထို့ကြောင့် အမှား ရှိကြောင်း သက်သေပြရန် ခက်သည်။ နည်းလမ်းတစ်ခုမှာ
thread နှစ်ခုကို "ဖတ်ပြီးသည့်နောက် ရပ်စောင့်" စေပြီး ရေးခြင်းကို တစ်ပြိုင်နက်
စေခြင်း ဖြစ်သည်။ `threading.Barrier` က ထို အလုပ်ကို လုပ်ပေးသည်။

```python
import threading

counter = {"value": 0}
both_read = threading.Barrier(2)


def bump_without_lock():
    current = counter["value"]          # 1. read
    both_read.wait()                    # 2. hold until the other thread also read
    counter["value"] = current + 1      # 3. write back


threads = [threading.Thread(target=bump_without_lock) for _ in range(2)]
for thread in threads:
    thread.start()
for thread in threads:
    thread.join()

print("expected:", 2)
print("actual  :", counter["value"])
# → expected: 2
# → actual  : 1
```

`Barrier(2)` သည် thread နှစ်ခု မရောက်မချင်း ရောက်ပြီးသော thread ကို
ရပ်စောင့်စေသည်။ ထို့ကြောင့် thread နှစ်ခုလုံး `current` ကို ဖတ်ပြီးမှ
ရေးသည့် အဆင့်သို့ ရောက်သည်။ ရလဒ်မှာ run တိုင်း `1` ဖြစ်သည်။
`2` ဖြစ်သင့်သည့် နေရာတွင် `1` ရသည်ကို တိတိကျကျ မြင်ရသည်။

ထို့ကြောင့် "စမ်းသပ်မှု တစ်ကြိမ် အောင်သည်" ဆိုသည်မှာ "အမှား မရှိ"
ဆိုသည့် အဓိပ္ပာယ် မဟုတ်ပါ။ လက်တွေ့ code တွင် ဆုံးရှုံးမှု အရေအတွက်
သည် run တိုင်း မတူပါ။ စမ်းသပ်မှု သည် ပြဿနာကို မတွေ့လျှင် ပြဿနာ
မရှိဟု မှတ်ယူ၍ မရပါ။ ထို့ကြောင့် ကာကွယ်မှုကို စမ်းသပ်မှု အတွက်
မဟုတ်ဘဲ အလေ့အကျင့်အဖြစ် အမြဲ ထည့်ရမည်။

### 3.5 `threading.Lock` ဖြင့် ကာကွယ်ခြင်း

ဖြေရှင်းနည်းမှာ `threading.Lock` ဖြစ်သည်။ `with lock:` block အတွင်း
ကုဒ်ကို တစ်ကြိမ်လျှင် thread တစ်ခုသာ ဝင်နိုင်သည်။ အခြား thread သည်
`with` သို့ ရောက်လျှင် ပထမ thread ထွက်သည်အထိ ရပ်စောင့်သည်။

```python
import threading

counter = {"value": 0}
lock = threading.Lock()


def bump():
    for _ in range(50_000):
        with lock:
            counter["value"] += 1


threads = [threading.Thread(target=bump) for _ in range(4)]
for thread in threads:
    thread.start()
for thread in threads:
    thread.join()

print("value:", counter["value"])
print("expected:", 4 * 50_000)
# → value: 200000
# → expected: 200000
```

thread လေးခု၊ တစ်ခုလျှင် ၅၀,၀၀၀ ကြိမ် ဖြစ်သဖြင့် မှန်ကန်သည့် ရလဒ်မှာ
`200000` ဖြစ်သည်။ Lock မပါလျှင် ဤတန်ဖိုးထက် နည်းနိုင်သည်။ ဤ
ဥပမာကို run တိုင်း တူညီသည့် ရလဒ် ရသည် — run တစ်ရာ လုပ်လျှင်
ရာခိုင်နှုန်း တစ်ရာလုံး `200000` ဖြစ်သည်။ ဤ အချက်သည် Lock ၏
အဓိက တန်ဖိုး ဖြစ်သည်။ ရလဒ်ကို ခန့်မှန်းနိုင်ခြင်း ဖြစ်သည်။

`Lock` တွင် သတိပြုရန် အချက် လေးခု ရှိသည်။

1. `with lock:` ကို သုံးလျှင် exception ဖြစ်သည့်တိုင် lock ပြန်လွှတ်ခံရသည်။
   `acquire()`/`release()` ကို ကိုယ်တိုင် ရေးလျှင် `try/finally` လိုအပ်သည်။
   မရေးလျှင် exception ဖြစ်သည့် အခါ lock သည် သိမ်းထားသည့် အတိုင်း
   ကျန်ခဲ့ပြီး ကျန် thread များ အမြဲ စောင့်နေမည်။
2. Lock တစ်ခုတည်းကို ထပ်မံ ရယူလျှင် (reentrant မဟုတ်သည့် `Lock`)
   deadlock ဖြစ်သည်။ ထိုအခြေအနေအတွက် `threading.RLock` ရှိသည်။
3. Lock သည် ကာကွယ်မှုကို ပေးသည်။ အလုပ်ကို မြန်စေသည် မဟုတ်ပါ။
   Lock ထဲတွင် ရှည်သည့် အလုပ်ကို လုပ်လျှင် thread များ အလှည့်ကျ
   စောင့်ရသဖြင့် concurrency ၏ အကျိုးအမြတ် ပျောက်သည်။ အခန်း 5.4 တွင်
   ဤ ကုန်ကျစရိတ်ကို တိုင်းတာမည်။
4. Lock သည် data ကို မကာကွယ်ပါ။ ကုဒ် အပိုင်းအခြားကို ကာကွယ်သည်။
   variable တစ်ခုကို နေရာ နှစ်ခုတွင် ပြင်လျှင် နေရာ နှစ်ခုလုံးကို
   lock တစ်ခုတည်းဖြင့် ကာကွယ်ရမည်။

lock အမည် ပေးခြင်းသည် ရှာဖွေရာတွင် အထောက်အကူ ဖြစ်သည်။
`threading.Lock()` တွင် အမည် မပေးနိုင်ပါ။ ထို့ကြောင့် ကုဒ်တွင်
`counter_lock`၊ `write_lock` ကဲ့သို့ variable အမည် ဖြင့် ခွဲခြားရသည်။
Lock တစ်ခုတည်းကို နေရာ အားလုံးတွင် သုံးလျှင် ရှာဖွေ ရ လွယ်သည်။
သို့သော် ဆက်စပ်မှု မရှိသည့် အလုပ်များ ပိုမို စောင့်ရသဖြင့်
အမြန်နှုန်း ကျသည်။ ဤ အပေးအယူကို အခန်း 4.6 တွင် ဆက်ရှင်းမည်။
### 3.6 `ThreadPoolExecutor` — thread အစုကို စီမံခြင်း

thread အရေအတွက် များလာလျှင် `Thread` object တစ်ခုချင်း ဖန်တီးခြင်း၊
list ထဲ သိမ်းခြင်း၊ `join()` လုပ်ခြင်း သည် ရှုပ်ထွေးလာသည်။
`concurrent.futures.ThreadPoolExecutor` သည် thread အစုကို ဖန်တီးပြီး
အလုပ်များကို တန်းစီ ခွဲပေးသည်။

```python
from concurrent.futures import ThreadPoolExecutor
import time


def square(n):
    return n * n


def slow(n):
    time.sleep(0.01)
    return n * 10


with ThreadPoolExecutor(max_workers=4) as pool:
    print(list(pool.map(square, range(5))))
    futures = [pool.submit(slow, n) for n in range(5)]
    print(sorted(f.result() for f in futures))
    print("order kept by map:", list(pool.map(slow, [3, 1, 2])) == [30, 10, 20])
# → [0, 1, 4, 9, 16]
# → [0, 10, 20, 30, 40]
# → order kept by map: True
```

`map()` သည် ရလဒ်များကို **ထည့်သည့် အစီအစဉ်အတိုင်း** ပြန်ပေးသည်။
မည်သည့် thread က အရင် ပြီးသည်က အရေးမကြီးပါ။ ဤ အချက်သည်
`map()` ၏ အဓိက တန်ဖိုး ဖြစ်သည်။ result များကို ကိုယ်တိုင် စီစဉ်ရန်
မလိုပါ။ `with` block မှ ထွက်သည့်အခါ thread အားလုံး ပြီးဆုံးသည်အထိ
စောင့်ပေးသည်။ `shutdown(wait=True)` ကို အလိုအလျောက် ခေါ်သည်။
ထို့ကြောင့် `with` ကို သုံးခြင်းသည် `join()` မေ့ခြင်း အန္တရာယ်ကို
ဖယ်ရှားပေးသည်။

`map()` သည် generator တစ်ခု ပြန်ပေးသဖြင့် ရလဒ်ကို တစ်ခုချင်း ယူသည်။
အစီအစဉ်ကို မူ ထည့်သည့် အတိုင်း ထိန်းထားသည်။ ပထမ အလုပ် နှေးလျှင်
ဒုတိယ ရလဒ် ပြီးသော်လည်း စောင့်ရသည်။ `as_completed()` က
ပြီးသည့် အစီအစဉ်အတိုင်း ပေးသည်။ သို့သော် ထို အစီအစဉ်သည်
run တိုင်း မတူပါ။

`max_workers` ကို မပေးလျှင် Python 3.12 တွင် `min(32, core + 4)` ဖြစ်သည်။
I/O-bound အလုပ်အတွက် ထို တန်ဖိုးသည် များသောအားဖြင့် လုံလောက်သည်။
အလွန် များလျှင် memory နှင့် context switching ကုန်ကျစရိတ် တိုးသည်။
အလွန် နည်းလျှင် စောင့်ဆိုင်းမှု ကို အပြည့် အသုံးမချနိုင်ပါ။

### 3.7 `Future` နှင့် exception ၏ လမ်းကြောင်း

`submit()` သည် `Future` object ကို ပြန်ပေးသည်။ `Future` သည်
"နောက်မှ ရမည့် ရလဒ်" ကို ကိုယ်စားပြုသည်။

- `future.result()` — ရလဒ်ကို စောင့်ယူသည်။ အလုပ် မပြီးသေးလျှင် ရပ်စောင့်သည်။
- `future.done()` — ပြီး/မပြီး စစ်သည်။ ရပ်စောင့်ခြင်း မရှိပါ။
- `future.exception()` — အလုပ်ထဲတွင် တက်ခဲ့သည့် exception ကို ပြန်ပေးသည်။
- `future.cancel()` — မ run ရသေးလျှင် ပယ်ဖျက်သည်။ run နေပြီးလျှင် `False` ပြန်သည်။

အလုပ်ထဲတွင် exception ဖြစ်ခဲ့လျှင် ထို exception သည် `Future` ထဲ
သိမ်းထားခံရပြီး `result()` ခေါ်သည့် နေရာတွင် ပြန်ပေါ်လာသည်။
ဤ အပြုအမူသည် အရေးကြီးသည်။ exception သည် အလုပ် လုပ်နေသည့်
thread ထဲတွင် မပျောက်ပါ။ ခေါ်သူထံ ပြန်ရောက်သည်။

```python
from concurrent.futures import ThreadPoolExecutor


def divide(pair):
    a, b = pair
    return a / b


with ThreadPoolExecutor(2) as pool:
    print("ok:", pool.submit(divide, (1, 2)).result())
    try:
        pool.submit(divide, (1, 0)).result()
    except ZeroDivisionError as error:
        print("raised at result():", type(error).__name__, error)
# → ok: 0.5
# → raised at result(): ZeroDivisionError division by zero
```

`result()` ကို မခေါ်လျှင် ထို exception ကို မည်သူမျှ မသိပါ။ program
ဆက်လက် run ပြီး အမှား ပျောက်သွားသည်။ ထို့ကြောင့် `submit()` ကို
သုံးလျှင် `result()` ကို ခေါ်ရမည်။ `map()` ကို သုံးလျှင် `list()`
ဖြင့် စုစည်းသည့် အခါ exception ပေါ်လာသည်။

### 3.8 `multiprocessing.Process` — memory သီးခြား အလုပ်သမား

process တစ်ခုစီတွင် interpreter နှင့် memory သီးခြား ရှိသည်။ ထို့ကြောင့်
GIL သည် မသက်ရောက်ပါ။ `Process` ၏ API သည် `Thread` နှင့် ဆင်တူသည်။

```python
import multiprocessing
import os


def child():
    print("child runs in its own process:", os.getpid() != os.getppid())


def square(n):
    return n * n


if __name__ == "__main__":
    with multiprocessing.Pool() as pool:
        print(pool.map(square, [1, 2, 3, 4]))
        print("pool size:", pool._processes)

    process = multiprocessing.Process(target=child)
    process.start()
    process.join()
    print("exit code:", process.exitcode)
# → [1, 4, 9, 16]
# → pool size: 32
# → child runs in its own process: True
# → exit code: 0
```

`pool._processes` သည် ဤ စက်၏ core အရေအတွက် ဖြစ်သည်။ စာဖတ်သူ၏ စက်တွင်
ကွာမည်။ `Pool()` ကို အရေအတွက် မပေးလျှင် `os.cpu_count()` ကို သုံးသည်။
process များ သည် memory မမျှဝေသဖြင့် module-level variable တစ်ခုကို
process တစ်ခုက ပြင်လျှင် အခြား process မမြင်ပါ။ ထို အချက်သည်
race condition ကို ဖယ်ရှားပေးသည်။ သို့သော် ရလဒ် မျှဝေရန် နည်းလမ်း
အသစ် လိုအပ်သည်။

`exitcode` သည် `0` ဖြစ်လျှင် ပုံမှန် ပြီးဆုံးသည်။ `None` ဖြစ်လျှင်
အလုပ်မပြီးသေးပါ။ သုည မဟုတ်သည့် တန်ဖိုး ဖြစ်လျှင် process သည်
အမှား ဖြင့် ရပ်သွားသည်။ ဥပမာ `1` သည် exception ကြောင့် ဖြစ်ပြီး
`-15` သည် signal ဖြင့် ရပ်ခံရခြင်း ဖြစ်သည်။ process pool တွင်
အလုပ် တစ်ခု ပျက်လျှင် ထို အမှား သည် caller ထံ ပြန်ရောက်သည်။

`if __name__ == "__main__":` guard သည် မရှိမဖြစ် လိုအပ်သည်။ spawn
နည်းလမ်းကို သုံးသည့် platform (Windows၊ macOS) တွင် child process သည်
module ကို ပြန်လည် import လုပ်သည်။ guard မရှိလျှင် process အသစ်များ
အဆုံးမဲ့ ဖန်တီးခံရမည်။ Linux တွင် default မှာ fork ဖြစ်သဖြင့်
guard မပါဘဲ အလုပ်ဖြစ်နိုင်သည်။ သို့သော် ကုဒ်ကို စက်တိုင်းတွင်
run နိုင်ရန် guard ကို အမြဲ ထည့်ရမည်။

### 3.9 `multiprocessing.Pool` နှင့် `map`

`Pool` သည် process အစုကို ဖန်တီးပြီး အလုပ်များကို ခွဲပေးသည်။
`ThreadPoolExecutor` နှင့် ဆင်တူသည်။ `map()` သည် ရလဒ်ကို အစီအစဉ်အတိုင်း
ပြန်ပေးသည်။

```mermaid
flowchart LR
    M["main process"] -->|"pool.map(square, data)"| Q["အလုပ်တန်းစီ (task queue)"]
    Q --> W1["worker 1"]
    Q --> W2["worker 2"]
    Q --> W3["worker 3"]
    W1 -->|"ရလဒ်"| R["ရလဒ် တန်းစီ"]
    W2 -->|"ရလဒ်"| R
    W3 -->|"ရလဒ်"| R
    R -->|"အစီအစဉ်အတိုင်း ပြန်ပေး"| M
```

**Figure 3 — `multiprocessing.Pool` ၏ အလုပ်ခွဲဝေမှု**

ပုံရှင်းလင်းချက်။ ပုံသည် `pool.map()` ခေါ်သည့်အခါ ဖြစ်ပေါ်သည့်
လုပ်ငန်းစဉ်ကို ပြသည်။ main process သည် အလုပ်များကို အလုပ်တန်းစီသို့
ပို့သည်။ worker process တစ်ခုစီသည် တန်းစီမှ အလုပ်တစ်ခုကို ယူပြီး
လုပ်ဆောင်သည်။ ပြီးဆုံးသည့်အခါ ရလဒ်ကို ရလဒ်တန်းစီသို့ ပို့သည်။
နောက်ဆုံးတွင် main process သည် ရလဒ်များကို မူလ အစီအစဉ်အတိုင်း
ပြန်လည် စုစည်းရရှိသည်။ worker တစ်ခုက အရင် ပြီးသည်ဖြစ်စေ၊ နောက်ကျ
ပြီးသည်ဖြစ်စေ ရလဒ်၏ အစီအစဉ် မပြောင်းလဲပါ။ ဤပုံမှ process များ
အချင်းချင်း memory မမျှဝေသဖြင့် ရလဒ်ကို တန်းစီမှတစ်ဆင့် ပြန်ပို့ရသည်
ဆိုသည့် အချက်ကိုလည်း ပြသည်။ မြှား နှစ်ခု (အလုပ် နှင့် ရလဒ်)
သည် လမ်းကြောင်း နှစ်ခု ဖြစ်ပြီး တစ်ခုစီတွင် serialization ကုန်ကျစရိတ်
ပါဝင်သည်။ အခန်း 4.4 တွင် ထို ကုန်ကျစရိတ်ကို တိုင်းတာမည်။

`Pool` နှင့် `ProcessPoolExecutor` သည် အလားတူ အလုပ်ကို လုပ်သည်။
`Pool` သည် ရှေးကျသည့် API ဖြစ်ပြီး `map`၊ `imap`၊ `apply_async` ကို
ပေးသည်။ `ProcessPoolExecutor` သည် `concurrent.futures` ၏ တစ်စိတ်တစ်ပိုင်း
ဖြစ်သဖြင့် `Future` နှင့် `ThreadPoolExecutor` နှင့် API တူသည်။
ရွေးချယ်ရာတွင် ကုဒ် တစ်ခုတည်းတွင် thread နှင့် process ကို
လွယ်လွယ် လဲလှယ်နိုင်ခြင်းကို ဦးစားပေးလျှင် `ProcessPoolExecutor`
ပိုသင့်တော်သည်။

process များ memory မမျှဝေသဖြင့် ရလဒ် ပို့ရန် တန်းစီ တစ်ခု လိုအပ်သည်။
`multiprocessing.Queue` က ထို အလုပ်ကို လုပ်ပေးသည်။ `put()` ဖြင့်
ထည့်ပြီး `get()` ဖြင့် ယူသည်။ `get()` သည် တန်ဖိုး တစ်ခု ရောက်သည်အထိ
ရပ်စောင့်သဖြင့် process များ ပြီးဆုံးမှ ခေါ်ခြင်းသည် ဘေးကင်းသည်။
`q.empty()` ကို မူ မမှီခိုသင့်ပါ — process တစ်ခု ထည့်နေဆဲ ဖြစ်နိုင်သည်။
တန်ဖိုး တိုင်းသည် pickle ဖြင့် ဖြတ်သွားသဖြင့် အလုပ် အလွန် သေးငယ်လျှင်
ထို ကုန်ကျစရိတ်က အကျိုးအမြတ်ကို စားသွားသည်။
## 4. အဆင့် ၃ — Advanced: ကုန်ကျစရိတ် နှင့် ထောင်ချောက်များ

### 4.1 GIL ဆိုသည်မှာ ဘာကို တားဆီးသနည်း

**GIL** (Global Interpreter Lock) ဆိုသည်မှာ CPython တွင် Python bytecode ကို
တစ်ကြိမ်လျှင် thread တစ်ခုသာ run ခွင့်ပြုသည့် lock ဖြစ်သည်။ thread
များစွာ ရှိသော်လည်း CPU အလုပ်အတွက် တကယ် တစ်ပြိုင်နက် မလုပ်နိုင်ပါ။
GIL သည် interpreter တစ်ခုလုံးအတွက် lock တစ်ခုတည်း ဖြစ်သည်။
thread တစ်ခုက bytecode ကို run နေစဉ် အခြား thread များသည်
လက်ခံရန် စောင့်နေရသည်။

```mermaid
flowchart LR
    T1["thread 1"] --> G["GIL (lock တစ်ခုတည်း)"]
    T2["thread 2"] --> G
    G --> C["CPython bytecode<br/>တစ်ကြိမ်လျှင် တစ်ခု"]
    T1 -.->|"sleep / read / recv စောင့်စဉ် GIL လွှတ်"| IO["OS စောင့်ဆိုင်းမှု"]
    IO -.->|"ပြန်လာလျှင် GIL ပြန်တောင်း"| G
    P["process 2"] --> G2["သီးခြား GIL"]
    G2 --> C2["bytecode ကိုယ်ပိုင်"]
```

**Figure 4 — GIL သည် thread များကို လမ်းကြောင်း တစ်ခုတည်းသို့ ကျဉ်းစေခြင်း**

ပုံရှင်းလင်းချက်။ ဘယ်ဘက်တွင် thread နှစ်ခု ရှိသည်။ မြှား နှစ်ခုလုံးသည်
`GIL` ဟူသည့် အကွက် တစ်ခုတည်းသို့ ရောက်သည်။ ထို အကွက်မှ ထွက်လာသည့်
လမ်းကြောင်း တစ်ခုသာ ရှိသည် — bytecode ကို တစ်ကြိမ်လျှင် တစ်ခု run
ခြင်း ဖြစ်သည်။ ထို့ကြောင့် thread နှစ်ခု ရှိသည့် တိုင် CPU core နှစ်ခုကို
အသုံးမချနိုင်ပါ။ အပေါ်မှ အောက်သို့ ဆွဲထားသည့် မြှား နှစ်ခုက
ခြွင်းချက် ကို ပြသည်။ `sleep`၊ ဖိုင် ဖတ်ခြင်း၊ socket မှ ဒေတာ
စောင့်ခြင်း ပြုလုပ်နေစဉ် thread သည် GIL ကို လွှတ်သည်။ ထို အခိုက်တွင်
အခြား thread က run နိုင်သည်။ ထို အချက်ကြောင့် I/O-bound အလုပ်တွင်
thread များ အကျိုးရှိသည်။ ညာဘက်တွင် process နှစ်ခု ရှိသည်။
process တစ်ခုစီတွင် GIL ကိုယ်ပိုင် ရှိသဖြင့် bytecode နှစ်ခု
တကယ် တစ်ပြိုင်နက် run နိုင်သည်။

GIL သည် thread များကို မတားဆီးပါ။ thread များ run သည်၊ လက်လှည့်သည်။
I/O ကိုလည်း မတားဆီးပါ။ memory ကိုလည်း မကာကွယ်ပါ — GIL ရှိသည့် တိုင်
`count += 1` သည် race ဖြစ်နိုင်သည်။

### 4.2 CPU-bound အလုပ်တွင် thread များ မမြန်ခြင်း

အောက်ပါ code သည် တူညီသည့် အလုပ်ကို နည်းလမ်း သုံးမျိုးဖြင့် လုပ်ပြီး
အချိန်ကို နှိုင်းယှဉ်သည်။ အလုပ်မှာ ဂဏန်း နှစ်သန်း ခန့် ပေါင်းခြင်း ဖြစ်သည်။
တိုင်းတာမှု တိုင်းတွင် အနည်းဆုံး တန်ဖိုးကို ယူသည်။ အဘယ်ကြောင့်ဆိုသော်
စက်၏ အခြား အလုပ်များက အချိန်ကို ဖြည့်စွက်နိုင်သဖြင့် တစ်ကြိမ် တိုင်းတာမှု
သည် မြင့်တတ်သည်။ အနည်းဆုံး တန်ဖိုးသည် အမှန်တကယ် ကုန်ကျသည့်
အချိန်နှင့် အနီးစပ်ဆုံး ဖြစ်သည်။

```python
import time
from concurrent.futures import ProcessPoolExecutor, ThreadPoolExecutor


def burn(n):
    total = 0
    for i in range(n):
        total += i * i
    return total


def best_of(rounds, run):
    times = []
    for _ in range(rounds):
        start = time.perf_counter()
        run()
        times.append((time.perf_counter() - start) * 1000)
    return min(times)


if __name__ == "__main__":
    jobs = [3_000_000, 3_000_000]
    burn(300_000)                                     # warm-up

    with ThreadPoolExecutor(2) as tpool:
        tpool.map(burn, [1000, 1000])
        t_thread = best_of(3, lambda: list(tpool.map(burn, jobs)))
    with ProcessPoolExecutor(2) as ppool:
        ppool.map(burn, [1000, 1000])
        t_proc = best_of(3, lambda: list(ppool.map(burn, jobs)))
    t_seq = best_of(3, lambda: [burn(3_000_000), burn(3_000_000)])

    print("threads within 30% of sequential:", abs(t_thread - t_seq) < t_seq * 0.3)
    print("threads run at 1x speed, not 2x:", round(t_thread / t_seq) == 1)
    print("processes at least 1.5x faster:", t_proc < t_seq / 1.5)
    print("process ratio under 0.7:", t_proc / t_seq < 0.7)
# → threads within 30% of sequential: True
# → threads run at 1x speed, not 2x: True
# → processes at least 1.5x faster: True
# → process ratio under 0.7: True
```

ရလဒ် နှစ်ခုမှာ ညီသည်။ သို့သော် အချိန် မတူပါ။ thread နှစ်ခုသည်
အလုပ်ကို တစ်ခုပြီး တစ်ခု run ရသဖြင့် sequential နှင့် နီးသည်။
ပို၍ နှေးနိုင်သည်။ အဘယ်ကြောင့်ဆိုသော် thread နှစ်ခု လက်လှည့်ရန်
ကုန်ကျစရိတ် ပေါင်းလာသည်။ process နှစ်ခုမှာမူ core နှစ်ခုတွင်
တကယ် တစ်ပြိုင်နက် run သဖြင့် ထက်ဝက် ခန့် ရသည်။

ဤ နှိုင်းယှဉ်မှုသည် စက်၏ core အရေအတွက်ပေါ် မူတည်သည်။ core တစ်ခု
တည်းသော စက်တွင် process ကလည်း အမြန်မဖြစ်နိုင်ပါ။ core ရှစ်ခု
ရှိသည့် စက်တွင် တန်ဖိုး နှစ်ခုအတွက် core နှစ်ခု လုံလောက်သဖြင့်
အမြန်နှုန်း နှစ်ဆ ခန့် ရသည်။ core အရေအတွက်ထက် ပိုသည့် process
ဖန်တီးလျှင် အကျိုးအမြတ် မတိုးတော့ပါ။ OS က core ကို အလှည့်ကျ
ခွဲပေးရသဖြင့် context switching ကုန်ကျစရိတ် သာ တိုးသည်။

`best_of` မပါဘဲ တစ်ကြိမ် တိုင်းတာလျှင် ရလဒ် မတည်ငြိမ်နိုင်သည်။
ဤစာတမ်းတွင် ပထမ ကြိုးစားမှုတွင် "processes faster" သည် `False` ဖြစ်ခဲ့သည်။
အဘယ်ကြောင့်ဆိုသော် process pool ဖန်တီးခြင်း နှင့် module import ကုန်ကျစရိတ်
သည် အလုပ်ကုန်ကျစရိတ်ထက် ကြီးနေသည်။ ထို့ကြောင့် pool ကို အရင်
ဖန်တီးပြီး အလုပ်တစ်ခု run ကာ အပူချိန် တင်ပြီးမှ တိုင်းတာရသည်။
ဤ အသေးစိတ် အချက်သည် အတွေ့အကြုံ မရှိဘဲ မသိနိုင်ပါ။

### 4.3 process မြန်သည့် အခြေအနေ နှင့် မမြန်သည့် အခြေအနေ

process သည် အမြဲ အမြန်မဖြစ်ပါ။ အကျိုးရှိသည့် အခြေအနေများမှာ —
အလုပ် တစ်ခုစီ ကြီးမားခြင်း (မီလီစက္ကန့် ဆယ်ဂဏန်း ထက် ကြာခြင်း)၊
core အရေအတွက် လုံလောက်ခြင်း၊ အလုပ်များ တစ်ခုနှင့်တစ်ခု မမှီခိုခြင်း၊
ဒေတာ နှင့် ရလဒ် သေးငယ်ခြင်း ဖြစ်သည်။ မမြန်သည့် အခြေအနေများမှာ —
အလုပ် အလွန် သေးငယ်ခြင်း၊ ဒေတာ ကြီးမားသဖြင့် pickle ကုန်ကျစရိတ်
တွက်ချက်မှုထက် ကြာခြင်း၊ `Manager` သို့မဟုတ် `Queue` ဖြင့် state
မျှဝေရန် လိုအပ်ခြင်း၊ platform က spawn ကို သုံးသဖြင့် process တစ်ခုစီ
module ကို အသစ် import လုပ်ရခြင်း ဖြစ်သည်။

ဤ စာရင်း နှစ်ခုကို ကြည့်လျှင် စည်းမျဉ်းတစ်ခု ထွက်လာသည်။ process
သည် "အလုပ် တစ်ခုလျှင် ကုန်ကျစရိတ် ကြီးပြီး ရလဒ် သေးသည့်" အလုပ်အတွက်
သင့်တော်သည်။ thread သည် "စောင့်ဆိုင်းမှု များပြီး အလုပ် သေးသည့်"
အလုပ်အတွက် သင့်တော်သည်။ ဤ စည်းမျဉ်း နှစ်ခုကို အခန်း 7 တွင်
ဆုံးဖြတ်ချက် ဇယား အဖြစ် ပြန်စုစည်းမည်။
### 4.4 ရလဒ် ပို့ဆောင်မှု၏ ကုန်ကျစရိတ်

process တစ်ခုမှ ရလဒ် ပြန်ပို့သည့် အခါ object ကို pickle လုပ်ပြီး
pipe မှတစ်ဆင့် ပို့သည်။ ထို လုပ်ငန်းစဉ်သည် အချိန် ကုန်သည်။ အလုပ်
တူညီပြီး ရလဒ် အရွယ်အစား မတူသည့် အခြေအနေ နှစ်ခုကို နှိုင်းယှဉ်ကြည့်လျှင်
ထို ကုန်ကျစရိတ်ကို တိုင်းတာနိုင်သည်။

```python
import pickle
import time
from concurrent.futures import ProcessPoolExecutor


def summarize(job):
    n, payload = job
    total = 0
    for i in range(n):
        total += i * i
    return [total] * payload


def bytes_of(result):
    return len(pickle.dumps(result, protocol=pickle.HIGHEST_PROTOCOL))


def timed(pool, jobs):
    start = time.perf_counter()
    results = list(pool.map(summarize, jobs))
    return results, time.perf_counter() - start


if __name__ == "__main__":
    with ProcessPoolExecutor(4) as pool:
        small, t_small = timed(pool, [(200_000, 1)] * 8)
        large, t_large = timed(pool, [(200_000, 400_000)] * 8)

    print("small result bytes:", bytes_of(small[0]), "count:", len(small))
    print("large result bytes:", bytes_of(large[0]), "count:", len(large))
    print("payload grew 400000x:", bytes_of(large[0]) > bytes_of(small[0]) * 10_000)
    print("all values correct:", all(r == small[0] for r in small),
          all(r == large[0] for r in large))
    print("large results at least 2x slower:", t_large > t_small * 2)
    print("large results at least 4x slower:", t_large > t_small * 4)
# → small result bytes: 24 count: 8
# → large result bytes: 3601300 count: 8
# → payload grew 400000x: True
# → all values correct: True True
# → large results at least 2x slower: True
# → large results at least 4x slower: True
```

တွက်ချက်မှု ပမာဏ သည် အတူတူ ဖြစ်သည်။ ကွာခြားသည်မှာ ရလဒ်၏
အရွယ်အစား သာ ဖြစ်သည်။ သေးငယ်သည့် ရလဒ်တွင် ၂၄ byte သာ ပို့သည်။
ကြီးမားသည့် ရလဒ်တွင် ၃.၆ မီဂါဘိုင် ပို့သည်။ ထို အချက်တည်းဖြင့်
အချိန် လေးဆ ကျော် ကွာသည်။ ဤ ကိန်းဂဏန်းသည် ဤ module ၏
အရေးကြီးဆုံး သင်ခန်းစာ တစ်ခု ဖြစ်သည်။ process pool ၏ အမြန်နှုန်းကို
ဆုံးဖြတ်သည့် အရာမှာ CPU core အရေအတွက် သာ မဟုတ်ပါ။ ရလဒ် ကို
ဘယ်လောက် ပို့ရသည်လည်း ပါဝင်သည်။

ဤ အချက်မှ လက်တွေ့ နည်းလမ်းများ ထွက်လာသည်။

- worker မှ ရလဒ် အပြည့်အစုံ မပြန်ပို့ဘဲ အနှစ်ချုပ် (စုစုပေါင်း၊ အရေအတွက်၊
  ပျမ်းမျှ) ကို ပြန်ပို့ခြင်း။
- ကြီးမားသည့် array ကို ပြန်မပို့ဘဲ ဖိုင်သို့ ရေးပြီး လမ်းကြောင်း အမည်
  ကို ပြန်ပို့ခြင်း။
- အလုပ်များကို အုပ်စု ဖွဲ့ပြီး ရလဒ် တစ်ခုတည်း အဖြစ် ပေါင်းခြင်း။

### 4.5 deadlock — lock နှစ်ခု ဆန့်ကျင်ဘက် အစီအစဉ်ဖြင့်

thread နှစ်ခုက lock နှစ်ခုကို ဆန့်ကျင်ဘက် အစီအစဉ်ဖြင့် ရယူလျှင်
deadlock ဖြစ်သည်။ `A` သည် `left` ကို ကိုင်ပြီး `right` ကို စောင့်သည်။
`B` သည် `right` ကို ကိုင်ပြီး `left` ကို စောင့်သည်။ နှစ်ဦးလုံး
အခြားတစ်ဦး လွှတ်မည့် အချိန်ကို စောင့်နေသဖြင့် ဘယ်သူမျှ ဆက်မလုပ်နိုင်ပါ။
ဤ အခြေအနေကို ပြန်လည် ဖန်တီးရန် `acquire(timeout=...)` ကို သုံးသည်။
timeout မပါလျှင် ဤ ဥပမာသည် အဆုံးမရှိ ရပ်နေမည်။

```python
import threading

left = threading.Lock()
right = threading.Lock()
both_hold = threading.Barrier(2)
both_recorded = threading.Barrier(2)
results = {}


def grab(first, second, name):
    first.acquire()
    both_hold.wait()                     # both threads now hold their first lock
    results[name] = second.acquire(timeout=0.2)
    both_recorded.wait()                 # keep holding until both have tried
    first.release()


a = threading.Thread(target=grab, args=(left, right, "A"))
b = threading.Thread(target=grab, args=(right, left, "B"))
a.start()
b.start()
a.join()
b.join()

print("results:", sorted(results.items()))
print("deadlock happened:", not any(results.values()))
# → results: [('A', False), ('B', False)]
# → deadlock happened: True
```

`both_hold` barrier က thread နှစ်ခုလုံး ကိုယ့် lock ကို ကိုင်ပြီးမှ
ဒုတိယ lock ကို စတင် စောင့်စေသည်။ ထို့ကြောင့် ရလဒ်သည် run တိုင်း
တူညီသည်။ `timeout` မပါလျှင် program သည် ထို နေရာတွင် အမြဲ
ရပ်နေမည်။ ထို အခြေအနေကို မြင်ရန် thread dump လိုအပ်သည်။
`Ctrl+C` ဖြင့် ရပ်လျှင် Python သည် `KeyboardInterrupt` ကို
main thread တွင်သာ ရသဖြင့် အခြား thread များ ဆက်ရပ်နေနိုင်သည်။
ထို့ကြောင့် deadlock ကို ဖြစ်ပြီးမှ ရှာခြင်းထက် မဖြစ်အောင်
ရေးခြင်းက ပိုကောင်းသည်။

### 4.6 deadlock ကို ရှောင်ခြင်း

deadlock ကို ရှောင်ရန် စည်းမျဉ်း သုံးခု ရှိသည်။ lock များကို အမြဲ
တူညီသည့် အစီအစဉ်ဖြင့် ရယူခြင်း (ဥပမာ account နှစ်ခုကို id အလိုက်
စီပြီး အငယ်ကို အရင် lock လုပ်ခြင်း)၊ lock တစ်ခုတည်းဖြင့် ရနိုင်သည့်
ပုံစံသို့ ဒေတာ ဖွဲ့စည်းပုံကို ပြောင်းခြင်း၊ `acquire(timeout=0.5)` ဖြင့်
မရလျှင် ပယ်ဖျက်ပြီး ပြန်ကြိုးစားခြင်း တို့ ဖြစ်သည်။ တတိယ
နည်းလမ်းသည် deadlock ကို မဖယ်ရှားပါ။ အဆုံးမဲ့ ရပ်ခြင်းကို သာ
ရှောင်သည်။

lock ၏ အပိုင်းအခြား (granularity) သည်လည်း အရေးကြီးသည်။ lock
တစ်ခုတည်းကို နေရာ အားလုံးတွင် သုံးလျှင် deadlock မဖြစ်နိုင်ပါ။
သို့သော် ဆက်စပ်မှု မရှိသည့် အလုပ်များ အလှည့်ကျ စောင့်ရသဖြင့်
အမြန်နှုန်း ကျသည်။ lock များ ခွဲလျှင် အမြန်နှုန်း တက်သည်။
သို့သော် deadlock ဖြစ်နိုင်ခြေ ပေါ်လာသည်။ lock နှစ်ခု ကိုင်ရန်
လိုအပ်သည့် နေရာ ရှိလျှင် ထို နေရာကို ပုံစံ ပြန်ဆွဲရမည်။

### 4.7 thread ထဲမှ exception ပျောက်ခြင်း

thread ထဲတွင် exception တက်လျှင် main thread သို့ အလိုအလျောက်
မရောက်ပါ။ Python သည် traceback ကို stderr တွင် print လုပ်ပြီး
thread ကို ရပ်သည်။ main thread သည် ဆက်လက် run သည်။

```python
import threading
from concurrent.futures import ThreadPoolExecutor

seen = []
threading.excepthook = lambda args: seen.append(type(args.exc_value).__name__)


def boom():
    raise ValueError("bad input")


worker = threading.Thread(target=boom)
worker.start()
worker.join()
print("hook saw:", seen)
print("main thread survived:", threading.current_thread().name)
threading.excepthook = threading.__excepthook__


def divide(pair):
    a, b = pair
    return a / b


with ThreadPoolExecutor(2) as pool:
    print("ok:", pool.submit(divide, (1, 2)).result())
    try:
        pool.submit(divide, (1, 0)).result()
    except ZeroDivisionError as error:
        print("raised at result():", type(error).__name__, error)
# → hook saw: ['ValueError']
# → main thread survived: MainThread
# → ok: 0.5
# → raised at result(): ZeroDivisionError division by zero
```

`threading.excepthook` ကို သတ်မှတ်ခြင်းသည် exception ကို ဖမ်းယူသည့်
နည်းလမ်း ဖြစ်သည်။ ထို hook ထဲတွင် log ရေးခြင်း၊ alert ပို့ခြင်း
ပြုလုပ်နိုင်သည်။ hook ကို မသတ်မှတ်လျှင် default သည် stderr သို့
print လုပ်သည်။ `try/except` ဖြင့် thread function ကို ကာရံခြင်းသည်
ပို၍ ရှင်းသည့် နည်းလမ်း ဖြစ်သည်။ exception ကို ဖမ်းပြီး ရလဒ် list
ထဲတွင် အမှား အဖြစ် ထည့်နိုင်သည်။

`submit()` ကို သုံးလျှင် ထို ပြဿနာ မရှိပါ။ exception သည် `Future`
ထဲ သိမ်းထားခံရပြီး `result()` တွင် ပြန်ပေါ်သည်။ ထို့ကြောင့်
အလုပ်များကို `submit()` ဖြင့် စီမံခြင်းသည် အမှား ဖမ်းရန် ပိုလုံခြုံသည်။

အလုပ် တစ်ခုစီအတွက် thread တစ်ခု ဖန်တီးခြင်းသည် အလုပ်များလာလျှင်
မကောင်းပါ။ thread တစ်ခုစီတွင် stack (မီဂါဘိုင် အနည်းငယ်) နှင့်
OS ၏ စီမံမှု ကုန်ကျစရိတ် ရှိသည်။ thread ၅၀ ခု ရှိစဉ်
`threading.active_count()` သည် `51` ဖြစ်သည် — main thread ပါ ပါဝင်သည်။
အလုပ် တစ်သောင်း ရှိလျှင် thread တစ်သောင်း ဖန်တီးခြင်းသည် memory ကို
ဖိစီးပြီး context switching ကုန်ကျစရိတ် ကြီးလာသည်။ ထို အခြေအနေတွင်
`ThreadPoolExecutor` ဖြင့် thread အရေအတွက်ကို ကန့်သတ်ရမည်။

## 5. အဆင့် ၄ — Expert: CPython ၏ အတွင်းပိုင်း နှင့် တိုင်းတာခြင်း

### 5.1 GIL ကို လွှတ်သည့် အချက်များ

GIL သည် အမြဲ ကိုင်ထားခြင်း မဟုတ်ပါ။ thread တစ်ခုက အောက်ပါ
လုပ်ဆောင်ချက်များ ပြုလုပ်သည့် အခါ GIL ကို လွှတ်သည်။

- `time.sleep()` — စောင့်ဆိုင်းမှု တစ်ခုလုံး အတွင်း GIL မရှိပါ။
- ဖိုင် ဖတ်ခြင်း/ရေးခြင်း — OS သို့ လွှဲပြီး စောင့်စဉ် လွှတ်သည်။
- socket မှ ဒေတာ လက်ခံခြင်း/ပို့ခြင်း — ကွန်ရက် စောင့်စဉ် လွှတ်သည်။
- `lock.acquire()` — lock ကို စောင့်နေစဉ် လွှတ်သည်။
- `queue.get()` — တန်ဖိုး မရောက်မချင်း စောင့်စဉ် လွှတ်သည်။
- C library များ (ဥပမာ ဖိုင် I/O၊ ကွန်ရက်) ကို ခေါ်သည့် အခါ
  ထို library က လွှတ်ပေးသည်။

ဤ အချက်ကြောင့် I/O-bound အလုပ်တွင် thread များ အလွန် အကျိုးရှိသည်။
စောင့်ဆိုင်းမှု ၉၀% ရှိသည့် အလုပ်တွင် thread ၄ ခုဖြင့် အချိန်
လေးပုံတစ်ပုံ ခန့် ရသည်။

```python
import time
from concurrent.futures import ThreadPoolExecutor


def nap(seconds):
    time.sleep(seconds)
    return "done"


def timed(run):
    start = time.perf_counter()
    result = run()
    return result, time.perf_counter() - start


if __name__ == "__main__":
    seq, t_seq = timed(lambda: [nap(0.2) for _ in range(4)])
    with ThreadPoolExecutor(4) as pool:
        thr, t_thr = timed(lambda: list(pool.map(nap, [0.2] * 4)))
    print("same answers:", seq == thr)
    print("threads at least 3x faster:", t_thr < t_seq / 3)
    print("threads at least 3.5x faster:", t_thr < t_seq / 3.5)
# → same answers: True
# → threads at least 3x faster: True
# → threads at least 3.5x faster: True
```

အလုပ် လေးခု၊ တစ်ခုစီ စက္ကန့် ၀.၂ စောင့်သည်။ အစဉ်လိုက် လုပ်လျှင်
စက္ကန့် ၀.၈ ခန့် ကြာသည်။ thread လေးခုဖြင့် စက္ကန့် ၀.၂ ခန့်သာ
ကြာသည်။ လေးဆ ခန့် မြန်သည်။ ထို အချိုးသည် စောင့်ဆိုင်းမှုနှင့်
တွက်ချက်မှု အချိုး ပေါ်တွင် မူတည်သည်။ စောင့်ဆိုင်းမှု ၁၀၀%
ဖြစ်လျှင် အလုပ်သမား အရေအတွက် အတိုင်း အမြန်နှုန်း တိုးသည်။
တွက်ချက်မှု ပါဝင်လာလျှင် အကျိုးအမြတ် လျော့သည်။

GIL လွှတ်သည့် အချက် စာရင်းတွင် မပါသည့် အရာများမှာ အရေးကြီးသည်။
`+=`၊ list comprehension၊ loop၊ function ခေါ်ခြင်း — ဤ အလုပ်များသည်
bytecode ဖြစ်သဖြင့် GIL ကို ကိုင်ထားသည်။ ထို့ကြောင့် "ကျွန်ုပ်၏
အလုပ် သည် အလွန် မြန်သည်" ဟု မှတ်ယူ၍ မရပါ။ အလုပ်က
GIL လွှတ်သည့် အချက် တစ်ခုခုကို စောင့်နေခြင်း ရှိ/မရှိ က
တိုင်းတာမှ သိနိုင်သည်။

### 5.2 switch interval

thread တစ်ခုက GIL ကို မည်မျှ ကြာကြာ ကိုင်ထားနိုင်သည်ကို
**switch interval** က သတ်မှတ်သည်။ default မှာ ၅ မီလီစက္ကန့် ဖြစ်သည်။
ထို အချိန်ကုန်လျှင် interpreter သည် GIL ကို အခြား thread ကို
ပေးရန် အခွင့်အလမ်း ဖန်တီးသည်။

```python
import sys

print("switch interval:", sys.getswitchinterval())
sys.setswitchinterval(0.001)
print("after change:", sys.getswitchinterval())
print("interpreter:", sys.implementation.name, sys.version_info[:2])
# → switch interval: 0.005
# → after change: 0.001
# → interpreter: cpython (3, 12)
```

`sys.setswitchinterval()` ကို လျှော့လျှင် thread များ ပို၍ မြန်မြန်
လက်လှည့်သည်။ သို့သော် context switching ကုန်ကျစရိတ် တိုးသဖြင့်
အလုပ်ပြီးစီးမှု နှုန်း ကျနိုင်သည်။ လက်တွေ့တွင် ဤ တန်ဖိုးကို ပြောင်းရန်
မလိုအပ်ပါ။ သိထားရန် အကြောင်းမှာ — race condition ဖြစ်နိုင်ခြေသည်
ဤ တန်ဖိုးနှင့် ဆက်စပ်သည်။ ၅ မီလီစက္ကန့် အတွင်း bytecode သိန်းဂဏန်း
run နိုင်သဖြင့် race ဖြစ်ရန် အခွင့်အလမ်းသည် ကျဉ်းသည်။ ထို့ကြောင့်
race သည် စမ်းသပ်မှုတွင် မပေါ်ဘဲ production တွင် ပေါ်တတ်သည်။

### 5.3 bytecode ဖြင့် ကြည့်ခြင်း

`count += 1` သည် opcode ၁၂ ခု ဖြစ်သည် — `BINARY_SUBSCR` ဖြင့် ဖတ်ခြင်း၊
`BINARY_OP` ဖြင့် တိုးခြင်း၊ `STORE_SUBSCR` ဖြင့် ရေးခြင်း ဖြစ်သည်။
`dis.get_instructions()` ဖြင့် ကိုယ်တိုင် စစ်နိုင်သည်။ ဖတ်ခြင်း နှင့်
ရေးခြင်း ကြားတွင် GIL လက်လွှဲလျှင် ဆုံးရှုံးမှု ဖြစ်သည်။

### 5.4 lock contention ကို တိုင်းတာခြင်း

lock က မှန်ကန်မှုကို ပေးသည်။ သို့သော် အခမဲ့ မဟုတ်ပါ။ thread
များက lock တစ်ခုတည်းကို မကြာခဏ ရယူလျှင် အလှည့်ကျ စောင့်ရသည်။
ထို ကုန်ကျစရိတ်ကို thread တစ်ခုတည်း၏ အလုပ်နှင့် နှိုင်းယှဉ်ခြင်းဖြင့်
တိုင်းတာနိုင်သည်။

```python
import threading
import time

ROUNDS = 200_000
lock = threading.Lock()
counter = {"value": 0}


def bump_locked(n):
    for _ in range(n):
        with lock:
            counter["value"] += 1


def bump_plain(n):
    for _ in range(n):
        counter["value"] += 1


def run(target, rounds, workers):
    threads = [threading.Thread(target=target, args=(rounds,)) for _ in range(workers)]
    start = time.perf_counter()
    for thread in threads:
        thread.start()
    for thread in threads:
        thread.join()
    return (time.perf_counter() - start) * 1000


single = run(bump_plain, ROUNDS * 4, 1)
counter["value"] = 0
contended = run(bump_locked, ROUNDS, 4)

print("total increments:", ROUNDS * 4)
print("final value with lock:", counter["value"])
print("contention costs at least 1.5x:", contended > single * 1.5)
print("contention costs at least 2x:", contended > single * 2)
print("four threads no faster than one:", contended > single)
# → total increments: 800000
# → final value with lock: 800000
# → contention costs at least 1.5x: True
# → contention costs at least 2x: True
# → four threads no faster than one: True
```

အလုပ် ပမာဏ သည် အတူတူ ဖြစ်သည် — တိုးမှု ၈ သိန်း။ thread တစ်ခုတည်းဖြင့်
lock မပါဘဲ လုပ်သည့် အချိန်နှင့် thread လေးခုဖြင့် lock တစ်ခုကို
မျှဝေသည့် အချိန်ကို နှိုင်းယှဉ်သည်။ ဒုတိယ သည် နှစ်ဆ ကျော်
ကြာသည်။ thread လေးခု ရှိသော်လည်း အလုပ်မမြန်ပါ။ lock က
သူတို့ကို အလှည့်ကျ စောင့်စေသဖြင့် ကုန်ကျစရိတ် သာ တိုးသည်။
ဤ ကိန်းဂဏန်းသည် အခန်း 4.6 ၏ lock အပိုင်းအခြား ဆွေးနွေးချက်ကို
ခိုင်မာစေသည်။ lock ကို ကျဉ်းအောင် ထားရမည်။ lock ထဲတွင်
တွက်ချက်မှု မလုပ်ရ။

ဤ တိုင်းတာမှုတွင် သတိထားရန် အချက် နှစ်ခု ရှိသည်။ ပထမ —
`counter["value"] += 1` ကို lock ဖြင့် ကာကွယ်ထားသဖြင့် ရလဒ်သည်
တိတိကျကျ `800000` ဖြစ်သည်။ ဒုတိယ — အချိန်ကို `min` ဖြင့်
မယူထားသဖြင့် တန်ဖိုးသည် run တိုင်း အနည်းငယ် ကွာသည်။ သို့သော်
"နှစ်ဆ ကျော်" ဆိုသည့် ကွာဟမှု ကြီးသဖြင့် ရလဒ်သည် တည်ငြိမ်သည်။

### 5.5 process start method နှင့် ကုန်ကျစရိတ်

process ဖန်တီးသည့် နည်းလမ်း သုံးမျိုး ရှိသည်။

- **fork** — လက်ရှိ process ကို ကူးယူသည်။ အမြန်ဆုံး ဖြစ်သည်။
  memory ကို copy-on-write ဖြင့် မျှဝေသည်။ Linux ၏ default ဖြစ်သည်။
- **spawn** — interpreter အသစ် တစ်ခု စတင်ပြီး module ကို import သည်။
  နှေးသည်။ သို့သော် လုံခြုံသည်။ Windows ၏ default ဖြစ်သည်။
- **forkserver** — server process တစ်ခုမှ fork လုပ်ပေးသည်။ အလယ်အလတ်
  ဖြစ်သည်။ thread ရှိသည့် program အတွက် သင့်တော်သည်။

```python
import multiprocessing as mp
import time


def noop():
    return 1


def spawn_cost(method, rounds=5):
    ctx = mp.get_context(method)
    start = time.perf_counter()
    for _ in range(rounds):
        p = ctx.Process(target=noop)
        p.start()
        p.join()
    return (time.perf_counter() - start) / rounds


if __name__ == "__main__":
    fork = spawn_cost("fork")
    spawn = spawn_cost("spawn")
    print("methods available:", sorted(mp.get_all_start_methods()))
    print("spawn slower than fork:", spawn > fork)
    print("spawn at least 5x fork:", spawn > fork * 5)
    print("fork under 10ms per process:", fork < 0.010)
# → methods available: ['fork', 'forkserver', 'spawn']
# → spawn slower than fork: True
# → spawn at least 5x fork: True
# → fork under 10ms per process: True
```

ဤ စက်၏ fork သည် process တစ်ခုလျှင် ၁၀ မီလီစက္ကန့် အောက် ဖြစ်ပြီး
spawn သည် ငါးဆ ကျော် ကြာသည်။ ကွာဟမှုသည် module import အရွယ်အစား
ပေါ် မူတည်သဖြင့် import များသည့် program တွင် spawn သည် စက္ကန့်
တစ်ခုအထိ ကြာနိုင်သည်။ ထို့ကြောင့် အလုပ် အလွန် သေးငယ်လျှင်
process pool သည် sequential ထက် နှေးသည်။
### 5.6 `Pool` ၏ chunking

process pool တွင် အလုပ်များကို တစ်ခုချင်း မပို့ပါ။ အုပ်စု (chunk) ဖွဲ့ပြီး
ပို့သည်။ အုပ်စု တစ်ခုလျှင် အလုပ် မည်မျှ ပါဝင်သည်ကို `chunksize` က
သတ်မှတ်သည်။ မပေးလျှင် `map` သည် အောက်ပါ ပုံသေနည်းဖြင့် တွက်သည်။

```python
import multiprocessing


def guessed_chunksize(items, workers):
    chunk, extra = divmod(items, workers * 4)
    if extra:
        chunk += 1
    return max(chunk, 1)


def square(n):
    return n * n


if __name__ == "__main__":
    for items in (4, 10, 100, 1_000):
        size = guessed_chunksize(items, 4)
        print(f"items={items:>5} workers=4 chunk={size:<4} chunks={-(-items // size)}")
    with multiprocessing.Pool(4) as pool:
        print(pool.map(square, range(10), chunksize=3))
        print(pool.map(square, range(10)))
# → items=    4 workers=4 chunk=1    chunks=4
# → items=   10 workers=4 chunk=1    chunks=10
# → items=  100 workers=4 chunk=7    chunks=15
# → items= 1000 workers=4 chunk=63   chunks=16
# → [0, 1, 4, 9, 16, 25, 36, 49, 64, 81]
# → [0, 1, 4, 9, 16, 25, 36, 49, 64, 81]
```

ကိန်းဂဏန်းများမှ စည်းမျဉ်း နှစ်ခု ထွက်လာသည်။ ပထမ — အလုပ် အရေအတွက်
နည်းလျှင် အုပ်စု တစ်ခုလျှင် အလုပ် တစ်ခု သာ ပါသည်။ ဒုတိယ — အလုပ်
အရေအတွက် များလာလျှင် အုပ်စု ကြီးလာသည်။ အုပ်စု အရေအတွက်သည်
worker အရေအတွက်၏ လေးဆ ခန့် တွင် ရပ်တန့်သည်။

အုပ်စု ဖွဲ့ခြင်း၏ အကျိုးအမြတ်မှာ IPC ကုန်ကျစရိတ် လျော့ခြင်း ဖြစ်သည်။
အလုပ် တစ်ခုလျှင် တစ်ကြိမ် ပို့လျှင် အလုပ် တစ်သောင်းအတွက်
တစ်သောင်း ကြိမ် ပို့ရသည်။ အုပ်စု တစ်ခုလျှင် အလုပ် ၆၃ ခု ပါလျှင်
ပို့မှု ၁၆ ကြိမ်သာ လိုသည်။ သို့သော် အုပ်စု ကြီးလွန်းလျှင်
အလုပ်ခွဲဝေမှု မညီပါ။ worker တစ်ခုက အုပ်စု ကြီးတစ်ခုကို ယူထားစဉ်
ကျန်သူများ အားလပ်နေနိုင်သည်။ ဤ အပေးအယူသည် load balancing
နှင့် overhead ၏ အပေးအယူ ဖြစ်သည်။

အလုပ်များ၏ အချိန် မညီမျှလျှင် `chunksize=1` က ပိုမျှတသည်။ အလုပ်များ
တူညီပြီး သေးငယ်လျှင် အုပ်စု ကြီးခြင်းက ပိုမြန်သည်။ `Pool.imap()` က
ရလဒ်ကို တစ်ခုချင်း ပေးသဖြင့် memory သက်သာသည်။

### 5.7 ကိုယ်ပိုင် workload အတွက် မော်ဒယ် ရွေးချယ်ခြင်း

လက်တွေ့ အလုပ်များတွင် စောင့်ဆိုင်းမှု နှင့် တွက်ချက်မှု ရောနှောနေသည်။
ထို အခြေအနေတွင် မည်သည့် မော်ဒယ် မှန်သည်ကို တိုင်းတာမှသာ သိနိုင်သည်။
အောက်ပါ ဥပမာတွင် အလုပ် ၁၂ ခု ရှိပြီး တစ်ခုစီတွင် စောင့်ဆိုင်းမှု
၅၀ မီလီစက္ကန့် နှင့် တွက်ချက်မှု အနည်းငယ် ပါဝင်သည်။

```python
import time
from concurrent.futures import ProcessPoolExecutor, ThreadPoolExecutor

JOBS = [(0.05, 300_000)] * 12


def job(args):
    seconds, n = args
    time.sleep(seconds)          # I/O wait: the GIL is released here
    total = 0
    for i in range(n):           # CPU work: the GIL is held here
        total += i * i
    return total


def timed(run):
    start = time.perf_counter()
    value = run()
    return value, time.perf_counter() - start


if __name__ == "__main__":
    seq, t_seq = timed(lambda: [job(a) for a in JOBS])
    with ThreadPoolExecutor(6) as pool:
        thr, t_thr = timed(lambda: list(pool.map(job, JOBS)))
    with ProcessPoolExecutor(4) as pool:
        pro, t_pro = timed(lambda: list(pool.map(job, JOBS)))

    print("same answers:", thr == seq, pro == seq)
    print("threads at least 3x faster:", t_thr < t_seq / 3)
    print("processes at least 2x faster:", t_pro < t_seq / 2)
    print("threads reach the process level:", t_thr < t_pro * 1.5)
    print("processes not much ahead:", t_pro > t_thr * 0.6)
# → same answers: True True
# → threads at least 3x faster: True
# → processes at least 2x faster: True
# → threads reach the process level: True
# → processes not much ahead: True
```

thread ၆ ခု နှင့် process ၄ ခု သည် ရလဒ် တူသည်။ အချိန်လည်း နီးသည်။
အဘယ်ကြောင့်ဆိုသော် အလုပ်၏ အဓိက အပိုင်းသည် စောင့်ဆိုင်းမှု ဖြစ်သည်။
ထို အပိုင်းတွင် process များ၏ အားသာချက် မပေါ်ပါ။ ထို့အပြင်
process များသည် ရလဒ် ပို့ရန် တစ်ခုခု ကုန်ကျသည်။

ဤ ဥပမာမှ သင်ခန်းစာ နှစ်ခု ထွက်လာသည်။ ပထမ — "စောင့်ဆိုင်းမှု
ပါဝင်သည်" ဆိုရုံဖြင့် process ကို မရွေးသင့်ပါ။ ဒုတိယ — မော်ဒယ်
ရွေးချယ်မှုကို စကားဖြင့် မဆုံးဖြတ်သင့်ပါ။ အလုပ်တစ်ခု၏ အချိန်ကို
တိုင်းတာပြီး ထို အချိုးကို ကြည့်ရမည်။ တိုင်းတာမှု မရှိလျှင်
ရွေးချယ်မှုသည် ခန့်မှန်းချက် သာ ဖြစ်သည်။

### 5.8 production ပုံစံ — အလုပ်တန်းစီ နှင့် အမှား ခွဲခြားခြင်း

production code တွင် အလုပ်များ အားလုံး အောင်မြင်မည် မဟုတ်ပါ။
အချို့ ပျက်မည်။ အလုပ်တစ်ခု ပျက်လျှင် ကျန်အလုပ်များ ဆက်လုပ်
နိုင်ရမည်။ ရလဒ် နှင့် အမှား ကို သီးခြား စုစည်းရမည်။

```python
import random
import threading

random.seed(7)
JOBS = [(f"job-{i}", random.randint(1, 5)) for i in range(12)]

results = []
failures = []
lock = threading.Lock()


def fetch(job):
    name, units = job
    if units == 5:
        raise ValueError(f"{name}: upstream 500")
    return (name, units * 10)


def worker(job):
    try:
        row = fetch(job)
    except ValueError as error:
        with lock:
            failures.append(str(error))
        return
    with lock:
        results.append(row)


threads = [threading.Thread(target=worker, args=(job,)) for job in JOBS]
for thread in threads:
    thread.start()
for thread in threads:
    thread.join()

print("successes:", len(results), "failures:", len(failures))
print("first failure:", sorted(failures)[0])
print("every row has two fields:", all(len(row) == 2 for row in results))
print("nothing lost:", len(results) + len(failures) == len(JOBS))
print("saved amount total:", sum(row[1] for row in results))
# → successes: 9 failures: 3
# → first failure: job-10: upstream 500
# → every row has two fields: True
# → nothing lost: True
# → saved amount total: 180
```

ဤ ပုံစံတွင် အချက် လေးခု ပါဝင်သည်။ အမှားကို အလုပ်တစ်ခုအတွင်း ဖမ်းပြီး
ကျန်အလုပ်များကို မထိခိုက်စေခြင်း၊ list နှစ်ခုကို lock ဖြင့် ကာကွယ်ခြင်း၊
နောက်ဆုံး စစ်ဆေးမှုဖြင့် "အလုပ် မပျောက်" ကို အတည်ပြုခြင်း၊
အလုပ်အရေအတွက်နှင့် ညီသည့် thread ကို ဖန်တီးခြင်း ဖြစ်သည်။
သောင်းဂဏန်း ရှိလျှင် pool ကို သုံးရမည်။ အလုပ်များ ပျောက်ခြင်းသည်
တိတ်ဆိတ်စွာ ဖြစ်တတ်သဖြင့် ထို စစ်ဆေးမှုသည် production တွင်
အလွန် အသုံးဝင်သည်။

`Future` ဖြင့် ရေးလျှင် အလုပ်တစ်ခုစီ၏ အမှား ကို `result()` တွင်
ဖမ်းနိုင်သဖြင့် ပိုရှင်းသည်။ `map()` ကမူ အစီအစဉ်ကို ထိန်းပေးသည်။
အလုပ်တစ်ခု ပျက်လျှင် `map()` သည် ထို နေရာတွင် ရပ်သည်။
ထို့ကြောင့် "အလုပ်တစ်ခု ပျက်လျှင် ကျန် ဆက်လုပ်" လိုလျှင် `submit()`
ကို ရွေးရမည်။

### 5.9 တိုင်းတာမှု မှားယွင်းနိုင်သည့် အချက်များ

concurrency ၏ အကျိုးအမြတ်ကို တိုင်းတာရာတွင် အမှား လေးမျိုး
ဖြစ်တတ်သည်။

1. **wall time နှင့် CPU time ကို မခွဲခြားခြင်း။** process pool ၏
   wall time သည် လျော့သည်။ သို့သော် parent process ၏ CPU time
   သည် မလျော့ပါ။ အလုပ်ကို child process များက လုပ်သည်။
   ထို ကွာဟမှုကို `os.times()` ဖြင့် မြင်နိုင်သည်။
2. **တစ်ကြိမ်တည်း တိုင်းတာခြင်း။** စက်၏ အခြား အလုပ်များ၊
   CPU အပူချိန်၊ cache အခြေအနေ ကြောင့် တန်ဖိုး မတည်ငြိမ်သည်။
   အနည်းဆုံး သုံးကြိမ် တိုင်းပြီး အနည်းဆုံး တန်ဖိုးကို ယူရမည်။
3. **အပူချိန် တင်ခြင်း မလုပ်ခြင်း။** ပထမ ခေါ်သည့် အခါ bytecode
   သည် specialize မဖြစ်သေးသဖြင့် နှေးသည်။ ထို အကျိုးသက်ရောက်မှုက
   နောက်ပိုင်း တိုင်းတာမှုကို ဖျက်နိုင်သည်။
4. **container ၏ CPU ကန့်သတ်ချက် နှင့် တိုင်းတာမှု ကုဒ်၏ သက်ရောက်မှု
   ကို မသိခြင်း။** `os.cpu_count()` သည် စက်၏ core အရေအတွက် ကို
   ပြသဖြင့် container တွင် ပိုများနိုင်သည်။ ထို့အပြင် `print` နှင့်
   log ရေးခြင်းသည် I/O ဖြစ်သဖြင့် GIL လွှတ်ပြီး အချိန် ကုန်သည်။
   ရလဒ်ကို တိုင်းတာမှု ပြီးမှ ထုတ်ရမည်။

`os.times()` သည် လက်ရှိ process ၏ `user`/`system` အချိန် နှင့်
ပြီးဆုံးသွားသည့် child process များ၏ `children_user`/`children_system`
အချိန်ကို ပေးသည်။ thread များသည် process တစ်ခုတည်းအတွင်း
ဖြစ်သဖြင့် ၎င်းတို့၏ CPU time သည် `user` တွင် ပါသည်။
process များ၏ CPU time မှာ `children_*` တွင် ပါသည်။
ထို အချက်က ဤ module ၏ အဓိက အချက်ကို ကိန်းဂဏန်းဖြင့် ပြသည် —
thread များသည် CPU core တစ်ခုကို မျှဝေသည်။ process များသည်
core များကို ခွဲယူသည်။
## 6. နှိုင်းယှဉ်ဇယား

| အချက် | thread | process |
|---|---|---|
| memory | process တစ်ခုအတွင်း memory ကို မျှဝေသည် | memory သီးခြား ရှိသည် |
| ဖန်တီးရန် ကုန်ကျမှု | နည်းသည် (မိုက်ခရိုစက္ကန့် ရာဂဏန်း) | များသည် (မီလီစက္ကန့် ဆယ်ဂဏန်း မှ စက္ကန့်) |
| ဆက်သွယ်ရန် | variable ကို တိုက်ရိုက် မျှဝေ | `Queue`၊ `Pipe`၊ return value လိုအပ် |
| ဒေတာ ပို့သည့် ကုန်ကျစရိတ် | မရှိသလောက် | pickle လုပ်ရသဖြင့် ရလဒ် အရွယ်အစားနှင့် အချိုး |
| ပျက်ကျမှု သက်ရောက်မှု | thread တစ်ခု ပျက်လျှင် process တစ်ခုလုံး ထိခိုက် | process တစ်ခု ပျက်လျှင် အခြားဟာ ဆက်လုပ် |
| GIL ၏ သက်ရောက်မှု | ခံရသည် (Python bytecode တစ်ပြိုင်နက် မ run) | မခံရပါ |
| CPU-bound အလုပ်တွင် အမြန်နှုန်း | တိုးခြင်း မရှိပါ | core အရေအတွက်အထိ တိုးသည် |
| I/O-bound အလုပ်တွင် အမြန်နှုန်း | အလွန် တိုးသည် | တိုးသည်၊ သို့သော် ကုန်ကျစရိတ် ပိုများ |
| shared state အန္တရာယ် | race condition ရှိသည်၊ Lock လိုအပ် | race မရှိသလောက်၊ ဒေတာ ပို့ရန် လိုအပ် |
| အမှား ရှာရ လွယ်မှု | ခက် (nondeterministic) | ပိုလွယ် (process တစ်ခုစီ သီးခြား) |
| သင့်လျော်သည့် အလုပ် | I/O-bound | CPU-bound |
| အရေအတွက် ကန့်သတ်ချက် | ရာဂဏန်း အထိ ဖြစ်နိုင်၊ ထို့နောက် context switching | core အရေအတွက် ခန့်တွင် ရပ်ရမည် |

ဤ ဇယားမှ အဓိက ကောက်ချက်မှာ — thread သည် "စောင့်ဆိုင်းမှုကို ဖြည့်ခြင်း"
ဖြစ်သည်။ process သည် "core ကို ခွဲယူခြင်း" ဖြစ်သည်။ ပထမ သည်
ကုန်ကျစရိတ် နည်းပြီး ဒုတိယ သည် ကုန်ကျစရိတ် များသဖြင့် အလုပ်က
ကြီးမှ ဒုတိယ ကို ရွေးသင့်သည်။

| ကိရိယာ | ဘယ်အခါ | ကုန်ကျစရိတ် | သတိထားရန် |
|---|---|---|---|
| အစဉ်လိုက် code | အလုပ် နည်းသည်၊ တစ်ခုစီ မြန်သည် | အနည်းဆုံး | မည်သည့် ပြဿနာမှ မရှိ |
| `threading.Thread` | I/O-bound အလုပ် ၂–၅ ခု | thread တစ်ခုလျှင် နည်းသည် | `join()` နှင့် Lock |
| `ThreadPoolExecutor` | I/O-bound အလုပ် များစွာ | အလယ်အလတ် | `max_workers` ကို ကန့်သတ်ရန် |
| `multiprocessing.Process` | CPU-bound အလုပ် အနည်းငယ်၊ သီးခြား လုပ်ငန်း | များသည် | `if __name__` guard |
| `multiprocessing.Pool` | CPU-bound အလုပ် အများအပြား | များသည် + pickle | `chunksize` နှင့် ရလဒ် အရွယ်အစား |
| `ProcessPoolExecutor` | အထက်ပါအတိုင်း၊ `Future` API လိုလျှင် | များသည် | `submit()` နှင့် `map()` ၏ အမှား အပြုအမူ |

## 7. မည်သည့် အဆင့်ကို ဘယ်အချိန် သုံးရမည်

```mermaid
flowchart TD
    S["အလုပ်တစ်ခု ရောက်လာသည်"] --> Q0{"အလုပ် တစ်ခုလျှင် မီလီစက္ကန့် ဆယ်ဂဏန်း အောက် လား"}
    Q0 -->|"ဟုတ်သည်"| SEQ["အစဉ်လိုက် လုပ်ခြင်း ပိုကောင်းသည်"]
    Q0 -->|"မဟုတ်"| Q1{"CPU ကို အပြည့် သုံးသလား"}
    Q1 -->|"ဟုတ်သည် (CPU-bound)"| P["multiprocessing / ProcessPoolExecutor"]
    Q1 -->|"မဟုတ် (I/O-bound)"| Q2{"အလုပ် အရေအတွက် များသလား"}
    Q2 -->|"နည်းသည်"| T["threading.Thread"]
    Q2 -->|"များသည်"| E["ThreadPoolExecutor"]
    P --> D["pickle လုပ်နိုင်သည့် function နှင့် ဒေတာ လိုအပ်"]
    P --> C["ရလဒ် ကြီးလျှင် ပြန်မပို့ဘဲ အနှစ်ချုပ် ပို့ရန်"]
    T --> L["မျှဝေ state အတွက် Lock လိုအပ်"]
    E --> L
```

**Figure 5 — thread သို့မဟုတ် process ကို ရွေးချယ်သည့် ဆုံးဖြတ်ချက်**

ပုံရှင်းလင်းချက်။ ပုံသည် ဆုံးဖြတ်ချက် သုံးဆင့်ကို ပြသည်။ ပထမဆင့်တွင်
အလုပ် တစ်ခု၏ အချိန်ကို စစ်သည်။ မီလီစက္ကန့် ဆယ်ဂဏန်း အောက်
ဖြစ်လျှင် concurrency ၏ ကုန်ကျစရိတ်က အကျိုးအမြတ်ထက် ကြီးသည်။
ထို အခြေအနေတွင် အစဉ်လိုက် လုပ်ခြင်း က အကောင်းဆုံး ဖြစ်သည်။
ဒုတိယဆင့်တွင် အလုပ်သည် CPU ကို အပြည့် အသုံးပြုခြင်း ရှိ/မရှိ
စစ်သည်။ CPU-bound ဖြစ်လျှင် process လမ်းကြောင်းသို့ သွားသည်။
ထို လမ်းကြောင်းတွင် သတိပေးချက် နှစ်ခု ပါသည် — function နှင့်
ဒေတာသည် pickle လုပ်နိုင်ရမည်၊ ရလဒ် ကြီးလျှင် အနှစ်ချုပ် ပို့ရမည်။
I/O-bound ဖြစ်လျှင် တတိယဆင့်သို့ ဆက်သွားပြီး အလုပ် အရေအတွက်ကို
စစ်သည်။ အနည်းငယ်သာ ဖြစ်လျှင် `Thread` ကို တိုက်ရိုက် သုံးနိုင်သည်။
အများအပြား ဖြစ်လျှင် thread pool က စီမံခြင်းက ပိုသင့်တော်သည်။
လမ်းကြောင်း နှစ်ခုစလုံးတွင် မျှဝေ state ရှိလျှင် Lock လိုအပ်သည်
ဆိုသည့် သတိပေးချက် ပါသည်။

ဤ ပုံကို အသုံးပြုရာတွင် ပထမ မေးခွန်း၏ အဖြေကို ခန့်မှန်း၍ မရပါ။
အလုပ် တစ်ခုလျှင် ၂ မီလီစက္ကန့် ဖြစ်သည့် အလုပ်တစ်သောင်းကို
process pool ဖြင့် လုပ်လျှင် pickle နှင့် IPC ကုန်ကျစရိတ်က
ထို အချိန်ထက် ကြီးသဖြင့် အကျိုးအမြတ် မရှိနိုင်ပါ။ ထို အခြေအနေတွင်
အလုပ်များကို အုပ်စု ဖွဲ့ပြီး အလုပ် တစ်ခုလျှင် ကြာချိန် တိုးလာအောင်
ပြုလုပ်ခြင်းက ဖြေရှင်းချက် ဖြစ်သည်။

## 8. အမှားများ နှင့် သတိပြုရန်

1. **`join()` ကို မေ့ခြင်း။** main thread သည် မစောင့်ဘဲ ဆက်သွားသဖြင့်
   ရလဒ် မပြည့်စုံဘဲ ရနိုင်သည်။ daemon thread ဖြစ်လျှင် program ပိတ်သည့်အခါ
   အလုပ်လယ်တွင် ရပ်သွားမည်။ `with` pool ကို သုံးလျှင် ဤ အမှား
   ဖြစ်နိုင်ခြေ မရှိပါ။
2. **`if __name__ == "__main__":` မထည့်ခြင်း။** spawn platform တွင် process
   အဆုံးမဲ့ ဖန်တီးခံရမည်။ Linux တွင် အလုပ်ဖြစ်သည့် တိုင် ကုဒ်ကို
   စက်တိုင်းတွင် run နိုင်ရန် guard ကို ထည့်ရမည်။
3. **Lock ကို မေ့ခြင်း။** race condition ဖြစ်သည်။ ရလဒ် မှားသည်ကို
   စမ်းသပ်မှု တစ်ကြိမ်တွင် တွေ့နိုင်ခြင်း မရှိနိုင်ပါ။ ထို့ကြောင့်
   `+ =` ပါသည့် shared state တိုင်းကို lock ဖြင့် ကာကွယ်ရမည်။
4. **Lock နှစ်ခုကို ဆန့်ကျင်ဘက် အစီအစဉ်ဖြင့် ရယူခြင်း။** deadlock ဖြစ်သည်။
   Lock များကို အမြဲ တူညီသည့် အစီအစဉ်ဖြင့် ရယူရမည်။
5. **process အရေအတွက် အလွန်များခြင်း။** process တစ်ခုစီတွင် memory
   သီးခြား လိုသဖြင့် အလွန်များလျှင် memory ကုန်နိုင်သည်။ CPU core
   အရေအတွက်ခန့်သာ ထားရမည်။
6. **thread ထဲမှ exception ကို မဖမ်းခြင်း။** thread ထဲ ဖြစ်သည့် exception
   သည် main thread သို့ အလိုအလျောက် မရောက်ပါ။ `Future.result()` ဖြင့်
   စစ်ရမည်။ သို့မဟုတ် `threading.excepthook` ကို သတ်မှတ်ရမည်။
7. **lock ထဲတွင် ရှည်သည့် အလုပ်ကို လုပ်ခြင်း။** ဥပမာ lock ထဲတွင်
   ကွန်ရက် ခေါ်ခြင်း သို့မဟုတ် ဖိုင် ရေးခြင်း။ ထို အခြေအနေတွင်
   thread များ အလှည့်ကျ စောင့်ရသဖြင့် concurrency ၏ အကျိုးအမြတ်
   ပျောက်သည်။ lock ထဲတွင် ဒေတာ ပြင်ခြင်းသာ လုပ်ရမည်။
8. **thread ရှိသည့် program တွင် `fork` ကို သုံးခြင်း။** child process တွင်
   lock အခြေအနေ ကူးလာပြီး လွှတ်မည့် thread မရှိသဖြင့် deadlock
   ဖြစ်နိုင်သည်။ `spawn` သို့မဟုတ် `forkserver` ကို ရွေးရမည်။
9. **ရလဒ် ကြီးများကို process မှ ပြန်ပို့ခြင်း။** pickle ကုန်ကျစရိတ်က
   တွက်ချက်မှုထက် ကြီးနိုင်သည်။ အနှစ်ချုပ် သို့မဟုတ် ဖိုင် လမ်းကြောင်း
   ကို ပြန်ပို့ရမည်။
10. **တိုင်းတာမှု တစ်ကြိမ်တည်းဖြင့် ဆုံးဖြတ်ခြင်း။** အနည်းဆုံး သုံးကြိမ်
    တိုင်းပြီး အနည်းဆုံး တန်ဖိုးကို ယူရမည်။ ထို့အပြင် wall time နှင့်
    CPU time ကို ခွဲခြားရမည်။
## 9. ကိုယ်တိုင် စစ်ဆေးရန် မေးခွန်း

**၁။ (Beginner) thread နှစ်ခုက CPU အလုပ်ကို တစ်ပြိုင်နက် လုပ်နိုင်သလား။**
မလုပ်နိုင်ပါ။ GIL ကြောင့် bytecode ကို တစ်ကြိမ်လျှင် thread တစ်ခုသာ
run သည်။ process ကို သုံးမှသာ တကယ် တစ်ပြိုင်နက် ဖြစ်သည်။

**၂။ (Beginner) `thread.start()` နှင့် `thread.join()` သည် ဘာကို လုပ်သနည်း။**
`start()` သည် OS thread အသစ် ဖန်တီးပြီး target ကို စrun စေသည်။
`join()` သည် ထို thread ပြီးဆုံးသည်အထိ ခေါ်သူ ကို ရပ်စောင့်စေသည်။
`join()` သည် တန်ဖိုး မပြန်ပါ။

**၃။ (Beginner) ရလဒ် list ထဲတွင် element များ၏ အစီအစဉ်ကို ကြိုတင်
သိနိုင်သလား။** မသိနိုင်ပါ။ thread တစ်ခုစီ၏ ကိုယ်ပိုင် အစီအစဉ်
သာ မှန်သည်။ thread များအကြား ရောနှောမှု အစီအစဉ်ကို OS က
ဆုံးဖြတ်သည်။

**၄။ (Core) I/O-bound အလုပ်အတွက် process ကို သုံးလျှင် ဘာဖြစ်မည်နည်း။**
အလုပ်ဖြစ်သည်။ သို့သော် process ဖန်တီးမှု ကုန်ကျမှု များသဖြင့်
thread ထက် နှေးနိုင်သည်။ ရလဒ်ကို pickle ဖြင့် ပို့ရသဖြင့် ပိုလေးသည်။

**၅။ (Core) `pool.map()` ၏ ရလဒ် အစီအစဉ် ပြောင်းနိုင်သလား။**
မပြောင်းပါ။ ထည့်သည့် အစီအစဉ်အတိုင်း ပြန်ပေးသည်။ မည်သည့် worker က
အရင် ပြီးသည်က အရေးမကြီးပါ။

**၆။ (Core) Lock မပါဘဲ counter သည် အမြဲ မှားသလား။**
မဟုတ်ပါ။ GIL ကြောင့် တစ်ခါတစ်ရံ မှန်နိုင်သည်။ ထို့ကြောင့် မှားခြင်း
သည် အချိန်ပေါ် မူတည်ပြီး ဖြစ်ပေါ်သည်။ ဤသို့ မတည်ငြိမ်သည့် အမှား
သည် ရှာရ ခက်သည်။ အခန်း 3.4 ၏ `Barrier` ဥပမာက ထို အမှားကို
တည်ငြိမ်စွာ ပြသည်။

**၇။ (Advanced) process များအကြား ဒေတာ မျှဝေရန် ဘာလိုအပ်သနည်း။**
`multiprocessing.Queue` သို့မဟုတ် `Pipe` လိုအပ်သည်။ သာမန် global
variable သည် process တစ်ခုစီတွင် သီးခြား ဖြစ်နေမည်။ ပို့သည့်
object သည် pickle လုပ်နိုင်ရမည်။

**၈။ (Advanced) အလုပ် တူညီပြီး ရလဒ် ကြီးလျှင် process pool သည်
အဘယ်ကြောင့် နှေးသနည်း။** ရလဒ် တိုင်းကို pickle လုပ်ပြီး pipe မှ
ပို့ရသည်။ ထို ကုန်ကျစရိတ်သည် တွက်ချက်မှု အချိန်ထက် ကြီးနိုင်သည်။
အခန်း 4.4 တွင် ရလဒ် ၂၄ byte နှင့် ၃.၆ မီဂါဘိုင် ကို နှိုင်းယှဉ်ထားသည်။

**၉။ (Advanced) deadlock ကို မဖြစ်အောင် ဘယ်လို ရေးရမည်နည်း။**
lock များကို အမြဲ တူညီသည့် အစီအစဉ်ဖြင့် ရယူရမည်။ သို့မဟုတ်
lock တစ်ခုတည်းဖြင့် ရနိုင်သည့် ပုံစံသို့ ဒေတာ ဖွဲ့စည်းပုံကို
ပြင်ရမည်။ နောက်ဆုံး နည်းလမ်းအဖြစ် `acquire(timeout=...)` ဖြင့်
အဆုံးမဲ့ ရပ်ခြင်းကို ရှောင်နိုင်သည်။

**၁၀။ (Expert) `time.process_time()` သည် process pool ၏ အလုပ်ကို
အဘယ်ကြောင့် မပြသနည်း။** ထို function သည် လက်ရှိ process ၏ CPU
အချိန်ကို သာ ပြသည်။ process pool ၏ အလုပ်ကို child process များက
လုပ်သဖြင့် ထို အချိန် မပါပါ။ `os.times()` ၏ `children_user` နှင့်
`children_system` ကို ကြည့်ရမည်။

## 10. အနှစ်ချုပ်

thread နှင့် process သည် တူညီသည့် ပန်းတိုင်ကို ရှာသည်။ သို့သော်
အတွင်းပိုင်း မတူပါ။ thread သည် memory ကို မျှဝေပြီး GIL ကို
မျှဝေသည်။ process သည် memory နှင့် GIL ကို ခွဲယူသည်။ ထို
ကွာခြားချက်မှ စည်းမျဉ်းတစ်ခု ထွက်လာသည် — စောင့်ဆိုင်းမှု များလျှင်
thread၊ တွက်ချက်မှု များလျှင် process။

Beginner အဆင့်တွင် `start()` က thread ကို စစေပြီး `join()` က စောင့်သည်ကို
လေ့လာခဲ့သည်။ thread များအကြား အစီအစဉ်ကို ကြိုတင် မသိနိုင်ပါ။
ထို ဒုတိယ အချက်သည် နောက်ပိုင်း အခန်း တစ်ခုလုံး၏ အခြေခံ ဖြစ်သည်။
race condition သည် "အစီအစဉ် မသေချာခြင်း" ၏ အကျိုးဆက် ဖြစ်သည်။
Core အဆင့်တွင် ကိရိယာ ငါးခု — `Thread`၊ `Lock`၊ `ThreadPoolExecutor`၊
`Process` နှင့် `Pool` — ကို လေ့လာခဲ့သည်။ တစ်ခုစီတွင် အသုံးချရန် နေရာ
နှင့် ကုန်ကျစရိတ် ရှိသည်။

Advanced အဆင့်တွင် တိုင်းတာမှု သုံးမျိုး လုပ်ခဲ့သည်။ thread များသည်
CPU-bound အလုပ်တွင် အမြန်မဖြစ်ခြင်း၊ ရလဒ် အရွယ်အစားက
process pool ၏ အမြန်နှုန်းကို ဆုံးဖြတ်ခြင်း၊ lock တစ်ခုတည်းကို
မျှဝေလျှင် thread လေးခု ပိုမမြန်ခြင်း ဖြစ်သည်။ ထို ကိန်းဂဏန်း
သုံးခုသည် "thread က ဘယ်အခါ ရပ်ရမည်" ကို ပြသည်။

Expert အဆင့်တွင် GIL ၏ အပြုအမူကို အတွင်းမှ ကြည့်ခဲ့သည်။
`sleep`၊ ဖိုင် I/O၊ socket၊ lock စောင့်ခြင်း တွင် GIL လွှတ်သည်။
switch interval သည် ၅ မီလီစက္ကန့် ဖြစ်သည်။ `count += 1` သည်
opcode ၁၂ ခု ဖြစ်သဖြင့် atomic မဟုတ်ပါ။ process ဖန်တီးမှုတွင်
fork သည် spawn ထက် ငါးဆ ကျော် မြန်သည်။ chunking က IPC
ကုန်ကျစရိတ်ကို လျော့သည်။

လက်တွေ့ အသုံးချရာတွင် အစီအစဉ် လေးဆင့် လိုက်နာရမည်။
ပထမ — အလုပ် တစ်ခု၏ အချိန်ကို တိုင်းပါ။ ဒုတိယ — စောင့်ဆိုင်းမှု
နှင့် တွက်ချက်မှု အချိုးကို ကြည့်ပါ။ တတိယ — ထို အချိုးအတွက်
မော်ဒယ်ကို ရွေးပါ။ စတုတ္ထ — ရွေးချယ်မှုကို တိုင်းတာပြီး အတည်ပြုပါ။
ဤ အစီအစဉ်သည် ခန့်မှန်းချက်ကို ဖယ်ရှားသည်။ concurrency ၏
အမှားများသည် တိတ်ဆိတ်သဖြင့် ခန့်မှန်းချက်ထက် တိုင်းတာမှုက
ပိုယုံကြည်ထိုက်သည်။

နောက်ဆုံး စည်းမျဉ်း သုံးခုကို မှတ်ထားရမည်။

- shared state ရှိလျှင် Lock ကို အလေ့အကျင့်အဖြစ် ထည့်ပါ။
  "စမ်းသပ်မှု အောင်သည်" ဆိုသည်မှာ "အမှား မရှိ" မဟုတ်ပါ။
- lock နှစ်ခု လိုအပ်လျှင် အစီအစဉ်ကို သတ်မှတ်ပါ။ မဟုတ်လျှင်
  ပုံစံကို ပြန်ဆွဲပါ။
- process ကို ရွေးလျှင် ရလဒ် အရွယ်အစားကို အရင် စဉ်းစားပါ။
  ရလဒ် ကြီးလျှင် အနှစ်ချုပ် ပို့ပါ။
