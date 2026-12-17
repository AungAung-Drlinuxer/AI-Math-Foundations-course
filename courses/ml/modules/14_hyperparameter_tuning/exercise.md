# Exercises — Module 14: Hyperparameter Tuning

ဤလေ့ကျင့်ခန်း ၄ ခုသည် `lab.py` ရှိ `exercise_1` … `exercise_4` function များနှင့် တိုက်ရိုက် သက်ဆိုင်သည်။ Course root (`courses/ml`) မှ အောက်ပါအတိုင်း run ရမည် —

```bash
python3 modules/14_hyperparameter_tuning/lab.py
```

Standard library သာ သုံးရမည်။ Random အရင်းအမြစ်အားလုံးသည် `random.Random(42)` သို့မဟုတ် သတ်မှတ်ထားသော seed များ ဖြစ်ရမည်။ Algorithm အားလုံး (k-Nearest Neighbors, cross-validation, grid/random search, early stopping, nested CV) ကို သုညမှ implement လုပ်ရမည်။

## Exercise 1 — grid_search_tiny

**ရည်ရွယ်ချက်** — Hyperparameter နှစ်ခု (k နှင့် distance metric) ၏ grid ကို 3-fold cross-validation ဖြင့် exhaustive ရှာဖွေပြီး အကောင်းဆုံး combination ကို စစ်ဆေးရန်။

**ပေးထားသော data** — `make_blobs(random.Random(42), n_per_class=30, spread=1.0)` ဖြင့် ထုတ်သော class နှစ်ခုပါ 2D Gaussian point ၆၀ ခု။ Center များမှာ `(0.0, 0.0)` နှင့် `(2.0, 2.0)` ဖြစ်သည်။

**implement ရမည့်အရာ** — k ∈ {1, 3, 5, 7} နှင့် metric ∈ {euclid, manhattan} ၏ combination ၈ ခုလုံးကို `cv_accuracy(xs, ys, k, metric)` (3-fold, seed 42) ဖြင့် evaluate လုပ်ရမည်။ k-Nearest Neighbors ၏ distance တွက်ခြင်း၊ အနီးဆုံး k ခု ရွေးခြင်းနှင့် majority vote ကို ကိုယ်တိုင် ရေးရမည်။ Distance တူညီလျှင် `(distance, label, index)` ဖြင့် deterministic tie-break လုပ်ရမည်။

**အောင်မြင်မှုကို စစ်သည့် နည်းလမ်း** — Evaluation အရေအတွက်သည် ၈ ခု အတိအကျ ဖြစ်ရမည် (`assert n_evals == 8`)။ ရွေးထုတ်သော best score သည် combination အားလုံး၏ အမြင့်ဆုံး ဖြစ်ရမည်။ Best CV accuracy သည် 0.75 ထက် ကြီးရမည်။ `[OK] exercise_1` လိုင်း ပေါ်ရမည်။

## Exercise 2 — random_search_budget

**ရည်ရွယ်ချက်** — Grid နှင့် budget တူညီသော random search ကို seed 42 ဖြင့် run ပြီး အရေးကြီးသော dimension (k) ၏ coverage ပိုသိပ်သည်းကြောင်း ပြရန်။

**ပေးထားသော data** — Exercise 1 နှင့် တူညီသော blob data (seed 42, n_per_class=30, spread=1.0)။

**implement ရမည့်အရာ** — Budget ၈ ကြိမ်အတွင်း `rng.randint(1, 9)` ဖြင့် k ကို၊ `rng.choice(["euclid", "manhattan"])` ဖြင့် metric ကို sample ယူပြီး CV score တွက်ရမည်။ Random instance သည် `random.Random(42)` ဖြစ်ရမည်။ ရလဒ်များထဲမှ အကောင်းဆုံးကို မှတ်ရမည်။

**အောင်မြင်မှုကို စစ်သည့် နည်းလမ်း** — Evaluation ၈ ကြိမ် အတိအကျ ဖြစ်ရမည်။ Random search ၏ unique k အရေအတွက်သည် grid ၏ ၄ ခုထက် မနည်းရမည် (တကယ် run တွင် ၆ ခု ရသည်)။ Random best score သည် grid best ထက် မဆိုးရမည် (`rand_best >= grid_best`)။ `[OK] exercise_2` လိုင်း ပေါ်ရမည်။

