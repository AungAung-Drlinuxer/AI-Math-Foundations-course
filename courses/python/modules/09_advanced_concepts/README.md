# Module 09 — Advanced Concepts (Iterator, Generator, Decorator)

ဤ module သည် `9-Advance Python Concepts` notebook သုံးခုကို အခြေခံပြီး
data ကို တစ်ခုချင်း စီးဆင်းစေသည့် နည်းလမ်းများ (iterator, generator) နှင့်
function ၏ အပြုအမူကို မူလ code မပြင်ဘဲ ချဲ့ထွင်သည့် နည်းလမ်း (decorator)
ကို သင်ပေးသည်။

## ဖုံးလွှမ်းသည့် အကြောင်းအရာ

- iterable နှင့် iterator ၏ ကွာခြားချက်၊ `iter()`/`next()` နှင့် `StopIteration`။
- `__iter__`/`__next__` ကို ကိုယ်တိုင် အကောင်အထည်ဖော်ပြီး iterator class ရေးခြင်း။
- `yield` ဖြင့် generator function ရေးခြင်း၊ lazy evaluation နှင့် memory သက်သာမှု။
- generator expression နှင့် `itertools.islice` ဖြင့် အဆုံးမရှိ sequence ကို ဖြတ်ခြင်း။
- closure နှင့် decorator၊ `functools.wraps`၊ argument ပါသည့် decorator။
- decorator ဖြင့် logging, retry, memoize ကဲ့သို့ အလုပ်များ ထပ်တိုးခြင်း။

## သင်ခန်းစာ စာရင်း

| အမှတ် | ခေါင်းစဉ် | အဓိက အချက် |
|---|---|---|
| 9.1 | Iterators | `iter()`, `next()`, `StopIteration`, ကိုယ်ပိုင် iterator |
| 9.2 | Generators | `yield`, lazy evaluation, ဖိုင်ကြီး ဖတ်ခြင်း |
| 9.3 | Decorators | closure, `@` syntax, `functools.wraps`, argument ပါသည့် decorator |

## ဖိုင်တစ်ခုစီ၏ အခန်းကဏ္ဍ

- `README.md` — module ၏ မိတ်ဆက်၊ သင်ခန်းစာ စာရင်း၊ run command။
- `explanation.md` — အယူအဆ အပြည့်အစုံ၊ run နိုင်သည့် code နမူနာ၊ mermaid ပုံ ၂ ခု၊
  အမှားများနှင့် self-check မေးခွန်းများ။
- `exercise.md` — ကိုယ်တိုင် ရေးရမည့် လေ့ကျင့်ခန်း ၆ ခု။
- `solution.md` — လေ့ကျင့်ခန်း ၆ ခု၏ အဖြေ၊ ရှင်းလင်းချက်နှင့် မျှော်လင့်ရလဒ်။
- `lab.py` — stdlib သပ်သပ်ရပ်ရပ်ဖြင့် အလိုအလျောက် စစ်ဆေးသည့် lab (exercise ၆ ခု)။

## Run command

```bash
python3 modules/09_advanced_concepts/lab.py
```

lab သည် library အပို မလိုအပ်ပါ။ စစ်ဆေးမှု အားလုံး အောင်လျှင် နောက်ဆုံးလိုင်းတွင်
`[PASS] All 6/6 exercises passed successfully.` ကို ပြပြီး exit code 0 ဖြင့်
ပြီးဆုံးသည်။
