# Module 01 — Exercises

Lab ဖိုင် — [`lab.py`](lab.py)။ Exercise တိုင်းသည် standard library သာ သုံးပြီး `random.Random(42)` ဖြင့် deterministic ဖြစ်သည်။ Course root မှ `python3 modules/01_what_is_ml/lab.py` ဖြင့် run ရမည်။ အဖြေများကို [solution.md](solution.md) တွင် ကြည့်ရမည်။

## Exercise 1 — nearest_centroid_classifier

**ရည်ရွယ်ချက်** — Nearest centroid classifier ကို သုညမှ implement လုပ်ပြီး class ခွဲခြားမှု မှန်ကန်ကြောင်းနှင့် random baseline ကို ကျော်ကြောင်း စစ်ရန်။

**ပေးထားသော data** — `random.Random(42)` ဖြင့် ဖန်တီးသော 2D Gaussian blob နှစ်ခု — class 0 ၏ center (1.0, 1.0)၊ class 1 ၏ center (−1.0, −1.0)၊ std 0.8၊ class တစ်ခုလျှင် point ၆၀။ Seeded shuffle ဖြင့် 80/20 train/test ခွဲထားသည်။

**Implement လုပ်ရမည့်အရာ** —
1. Class တစ်ခုချင်း၏ centroid (mean vector) ကို တွက်သော `fit_centroids`
2. Point အသစ်ကို Euclidean distance အနီးဆုံး centroid ၏ class သို့ assign လုပ်သော `predict_centroid`
3. Test set ပေါ်တွင် accuracy တွက်ပြီး random baseline နှင့် နှိုင်းယှဉ်ခြင်း

**အောင်မြင်မှုကို စစ်သည့် နည်းလမ်း** — Point (1, 1) သည် class 0၊ (−1, −1) သည် class 1 ဖြစ်ရမည်။ Centroid တိုင်းသည် true center မှ distance 0.35 အတွင်း ရှိရမည်။ Test accuracy ≥ 0.85 ဖြစ်ပြီး baseline ထက် မြင့်ရမည်။ `[OK] exercise_1` print ရမည်။

## Exercise 2 — train_test_split

**ရည်ရွယ်ချက်** — Deterministic ဖြစ်သော stratified 80/20 split ကို implement လုပ်ပြီး leakage မရှိကြောင်း စစ်ရန်။

**ပေးထားသော data** — Class 0 point ၁၀၀ နှင့် class 1 point ၁၀၀ (စုစုပေါင်း ၂၀၀)။

**Implement လုပ်ရမည့်အရာ** —
1. Class တစ်ခုချင်းအလိုက် index များကို `random.Random(seed)` ဖြင့် shuffle လုပ်ခြင်း
2. Class တိုင်းမှ 20% ကို test၊ 80% ကို train သို့ ခွဲခြင်း
3. Size၊ overlap၊ class balance၊ determinism စစ်ဆေးခြင်း

**အောင်မြင်မှုကို စစ်သည့် နည်းလမ်း** — Train ၁၆၀၊ test ၄၀ ဖြစ်ရမည်။ Index set နှစ်ခု disjoint ဖြစ်ပြီး union သည် data အားလုံး ဖြစ်ရမည်။ Class တစ်ခုချင်းတွင် train ၈၀ / test ၂၀ ဖြစ်ရမည်။ Seed တူလျှင် split တူရမည်။ `[OK] exercise_2` print ရမည်။

## Exercise 3 — accuracy_and_confusion

**ရည်ရွယ်ချက်** — Confusion matrix ကို လက်ဖြင့် တည်ဆောက်ပြီး accuracy, precision, recall ကို count များမှ တွက်ရန်။

**ပေးထားသော data** — Case ၂၀၀ — actual positive ၆၀၊ actual negative ၁၄၀။ Prediction — positive ၆၀ ထဲမှ ၄၀ ဖမ်းမိ (TP 40, FN 20)၊ negative ၁၄၀ ထဲမှ ၁၀ ခု မှားယွင်းစွဲချက်တင် (FP 10, TN 130)။

**Implement လုပ်ရမည့်အရာ** —
1. `y_true`, `y_pred` list မှ TP, FP, FN, TN ရေတွက်သော function
2. Accuracy = (TP + TN) / total၊ precision = TP / (TP + FP)၊ recall = TP / (TP + FN) တွက်ချက်ခြင်း

**အောင်မြင်မှုကို စစ်သည့် နည်းလမ်း** — Counts သည် (40, 10, 20, 130) ဖြစ်ရမည်။ Accuracy 0.85၊ precision 0.8၊ recall 40/60 နှင့် 1e-9 အတွင်း ကိုက်ရမည်။ `[OK] exercise_3` print ရမည်။

## Exercise 4 — overfitting_demo

**ရည်ရွယ်ချက်** — 1-nearest-neighbor ၏ train accuracy သည် အမြဲ 1.0 ဖြစ်သော်လည်း noisy test တွင် ကျဆင်းကြောင်း ပြရန်။

**ပေးထားသော data** — Overlap များသော blob နှစ်ခု (std 1.2)၊ train ၈၀ point (class တစ်ခုလျှင် ၄၀)၊ သီးခြား ဖန်တီးထားသော test ၈၀ point။

**Implement လုပ်ရမည့်အရာ** —
1. 1-NN predict (အနီးဆုံး training point ၏ label)
2. Train accuracy နှင့် test accuracy တွက်ချက်ခြင်း
3. Generalization gap (train − test) print လုပ်ခြင်း

**အောင်မြင်မှုကို စစ်သည့် နည်းလမ်း** — Train accuracy == 1.0 (မိမိကိုယ်တိုင် အနီးဆုံး ဖြစ်သောကြောင့်)။ Test accuracy သည် train ထက် နိမ့်ရမည်၊ chance level 0.5 ထက် မြင့်ရမည်။ Gap ကို print လုပ်ရမည်။ `[OK] exercise_4` print ရမည်။

လေးခုလုံးအောင်မြင်လျှင် `[PASS] All 4/4 exercises passed successfully.` print ရမည်။
