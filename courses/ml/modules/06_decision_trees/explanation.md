# Module 06 — Decision Trees နှင့် Random Forests

## ဇာတ်လမ်းအစ

ဘဏ်တစ်ခု၏ ချေးငွေဌာနတွင် ဝန်ထမ်းတစ်ဦးသည် လျှောက်လွှာတစ်စောင်ကို စစ်ဆေးနေသည်။ အသက် 30 အောက် ဖြစ်မှု၊ ဝင်ငွေ 50k ကျော်မှု၊ credit score 700 ကျော်မှု — ဤအချက်အနည်းငယ်ကို စစ်ဆေးရုံဖြင့် approve သို့မဟုတ် deny ဆုံးဖြတ်ချက် ချနိုင်သည်။ ဤဆုံးဖြတ်ချက်သည် လူတစ်ဦး နားလည်နိုင်သော စည်းမျဉ်းများ ဖြစ်သည်။ မန်နေဂျာက ငြင်းပယ်ရသည့် အကြောင်းရင်းကို မေးမြန်းလျှင် အတိအကျ ဖြေနိုင်သည်။

ယခု ထိုဆုံးဖြတ်ချက်ကို စက်ဖြင့် အလိုအလျောက် ချလိုသည်ဟု ယူဆပါ။ Neural network တစ်ခု သုံးနိုင်သည် — သို့သော် ၎င်းသည် black box ဖြစ်ပြီး "ဘာကြောင့်" ကို ရှင်းပြရန် ခက်ခဲသည်။ ထို့ပြင် tabular data (row သည် sample၊ column သည် feature ဖြစ်သော ဇယားဒေတာ) တွင် tree-based model များ — decision tree, random forest, gradient boosted tree — သည် deep learning ထက် တသမတ်တည်း ပိုကောင်းအောင် လုပ်ဆောင်နိုင်သည်။ Structured data ပေါ်မှ Kaggle competition များကို transformer များ မဟုတ်ဘဲ XGBoost နှင့် LightGBM က လွှမ်းမိုးထားသည်။

အကြောင်းရင်းများစွာ ရှိသည်။ Tree များသည် numeric နှင့် categorical feature ရောနေမှုကို preprocessing မလိုဘဲ ကိုင်တွယ်နိုင်သည်။ Nonlinear relationship ကို feature engineering မလိုဘဲ တွေ့ရှိနိုင်သည်။ Interpretable ဖြစ်သည် — tree ကို ကြည့်ရုံဖြင့် prediction တစ်ခု၏ အကြောင်းရင်းကို အတိအကျ မြင်နိုင်သည်။ Random forest ကဲ့သို့ tree များစွာကို ပေါင်းစပ်ထားသော model သည် အလယ်အလတ်အရွယ် dataset များတွင် Overfitting (training data ကို အလွန်အကျွံ မှတ်သားပြီး data အသစ်တွင် မှားယွင်းခြင်း) ကို ခုခံနိုင်သည်။

ဤ module တွင် decision tree ကို recursive splitting ဖြင့် သုညမှ တည်ဆောက်မည်။ Split criterion ၏ သင်္ချာ — Gini impurity, entropy, information gain — ကို ကိုယ်တိုင် implement လုပ်ပြီး weak learner များ၏ ensemble သည် strong learner ဖြစ်လာပုံကို နားလည်မည် ဖြစ်သည်။

## သမိုင်းနောက်ခံ

Decision tree ၏ သမိုင်းသည် 1984 တွင် Leo Breiman, Jerome Friedman, Richard Olshen နှင့် Charles Stone တို့ ရေးသားသော "Classification and Regression Trees" (CART) စာအုပ်မှ စတင်ခိုင်မာလာသည်။ CART သည် binary split, Gini impurity, cost-complexity pruning တို့၏ အခြေခံကို ချမှတ်ပေးခဲ့သည်။ ထို့နောက် Ross Quinlan သည် ID3 (1986) နှင့် C4.5 (1993) algorithm များဖြင့် entropy နှင့် information gain ပေါ်အခြေခံသော tree များကို ဖွံ့ဖြိုးစေခဲ့သည်။ ယနေ့ scikit-learn ၏ DecisionTreeClassifier သည် CART အခြေခံ optimized implementation ဖြစ်သည်။

Ensemble အယူအဆကို Leo Breiman က bagging (bootstrap aggregating, 1996) ဖြင့် စတင်ခဲ့ပြီး 2001 တွင် "Random Forests" စာတမ်းဖြင့် bootstrap sampling နှင့် feature randomization ကို ပေါင်းစပ်ကာ ယနေ့ခေတ် random forest ကို ဖော်ထုတ်ခဲ့သည်။ ၎င်း၏ အဓိကထိုးထွင်းဉာဏ်မှာ decorrelated tree များစွာကို average လုပ်ခြင်းသည် bias မတိုးစေဘဲ variance ကို လျှော့ချနိုင်ခြင်း ဖြစ်သည်။ နောက်ပိုင်းတွင် gradient boosted tree များ — XGBoost (Chen နှင့် Guestrin, 2016)၊ LightGBM၊ CatBoost — က tree များကို အစဉ်လိုက် တည်ဆောက်ပြီး ယခင် tree ၏ error ကို ပြင်ဆေစသည့် နည်းလမ်းဖြင့် Kaggle ကဲ့သို့ structured data competition များကို လွှမ်းမိုးလာသည်။ Grinsztajn et al. (2022) ၏ "Why do tree-based models still outperform deep learning on tabular data?" စာတမ်းက ဤအားသာချက်ကို စနစ်တကျ သက်သေပြခဲ့သည်။ ဤစာတမ်းများကို SOURCE.md ၏ Further Reading တွင် ဖော်ပြထားသည်။