## Exercise 3 — early_stopping_sim

**ရည်ရွယ်ချက်** — Patience-based early stopping ကို လက်ဖြင့် trace လုပ်နိုင်သော validation loss sequence ပေါ်တွင် simulate လုပ်ပြီး stop epoch မှန်ကန်ကြောင်း စစ်ရန်။

**ပေးထားသော data** — Validation loss sequence `[1.00, 0.80, 0.65, 0.66, 0.67, 0.68, 0.69, 0.70, 0.71, 0.72]` (epoch ၁ မှ ၁၀)၊ patience = 3။

**implement ရမည့်အရာ** — Epoch တိုင်းတွင် loss သည် လက်ရှိ best ထက် တိုးတက်လျှင် best ကို update လုပ်ပြီး wait counter ကို reset လုပ်ရမည်။ မတိုးတက်လျှင် wait ကို တိုးရမည်။ Wait ≥ patience ဖြစ်လျှင် ထို epoch တွင် ရပ်ရမည်။ Best epoch နှင့် best loss ကို မှတ်တမ်းတင်ရမည်။

**အောင်မြင်မှုကို စစ်သည့် နည်းလမ်း** — Hand trace အရ best epoch သည် 3 (loss 0.65) ဖြစ်ရမည်။ Epoch 4, 5, 6 တွင် တိုးတက်မှု မရှိသဖြင့် stop epoch သည် 6 ဖြစ်ရမည် (`assert stop_epoch == 6`)။ ကျန် epoch ၄ ခု သက်သာကြောင်း print ရမည်။ `[OK] exercise_3` လိုင်း ပေါ်ရမည်။

## Exercise 4 — nested_cv_leakage

**ရည်ရွယ်ချက်** — Test fold ပေါ်တွင် hyperparameter ရွေးချယ်ခြင်း (မှားယွင်း protocol) ၏ optimistic bias ကို nested cross-validation (မှန်ကန် protocol) နှင့် နှိုင်းယှဉ်ပြရန်။

**ပေးထားသော data** — `make_blobs(random.Random(42), n_per_class=30, spread=2.0)` — class နှစ်ခု ပြင်းထန်စွာ ထပ်နေသော data ၆၀ ခု။ Candidate k များမှာ `[1, 3, 5, 7, 9, 11, 13, 15]`။ Outer fold ၃ ခုကို `random.Random(7)` ဖြင့် ခွဲရမည်။

**implement ရမည့်အရာ** — မှားယွင်း protocol တွင် k တစ်ခုချင်းစီ၏ outer test-fold accuracy ကို တွက်ပြီး အကောင်းဆုံး k ကို ထို test score ဖြင့် ရွေးကာ ထို score ကိုပင် estimate အဖြစ် report လုပ်ရမည်။ မှန်ကန် protocol တွင် outer fold တစ်ခုချင်းစီ၏ training part အတွင်း inner 3-fold CV (seed 100+f) ဖြင့် k ရွေးပြီး ထို k ဖြင့် outer test fold ပေါ်တွင် evaluate လုပ်ရမည်။ Test fold သည် selection ထဲ ဘယ်တော့မှ မပါဝင်ရ။

**အောင်မြင်မှုကို စစ်သည့် နည်းလမ်း** — Wrong estimate သည် nested estimate ထက် ကြီးရမည် (`optimistic_bias > 0`)။ Nested estimate သည် 0 နှင့် 1 ကြားတွင် ရှိရမည်။ တကယ် run တွင် wrong = 0.8167, nested = 0.7667, bias = 0.0500 ဖြစ်သည်။ `[OK] exercise_4` လိုင်း ပေါ်ရမည်။

လေးခုလုံး အောင်မြင်လျှင် နောက်ဆုံးလိုင်းမှာ အောက်ပါအတိုင်း ဖြစ်ရမည် —

```text
[PASS] All 4/4 exercises passed successfully.
```
