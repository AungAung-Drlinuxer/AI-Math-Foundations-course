# Module 16 — Multithreading နှင့် Multiprocessing

ဤ module တွင် program တစ်ခုက အလုပ်များကို တစ်ပြိုင်နက် လုပ်ဆောင်သည့်
နည်းလမ်း နှစ်မျိုးကို လေ့လာသည်။ thread သည် မျှဝေ memory ဖြင့်
စောင့်ဆိုင်းမှု များသည့် အလုပ်အတွက် သင့်တော်သည်။ process သည် memory
သီးခြား ဖြင့် CPU ကို အပြည့် အသုံးပြုသည့် အလုပ်အတွက် သင့်တော်သည်။
GIL ၏ အခန်းကဏ္ဍက ဤရွေးချယ်မှုကို အဆုံးအဖြတ် ပေးသည်။

## ဤ module ပြီးဆုံးလျှင် လုပ်နိုင်လာမည့် အရာများ

- concurrency နှင့် parallelism ကို ခွဲခြားပြီး မိမိ အလုပ်အတွက်
  မည်သည့် နည်းလမ်း သင့်တော်သည်ကို ဆုံးဖြတ်နိုင်ခြင်း။
- `threading.Thread` ဖြင့် thread ဖန်တီးခြင်း၊ `start()`/`join()` ဖြင့်
  စီမံခြင်း။
- `threading.Lock` ဖြင့် shared state ကို race condition မှ ကာကွယ်ခြင်း။
- `ThreadPoolExecutor` ဖြင့် အလုပ်များကို အစုလိုက် ခွဲဝေခြင်း။
- `multiprocessing.Process` နှင့် `Pool` ဖြင့် CPU-bound အလုပ်ကို
  core အများအပြားသို့ ဖြန့်ခြင်း။
- GIL ကြောင့် thread များက CPU အလုပ်တွင် အမြန်မဖြစ်ခြင်းကို
  တိုင်းတာပြခြင်း။

## သင်ခန်းစာ စာရင်း

1. concurrency နှင့် parallelism — အခြေခံ သဘောတရား။
2. thread နှင့် process ၏ ကွာခြားချက် နှိုင်းယှဉ်ဇယား။
3. `threading.Thread`၊ `join()`၊ `is_alive()`။
4. shared state၊ race condition နှင့် `Lock`။
5. `ThreadPoolExecutor` နှင့် `Future`။
6. GIL ၏ အခန်းကဏ္ဍ နှင့် CPU-bound တိုင်းတာမှု။
7. `multiprocessing` — `Process`၊ `Pool`၊ `map`၊ pickle လိုအပ်ချက်။

## ဖိုင်တစ်ခုစီ၏ အခန်းကဏ္ဍ

| ဖိုင် | အကြောင်းအရာ |
|---|---|
| `README.md` | ဤမိတ်ဆက် နှင့် လမ်းညွှန် |
| `explanation.md` | သီအိုရီ၊ ဥပမာ ကုဒ်၊ ပုံ ငါးခု နှင့် self-check မေးခွန်းများ |
| `exercise.md` | လေ့ကျင့်ခန်း ခြောက်ခု၏ လိုအပ်ချက်များ |
| `solution.md` | လေ့ကျင့်ခန်း တစ်ခုစီ၏ အဖြေ၊ ရှင်းလင်းချက် နှင့် မျှော်လင့်ရလဒ် |
| `lab.py` | thread၊ Lock နှင့် process pool ကို စမ်းသပ်သည့် ကုဒ် |

## Run လုပ်ခြင်း

```bash
python3 modules/16_concurrency/lab.py
```

မျှော်လင့်ရသည့် နောက်ဆုံးလိုင်း —

```text
[PASS] All 6/6 exercises passed successfully.
```

`lab.py` သည် စက္ကန့် တန်ဖိုးများကို print မလုပ်သဖြင့် run တိုင်း output
တူညီသည်။ မည်သည့် ပြင်ပ package မှ မလိုအပ်ပါ။
