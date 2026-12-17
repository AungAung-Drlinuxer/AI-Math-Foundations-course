# Module 15 — Exercises (Handling Imbalanced Data)

Lab ဖိုင် — [`lab.py`](lab.py)။ Course root (`courses/ml`) မှ `python3 modules/15_imbalanced_data/lab.py` ဖြင့် run ရမည်။ Exercise တိုင်းသည် standard library သာ သုံးပြီး `random.Random(42)` ဖြင့် deterministic ဖြစ်ရမည်။ အဖြေများကို [`solution.md`](solution.md) တွင် ကြည့်နိုင်သည်။

## Exercise 1 — class_weights_loss

**ရည်ရွယ်ချက်** — Class weights သည် minority class ၏ loss influence ကို မြှင့်တင်ပုံကို သုညမှ သက်သေပြရန်။

**ပေးထားသော ဒေတာ** — `random.Random(42)` ဖြင့် ထုတ်သော toy set — majority (y=0) ၄၀ ခုကို `gauss(0.0, 0.8)`၊ minority (y=1) ၅ ခုကို `gauss(1.0, 0.4)`။

**လုပ်ဆောင်ရမည့်အချက်များ**

၁။ Balanced class weights ကို `w_class = n_samples / (2 * n_class)` ဖြင့် တွက်ပါ — negative အတွက် 0.5625၊ positive အတွက် 4.5 ရမည်။
၂။ Weighted cross-entropy loss `weighted_loss = -sum(w_i * [y_i*log(p_i) + (1-y_i)*log(1-p_i)])` ကို implement လုပ်ပါ။ p = 0.5 (w=0, b=0) တွင် minority ၏ loss share သည် 0.5 ဖြစ်ကြောင်း စစ်ပါ။
၃။ Logistic regression ကို gradient descent ဖြင့် weights ပါ/မပါ နှစ်မျိုး train လုပ်ပါ (lr=0.2, epochs=400)။
၄။ Threshold 0.5 တွင် recall နှစ်ခုကို တွက်ပြီး weighted model ၏ recall သည် မလျော့ကြောင်းနှင့် weighted loss ပိုနိမ့်ကြောင်း assert ဖြင့် စစ်ပါ။

**အောင်မြင်မှုကို စစ်သည့် နည်းလမ်း** — Minority loss share = 0.5 (±1e-9)၊ weight ratio = count ratio ၏ ပြောင်းပြန်၊ weighted recall ≥ unweighted recall၊ weighted training ၏ weighted loss သည် unweighted ထက် ငယ်။ အားလုံး pass လျှင် `[OK] exercise_1` print ဖြစ်သည်။

## Exercise 2 — smote_from_scratch

**ရည်ရွယ်ချက်** — SMOTE ၏ interpolation ကို သုညမှ implement လုပ်ပြီး synthetic point များသည် minority segment ပေါ်တွင်သာ ရှိကြောင်း သက်သေပြရန်။

**ပေးထားသော ဒေတာ** — Minority point ၅ ခု — `[(1.0, 2.0), (1.5, 2.5), (2.0, 1.5), (2.5, 2.0), (1.2, 1.8)]`။ k = 3။

**လုပ်ဆောင်ရမည့်အချက်များ**

၁။ Euclidean distance function ရေးပါ။
၂။ Minority point တစ်ခုချင်းအတွက် အခြား minority point များထဲမှ k=3 nearest neighbors ရှာပါ။
၃။ Neighbor တစ်ခုကို `rng.randrange(k)` ဖြင့် ရွေးပြီး `t = rng.random()` ဖြင့် `new = x + t * (neighbor - x)` ကို feature အလိုက် တွက်ပါ။
၄။ Synthetic point တိုင်းအတွက် `dist(x, new) + dist(new, neighbor) == dist(x, neighbor)` (±1e-9) ဖြစ်ကြောင်း — segment ပေါ်ရှိကြောင်း — assert ဖြင့် စစ်ပါ။ မူရင်း point နှင့် မတူကြောင်းလည်း စစ်ပါ။

