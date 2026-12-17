# Module 06 — Lab Exercises

Lab ဖိုင် — [lab.py](lab.py)။ Course root (`courses/ml`) မှ `python3 modules/06_decision_trees/lab.py` ဖြင့် run ရမည်။ Standard library သာ အသုံးပြုသည်။ Exercise တစ်ခုချင်းသည် `assert` ဖြင့် စစ်ဆေးပြီး `[OK]` လိုင်း print သည်။ အားလုံးအောင်မြင်လျှင် `[PASS] All 4/4 exercises passed successfully.` print သည်။

## Exercise 1 — gini_and_entropy

**ရည်ရွယ်ချက်** — Pure node နှင့် mixed node များ၏ impurity ကို လက်တွက်တန်ဖိုးဖြင့် စစ်ဆေးခြင်း။

**ပေးထားသည့် data** — Pure label list `[1, 1, 1, 1]`၊ 50/50 list `[0, 0, 1, 1]`၊ cat 6 ခု dog 4 ခု list။

**implement လုပ်ရမည့်အရာ**

1. `gini_impurity(labels)` — $1 - \sum_k p_k^2$။ Empty set အတွက် 0.0။
2. `entropy(labels)` — $-\sum_k p_k \log_2 p_k$။ $p_k = 0$ term များကို ကျော်ရမည်။
3. Pure node တွင် Gini = 0, entropy = 0 ဖြစ်ကြောင်း စစ်ရမည်။
4. 50/50 တွင် Gini = 0.5, entropy = 1.0 ဖြစ်ကြောင်း စစ်ရမည်။
5. 6 cats / 4 dogs တွင် Gini = 0.48, entropy ≈ 0.9710 bits ဖြစ်ကြောင်း စစ်ရမည်။

**အောင်မြင်မှုကို စစ်သည့် နည်းလမ်း** — `assert` များ (tolerance 1e-12 / 1e-9) pass ဖြစ်ပြီး `[OK] exercise_1` print ခြင်း။

## Exercise 2 — best_split_search

**ရည်ရွယ်ချက်** — 1D feature ပေါ်တွင် threshold အားလုံး scan လုပ်ပြီး အကောင်းဆုံး split ကို လက်တွက်နှင့် တိုက်စစ်ခြင်း။

**ပေးထားသည့် data** — X = [[1], [2], [3], [4], [5], [6]]၊ y = [0, 0, 0, 1, 1, 1]။

**implement လုပ်ရမည့်အရာ**

1. `information_gain(parent, left, right)` — parent impurity − child impurity ၏ sample-weighted average။ Empty child ဖြစ်လျှင် gain 0။
2. `best_split(X, y)` — feature တိုင်း၏ distinct value များကြား midpoint threshold တိုင်းကို စမ်းပြီး gain အမြင့်ဆုံး (feature, threshold, gain) ပြန်ပေးခြင်း။
3. Best threshold = 3.5, gain = 0.5 ဖြစ်ကြောင်း စစ်ရမည် (parent Gini 0.5 − pure child နှစ်ခု၏ 0)။
4. ကျန် threshold များ (1.5, 2.5, 4.5, 5.5) ၏ gain သည် 0.5 အောက် ငယ်ကြောင်း စစ်ရမည်။

**အောင်မြင်မှုကို စစ်သည့် နည်းလမ်း** — Threshold, gain နှင့် comparison `assert` များ pass ဖြစ်ပြီး `[OK] exercise_2` print ခြင်း။

## Exercise 3 — build_tree_recursive

**ရည်ရွယ်ချက်** — Depth-limited CART tree ကို recursive ဖြင့် တည်ဆောက်ပြီး leaf prediction များ စစ်ဆေးခြင်း။

**ပေးထားသည့် data** — Feature 2 ခုရှိ sample 6 ခု။ [1,1], [2,1], [1,2] သည် class 0၊ [5,5], [6,5], [5,6] သည် class 1။

**implement လုပ်ရမည့်အရာ**

1. `build_tree(X, y, depth, max_depth)` — pure node၊ depth limit၊ sample နည်းမှု၊ gain ≤ 0 တို့တွင် majority-class leaf ပြန်ခြင်း။ မဟုတ်လျှင် best split ယူပြီး left/right child တွင် recurse လုပ်ခြင်း။
2. `predict_one(x, node)` — root မှ leaf အထိ threshold နှိုင်းယှဉ်ကာ ဆင်းသွားခြင်း။
3. max_depth=1 tree ၏ root သည် feature 0, threshold 3.5 ဖြစ်ကြောင်း၊ left leaf = 0, right leaf = 1 ဖြစ်ကြောင်း စစ်ရမည်။
4. [1.5, 1.5] → 0, [5.5, 5.5] → 1 နှင့် train accuracy = 1.0 ဖြစ်ကြောင်း စစ်ရမည်။

**အောင်မြင်မှုကို စစ်သည့် နည်းလမ်း** — Tree structure, prediction, depth, accuracy `assert` များ pass ဖြစ်ပြီး `[OK] exercise_3` print ခြင်း။

## Exercise 4 — tree_overfit_depth

**ရည်ရွယ်ချက်** — Noisy data ပေါ်တွင် depth 1 နှင့် unlimited depth tree ၏ train/test accuracy gap ကွာခြားချက်ဖြင့် Overfitting ကို ပြသခြင်း။

**ပေးထားသည့် data** — `random.Random(42)` ဖြင့် generate လုပ်သော 1D data။ x ∈ [0, 1)၊ true label = 1 if x ≥ 0.5 else 0။ Label 20% ကို flip လုပ်ထားသည် (noise)။ Train 40 ခု၊ test 60 ခု။

**implement လုပ်ရမည့်အရာ**

1. Data generator — `rng.random()` ဖြင့် x ဆွဲ၊ threshold 0.5 ဖြင့် label သတ်မှတ်၊ `rng.random() < 0.2` ဖြင့် label flip။
2. Depth 1 tree နှင့် unlimited depth tree နှစ်ခု train လုပ်ခြင်း။
3. Unlimited tree ၏ train accuracy = 1.0 (noise ကိုပါ မှတ်သားခြင်း)၊ depth-1 tree ၏ train accuracy < 1.0 ဖြစ်ကြောင်း စစ်ရမည်။
4. Depth-1 tree ၏ test accuracy သည် unlimited tree ထက် မြင့်ကြောင်း၊ train−test gap သည် unlimited tree တွင် ပိုကြီးကြောင်း စစ်ရမည်။

**အောင်မြင်မှုကို စစ်သည့် နည်းလမ်း** — Accuracy နှင့် gap `assert` များ pass ဖြစ်ပြီး accuracy လိုင်းများနှင့် `[OK] exercise_4` print ခြင်း။ နောက်ဆုံးတွင် `[PASS] All 4/4 exercises passed successfully.` ဖြစ်ရမည်။