## အခြေခံသဘောတရား

### What a decision tree does — Decision tree ၏ လုပ်ဆောင်ပုံ

Decision tree သည် feature space ကို yes/no မေးခွန်းအစဉ်ဖြင့် rectangular region များအဖြစ် ပိုင်းခြားသည်။

**Figure 1 — ချေးငွေဆုံးဖြတ်ချက် tree ဥပမာ**

```mermaid
flowchart TD
    A["Age < 30 စစ်ဆေး"] -->|Yes| B["Income > 50k စစ်ဆေး"]
    A -->|No| C["Credit Score > 700 စစ်ဆေး"]
    B -->|Yes| D[Approve]
    B -->|No| E[Deny]
    C -->|Yes| F[Approve]
    C -->|No| G[Deny]
```

**ပုံရှင်းလင်းချက် (Figure 1):** Internal node တိုင်းသည် feature တစ်ခုကို threshold တစ်ခုနှင့် စစ်ဆေးသည်။ Leaf node တိုင်းသည် prediction တစ်ခု ပြုလုပ်သည်။ Data point အသစ်ကို classify လုပ်ရန် root မှ စတင်ပြီး အဖြေအတိုင်း branch ကို လိုက်ကာ leaf ရောက်သည်အထိ ဆင်းသွားသည်။ လမ်းကြောင်းတစ်ခုချင်းသည် လူဖတ်နိုင်သော if/else စည်းမျဉ်းတစ်ခု ဖြစ်သဖြင့် ဆုံးဖြတ်ချက်၏ အကြောင်းရင်းကို ရှင်းပြနိုင်သည်။

Tree ကို top-down တည်ဆောက်သည် — node တိုင်းတွင် data ကို အကောင်းဆုံး ခွဲခြားပေးနိုင်သော feature နှင့် threshold ကို ရွေးသည်။ "အကောင်းဆုံး" ကို split criterion ဖြင့် သတ်မှတ်သည်။

### Split criteria: measuring impurity — Impurity တိုင်းတာခြင်း

Node တစ်ခုတွင် sample များ ရှိသည်။ Split ပြုလုပ်ပြီးနောက် child node များသည် တတ်နိုင်သမျှ "pure" ဖြစ်စေချင်သည် — child တစ်ခုချင်းတွင် class တစ်ခုတည်းသာ အများစု ပါစေချင်သည်။

**Gini impurity** သည် node ၏ class distribution အတိုင်း random sample တစ်ခုကို label ပေးလျှင် မှားယွင်းနိုင်ခြေကို တိုင်းတာသည် —

```math
\text{Gini}(S) = 1 - \sum_k p_k^2 \quad \text{where } p_k \text{ is the proportion of class } k \text{ in set } S.
```

$p_k$ သည် set $S$ အတွင်း class $k$ ၏ အချိုးအစား ဖြစ်သည်။ Pure node (class တစ်ခုတည်း) တွင် Gini = 0။ Binary 50/50 တွင် Gini = 0.5။ နိမ့်လေ ကောင်းလေ ဖြစ်သည်။

```text
Example: 6 cats, 4 dogs

Gini = 1 - (0.6^2 + 0.4^2) = 1 - (0.36 + 0.16) = 0.48
```

**Entropy** သည် node အတွင်းရှိ information content (မရေရာမှု) ကို တိုင်းတာသည် —

```math
\text{Entropy}(S) = -\sum_k p_k \log_2(p_k)
```

Pure node တွင် entropy = 0။ Binary 50/50 တွင် entropy = 1.0 bits။ နိမ့်လေ ကောင်းလေ ဖြစ်သည်။

```text
Example: 6 cats, 4 dogs

Entropy = -(0.6 * log2(0.6) + 0.4 * log2(0.4))
        = -(0.6 * -0.737 + 0.4 * -1.322)
        = 0.442 + 0.529
        = 0.971 bits
```

**Information gain** သည် split ပြုလုပ်ပြီးနောက် impurity လျော့ကျမှု ဖြစ်သည် —

```math
\begin{aligned}
& IG(S, \text{feature}, \text{threshold}) = \text{Impurity}(S) - \text{weighted\_avg}(\text{Impurity}(S_{\text{left}}), \text{Impurity}(S_{\text{right}})) \\[4pt]
& \text{where the weights are the proportions of samples in each child.}
\end{aligned}
```

