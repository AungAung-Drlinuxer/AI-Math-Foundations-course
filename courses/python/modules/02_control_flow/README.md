# Module 02 — Control Flow

ဤ module သည် program ၏ ဆုံးဖြတ်ချက် နှင့် ထပ်ခါ လုပ်ဆောင်မှုကို
ဖုံးလွှမ်းသည်။ truthiness မှ စပြီး `if / elif / else` အစီအစဉ်၊ nested
condition၊ ternary expression၊ `for` နှင့် `range`၊ `while` နှင့်
accumulator၊ `break` / `continue` / `pass`၊ loop `else` နှင့် nested loop
အထိ အဆင့်လိုက် တင်ပြထားသည်။ နောက်ဆုံးတွင် off-by-one နှင့် infinite
loop ကဲ့သို့ အဖြစ်အများဆုံး အမှားများကို ခွဲခြားပြထားသည်။

## ဤ module ပြီးဆုံးလျှင် လုပ်နိုင်လာမည့် အရာများ

- တန်ဖိုး တစ်ခုသည် မှန် သို့မဟုတ် မှား ဖြစ်ကြောင်းကို truthiness
  ဖြင့် ဆုံးဖြတ်နိုင်မည်။
- `if / elif / else` ကို အစီအစဉ် မှန်ကန်စွာ စီနိုင်မည်။
- အဆင့် နှစ်ခု လိုအပ်သည့် ဆုံးဖြတ်ချက်ကို nested condition ဖြင့်
  ရေးနိုင်မည်။
- `range(start, stop, step)` ၏ နယ်စပ်ကို တိတိကျကျ ခန့်မှန်းနိုင်မည်။
- `while` loop ဖြင့် accumulator တည်ဆောက်နိုင်မည်။
- `break`, `continue`, loop `else` တို့ကို ရည်ရွယ်ချက်နှင့် အံကိုက်
  ရွေးချယ်နိုင်မည်။
- nested loop ဖြင့် ဇယား နှင့် ပုံစံများ ဆောက်နိုင်မည်။

## သင်ခန်းစာ စာရင်း

1. ပြဿနာ — အခြေအနေအလိုက် မလုပ်နိုင်ခြင်း
2. Truthiness — တန်ဖိုးတိုင်း အခြေအနေ အဖြစ် အသုံးပြုခြင်း
3. `if / elif / else` နှင့် အစီအစဉ်၏ အရေးပါမှု
4. Nested condition နှင့် ternary expression
5. `for` loop နှင့် `range` ၏ နယ်စပ်
6. `while` loop နှင့် accumulator
7. `break`, `continue`, `pass`, loop `else`
8. Nested loop
9. သတိပြုရန် အချက်များ နှင့် ကိုယ်တိုင် စစ်ဆေးရန် မေးခွန်း

## ဖိုင်တစ်ခုစီ၏ အခန်းကဏ္ဍ

| ဖိုင် | အခန်းကဏ္ဍ |
|---|---|
| `README.md` | module ၏ ရည်မှန်းချက်၊ သင်ခန်းစာ စာရင်း၊ run command |
| `explanation.md` | အယူအဆ ရှင်းလင်းချက်၊ ဇယား၊ mermaid ပုံ နှစ်ခု၊ run နိုင်သည့် code |
| `exercise.md` | ကိုယ်တိုင် ရေးရမည့် လေ့ကျင့်ခန်း ခြောက်ခု |
| `solution.md` | လေ့ကျင့်ခန်း တစ်ခုစီ၏ အဖြေ နှင့် ရှင်းလင်းချက် |
| `lab.py` | စမ်းသပ်မှု အလိုအလျောက် run သည့် script |

## Run လုပ်ခြင်း

```bash
python3 modules/02_control_flow/lab.py
```

lab သည် လေ့ကျင့်ခန်း တစ်ခုစီကို စမ်းသပ်ပြီး အောင်မြင်လျှင်
`[PASS]` လိုင်း ခြောက်လိုင်း နှင့် အဆုံးသတ် လိုင်း တစ်လိုင်း ထုတ်သည်။
မအောင်မြင်လျှင် `AssertionError` ဖြင့် ရပ်တန့်သည်။

## လိုအပ်ချက်

- Python 3.12
- ပြင်ပ package မလိုပါ။ standard library သာ သုံးထားသည်။
