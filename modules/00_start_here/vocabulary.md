# Module 00 — Vocabulary

ဤ module တွင် သုံးထားသည့် technical term များကို English အတိုင်းထားပြီး မြန်မာလို အတိုချုပ် ရှင်းပြထားသည်။
ပထမအကြိမ် တွေ့သည့်နေရာကို ညာဘက်ကော်လံတွင် ဖော်ပြထားသည်။

| Term | မြန်မာ ရှင်းလင်းချက် | တွေ့ရသည့်နေရာ |
|---|---|---|
| **Variable** | ကိန်းတစ်ခုကို ယာယီအမည်ဖြင့် သိမ်းထားခြင်း။ `x = 3` ဆိုလျှင် `x` သည် ၃ ကို ကိုယ်စားပြုသည်။ | Module 00 · Mathematical Foundation |
| **Function** | input တစ်ခုထည့်လျှင် output တစ်ခုပေးသည့် စည်းမျဉ်း။ `f(x) = 2x + 1` တွင် 3 ထည့်လျှင် 7 ထွက်သည်။ | Module 00 · Intuitive Explanation |
| **Slope** | x တစ်ယူနစ်တိုးလျှင် y မည်မျှပြောင်းသည်ကို ပြသည့်နှုန်း။ `(f(3) − f(1)) / (3 − 1)` ဖြင့် တွက်သည်။ | Module 00 · Step-by-Step ဥပမာ ၁ |
| **Sigma (Σ)** | ကိန်းများကို အားလုံးပေါင်းပါဟု ဆိုသည့် အတိုကောက်သင်္ကေတ။ အပေါ်ခြေ limit အထိ ပါဝင်တွက်သည်။ | Module 00 · Mathematical Foundation |
| **Logarithm (log)** | ဘယ်ပါဝါထည့်လျှင် ဤကိန်းရမည်နည်းဟူသော မေးခွန်း၏အဖြေ။ `log₂ 8 = 3`။ | Module 00 · Intuitive Explanation |
| **Natural log (ln)** | base `e ≈ 2.71828` ရှိသော logarithm။ Python တွင် `math.log(x)`။ ML တွင် အများဆုံးသုံးသည်။ | Module 00 · Mathematical Foundation |
| **exp** | logarithm ၏ Inverse။ `exp(ln 5) = 5`။ softmax တွင် တွေ့ရသည်။ | Module 00 · Mathematical Foundation |
| **Set နှင့် ∈** | ထပ်မနေသော အရာများ၏ အဖွဲ့။ `2 ∈ {1, 2, 3}` သည် 2 သည် ထိုအဖွဲ့ထဲတွင် ပါဝင်သည်ဟု ဖတ်သည်။ | Module 00 · Mathematical Foundation |
| **ℝⁿ** | ကိန်းမှန် n ခုပါသော ကိန်းစာရင်းများ၏ အဖွဲ့။ `[3, 4] ∈ ℝ²`။ | Module 00 · Mathematical Foundation |
| **Vector** | ဦးတည်ချက်တစ်ခုစီအတွက် ဘယ်လောက်ကို ဖော်ပြသည့် ကိန်းစာရင်း။ Python တွင် list ဖြင့်ရေးသည်။ | Module 00 · Intuitive Explanation |
| **Matrix** | row m ခု၊ column n ခုပါသော ကိန်းဇယား။ `A ∈ ℝᵐˣⁿ`။ | Module 00 · Mathematical Foundation |
| **Loss (ဆုံးရှုံးမှု)** | model မည်မျှမှားနေသည်ကို ကိန်းတစ်ခုဖြင့် ဖော်ပြခြင်း။ `L = −Σ y log ŷ`။ | Module 00 · AI Connection |
| **Gradient (∂L/∂W)** | Weight ပြောင်းလျှင် Loss မည်မျှပြောင်းသည်ကို ပြသည့် ဦးတည်ချက်။ | Module 00 · AI Connection |
| **Learning rate (η)** | Weight ပြင်သည့်အခါ တစ်ဆင့်ချင်း မည်မျှရွှေ့မည်ကို သတ်မှတ်သည့် ကိန်း။ | Module 00 · AI Connection |
| **Softmax** | score များကို ပေါင်းလျှင် 1 ဖြစ်သော probability များအဖြစ် ပြောင်းခြင်း။ | Module 00 · AI Connection |
| **One-hot label** | မှန်ကန်သော class နေရာတွင် 1၊ ကျန်နေရာများတွင် 0 ရှိသော label။ `[1, 0, 0]`။ | Module 00 · Step-by-Step ဥပမာ ၄ |
| **Index** | စာရင်းထဲမှ နေရာပြအမည်။ သင်္ချာတွင် 1 မှစပြီး Python တွင် 0 မှစသည်။ | Module 00 · သတိထားရမည့်အချက်များ |
| **assert** | ရှေ့က အချက်မှန်ကြောင်း စစ်သည့် Python command။ မမှန်လျှင် AssertionError ဖြင့်ရပ်သည်။ | Module 00 · Python Implementation |

ဝေါဟာရများကို `WRITING_RULES.md` ၏ သတ်မှတ်ချက်နှင့်အညီ သုံးထားသည်။