Weight များသည် child တစ်ခုချင်းရှိ sample အချိုးအစား ဖြစ်သည်။ Node တိုင်းရှိ greedy algorithm — feature တိုင်းနှင့် threshold တိုင်းကို စမ်းပြီး information gain အမြင့်ဆုံး (feature, threshold) pair ကို ရွေးသည်။

### How splitting works — Split ရှာဖွေပုံ

Node တစ်ခုတွင် feature $n$ ခု၊ sample $m$ ခု ရှိလျှင် —

1. Feature $j$ တိုင်းအတွက် ($j = 1$ မှ $n$) — sample များကို feature $j$ အလိုက် sort လုပ်ပြီး ဆက်တိုက်ရှိသော distinct value နှစ်ခုကြား midpoint တိုင်းကို threshold အဖြစ် စမ်းကာ information gain တွက်သည်။
2. Information gain အမြင့်ဆုံး feature နှင့် threshold ကို ရွေးသည်။
3. Data ကို left (feature <= threshold) နှင့် right (feature > threshold) ခွဲသည်။
4. Child တစ်ခုချင်းတွင် recursion လုပ်သည်။

ဤ greedy approach သည် globally optimal tree ကို အာမ မခံနိုင်ပေ။ Optimal tree ရှာခြင်းသည် NP-hard ဖြစ်သည်။ သို့သော် greedy splitting သည် လက်တွေ့တွင် ကောင်းစွာ အလုပ်လုပ်သည်။

### Stopping conditions — ရပ်တန့်သည့် အခြေအနေများ

Stopping condition မရှိလျှင် tree သည် leaf တိုင်း pure ဖြစ်သည်အထိ — မကြာခဏ leaf တစ်ခုလျှင် sample တစ်ခုအထိ — ကြီးထွားသွားသည်။ ၎င်းသည် training data ကို ပြီးပြည့်စုံစွာ မှတ်သားပြီး generalization ဆိုးရွားစွာ ကျဆင်းသည်။

**Pre-pruning** သည် tree အပြည့်မကြီးမီ ရပ်တန့်စေသည် —

- Maximum depth — သတ်မှတ် depth ရောက်လျှင် split မလုပ်တော့
- Minimum samples per leaf — node တွင် sample $k$ ခုအောက် နည်းလျှင် ရပ်
- Minimum information gain — အကောင်းဆုံး split ၏ impurity တိုးတက်မှု threshold အောက် နည်းလျှင် ရပ်
- Maximum leaf nodes — leaf စုစုပေါင်း အရေအတွက်ကို ကန့်သတ်

**Post-pruning** သည် tree အပြည့်ကြီးပြီးမှ ပြန်ဖြတ်သည် —

- Cost-complexity pruning (scikit-learn တွင် သုံးသည်) — leaf အရေအတွက်နှင့် အချိုးကျသော penalty ပေါင်းထည့်သည်။ Penalty တိုးလျှင် tree ပိုသေးသွားသည်။
- Reduced error pruning — validation error မတိုးလျှင် subtree ကို ဖယ်ရှားသည်။

Pre-pruning သည် ပိုရိုးရှင်းပြီး မြန်သည်။ Post-pruning သည် အသုံးဝင်နိုင်သော နောက်ဆက်တွဲ split များကို စောစီးစွာ မရပ်မိသဖြင့် မကြာခဏ ပိုကောင်းသော tree ထုတ်ပေးသည်။

### Decision trees for regression — Regression tree

Regression အတွက် leaf prediction သည် ထို leaf အတွင်းရှိ target value များ၏ mean ဖြစ်သည်။ Split criterion လည်း ပြောင်းသည် — information gain အစား **variance reduction** ကို သုံးသည် —

```math
VR(S, \text{feature}, \text{threshold}) = \text{Var}(S) - \text{weighted\_avg}(\text{Var}(S_{\text{left}}), \text{Var}(S_{\text{right}}))
```

$\text{Var}(S)$ သည် set $S$ အတွင်း target value များ၏ variance ဖြစ်သည်။ Variance အများဆုံး လျှော့ချပေးသော split ကို ရွေးသည်။ Tree သည် input space ကို region များခွဲပြီး region တစ်ခုချင်းတွင် constant (mean) တစ်ခု predict လုပ်သည်။

### Random forests: the power of ensembles

Single decision tree သည် high variance ဖြစ်သည် — data အနည်းငယ် ပြောင်းလဲရုံဖြင့် လုံးဝမတူသော tree ဖြစ်သွားနိုင်သည်။ Random forest သည် tree များစွာကို average လုပ်ခြင်းဖြင့် ဤပြဿနာကို ဖြေရှင်းသည်။

**Figure 2 — Random forest ၏ တည်ဆောက်ပုံ**

```mermaid
flowchart TD
    D[Training Data] --> B1[Bootstrap Sample 1]
    D --> B2[Bootstrap Sample 2]
    D --> B3[Bootstrap Sample 3]
    D --> BN[Bootstrap Sample N]
    B1 --> T1[Tree 1 - random feature subset]
    B2 --> T2[Tree 2 - random feature subset]
    B3 --> T3[Tree 3 - random feature subset]
    BN --> TN[Tree N - random feature subset]
    T1 --> V[Aggregate Predictions - majority vote or average]
    T2 --> V
    T3 --> V
    TN --> V
```