**အောင်မြင်မှုကို စစ်သည့် နည်းလမ်း** — Synthetic point ၅ ခု ထွက်ရမည်၊ အားလုံး segment ပေါ်တွင် ရှိရမည်၊ မည်သည့် point မျှ မူရင်း၏ ကူးယူချက် မဟုတ်ရ။ Pass လျှင် `[OK] exercise_2` print ဖြစ်သည်။

## Exercise 3 — threshold_moving_cost

**ရည်ရွယ်ချက်** — Cost-sensitive learning ၏ cost matrix ဖြင့် threshold sweep လုပ်ပြီး လက်ဖြင့် တွက်ထားသော optimum နှင့် တိုက်ရန်။

**ပေးထားသော ဒေတာ** — Label ၁၀ ခု — `y_true = [1, 1, 1, 0, 0, 0, 0, 0, 0, 0]`၊ probability — `[0.90, 0.60, 0.35, 0.40, 0.30, 0.20, 0.15, 0.10, 0.05, 0.02]`။ Cost matrix — `C_FN = 100`, `C_FP = 1`။

**လုပ်ဆောင်ရမည့်အချက်များ**

၁။ Threshold တစ်ခုအတွက် `total_cost = FP * C_FP + FN * C_FN` တွက်သော function ရေးပါ (p ≥ threshold ဖြစ်လျှင် positive ဟု ခန့်မှန်းပါ)။
၂။ Threshold ကို 0.05 မှ 0.95 အထိ 0.05 အဆင့်ဖြင့် sweep လုပ်ပြီး cost အနည်းဆုံး threshold ရွေးပါ။
၃။ လက်ဖြင့် တွက်ထားသော optimum — threshold 0.35 တွင် positive ၃ ခုလုံး ဖမ်းမိပြီး 0.40 negative တစ်ခုသာ false alarm ဖြစ်၍ cost = 1 — နှင့် assert ဖြင့် တိုက်ပါ။
၄။ Default threshold 0.5 ၏ cost = 100 ဖြစ်ကြောင်းနှင့် tuned cost သည် ၎င်းထက် ငယ်ကြောင်း စစ်ပါ။

**အောင်မြင်မှုကို စစ်သည့် နည်းလမ်း** — Best threshold = 0.35 (±1e-9)၊ best cost = 1၊ default cost = 100။ Pass လျှင် `[OK] exercise_3` print ဖြစ်သည်။

## Exercise 4 — stratified_sampling

**ရည်ရွယ်ချက်** — Stratified split သည် class ratio ကို train/test နှစ်ဖက်လုံးတွင် ထိန်းသိမ်းကြောင်း သက်သေပြရန်။

**ပေးထားသော ဒေတာ** — Label ၁၀၀ ခု — negative ၉၀၊ positive ၁၀ (ratio 90:10)။ `random.Random(42)`။

**လုပ်ဆောင်ရမည့်အချက်များ**

၁။ Index များကို shuffle လုပ်ပြီး class အလိုက် ခွဲပါ။
၂။ Class တစ်ခုချင်းမှ 20 ရာခိုင်နှုန်းကို test အဖြစ် ခွဲပါ (round ဖြင့်) — class 0 မှ ၁၈ ခု၊ class 1 မှ ၂ ခု။ ကျန်သည်များကို train တွင် ထည့်ပါ။
၃။ Split size 80/20 ဖြစ်ကြောင်း၊ train/test မထပ်ကြောင်း၊ sample တိုင်း တစ်ကြိမ်သာ ပါကြောင်း assert ဖြင့် စစ်ပါ။
၄။ Train နှင့် test တစ်ခုချင်း၏ minority ratio သည် overall ratio 0.10 နှင့် ညီကြောင်း (±1e-9) စစ်ပါ။

**အောင်မြင်မှုကို စစ်သည့် နည်းလမ်း** — Train ၈၀ (minority ratio 0.10)၊ test ၂၀ (minority ratio 0.10)၊ overlap မရှိ၊ coverage ပြည့်။ Pass လျှင် `[OK] exercise_4` print ဖြစ်သည်။ နောက်ဆုံးတွင် `[PASS] All 4/4 exercises passed successfully.` print ဖြစ်ရမည်။
