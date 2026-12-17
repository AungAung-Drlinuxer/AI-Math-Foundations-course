# Module 06 — Lab Solutions

အောက်ပါ code များသည် [lab.py](lab.py) ၏ အလုပ်လုပ်သော implementation ဖြစ်သည်။ Run ရလဒ်များသည် course root မှ `python3 modules/06_decision_trees/lab.py` ဖြင့် တကယ် run ခဲ့သော output များ ဖြစ်သည်။

## Exercise 1 — gini_and_entropy

```python
import math
from collections import Counter

def gini_impurity(labels):
    n = len(labels)
    if n == 0:
        return 0.0
    counts = Counter(labels)
    return 1.0 - sum((c / n) ** 2 for c in counts.values())

def entropy(labels):
    n = len(labels)
    if n == 0:
        return 0.0
    counts = Counter(labels)
    return -sum((c / n) * math.log2(c / n) for c in counts.values() if c > 0)

assert gini_impurity([1, 1, 1, 1]) == 0.0
assert entropy([1, 1, 1, 1]) == 0.0
assert abs(gini_impurity([0, 0, 1, 1]) - 0.5) < 1e-12
assert abs(entropy([0, 0, 1, 1]) - 1.0) < 1e-12
cd = ["cat"] * 6 + ["dog"] * 4
assert abs(gini_impurity(cd) - 0.48) < 1e-12
assert abs(entropy(cd) - 0.9709505944546686) < 1e-9
```

**အဘယ်ကြောင့် ဤနည်းဖြင့် ဖြေရှင်းသနည်း** — Formula နှစ်ခုလုံးသည် class proportion $p_k$ ပေါ်တွင်သာ မူတည်သည်။ Pure node တွင် $p_k = 1$ ဖြစ်၍ Gini = 1 − 1 = 0၊ entropy = −log2(1) = 0 ဖြစ်သည်။ Binary 50/50 တွင် Gini = 1 − (0.25 + 0.25) = 0.5၊ entropy = −2 × 0.5 × log2(0.5) = 1.0 bit ဖြစ်သည်။ 6/4 ဥပမာသည် SOURCE ၏ လက်တွက် (0.48, 0.971) ကို ပြန်လည်အတည်ပြုသည်။ `if c > 0` guard သည် log2(0) error ကို ကာကွယ်သည်။

တကယ် run ရလဒ် —

```text
  pure: Gini = 0.0, Entropy = -0.0
  50/50: Gini = 0.5, Entropy = 1.0
  6 cats / 4 dogs: Gini = 0.4800, Entropy = 0.9710 bits
[OK] exercise_1 — gini_and_entropy: pure=0, 50/50 entropy=1.0, 6/4 Gini=0.48 verified
```

## Exercise 2 — best_split_search

```python
def information_gain(parent_labels, left_labels, right_labels, measure=gini_impurity):
    n = len(parent_labels)
    n_left, n_right = len(left_labels), len(right_labels)
    if n_left == 0 or n_right == 0:
        return 0.0
    child = (n_left / n) * measure(left_labels) + (n_right / n) * measure(right_labels)
    return measure(parent_labels) - child

def best_split(X, y, measure=gini_impurity):
    best = (None, None, -1.0)
    n_features = len(X[0])
    for j in range(n_features):
        values = sorted({row[j] for row in X})
        for i in range(len(values) - 1):
            threshold = (values[i] + values[i + 1]) / 2.0
            left_y = [y[k] for k in range(len(X)) if X[k][j] <= threshold]
            right_y = [y[k] for k in range(len(X)) if X[k][j] > threshold]
            gain = information_gain(y, left_y, right_y, measure)
            if gain > best[2]:
                best = (j, threshold, gain)
    return best

feature, threshold, gain = best_split([[v] for v in [1., 2., 3., 4., 5., 6.]],
                                      [0, 0, 0, 1, 1, 1])
assert feature == 0 and abs(threshold - 3.5) < 1e-12 and abs(gain - 0.5) < 1e-12
```

**အဘယ်ကြောင့် ဤနည်းဖြင့် ဖြေရှင်းသနည်း** — Threshold ကို distinct value နှစ်ခုကြား midpoint တွင် ထားခြင်းသည် data point တစ်ခုမှ threshold ပေါ်တွင် မကျစေရန် ဖြစ်သည်။ X = 1..6, y = 0,0,0,1,1,1 တွင် threshold 3.5 သည် pure child နှစ်ခု ဖြစ်စေသဖြင့် parent Gini 0.5 တစ်ခုလုံး လျော့ကျကာ gain = 0.5 ဖြစ်သည်။ ကျန် threshold များသည် mixed child ဖြစ်စေသဖြင့် gain ငယ်သည်။ Child impurity ကို sample အချိုးဖြင့် weight လုပ်ခြင်းသည် သေးငယ်သော pure child က ကြီးမားသော mixed child ကို မဖုံးကွယ်စေရန် ဖြစ်သည်။

တကယ် run ရလဒ် —