**ပုံရှင်းလင်းချက် (Figure 2):** Training data မှ bootstrap sample N ခု ထုတ်သည်။ Sample တစ်ခုချင်းသည် replacement ပါသော random ရွေးချယ်မှု ဖြစ်သဖြင့် row တစ်ခုတည်း နှစ်ကြိမ်သုံးကြိမ် ပါနိုင်သည်။ Sample တစ်ခုချင်းပေါ်တွင် split တိုင်း၌ random feature subset သာ စဉ်းစားသော tree တစ်ခုစီ train လုပ်သည်။ Prediction အဆင့်တွင် tree အားလုံး၏ အဖြေကို majority vote (classification) သို့မဟုတ် average (regression) ဖြင့် ပေါင်းစပ်သည်။ Randomness နှစ်ခုက tree များကို ကွဲပြားစေပြီး ကွဲပြားမှုက variance လျှော့ချရေး၏ သော့ချက် ဖြစ်သည်။

Randomness အရင်းအမြစ် နှစ်ခုက tree များကို diverse ဖြစ်စေသည် —

**Bagging (bootstrap aggregating)** — tree တစ်ခုချင်းကို bootstrap sample (training data မှ replacement ပါသော random sample) ပေါ်တွင် train လုပ်သည်။ Original sample ၏ 63% ခန့်သည် bootstrap တစ်ခုချင်းတွင် ပါဝင်လာသည် (ကျန်သည်မှာ out-of-bag sample ဖြစ်ပြီး validation အဖြစ် သုံးနိုင်သည်)။

**Feature randomization** — split တိုင်းတွင် random feature subset ကိုသာ စဉ်းစားသည်။ Classification အတွက် default သည် $\sqrt{n_{\text{features}}}$၊ regression အတွက် $n_{\text{features}}/3$ ဖြစ်သည်။ ဤကန့်သတ်ချက်က tree အားလုံး တူညီသော dominant feature ပေါ်တွင် split မလုပ်မိစေရန် တားဆီးသည်။

အဓိကထိုးထွင်းဉာဏ် — decorrelated tree များစွာကို average လုပ်ခြင်းသည် bias မတိုးစေဘဲ variance လျှော့ချသည်။ Tree တစ်ခုချင်းသည် အလယ်အလတ်သာ ဖြစ်နိုင်သော်လည်း ensemble သည် အားကောင်းသည်။

### Feature importance

Random forest သည် feature importance score ကို သဘာဝအလျောက် ပေးနိုင်သည်။ အသုံးအများဆုံးနည်းလမ်းမှာ —

**Mean Decrease in Impurity (MDI)** — feature တစ်ခုချင်းအတွက် ထို feature ကို သုံးထားသော tree အားလုံး၊ node အားလုံး၏ impurity လျှော့ချမှု စုစုပေါင်းကို ပေါင်းသည်။ အစောပိုင်း split များတွင် impurity ပိုလျှော့ချပေးသော feature သည် ပိုအရေးကြီးသည် —

```math
\text{importance}(\text{feature}_j) = \sum_{\text{nodes where feature}_j \text{ is used}} \frac{n_{\text{samples at node}}}{n_{\text{total samples}}} \cdot \text{impurity\_decrease}
```

$n_{\text{samples at node}}$ သည် ထို node ရှိ sample အရေအတွက်၊ $n_{\text{total samples}}$ သည် training sample စုစုပေါင်း ဖြစ်သည်။ MDI သည် မြန်သည် (training အတွင်း တွက်ပြီးသား ဖြစ်သည်) သို့သော် high-cardinality feature နှင့် split point များစွာရှိသော feature ဘက်သို့ biased ဖြစ်သည်။

**Permutation importance** သည် အခြားရွေးချယ်စရာ ဖြစ်သည် — feature တစ်ခု၏ value များကို shuffle လုပ်ပြီး model ၏ accuracy မည်မျှ ကျဆင်းသည်ကို တိုင်းတာသည်။ ပိုစိတ်ချရသော်လည်း ပိုနှေးသည်။

### When trees beat neural networks

Tabular data တွင် tree နှင့် forest သည် neural network ထက် လွှမ်းမိုးသည် —

| Factor | Trees | Neural networks |
|--------|-------|----------------|
| Mixed types (numeric + categorical) | Native support | Need encoding |
| Small datasets (< 10k rows) | Work well | Overfit |
| Feature interactions | Found by splitting | Need architecture design |
| Interpretability | Full transparency | Black box |
| Training time | Minutes | Hours |
| Hyperparameter sensitivity | Low | High |

Neural network သည် spatial သို့မဟုတ် sequential structure ရှိသော data (image, text, audio) တွင် အနိုင်ရသည်။ Feature ဇယားပြားများအတွက်မူ tree သည် default ဖြစ်သည်။

![Decision tree split plate](../../images/ch06_tree_split.svg)

*Figure — feature space ကို threshold split ဖြင့် rectangular region များ ခွဲခြားပုံ။*

### Build It — အဆင့် ၄ ဆင့်ဖြင့် တည်ဆောက်ခြင်း

