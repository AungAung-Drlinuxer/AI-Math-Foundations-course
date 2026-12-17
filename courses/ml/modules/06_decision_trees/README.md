# Module 06 — Decision Trees and Random Forests (Decision Trees နှင့် Random Forests)

> Source lesson — [decision-trees](https://aiengineeringfromscratch.com/learn/ml-fundamentals/decision-trees) (မူရင်း English lesson ကို `SOURCE.md` တွင် အပြည့်အစုံ ထားရှိသည်)။
> Type — Build။ Lab — exercise ၄ ခု။

## ရည်ရွယ်ချက်

ဤ module သည် decision tree classifier ကို သုညမှ တည်ဆောက်တတ်စေရန် ဖြစ်သည်။ Gini impurity, entropy, information gain တို့ကို ကိုယ်တိုင်တွက်တတ်ရမည်။ Recursive splitting ဖြင့် tree တည်ဆောက်ပြီး pre-pruning (max depth, min samples) ဖြင့် Overfitting ကို ထိန်းချုပ်တတ်ရမည်။ Bootstrap sampling နှင့် feature randomization ဖြင့် random forest ၏ variance လျှော့ချပုံကို နားလည်ရမည်။ MDI feature importance နှင့် permutation importance ကွာခြားချက်ကို သိရမည်။ Tabular data တွင် tree-based model များ ဘာကြောင့် အားကောင်းသည်ကို ရှင်းပြနိုင်ရမည်။

ဤ course ၏ သမိုင်းအချက်များနှင့် သင်္ချာဖော်မြူလာများကို စစ်ဆေးထားသည်။ သို့သော် library version နှင့် API များသည် ပြောင်းလဲနိုင်သဖြင့် run မီ မိမိ version ၏ official documentation ကို စစ်ပါ။

## လိုအပ်ချက်

- Module 01 — What Is Machine Learning (train/test split, Overfitting အခြေခံ)
- Probability အခြေခံ (proportion, log2)
- Python — recursion, dict, list comprehension

## ပါဝင်သည့် အကြောင်းအရာ

| အပိုင်း | Source heading | အကျဉ်းချုပ် |
|---|---|---|
| 1 | Learning Objectives / The Problem | Tabular data ပြဿနာ၊ tree-based model ၏ အားသာချက် |
| 2 | What a decision tree does | If/else split ဖြင့် feature space ကို rectangular region ခွဲခြင်း |
| 3 | Split criteria: measuring impurity | Gini impurity, entropy, information gain |
| 4 | How splitting works / Stopping conditions | Greedy threshold scan, pre-pruning, post-pruning |
| 5 | Decision trees for regression | Variance reduction, leaf mean prediction |
| 6 | Random forests: the power of ensembles | Bagging, feature randomization, majority vote |
| 7 | Feature importance / When trees beat neural networks | MDI vs permutation importance, tabular dominance |
| 8 | Build It — Steps 1–4 | Gini/entropy, best split, DecisionTree, RandomForest |
| 9 | Use It / Ship It | sklearn usage, boosted trees, tree interpreter prompt |
| 10 | Exercises / Key Terms / Further Reading | လေ့ကျင့်ခန်းများ၊ ဝေါဟာရ၊ ဆက်ဖတ်ရန် |

## Lab exercise များ

| # | Exercise | ရည်ရွယ်ချက် |
|---|---|---|
| 1 | `gini_and_entropy` | Pure node = 0, 50/50 entropy = 1.0, 6/4 Gini = 0.48 စစ်ခြင်း |
| 2 | `best_split_search` | 1D feature ပေါ်တွင် threshold scan လုပ်ပြီး လက်တွက်နှင့် တိုက်ခြင်း |
| 3 | `build_tree_recursive` | Depth-limited CART တည်ဆောက်ပြီး leaf prediction စစ်ခြင်း |
| 4 | `tree_overfit_depth` | Depth 1 vs unlimited ၏ train/test accuracy gap ဖြင့် overfitting ပြခြင်း |

## ဖိုင်စာရင်း

- `README.md` — ဤဖိုင်
- `explanation.md` — သဘောတရား အပြည့်အစုံ
- `exercise.md` — exercise ၄ ခု၏ လိုအပ်ချက်များ
- `solution.md` — အဖြေ code နှင့် တကယ် run ရလဒ်
- `lab.py` — stdlib-only implementation
- `vocabulary.md` — ဝေါဟာရဇယား
- `quiz.md` — ရွေးချယ်ဖြေ မေးခွန်း ၆ ခု
- `SOURCE.md` — မူရင်း English lesson (ပြင်ခွင့်မရှိ)

## Lab ကို run ခြင်း

Course root (`courses/ml`) မှ အောက်ပါ command ကို run ရမည် —

```bash
python3 modules/06_decision_trees/lab.py
```

မျှော်မှန်းရလဒ် — exercise တစ်ခုစီ၏ `[OK]` လိုင်း ၄ ကြောင်းနှင့် နောက်ဆုံးတွင် —

```text
[PASS] All 4/4 exercises passed successfully.
```

## Source provenance

မူရင်း lesson — [aiengineeringfromscratch.com/learn/ml-fundamentals/decision-trees](https://aiengineeringfromscratch.com/learn/ml-fundamentals/decision-trees)။ မူရင်းစာသား အပြည့်အစုံကို [SOURCE.md](SOURCE.md) တွင် sha256 pin ဖြင့် ထိန်းသိမ်းထားသည်။