```text
  best split: feature 0, threshold 3.5, Gini gain 0.5
[OK] exercise_2 — best_split_search: threshold 3.5 with gain 0.5 matches hand calculation
```

## Exercise 3 — build_tree_recursive

```python
def make_leaf(y):
    counts = Counter(y)
    return {"leaf": True, "value": max(counts, key=counts.get)}

def build_tree(X, y, depth=0, max_depth=None):
    if len(set(y)) == 1:
        return make_leaf(y)
    if max_depth is not None and depth >= max_depth:
        return make_leaf(y)
    if len(y) < 2:
        return make_leaf(y)
    feature, threshold, gain = best_split(X, y)
    if feature is None or gain <= 0:
        return make_leaf(y)
    left_X, left_y, right_X, right_y = [], [], [], []
    for row, lab in zip(X, y):
        if row[feature] <= threshold:
            left_X.append(row); left_y.append(lab)
        else:
            right_X.append(row); right_y.append(lab)
    return {
        "leaf": False, "feature": feature, "threshold": threshold,
        "left": build_tree(left_X, left_y, depth + 1, max_depth),
        "right": build_tree(right_X, right_y, depth + 1, max_depth),
    }

def predict_one(x, node):
    if node["leaf"]:
        return node["value"]
    if x[node["feature"]] <= node["threshold"]:
        return predict_one(x, node["left"])
    return predict_one(x, node["right"])
```

**အဘယ်ကြောင့် ဤနည်းဖြင့် ဖြေရှင်းသနည်း** — `_build` ၏ stop condition လေးခု (pure, depth limit, sample နည်း, gain မရှိ) သည် SOURCE ၏ pre-pruning logic အတိုင်း ဖြစ်သည်။ Leaf value သည် majority class ဖြစ်သည်။ Cluster နှစ်ခုသည် feature 0 တွင် 1–2 နှင့် 5–6 ဟု ကွဲနေသဖြင့် root split (feature 0, threshold 3.5) တစ်ခုတည်းဖြင့် data အားလုံး မှန်ကန်စွာ ခွဲနိုင်သည်။ max_depth=1 ဖြစ်သဖြင့် child နှစ်ခုလုံး leaf ဖြစ်ပြီး depth တိတိကျကျ 1 ဖြစ်သည်။

တကယ် run ရလဒ် —

```text
  root: feature 0 <= 3.5 -> left leaf 0, right leaf 1
  train accuracy = 1.000, depth = 1
[OK] exercise_3 — build_tree_recursive: depth-1 tree leaves predict 0 and 1 correctly
```

## Exercise 4 — tree_overfit_depth

```python
import random

rng = random.Random(42)

def make_data(n):
    X, y = [], []
    for _ in range(n):
        x = rng.random()
        label = 1 if x >= 0.5 else 0
        if rng.random() < 0.2:  # 20% label noise
            label = 1 - label
        X.append([x])
        y.append(label)
    return X, y

X_train, y_train = make_data(40)
X_test, y_test = make_data(60)

shallow = build_tree(X_train, y_train, max_depth=1)
deep = build_tree(X_train, y_train, max_depth=None)

train_shallow = accuracy(shallow, X_train, y_train)
test_shallow = accuracy(shallow, X_test, y_test)
train_deep = accuracy(deep, X_train, y_train)
test_deep = accuracy(deep, X_test, y_test)

assert train_deep == 1.0
assert train_shallow < 1.0
assert test_shallow > test_deep
assert (train_deep - test_deep) > (train_shallow - test_shallow)
```

**အဘယ်ကြောင့် ဤနည်းဖြင့် ဖြေရှင်းသနည်း** — True boundary သည် x = 0.5 ဖြစ်သော်လည်း label 20% ကို flip လုပ်ထားသဖြင့် noise ပါသည်။ Unlimited tree သည် leaf တစ်ခုလျှင် sample တစ်ခုအထိ split ဆက်လုပ်ပြီး noisy label များကိုပါ မှတ်သားသဖြင့် train accuracy 1.0 ရသည် — သို့သော် test တွင် ထိုမှတ်သားမှုက အမှားဖြစ်စေသည်။ Depth-1 tree သည် boundary တစ်ခုတည်း သင်ယူနိုင်သဖြင့် noise ကို မမှတ်မိဘဲ test တွင် ပိုကောင်းသည်။ Train−test gap သည် overfitting ၏ တိုင်းတာမှု ဖြစ်သည်။ `random.Random(42)` instance သုံးခြင်းဖြင့် run တိုင်း တူညီသော ရလဒ် ရသည်။

တကယ် run ရလဒ် —

```text
  depth 1   : train = 0.800, test = 0.683, gap = 0.117, depth = 1
  unlimited : train = 1.000, test = 0.567, gap = 0.433, depth = 9
[OK] exercise_4 — tree_overfit_depth: unlimited tree memorizes noise; depth 1 generalizes better
[PASS] All 4/4 exercises passed successfully.
```