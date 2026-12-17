# Module 07 — Support Vector Machines (Support Vector Machines — Maximum Margin)

> Source lesson — [support-vector-machines](https://aiengineeringfromscratch.com/learn/ml-fundamentals/support-vector-machines)။ မူရင်း English lesson အပြည့်အစုံကို [`SOURCE.md`](SOURCE.md) တွင် သိမ်းထားသည်။
> Type — Build။ Lab — exercise ၄ ခု။

## ရည်ရွယ်ချက်

Class နှစ်ခုကို ခွဲခြားသည့် မျဉ်း (hyperplane) အများအပြား ရှိသည့်အနက် margin အကျယ်ဆုံး မျဉ်းကို ရွေးချယ်သည့် maximum margin နိယာမကို နားလည်စေရန် ဖြစ်သည်။ Hinge loss နှင့် subgradient descent ဖြင့် linear SVM ကို သုညမှ implement လုပ်နိုင်ရမည်။ Support vector များကို ခွဲခြားသိမြင်ခြင်း၊ C parameter ၏ margin width နှင့် classification error trade-off၊ kernel trick ဖြင့် nonlinear boundary သင်ယူခြင်းတို့ကို လက်တွေ့ ကျင့်သုံးနိုင်ရမည်။ ဤ course ၏ သမိုင်းအချက်များနှင့် သင်္ချာဖော်မြူလာများကို စစ်ဆေးထားသည်။ သို့သော် library version နှင့် API များသည် ပြောင်းလဲနိုင်သဖြင့် run မီ မိမိ version ၏ official documentation ကို စစ်ပါ။

## လိုအပ်ချက်

- Module 02 — `../02_linear_regression/explanation.md` (gradient descent၊ Loss (ဆုံးရှုံးမှု)၊ regularization)
- Module 03 — `../03_logistic_regression/explanation.md` (linear classifier၊ decision boundary)
- Vector dot product၊ norm နှင့် အခြေခံ optimization သဘောတရား (convex function ၏ global minimum)
- Python function၊ list comprehension နှင့် loop

## ပါဝင်သည့် အကြောင်းအရာ

| အပိုင်း | Source heading | အကျဉ်းချုပ် |
|---|---|---|
| 1 | Learning Objectives | Linear SVM ကို သုညမှရေးခြင်း၊ support vector ရှာခြင်း၊ kernel နှိုင်းယှဉ်ခြင်း၊ C trade-off |
| 2 | The Problem | ခွဲခြားနိုင်သည့် မျဉ်းအများအပြားထဲမှ margin အကျယ်ဆုံးကို ရွေးခြင်း |
| 3 | The maximum margin classifier | `w^T x + b = 0`၊ distance formula၊ margin width `2/‖w‖`၊ convex QP |
| 4 | Support vectors: the critical few | Boundary ကို ဆုံးဖြတ်သည့် အနီးဆုံး point များ၊ memory efficiency |
| 5 | Soft margin: the C parameter | Slack variable `ξ_i`၊ C ကြီးလျှင် margin ကျဉ်း၍ error နည်းခြင်း |
| 6 | Hinge loss | `max(0, 1 − y f(x))`၊ logistic loss နှင့် နှိုင်းယှဉ်ချက် |
| 7 | Training with gradient descent | Primal formulation ၏ subgradient၊ epoch တစ်ခုလျှင် `O(n·d)` |
| 8 | Dual formulation and kernel trick | Lagrangian dual၊ linear/polynomial/RBF kernel၊ feature map ရှောင်ခြင်း |
| 9 | SVM for regression (SVR) | ε-tube၊ tube အတွင်း loss သုည |
| 10 | Why SVMs lost to deep learning (and when they still win) | Scale၊ feature engineering၊ ယနေ့ SVM အနိုင်ရသည့် အခြေအနေများ |
| 11 | Build It (Steps 1–4) | Hinge loss၊ LinearSVM class၊ kernel function များ၊ support vector identification |
| 12 | Use It | scikit-learn `SVC`/`LinearSVC`/`SVR`၊ feature scaling မဖြစ်မနေလိုခြင်း |
| 13 | Exercises / Key Terms / Further Reading | လေ့ကျင့်ခန်း၊ ဝေါဟာရ၊ Cortes & Vapnik (1995) အပါအဝင် ကျမ်းကိုးများ |

## Lab exercise များ

| # | Exercise | တစ်လိုင်း ရည်ရွယ်ချက် |
|---|---|---|
| 1 | `margin_and_hinge` | Geometric margin `|w·x+b|/‖w‖` နှင့် hinge loss တွက်ပြီး margin ≥ 1 တွင် loss = 0 စစ်ခြင်း |
| 2 | `svm_subgradient_step` | Linear SVM ကို subgradient descent ဖြင့်သင်ပြီး loss ကျဆင်း၍ margin > 0 စစ်ခြင်း |
| 3 | `svm_vs_logistic_boundary` | Data တစ်ခုတည်းပေါ်တွင် SVM နှင့် logistic regression boundary နှိုင်းယှဉ်ပြီး နှစ်ခုလုံး accuracy ≥ 0.9 စစ်ခြင်း |
| 4 | `soft_margin_c_effect` | C = 0.1 နှင့် C = 10 တွင် margin width နှင့် misclassification count ပြောင်းလဲပုံ ပြခြင်း |

## ဖိုင်စာရင်း

| ဖိုင် | အလုပ်တာဝန် |
|---|---|
| `README.md` | ဤဖိုင် |
| `explanation.md` | အဓိက သင်ခန်းစာ — maximum margin၊ hinge loss၊ kernel trick၊ SVR |
| `exercise.md` | Exercise ၄ ခု၏ လိုအပ်ချက်နှင့် စစ်နည်း |
| `solution.md` | အဖြေ ၄ ခု (တကယ် run ရလဒ်နှင့်တကွ) |
| `lab.py` | Standard library သာသုံးသော offline lab |
| `vocabulary.md` | ဝေါဟာရဇယား |
| `quiz.md` | ရွေးချယ်ဖြေ မေးခွန်း ၆ ခု |
| `SOURCE.md` | မူရင်း English lesson (ပြင်ခွင့်မရှိ) |

## Lab ကို run ခြင်း

Course root (`courses/ml`) မှ run ရမည် —

```bash
python3 modules/07_support_vector_machines/lab.py
```

Exercise တိုင်းအောင်မြင်လျှင် `[OK] exercise_N — ...` လိုင်း ထွက်မည်။ လေးခုလုံးအောင်မြင်လျှင် နောက်ဆုံးလိုင်းသည် အောက်ပါအတိုင်း ဖြစ်ရမည် —

```text
[PASS] All 4/4 exercises passed successfully.
```

Third-party library မလိုပါ။ Network မလိုပါ။ `random.Random(42)` ဖြင့် deterministic ဖြစ်သည်။

## Source

မူရင်း lesson — https://aiengineeringfromscratch.com/learn/ml-fundamentals/support-vector-machines (MIT license, rohitg00/ai-engineering-from-scratch)။ Provenance အပြည့်အစုံ — [`SOURCE.md`](SOURCE.md)။