**Step 1 — Gini impurity နှင့် entropy** — label list မှ class count ရေတွက်ပြီး အထက်ပါ formula အတိုင်း တွက်သည်။ Empty set အတွက် 0.0 ပြန်ပေးသည်။

```python
import math

def gini_impurity(labels):
    n = len(labels)
    if n == 0:
        return 0.0
    counts = {}
    for label in labels:
        counts[label] = counts.get(label, 0) + 1
    return 1.0 - sum((c / n) ** 2 for c in counts.values())

def entropy(labels):
    n = len(labels)
    if n == 0:
        return 0.0
    counts = {}
    for label in labels:
        counts[label] = counts.get(label, 0) + 1
    return -sum(
        (c / n) * math.log2(c / n) for c in counts.values() if c > 0
    )
```

**Step 2 — Best split ရှာခြင်း** — feature တိုင်း၊ threshold တိုင်းကို စမ်းပြီး information gain အမြင့်ဆုံးကို ပြန်ပေးသည်။ Child တစ်ခုခု empty ဖြစ်လျှင် gain 0 ပြန်သည်။

```python
def information_gain(parent_labels, left_labels, right_labels, criterion="gini"):
    measure = gini_impurity if criterion == "gini" else entropy
    n = len(parent_labels)
    n_left = len(left_labels)
    n_right = len(right_labels)
    if n_left == 0 or n_right == 0:
        return 0.0
    parent_impurity = measure(parent_labels)
    child_impurity = (
        (n_left / n) * measure(left_labels) +
        (n_right / n) * measure(right_labels)
    )
    return parent_impurity - child_impurity
```

**Step 3 — DecisionTree class** — recursive splitting, prediction, feature importance tracking။ `_build` သည် tree ၏ နှလုံးသား ဖြစ်သည် — node သည် pure ဖြစ်လျှင် သို့မဟုတ် pre-pruning limit တစ်ခုခုနှင့် တိုက်လျှင် leaf လုပ်သည်၊ မဟုတ်လျှင် best split ယူပြီး child နှစ်ခုလုံးတွင် recurse လုပ်သည်။ Constructor parameter များမှာ `max_depth`, `min_samples_split`, `min_samples_leaf`, `criterion`, `max_features` ဖြစ်သည်။ Split တစ်ခုချင်း၏ weighted gain ကို `feature_importances_` တွင် စုဆောင်းပြီး fit အဆုံးတွင် normalize လုပ်သည်။ Prediction သည် root မှ leaf အထိ threshold နှိုင်းယှဉ်ကာ ဆင်းသွားခြင်း ဖြစ်သည်။

**Step 4 — RandomForest class** — bootstrap sampling, feature randomization, majority voting။ Fit တွင် tree တစ်ခုချင်းအတွက် `[random.randint(0, n - 1) for _ in range(n)]` ဖြင့် index များ ရွေးကာ bootstrap sample တည်ဆောက်သည်။ Tree တစ်ခုချင်းကို `max_features="sqrt"` ဖြင့် train လုပ်သည်။ Predict တွင် tree အားလုံး၏ vote ကို ရေတွက်ပြီး အများဆုံး vote ရ class ကို ပြန်ပေးသည်။

ဤ course ၏ [lab.py](lab.py) သည် အထက်ပါ အဆင့်များကို stdlib ဖြင့် implement လုပ်ထားသည် — `random.Random(42)` instance ဖြင့် deterministic ဖြစ်အောင် ထိန်းထားသည်။

### Use It နှင့် Ship It

scikit-learn တွင် random forest train လုပ်ခြင်းသည် သုံးကြောင်းသာ ဖြစ်သည် —

```python
from sklearn.ensemble import RandomForestClassifier
from sklearn.datasets import load_iris
from sklearn.model_selection import train_test_split

X, y = load_iris(return_X_y=True)
X_train, X_test, y_train, y_test = train_test_split(X, y, random_state=42)

rf = RandomForestClassifier(n_estimators=100, random_state=42)
rf.fit(X_train, y_train)
```

လက်တွေ့တွင် gradient boosted tree များ (XGBoost, LightGBM, CatBoost) သည် random forest ထက် မကြာခဏ ပိုအားကောင်းသည် — tree များကို sequentially တည်ဆောက်ပြီး tree တစ်ခုချင်းက ယခင် tree ၏ error ကို ပြင်ဆေသောကြောင့် ဖြစ်သည်။ သို့သော် random forest သည် misconfigure လုပ်ရန် ခက်ခဲပြီး hyperparameter tuning မလိုသလောက် ဖြစ်သည်။

SOURCE ၏ Ship It အပိုင်းသည် `outputs/prompt-tree-interpreter.md` ကို ထုတ်ပေးသည် — trained tree ၏ structure (depth, feature, split threshold, accuracy) ကို business stakeholder နားလည်သော plain-language စည်းမျဉ်းများအဖြစ် ပြန်ဆိုပေးသည့် prompt ဖြစ်သည်။ Feature importance အဆင့်သတ်မှတ်ခြင်း၊ overfitting သို့မဟုတ် leakage flag ထောင်ခြင်း၊ next step အကြံပြုခြင်းတို့ ပါဝင်သည်။ Code မဖတ်တတ်သူအား tree-based model ရှင်းပြရမည့်အခါတိုင်း သုံးနိုင်သည်။

