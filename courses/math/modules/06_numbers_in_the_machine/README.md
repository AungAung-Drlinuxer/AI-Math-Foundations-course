# Module 06 — Numbers in the Machine (စက်ထဲက ကိန်းများ)

> Source lessons — 10 Numerical Methods · 13 Numerical Stability။
> Type — Build (lessons ၂ ခု ကို ပေါင်းစပ်)။ Lab — ၄ exercise။

![softmax overflow](../../images/ch06_softmax_overflow.svg)

*Figure — $\exp(z)$ သည် ကြီးမားသော logits များတွင် ဘယ်လိုပြိုလဲသွားပြီး max-subtraction က ဘယ်လိုကယ်သည်ကို ပြသည့် plate။*

## ရည်ရွယ်ချက်

Tensor ၏ rank၊ shape၊ axis နှင့် dtype ကို ဖတ်တတ်စေရန် နှင့် broadcasting စည်းမျဉ်းကို အလိုအလျောက်
တွက်နိုင်စေရန် ဖြစ်သည်။ Floating point ၏ ကန့်သတ်ချက်များ (rounding၊ overflow၊ cancellation) ကို
လက်တွေ့မြင်ပြီး stable softmax၊ log-sum-exp နှင့် Kahan summation ကို ကိုယ်တိုင်ရေးနိုင်ရမည်။

## လိုအပ်ချက် (Prerequisites)

- Module 00 — `log`, `exp`၊ Python list
- Module 01 — matrix multiply၊ transpose
- Module 04 — softmax၊ cross-entropy

## အကြောင်းအရာ စာရင်း

| အစဉ် | အကြောင်းအရာ | အကျဉ်းချုပ် |
|---|---|---|
| 1 | Tensor — rank၊ shape၊ axis၊ dtype | scalar → vector → matrix → tensor |
| 2 | Operations | element-wise၊ reshape၊ transpose၊ matmul၊ reduction |
| 3 | Broadcasting | ညာဘက်မှ စီ၍ dim တူခြင်း သို့မဟုတ် 1 ဆွဲဆန့်ခြင်း |
| 4 | Memory နှင့် FLOPs | element count = shape များ၏ ထုတ်ကုန် |
| 5 | Floating point | IEEE 754 sign/exponent/mantissa၊ float16/32/64 |
| 6 | Stability | overflow၊ underflow၊ catastrophic cancellation၊ Kahan summation |
| 7 | Softmax stability | max-subtraction၊ log-sum-exp identity |
| 8 | Mixed precision | fp16 + loss scaling၊ bf16 |

## Exercise ၄ ခု

| # | Exercise | တစ်လိုင်း ရည်ရွယ်ချက် |
|---|---|---|
| 1 | `shape_rules` | broadcast `(2,3) + (3,) → (2,3)` နှင့် matmul `(2,3) × (3,4) → (2,4)` စစ်ခြင်း |
| 2 | `stable_softmax` | $\operatorname{softmax}([1000, 999, 998])$ → `[0.6652, 0.2447, 0.0900]` စစ်ခြင်း |
| 3 | `logsumexp_identity` | `logsumexp([1000,999,998]) == 1000 + log(1 + e⁻¹ + e⁻²)` စစ်ခြင်း |
| 4 | `kahan_sum` | `0.1` ကို ၁,၀၀၀,၀၀၀ ကြိမ်ပေါင်း၍ naive နှင့် Kahan ကို နှိုင်းယှဉ်ခြင်း |

## ဖိုင်စာရင်း

| ဖိုင် | အလုပ်တာဝန် |
|---|---|
| `README.md` | ဤဖိုင် |
| `explanation.md` | အဓိက သင်ခန်းစာ |
| `exercise.md` | Exercise ၄ ခု |
| `solution.md` | အဖြေ ၄ ခု (တကယ် run ရလဒ်နှင့်တကွ) |
| `lab.py` | Offline lab |

## Lab ကို run ခြင်း

```bash
python3 modules/06_numbers_in_the_machine/lab.py
python3 run_all_labs.py --module 06 --verbose
```

## အရေးကြီး

ဤ course ၏ သမိုင်းအချက်များနှင့် သင်္ချာဖော်ပြချက်များကို စစ်ဆေးထားသည်။ သို့သော် library version နှင့် API များသည်
ပြောင်းလဲနိုင်သဖြင့် run မီ မိမိ version ၏ official documentation ကို စစ်ပါ။
