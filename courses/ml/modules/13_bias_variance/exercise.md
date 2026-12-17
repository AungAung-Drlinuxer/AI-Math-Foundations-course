# Exercise — Module 13: Bias-Variance Tradeoff

ဤ exercise ၄ ခုသည် `lab.py` ထဲရှိ `exercise_1` … `exercise_4` function များနှင့် တိုက်ရိုက် သက်ဆိုင်သည်။ Course root (`courses/ml`) မှ `python3 modules/13_bias_variance/lab.py` ဖြင့် run ရမည်။ Standard library သာ သုံးရမည်ဖြစ်ပြီး random source အားလုံးသည် `random.Random(42)` (သို့မဟုတ် သတ်မှတ်ထားသော derived seed) ဖြစ်ရမည်။

## Exercise 1 — bias_variance_decomposition

**ရည်ရွယ်ချက် —** Squared loss အောက်ရှိ expected error ကို bias² နှင့် variance အဖြစ် တိတိကျကျ ခွဲခြားနိုင်ကြောင်း လက်တွေ့ သက်သေပြရန်။

**ပေးထားသော data —** True function $f(x) = \sin(1.5x) + 0.5x$၊ `noise_std=0.5`၊ training set size 30၊ interior test grid $[-2.5, 2.5]$ (point ၅၁ ခု)။ Fresh training set ၂၀၀ ကို `random.Random(42)` ဖြင့် ထုတ်ရမည်။

**အကောင်အထည်ဖော်ရမည့်အရာ —**
1. Training set တစ်ခုချင်းစီအတွက် degree 1, 3, 5 polynomial ကို normal equation $(X^T X + \lambda I) w = X^T y$ ဖြင့် fit လုပ်ရမည် (Gaussian elimination ကိုယ်တိုင်ရေး၊ $\lambda = 10^{-8}$ jitter၊ intercept unpenalized)။
2. Test grid ပေါ်ရှိ prediction ၂၀၀ စုမှ `mean_pred`၊ `bias_sq`၊ `variance`၊ `total_error` တွက်ရမည်။
3. Degree တစ်ခုချင်းစီအတွက် `total_error == bias_sq + variance` identity ကို tolerance `1e-9` အတွင်း assert ဖြင့် စစ်ရမည်။

**အောင်မြင်မှုကို စစ်သည့် နည်းလမ်း —** Identity သည် degree သုံးခုလုံးအတွက် ကျရမည်။ Degree 1 ၏ bias² သည် degree 5 ထက် ကြီးရမည်ဖြစ်ပြီး degree 5 ၏ variance သည် degree 1 ထက် ကြီးရမည်။ `[OK] exercise_1` လိုင်း print ရမည်။

## Exercise 2 — polynomial_degree_sweep

**ရည်ရွယ်ချက် —** Noisy sine data ပေါ်တွင် degree 1/3/15 ၏ train/test error curve ကို ထုတ်ပြီး U-shaped tradeoff ကို ပြရန်။

**ပေးထားသော data —** Run ၁၀ ကြိမ်၊ run တိုင်းတွင် training point ၃၀ နှင့် held-out test point ၂၀၀ ကို fresh ထုတ်ရမည် (`random.Random(42)` တစ်ခုတည်း ဆက်သုံး)။

**အကောင်အထည်ဖော်ရမည့်အရာ —**
1. Degree 1, 3, 15 တစ်ခုချင်းစီအတွက် fit လုပ်ပြီး train MSE နှင့် test MSE မှတ်ရမည်။
2. Run ၁၀ ကြိမ်၏ ပျမ်းမျှယူရမည်။
3. Training error သည် degree တိုးလျှင် ဆင်းရမည် (`tr[1] > tr[3] > tr[15]`)။ Test error သည် U-shape ဖြစ်ရမည် (`te[3] < te[1]` နှင့် `te[3] < te[15]`)။ Degree 15 ၏ gap သည် degree 3 ထက် ကြီးရမည်။

**အောင်မြင်မှုကို စစ်သည့် နည်းလမ်း —** Assert အားလုံး ကျပြီး `[OK] exercise_2` လိုင်း print ရမည်။ Degree 15 ၏ test MSE သည် training MSE ထက် အဆများစွာ ကြီးနေသည်ကို output တွင် မြင်ရမည်။

## Exercise 3 — regularization_path

**ရည်ရွယ်ချက် —** Degree 15 ကို ပုံသေထားပြီး Ridge lambda တိုးလာလျှင် weight norm ကျုံ့ကြောင်းနှင့် test error ၏ U-shape ကို ပြရန်။

**ပေးထားသော data —** Training set ၃၀ (`random.Random(42)`)၊ test set ၄၀၀ (`random.Random(123)`)၊ lambda list `[0.001, 0.01, 0.1, 1.0, 10.0, 100.0]`။

**အကောင်အထည်ဖော်ရမည့်အရာ —**
1. Lambda တစ်ခုချင်းစီအတွက် ridge fit လုပ်ရမည်။
2. Intercept မှလွဲ၍ coefficient များ၏ L2 norm `||w||` နှင့် test MSE တွက်ရမည်။
3. Norm သည် lambda တိုးလျှင် strictly monotonic ကျရမည်။ Best lambda သည် list ၏ အစွန်း မဟုတ်ဘဲ အလယ်တွင် ရှိရမည် (interior optimum)။

**အောင်မြင်မှုကို စစ်သည့် နည်းလမ်း —** Norm monotonicity assert နှင့် interior-optimum assert ကျပြီး `[OK] exercise_3` print ရမည်။

## Exercise 4 — learning_curve_sizes

**ရည်ရွယ်ချက် —** Training size တိုးလာလျှင် high-bias model နှင့် high-variance model ၏ learning curve ပုံစံ ကွာခြားကြောင်း ပြရန်။

**ပေးထားသော data —** Sizes `[20, 40, 80, 160]`၊ size တစ်ခုချင်းစီအတွက် run ၈ ကြိမ်၊ fixed test set ၃၀၀ (`random.Random(7)`)၊ training data ကို `random.Random(42)` ဖြင့် ဆက်ထုတ်။

**အကောင်အထည်ဖော်ရမည့်အရာ —**
1. Degree 1 (high bias) နှင့် degree 15 (high variance) အတွက် size တစ်ခုချင်းစီ၌ train/test MSE ပျမ်းမျှယူရမည်။
2. Degree 15 ၏ gap သည် size အကြီးဆုံးတွင် သိသိသာသာ ကျုံ့ရမည်ဖြစ်ပြီး test error ဆင်းရမည်။
3. Degree 1 ၏ gap သည် သေးငယ်ဆဲ (0.3 အောက်) ဖြစ်ပြီး test error သည် မြင့်ဆဲ (0.6 အထက်) ဖြစ်ရမည် — data ပိုယူ၍ မရကြောင်း လက္ခဏာ။

**အောင်မြင်မှုကို စစ်သည့် နည်းလမ်း —** Signature assert နှစ်မျိုးလုံး ကျပြီး `[OK] exercise_4` print ရမည်။ နောက်ဆုံးတွင် `[PASS] All 4/4 exercises passed successfully.` ပေါ်ရမည်။