### Exercises နှင့် Further Reading (SOURCE မှ)

SOURCE.md ၏ လေ့ကျင့်ခန်းများ — (1) class 3 ခုရှိ 2D dataset တွင် max_depth=2 နှင့် 10 ၏ rectangular decision boundary နှိုင်းယှဉ်ခြင်း၊ (2) $y = \sin(x) + \text{noise}$ point 200 အတွက် variance reduction regression tree implement လုပ်ခြင်း၊ (3) tree 1, 5, 10, 50, 200 ခုဖြင့် forest တည်ဆောက်ပြီး test accuracy သည် plateau ဖြစ်သော်လည်း မကျဆင်းကြောင်း (forest သည် overfitting ခုခံကြောင်း) ကြည့်ခြင်း၊ (4) Gini vs entropy ကို dataset 5 ခုတွင် နှိုင်းယှဉ်ခြင်း (ရလဒ်များ ဆင်တူတတ်သည် — criterion နှစ်ခုလုံးသည် purity တိုင်းတာမှုဖြစ်ပြီး အစွန်းရောက်တန်ဖိုးများ တူညီသောကြောင့် ဖြစ်သည်)၊ (5) high-cardinality noise feature ပါ dataset တွင် MDI နှင့် permutation importance နှိုင်းယှဉ်ခြင်း (MDI က noise feature ကို အဆင့်မြင့်မြင့် သတ်မှတ်တတ်ပြီး permutation က မသတ်မှတ်ပေ)။ Further Reading — Breiman "Random Forests" (2001)၊ Grinsztajn et al. (2022)၊ scikit-learn Decision Trees docs၊ Chen & Guestrin "XGBoost" (2016)။

## နည်းလမ်း နှိုင်းယှဉ်ချက်

| Aspect | Single Decision Tree | Random Forest | Neural Network |
|---|---|---|---|
| အသုံးချမှု | ရှင်းပြရလွယ်သော စည်းမျဉ်းလိုသည့် tabular task | Tabular data ၏ default strong baseline | Image, text, audio ကဲ့သို့ structured signal |
| အားသာချက် | Full interpretability၊ train မြန်၊ scaling မလို | Variance နည်း၊ overfitting ခုခံနိုင်၊ tuning မလိုသလောက် | Spatial/sequential pattern သင်ယူနိုင်၊ data များလေ ကောင်းလေ |
| အားနည်းချက် | High variance — data အနည်းငယ်ပြောင်းလျှင် tree လုံးဝပြောင်း | Single tree ထက် ရှင်းပြရခက်၊ memory ပိုသုံး | Tabular data တွင် overfit လွယ်၊ tuning ခက်၊ black box |
| Overfitting ထိန်းချုပ်နည်း | Pre-pruning (max depth, min samples) / post-pruning | Bagging + feature randomization ဖြင့် variance လျှော့ | Regularization, dropout, early stopping |

Split criterion နှစ်ခုကိုလည်း နှိုင်းယှဉ်နိုင်သည် — Gini သည် log မလိုသဖြင့် တွက်ရမြန်ပြီး entropy သည် information theory နှင့် တိုက်ရိုက်ချိတ်ဆက်သည်။ လက်တွေ့တွင် ၎င်းတို့ရွေးသော split များ ဆင်တူတတ်သဖြင့် accuracy ကွာခြားမှု နည်းပါးသည်။

## AI နှင့် ဆက်စပ်မှု (AI Connection)

ယနေ့ ဉာဏ်ရည်တု (Artificial Intelligence) system များတွင် tree-based model သည် နေရာသုံးခု၌ အရေးပါသည်။ ပထမ — production ၏ tabular prediction အများစု (fraud detection, churn prediction, credit scoring) တွင် random forest နှင့် gradient boosted tree သည် ပင်မ model ဖြစ်နေဆဲ ဖြစ်သည်။ Feature store မှ ထုတ်သော feature များပေါ်တွင် scaling မလိုဘဲ train နိုင်ခြင်းက pipeline ကို ရိုးရှင်းစေသည်။ ဒုတိယ — **model monitoring** တွင် feature importance သည် drift စောင့်ကြည့်ရေး၏ လမ်းညွှန် ဖြစ်သည် — MDI အမြင့်ဆုံး feature ၏ distribution ပြောင်းလဲလာလျှင် model performance ကျဆင်းနိုင်ခြေ အမြင့်ဆုံး ဖြစ်သဖြင့် ထို feature ကို ဦးစားပေး စောင့်ကြည့်ရသည်။ သို့သော် MDI ၏ high-cardinality bias ကြောင့် အရေးကြီးဆုံး feature ဆုံးဖြတ်ရာတွင် permutation importance ဖြင့် အတည်ပြုသင့်သည်။ တတိယ — LLM နှင့် agent system များတွင် tree ၏ interpretability သင်ခန်းစာသည် ရှင်းပြနိုင်သော AI (explainable AI) ၏ ရှေ့ပြေး ဖြစ်သည် — SOURCE ၏ tree-interpreter prompt ကဲ့သို့ model structure ကို plain-language စည်းမျဉ်းအဖြစ် ပြန်ဆိုခြင်းသည် ယနေ့ LLM evaluation report များနှင့် agent tool calling ဆုံးဖြတ်ချက်များကို လူအား ရှင်းပြရာတွင် တိုက်ရိုက် အသုံးဝင်သော pattern ဖြစ်သည်။

