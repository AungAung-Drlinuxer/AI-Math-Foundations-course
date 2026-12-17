# Module 03 — Exercises

ဤ exercise ၄ ခုသည် [lab.py](lab.py) ၏ `exercise_1` … `exercise_4` function များနှင့် တစ်ခုချင်း ကိုက်ညီသည်။ Standard library သာ သုံးရမည်။ အဖြေများကို [solution.md](solution.md) တွင် ကြည့်နိုင်သည်။

## Exercise 1 — sigmoid_and_logloss

**ရည်ရွယ်ချက်** — Numerically stable sigmoid function နှင့် binary cross-entropy Loss (ဆုံးရှုံးမှု) ကို သုညမှ implement လုပ်ရန်။

**ပေးထားသည့် data** — `z` တန်ဖိုးများ `-1000, -50, -1, 0, 1, 50, 1000` နှင့် prediction အတွဲများ `[1, 0]` label အတွက် `[0.5, 0.5]`, `[1−1e-12, 1e-12]`, `[1e-12, 1−1e-12]`။

**implement လုပ်ရမည့်အရာ**

1. `sigmoid(z)` — `z` ကို ±500 အတွင်း clamp ပြီး `1/(1+e^-z)` တွက်သည်။
2. `bce_loss(y_true, probs)` — probability ကို `1e-15` ဖြင့် clip ပြီး `−(1/n)Σ(y log p + (1−y) log(1−p))` တွက်သည်။

**အောင်မြင်မှုကို စစ်သည့် နည်းလမ်း** — `sigmoid(0) == 0.5`၊ sigmoid output အားလုံး `[0, 1]` အတွင်း၊ `p=0.5` တွင် loss သည် `ln 2` နှင့် `1e-12` အတွင်း တူညီ၊ မှန်ကန်သော prediction ၏ loss သည် `1e-10` အောက်၊ ယုံကြည်စွာ မှားယွင်းသော prediction ၏ loss သည် 20 အထက် ဖြစ်ရမည်။ Lab ၏ assert များက ဤအချက်များကို စစ်ဆေးသည်။

## Exercise 2 — logistic_gradient_step

**ရည်ရွယ်ချက်** — Gradient descent တစ်ဆင့်တည်း၏ သက်ရောက်မှုကို တွက်ချက်၍ နားလည်ရန်။

**ပေးထားသည့် data** — 1D dataset `X = [[1], [2], [3], [4]]`, `y = [0, 0, 1, 1]`, starting `w = 0, b = 0`, learning rate `0.5`။

**implement လုပ်ရမည့်အရာ**

1. Forward pass ဖြင့် probability နှင့် loss ကို တွက်သည်။
2. `dw = (1/n)Σ(p−y)x`, `db = (1/n)Σ(p−y)` ကို တွက်သည်။
3. `w −= lr·dw`, `b −= lr·db` update ပြုလုပ်ပြီး loss အသစ် တွက်သည်။

**အောင်မြင်မှုကို စစ်သည့် နည်းလမ်း** — ဤ data တွင် `dw = −0.5`, `db = 0` ဖြစ်ရမည် (လက်ဖြင့် တွက်နိုင်သည် — စမှတ်တွင် `p=0.5` ဖြစ်သောကြောင့်)။ Update ပြီးနောက် loss သည် update မပြုမီ loss ထက် ငယ်ရမည်။

## Exercise 3 — train_logistic_separable

**ရည်ရွယ်ချက်** — Linearly separable data ပေါ်တွင် logistic regression အပြည့်အစုံ သင်ယူရန်။

**ပေးထားသည့် data** — `random.Random(42)` ဖြင့် class 0 center (2, 2)၊ class 1 center (5, 5)၊ standard deviation 1 ရှိ sample ၂၀၀ ခု (class တစ်ခုလျှင် ၁၀၀)၊ shuffle ပြီးသား။

**implement လုပ်ရမည့်အရာ**

1. Full-batch gradient descent loop — step ၅၀၀၊ learning rate 0.1။
2. Step တိုင်းတွင် gradient ပေါင်းပြီး Weight (အလေးချိန်တန်ဖိုး) နှင့် bias update လုပ်သည်။
3. Loss history မှတ်တမ်းတင်ပြီး နောက်ဆုံး accuracy တွက်သည်။

**အောင်မြင်မှုကို စစ်သည့် နည်းလမ်း** — Train accuracy ≥ 0.9 ဖြစ်ရမည်။ Loss history ၏ နောက်ဆုံးတန်ဖိုးသည် ပထမတန်ဖိုးထက် ငယ်ရမည်။ Lab တွင် accuracy 0.9850 ရရှိသည်။

## Exercise 4 — decision_boundary_threshold

**ရည်ရွယ်ချက်** — Decision boundary ၏ သဘောတရားနှင့် threshold tuning ၏ precision/recall tradeoff ကို လက်တွေ့ ပြသရန်။

**ပေးထားသည့် data** — `random.Random(42)` ဖြင့် class 0 center (2, 2)၊ class 1 center (4, 4)၊ standard deviation 1.5 ရှိ sample ၂၀၀ ခု၊ 80/20 split။ (Center နီး၍ noise များသဖြင့် class များ ထပ်နေသည်။)

**implement လုပ်ရမည့်အရာ**

1. Train set ပေါ်တွင် step ၅၀၀ သင်ယူသည်။
2. Test point တိုင်းအတွက် prediction သည် `w·x + b` ၏ sign နှင့် ကိုက်ညီကြောင်း စစ်သည်။
3. Threshold 0.3, 0.5, 0.7 တို့တွင် precision, recall, F1 တွက်၍ ဇယား ထုတ်သည်။

**အောင်မြင်မှုကို စစ်သည့် နည်းလမ်း** — Threshold တိုးလျှင် recall သည် မတိုးရ (ကျဆင်း သို့မဟုတ် တူညီ)။ ဤ data တွင် threshold 0.7 ၏ precision သည် 0.3 ၏ precision ထက် မငယ်ရ။ Tradeoff သည် မြင်သာရမည် — recall ကျဆင်းခြင်း သို့မဟုတ် precision တိုးတက်ခြင်း အနည်းဆုံး တစ်ခု ဖြစ်ပေါ်ရမည်။