## လက်တွေ့ဥပမာ

Impurity တွက်ချက်မှုနှင့် threshold scan ကို Python stdlib ဖြင့် ကိုယ်တိုင် run ကြည့်မည် —

```python
import math
from collections import Counter

def gini(labels):
    n = len(labels)
    counts = Counter(labels)
    return 1.0 - sum((c / n) ** 2 for c in counts.values())

def entropy(labels):
    n = len(labels)
    counts = Counter(labels)
    return -sum((c / n) * math.log2(c / n) for c in counts.values())

labels = ["cat"] * 6 + ["dog"] * 4
print(f"Gini(6 cats, 4 dogs)    = {gini(labels):.4f}")
print(f"Entropy(6 cats, 4 dogs) = {entropy(labels):.4f} bits")

X = [[1.0], [2.0], [3.0], [4.0], [5.0], [6.0]]
y = [0, 0, 0, 1, 1, 1]
best = (None, -1.0)
for i in range(len(X) - 1):
    t = (X[i][0] + X[i + 1][0]) / 2.0
    left = [y[k] for k in range(len(X)) if X[k][0] <= t]
    right = [y[k] for k in range(len(X)) if X[k][0] > t]
    gain = gini(y) - (len(left) / 6) * gini(left) - (len(right) / 6) * gini(right)
    print(f"threshold {t}: gain = {gain:.4f}")
    if gain > best[1]:
        best = (t, gain)
print(f"best threshold = {best[0]}, gain = {best[1]:.4f}")
```

တကယ် run ရလဒ် —

```text
Gini(6 cats, 4 dogs)    = 0.4800
Entropy(6 cats, 4 dogs) = 0.9710 bits
threshold 1.5: gain = 0.1000
threshold 2.5: gain = 0.2500
threshold 3.5: gain = 0.5000
threshold 4.5: gain = 0.2500
threshold 5.5: gain = 0.1000
best threshold = 3.5, gain = 0.5000
```

Threshold 3.5 သည် class 0 သုံးခုနှင့် class 1 သုံးခုကို pure child နှစ်ခုအဖြစ် ခွဲထုတ်ပေးသဖြင့် parent Gini 0.5 တစ်ခုလုံး လျော့ကျသွားသည်။ Lab ၏ exercise 2 သည် ဤရလဒ်ကို assert ဖြင့် စစ်ဆေးသည်။

## သတိထားရမည့်အချက်များ

- **Unlimited depth = memorization** — Stopping condition မရှိသော tree သည် noisy label များကိုပါ မှတ်သားပြီး test accuracy ကျဆင်းသည်။ Lab exercise 4 တွင် unlimited tree ၏ train accuracy 1.0 ဖြစ်သော်လည်း test accuracy သည် depth-1 tree ထက် နိမ့်ကြောင်း တွေ့ရမည်။
- **Wrong metric** — Imbalanced Data (class အချိုးအစား မညီမျှသော data) တွင် accuracy သက်သက် မလုံလောက်ပေ။ Precision, recall ကို တွဲကြည့်ရမည်။
- **MDI bias** — High-cardinality feature (ID ကဲ့သို့ value မတူများစွာရှိသော column) သည် split point များသဖြင့် MDI importance မြင့်တတ်သည်။ ၎င်းသည် အမှန်တကယ် အရေးကြီးမှု မဟုတ်ပေ — permutation importance ဖြင့် အတည်ပြုရမည်။
- **Leakage** — Target နှင့် တိုက်ရိုက်ဆက်စပ်နေသော feature (ဥပမာ — ချေးငွေ approve ပြီးမှ ရရှိသော column) ပါလျှင် tree သည် ထို feature ပေါ်တွင်သာ split လုပ်ပြီး လက်တွေ့တွင် အသုံးမဝင်သော model ဖြစ်သွားမည်။ Train/test split ကိုလည်း အချိန်အလိုက် data တွင် walk-forward ဖြင့် လုပ်ရမည်။
- **Drift** — Feature distribution ပြောင်းလဲလာလျှင် သင်ယူထားသော threshold များသည် ခေတ်မမီတော့ပေ။ Importance မြင့်သော feature များကို ဦးစားပေး monitor လုပ်ပြီး retrain trigger သတ်မှတ်သင့်သည်။
- **Extrapolation မလုပ်နိုင်** — Regression tree သည် training range အပြင်ဘက်တွင် constant သာ predict လုပ်သည်။ Trend ဆက်လက်တက်မည့် data အတွက် linear model နှင့် ပေါင်းစဉ်းစားသင့်သည်။

## မိမိကိုယ်ကို စစ်ဆေးခြင်း

1. Pure node တစ်ခု၏ Gini impurity နှင့် entropy သည် အဘယ်ကြောင့် သုညဖြစ်သနည်း။
   **အဖြေ** — Class တစ်ခုတည်းသာ ရှိသဖြင့် $p_k = 1$ ဖြစ်ပြီး Gini = 1 − 1² = 0၊ entropy = −1·log2(1) = 0 ဖြစ်သည်။ မရေရာမှု လုံးဝမရှိတော့ပေ။
2. Information gain တွင် child impurity ကို sample အချိုးဖြင့် weight လုပ်ရသည်မှာ အဘယ်ကြောင့်နည်း။
   **အဖြေ** — Sample တစ်ခုပါ child ၏ purity သည် sample ရာချီပါ child ၏ purity ထက် အရေးပါမှု နည်းသည်။ Weight မလုပ်လျှင် သေးငယ်သော pure child တစ်ခုက ကြီးမားသော mixed child ကို ဖုံးကွယ်သွားနိုင်သည်။
3. Random forest တွင် feature randomization မရှိဘဲ bagging သာ သုံးလျှင် မည်သို့ဖြစ်နိုင်သနည်း။
   **အဖြေ** — Dominant feature တစ်ခုရှိလျှင် tree အားလုံး ထို feature ပေါ်တွင် တူညီစွာ split လုပ်ပြီး tree များ correlated ဖြစ်သွားသည်။ Averaging ၏ variance လျှော့ချမှု အားပျော့သွားသည်။
4. Max depth ကန့်သတ်ခြင်းသည် bias နှင့် variance ကို မည်သို့ သက်ရောက်သနည်း။
   **အဖြေ** — Depth ငယ်လျှင် model ရိုးရှင်းသွားသဖြင့် variance လျှော့ပြီး bias တိုးသည်။ Depth ကြီးလျှင် bias လျှော့ပြီး variance တိုးကာ Overfitting ဖြစ်နိုင်ခြေ မြင့်လာသည်။

## Technical review notes

- SOURCE.md ၏ formula အားလုံး (Gini, entropy, information gain, variance reduction, MDI importance) ကို မူရင်းအတိုင်း ထိန်းသိမ်းထားသည်။ 6 cats / 4 dogs ဥပမာ၏ Gini 0.48 နှင့် entropy 0.971 bits ကို lab exercise 1 တွင် တကယ်တွက်စစ်ထားသည် (entropy အတိအကျ 0.9709505944…)။
- လက်တွေ့ဥပမာ snippet ကို ကိုယ်တိုင် run ပြီး ရလဒ်အစစ်ကို ကူးထည့်ထားသည်။ Threshold scan ၏ gain တန်ဖိုးများ (0.1, 0.25, 0.5, 0.25, 0.1) သည် လက်တွက်နှင့် ကိုက်ညီသည်။
- သမိုင်းအချက်များ — CART စာအုပ် (Breiman, Friedman, Olshen, Stone, 1984)၊ ID3 (Quinlan, 1986)၊ C4.5 (1993)၊ bagging (Breiman, 1996)၊ Random Forests (Breiman, 2001) — သည် well-established အချက်များ ဖြစ်သည်။ SOURCE.md တွင် သမိုင်းအပိုင်း သီးသန့်မပါသဖြင့် ပြင်ပအသိပညာဖြင့် ဖြည့်စွက်ထားကြောင်း မှတ်တမ်းတင်သည်။ Breiman (2001)၊ Grinsztajn et al. (2022)၊ Chen & Guestrin (2016) ကို SOURCE ၏ Further Reading မှ တိုက်ရိုက်ကိုးကားသည်။
- Lab သည် brief ၏ 4-exercise plan အတိုင်း ဖြစ်သည် (gini_and_entropy, best_split_search, build_tree_recursive, tree_overfit_depth)။ MODULE_SPEC ၏ စတုတ္ထ exercise (random_forest) နေရာတွင် brief plan ၏ tree_overfit_depth ကို ဦးစားပေးထားသည် — random forest အယူအဆကို explanation တွင် အပြည့်အစုံ ဖုံးအုပ်ထားပြီး bagging variance လေ့ကျင့်မှုကို Module 08 တွင် ဆက်လက်လေ့လာနိုင်သည်။
- SOURCE ၏ DecisionTree code သည် module-level `random` ကို သုံးထားသည်။ ဤ course ၏ lab သည် determinism စည်းမျဉ်းအရ `random.Random(42)` instance ကိုသာ သုံးသည်။ Source ၏ code semantics (greedy split, midpoint threshold, majority leaf) ကို မပြောင်းလဲစေဘဲ ထိန်းထားသည်။
- မသေချာသေးသည့်အချက် — SOURCE ၏ entropy ဥပမာတွင် log2 တန်ဖိုးများကို ဒသမ ၃ နေရာဖြတ်ပြထားသည် (-0.737, -1.322)။ အမှန်တကယ်တန်ဖိုးမှာ log2(0.6) = -0.73697…၊ log2(0.4) = -1.32193… ဖြစ်ပြီး ရလဒ် 0.971 မှာ မှန်ကန်သည်။