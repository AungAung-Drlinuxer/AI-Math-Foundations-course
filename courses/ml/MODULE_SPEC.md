# Module Spec — ML Fundamentals: From Scratch to Production

Module တိုင်း၏ မဖြစ်မနေ ပါရမည့် အကြောင်းအရာ၊ lab exercise ၄ ခု၏ အမည်နှင့် တိကျသည့် တာဝန်၊ ပုံများ။
စာမူ စစ်ဆေးသည့်အခါ ဤဖိုင်ကို သတ်မှတ်ချက် အဖြစ် သုံးသည်။

Module တိုင်းတွင် `README.md`, `explanation.md`, `exercise.md`, `solution.md`, `lab.py`,
`vocabulary.md`, `quiz.md` ပါရမည်။ `SOURCE.md` (မူရင်း English lesson) သည် ပြင်ခွင့်မရှိသော
provenance ဖိုင်ဖြစ်သည်။ `vocabulary.md` တွင် term အနည်းဆုံး ၁၀ ခု (မြန်မာ ရှင်းလင်းချက်နှင့်
တွေ့ရသည့်နေရာ)၊ `quiz.md` တွင် ရွေးချယ်ဖြေ မေးခွန်း ၆ ခု (အဖြေနှင့် ရှင်းလင်းချက်ပါ) ပါရမည်။
အသေးစိတ် စည်းမျဉ်း — `WRITING_RULES.md`။ Course တစ်ခုလုံး၏ term များ — `GLOSSARY.md`။

**Lab စည်းမျဉ်း (module အားလုံးတူ)** — standard library Python သာ (numpy/sklearn မသုံးရ)။
`random.Random(42)` seed ဖြင့် deterministic။ `def exercise_1()` … `def exercise_4()`။
Exercise တိုင်းတွင် assert များ၊ တွက်ချက်မှုရလဒ် print တစ်ကြောင်း၊ နောက်ဆုံး
`[OK] exercise_N — <name>: <အတိုချုပ်>`။ `main()` က လေးခုလုံးခေါ်ပြီး
`[PASS] All 4/4 exercises passed successfully.` print ရမည်။ Run — `python3 modules/<folder>/lab.py`။

**Figure စည်းမျဉ်း (module အားလုံးတူ)** — explanation တွင် Mermaid diagram အနည်းဆုံး ၂ ခု။
Caption `**Figure N — ...**` (N = 1..n အစဉ်လိုက်)၊ diagram ပြီးလျှင်
`**ပုံရှင်းလင်းချက် (Figure N):** ...`။ Module plate `images/chNN_<name>.svg` ကို
explanation ထဲတွင် `![...](../../images/chNN_<name>.svg)` ဖြင့် ကိုးကားရမည်။

---

## Module 01 — `01_what_is_ml` (What Is Machine Learning — Machine Learning ၏ အခြေခံ — Learning Paradigms)

**Source lesson** — [what-is-machine-learning](https://aiengineeringfromscratch.com/learn/ml-fundamentals/what-is-machine-learning) (`SOURCE.md` တွင် အပြည့်အစုံ)။

**မဖြစ်မနေ ပါရမည့် အကြောင်းအရာ** — SOURCE.md ၏ အယူအဆအားလုံး (အောက်ပါ lab exercise များက
အဓိကအချက်များကို လက်တွေ့ကျင့်စေသည်)။ သမိုင်းနောက်ခံကို SOURCE.md တွင် ပါသည့်အတိုင်း
အတည်ပြုနိုင်သည့် အချက်များဖြင့်သာ ရေးရမည်။

**Lab ၄ ခု**
1. `nearest_centroid` — Toy data 2 class ကို class တစ်ခုချင်း၏ centroid ဖြင့် ခွဲပြီး accuracy တွက်သည် (train/test split ပါ)။
2. `train_test_split` — Deterministic shuffle (random.Random(42)) ဖြင့် 80/20 split လုပ်ပြီး class balance နှင့် leakage မရှိကြောင်း စစ်သည်။
3. `accuracy_and_confusion` — Confusion matrix ကို လက်ဖြင့် တည်ဆောက်ပြီး accuracy, precision, recall တွက်သည်။
4. `overfitting_demo` — 1-nearest-neighbor ၏ train accuracy = 1.0 ဖြစ်သော်လည်း noisy test တွင် ကျဆင်းကြောင်း ပြသည်။

---

## Module 02 — `02_linear_regression` (Linear Regression — Linear Regression — ပထမဆုံး Regression Model)

**Source lesson** — [linear-regression](https://aiengineeringfromscratch.com/learn/ml-fundamentals/linear-regression) (`SOURCE.md` တွင် အပြည့်အစုံ)။

**မဖြစ်မနေ ပါရမည့် အကြောင်းအရာ** — SOURCE.md ၏ အယူအဆအားလုံး (အောက်ပါ lab exercise များက
အဓိကအချက်များကို လက်တွေ့ကျင့်စေသည်)။ သမိုင်းနောက်ခံကို SOURCE.md တွင် ပါသည့်အတိုင်း
အတည်ပြုနိုင်သည့် အချက်များဖြင့်သာ ရေးရမည်။

**Lab ၄ ခု**
1. `mse_and_gradients` — MSE loss နှင့် w, b အလိုက် gradient ကို analytic formula ဖြင့် တွက်ပြီး numerical gradient နှင့် 1e-6 အတွင်း တိုက်သည်။
2. `gradient_descent_line` — Toy data (y = 2x + 1 + noise အနည်းငယ်) တွင် gradient descent ဖြင့် w, b ကို သင်ယူပြီး loss ကျဆင်းကြောင်း စစ်သည်။
3. `normal_equation` — 2×2 system ကို normal equation (XᵀX)w = Xᵀy ဖြင့် ဖြေပြီး gradient descent ရလဒ်နှင့် နှိုင်းယှဉ်သည်။
4. `ridge_and_r2` — Ridge penalty ပါသော closed-form ဖြင့် ဖြေပြီး R² score တွက်သည်; λ တိုးလျှင် coefficient ကျုံ့ကြောင်း ပြသည်။

---

## Module 03 — `03_logistic_regression` (Logistic Regression — Logistic Regression — Classification ၏အခြေခံ)

**Source lesson** — [logistic-regression](https://aiengineeringfromscratch.com/learn/ml-fundamentals/logistic-regression) (`SOURCE.md` တွင် အပြည့်အစုံ)။

**မဖြစ်မနေ ပါရမည့် အကြောင်းအရာ** — SOURCE.md ၏ အယူအဆအားလုံး (အောက်ပါ lab exercise များက
အဓိကအချက်များကို လက်တွေ့ကျင့်စေသည်)။ သမိုင်းနောက်ခံကို SOURCE.md တွင် ပါသည့်အတိုင်း
အတည်ပြုနိုင်သည့် အချက်များဖြင့်သာ ရေးရမည်။

**Lab ၄ ခု**
1. `sigmoid_and_bce` — Sigmoid, numerical stable BCE loss ကို implement လုပ်ပြီး p=0.5 တွင် loss = ln 2 စစ်သည်။
2. `gradient_descent_classifier` — Logistic regression ကို gradient descent ဖြင့် သင်ပြီး linearly separable toy data တွင် accuracy ≥ 0.9 စစ်သည်။
3. `decision_boundary` — 2D data အတွက် decision boundary (w·x + b = 0) ၏ တစ်ဖက်တစ်ချက်တွင် prediction ကွဲကြောင်း စစ်သည်။
4. `precision_recall` — Confusion matrix မှ precision, recall, F1 တွက်ပြီး accuracy နှင့် ကွာခြားချက်ကို imbalanced toy data ဖြင့် ပြသည်။

---

## Module 04 — `04_knn_and_distances` (K-Nearest Neighbors and Distances — KNN နှင့် Distance Metrics)

**Source lesson** — [knn-and-distances](https://aiengineeringfromscratch.com/learn/ml-fundamentals/knn-and-distances) (`SOURCE.md` တွင် အပြည့်အစုံ)။

**မဖြစ်မနေ ပါရမည့် အကြောင်းအရာ** — SOURCE.md ၏ အယူအဆအားလုံး (အောက်ပါ lab exercise များက
အဓိကအချက်များကို လက်တွေ့ကျင့်စေသည်)။ သမိုင်းနောက်ခံကို SOURCE.md တွင် ပါသည့်အတိုင်း
အတည်ပြုနိုင်သည့် အချက်များဖြင့်သာ ရေးရမည်။

**Lab ၄ ခု**
1. `euclidean_and_manhattan` — Euclidean, Manhattan, Chebyshev distance တို့ကို implement လုပ်ပြီး triangle inequality စစ်သည်။
2. `knn_predict` — k = 1, 3, 5 ဖြင့် KNN classifier ကို toy data ပေါ်တွင် run ပြီး majority vote မှန်ကန်ကြောင်း စစ်သည်။
3. `scaling_matters` — Feature scaling မလုပ်ဘဲနှင့် လုပ်ပြီး KNN prediction ပြောင်းလဲကြောင်း ပြသည် (unit mismatch ဥပမာ)။
4. `leave_one_out` — Leave-one-out cross-validation ဖြင့် k ရွေးချယ်ပြီး အကောင်းဆုံး k ကို ရွေးသည်။

---

## Module 05 — `05_naive_bayes` (Naive Bayes — Naive Bayes — Probabilistic Classification)

**Source lesson** — [naive-bayes](https://aiengineeringfromscratch.com/learn/ml-fundamentals/naive-bayes) (`SOURCE.md` တွင် အပြည့်အစုံ)။

**မဖြစ်မနေ ပါရမည့် အကြောင်းအရာ** — SOURCE.md ၏ အယူအဆအားလုံး (အောက်ပါ lab exercise များက
အဓိကအချက်များကို လက်တွေ့ကျင့်စေသည်)။ သမိုင်းနောက်ခံကို SOURCE.md တွင် ပါသည့်အတိုင်း
အတည်ပြုနိုင်သည့် အချက်များဖြင့်သာ ရေးရမည်။

**Lab ၄ ခု**
1. `bayes_rule` — P(A|B) ကို Bayes rule ဖြင့် တွက်ပြီး spam toy example (prior, likelihood, evidence) နှင့် စစ်သည်။
2. `naive_bayes_train` — Word-count Naive Bayes ကို Laplace smoothing ဖြင့် train လုပ်ပြီး spam/ham classification မှန်ကန်ကြောင်း စစ်သည်။
3. `log_space` — Log-probability ပေါင်းခြင်းဖြင့် underflow ရှောင်ကြောင်း ပြသည် (အလွန်သေးငယ်သော product ဥပမာ)။
4. `gaussian_nb` — Continuous feature အတွက် Gaussian Naive Bayes (mean, variance per class) ကို implement လုပ်ပြီး ခွဲခြားမှန်ကန်ကြောင်း စစ်သည်။

---

## Module 06 — `06_decision_trees` (Decision Trees and Random Forests — Decision Trees နှင့် Random Forests)

**Source lesson** — [decision-trees](https://aiengineeringfromscratch.com/learn/ml-fundamentals/decision-trees) (`SOURCE.md` တွင် အပြည့်အစုံ)။

**မဖြစ်မနေ ပါရမည့် အကြောင်းအရာ** — SOURCE.md ၏ အယူအဆအားလုံး (အောက်ပါ lab exercise များက
အဓိကအချက်များကို လက်တွေ့ကျင့်စေသည်)။ သမိုင်းနောက်ခံကို SOURCE.md တွင် ပါသည့်အတိုင်း
အတည်ပြုနိုင်သည့် အချက်များဖြင့်သာ ရေးရမည်။

**Lab ၄ ခု**
1. `gini_and_entropy` — Gini impurity နှင့် entropy ကို class proportion မှ တွက်ပြီး pure node = 0, uniform = အမြင့်ဆုံး စစ်သည်။
2. `best_split` — Candidate threshold များထဲမှ information gain အမြင့်ဆုံး split ကို ရွေးသည်။
3. `build_tree` — Depth-limited decision tree ကို recursive ဖြင့် တည်ဆောက်ပြီး toy data တွင် train accuracy စစ်သည်။
4. `random_forest` — Bootstrap sample + random feature subset ဖြင့် tree ၅ ခု တည်ဆောက်ပြီး majority vote သည် single tree ထက် တည်ငြိမ်ကြောင်း ပြသည်။

---

## Module 07 — `07_support_vector_machines` (Support Vector Machines — Support Vector Machines — Maximum Margin)

**Source lesson** — [support-vector-machines](https://aiengineeringfromscratch.com/learn/ml-fundamentals/support-vector-machines) (`SOURCE.md` တွင် အပြည့်အစုံ)။

**မဖြစ်မနေ ပါရမည့် အကြောင်းအရာ** — SOURCE.md ၏ အယူအဆအားလုံး (အောက်ပါ lab exercise များက
အဓိကအချက်များကို လက်တွေ့ကျင့်စေသည်)။ သမိုင်းနောက်ခံကို SOURCE.md တွင် ပါသည့်အတိုင်း
အတည်ပြုနိုင်သည့် အချက်များဖြင့်သာ ရေးရမည်။

**Lab ၄ ခု**
1. `margin_and_hinge` — Geometric margin နှင့် hinge loss ကို implement လုပ်ပြီး margin ≥ 1 တွင် loss = 0 စစ်သည်။
2. `svm_subgradient` — Linear SVM ကို subgradient descent ဖြင့် သင်ပြီး separable data တွင် margin > 0 စစ်သည်။
3. `c_effect` — C တန်ဖိုး အသေး/အကြီး နှင့် margin width, misclassification count ပြောင်းလဲကြောင်း ပြသည်။
4. `kernel_dot` — Polynomial kernel K(x,z) = (x·z + 1)² ကို explicit feature map နှင့် တွက်ချက်မှု တူညီကြောင်း စစ်သည် (kernel trick သက်သေ)။

---

## Module 08 — `08_ensemble_methods` (Ensemble Methods — Ensemble Methods — Bagging, Boosting, Stacking)

**Source lesson** — [ensemble-methods](https://aiengineeringfromscratch.com/learn/ml-fundamentals/ensemble-methods) (`SOURCE.md` တွင် အပြည့်အစုံ)။

**မဖြစ်မနေ ပါရမည့် အကြောင်းအရာ** — SOURCE.md ၏ အယူအဆအားလုံး (အောက်ပါ lab exercise များက
အဓိကအချက်များကို လက်တွေ့ကျင့်စေသည်)။ သမိုင်းနောက်ခံကို SOURCE.md တွင် ပါသည့်အတိုင်း
အတည်ပြုနိုင်သည့် အချက်များဖြင့်သာ ရေးရမည်။

**Lab ၄ ခု**
1. `bagging_variance` — Bootstrap resample ၁၀ ခု၏ mean variance သည် single sample ထက် ငယ်ကြောင်း တွက်ပြသည်။
2. `adaboost_weights` — AdaBoost ၏ sample weight update (error ပေါ်မူတည်၍) ကို implement လုပ်ပြီး weighted error ကျဆင်းကြောင်း စစ်သည်။
3. `gradient_boosting_residuals` — Squared loss အတွက် residual-fitting boosting ကို stump ၃ ဆင့်ဖြင့် run ပြီး loss ကျဆင်းကြောင်း စစ်သည်။
4. `voting_ensemble` — Hard voting နှင့် soft voting (probability average) ကို နှိုင်းယှဉ်ပြီး toy data တွင် ensemble accuracy ≥ single model စစ်သည်။

---

## Module 09 — `09_unsupervised_learning` (Unsupervised Learning — Unsupervised Learning — Clustering နှင့် Dimensionality Reduction)

**Source lesson** — [unsupervised-learning](https://aiengineeringfromscratch.com/learn/ml-fundamentals/unsupervised-learning) (`SOURCE.md` တွင် အပြည့်အစုံ)။

**မဖြစ်မနေ ပါရမည့် အကြောင်းအရာ** — SOURCE.md ၏ အယူအဆအားလုံး (အောက်ပါ lab exercise များက
အဓိကအချက်များကို လက်တွေ့ကျင့်စေသည်)။ သမိုင်းနောက်ခံကို SOURCE.md တွင် ပါသည့်အတိုင်း
အတည်ပြုနိုင်သည့် အချက်များဖြင့်သာ ရေးရမည်။

**Lab ၄ ခု**
1. `kmeans_lloyd` — K-means (Lloyd's algorithm) ကို deterministic init ဖြင့် run ပြီး inertia ကျဆင်းကြောင်းနှင့် cluster assignment မှန်ကန်ကြောင်း စစ်သည်။
2. `silhouette` — Silhouette coefficient ကို a(i), b(i) မှ တွက်ပြီး ကွဲပြားသော cluster များတွင် တန်ဖိုးမြင့်ကြောင်း စစ်သည်။
3. `dbscan_core_noise` — DBSCAN (eps, min_samples) ဖြင့် core/border/noise ခွဲပြီး noise point များကို -1 ပေးကြောင်း စစ်သည်။
4. `gmm_em` — 1D Gaussian mixture 2 ခုကို EM ၅ ဆင့်ဖြင့် fit ပြီး log-likelihood တိုးကြောင်းနှင့် mean များ မူရင်းနှင့် နီးကြောင်း စစ်သည်။

---

## Module 10 — `10_feature_engineering` (Feature Engineering & Selection — Feature Engineering — Data ကို Model နားလည်အောင်ပြင်ခြင်း)

**Source lesson** — [feature-engineering](https://aiengineeringfromscratch.com/learn/ml-fundamentals/feature-engineering) (`SOURCE.md` တွင် အပြည့်အစုံ)။

**မဖြစ်မနေ ပါရမည့် အကြောင်းအရာ** — SOURCE.md ၏ အယူအဆအားလုံး (အောက်ပါ lab exercise များက
အဓိကအချက်များကို လက်တွေ့ကျင့်စေသည်)။ သမိုင်းနောက်ခံကို SOURCE.md တွင် ပါသည့်အတိုင်း
အတည်ပြုနိုင်သည့် အချက်များဖြင့်သာ ရေးရမည်။

**Lab ၄ ခု**
1. `minmax_and_standard` — Min-max scaling နှင့် standardization (z-score) ကို implement လုပ်ပြီး range/mean/std စစ်သည်။
2. `one_hot_and_ordinal` — Categorical feature ကို one-hot နှင့် ordinal encoding ပြောင်းပြီး dimension မှန်ကန်ကြောင်း စစ်သည်။
3. `bag_of_words` — Text ၃ ကြောင်းမှ vocabulary + count vector တည်ဆောက်ပြီး TF တွက်သည်။
4. `imputation_and_leakage` — Train statistics ဖြင့်သာ test ကို impute လုပ်ခြင်း (leakage မရှိ) နှင့် full-data imputation (leakage ရှိ) ကို နှိုင်းယှဉ်ပြသည်။

---

## Module 11 — `11_feature_selection` (Feature Selection — Feature Selection — အရေးကြီးသော Feature များရွေးခြင်း)

**Source lesson** — [feature-selection](https://aiengineeringfromscratch.com/learn/ml-fundamentals/feature-selection) (`SOURCE.md` တွင် အပြည့်အစုံ)။

**မဖြစ်မနေ ပါရမည့် အကြောင်းအရာ** — SOURCE.md ၏ အယူအဆအားလုံး (အောက်ပါ lab exercise များက
အဓိကအချက်များကို လက်တွေ့ကျင့်စေသည်)။ သမိုင်းနောက်ခံကို SOURCE.md တွင် ပါသည့်အတိုင်း
အတည်ပြုနိုင်သည့် အချက်များဖြင့်သာ ရေးရမည်။

**Lab ၄ ခု**
1. `variance_threshold` — Low-variance feature များကို threshold ဖြင့် ဖယ်ထုတ်ပြီး ကျန် feature စာရင်း မှန်ကန်ကြောင်း စစ်သည်။
2. `mutual_information` — Discrete feature နှင့် label ကြား mutual information ကို joint count မှ တွက်ပြီး informative feature > noise feature စစ်သည်။
3. `rfe_loop` — Recursive feature elimination ကို simple model (nearest centroid) ဖြင့် run ပြီး feature count လျော့သွားကြောင်း စစ်သည်။
4. `permutation_importance` — Feature column ကို shuffle လုပ်ပြီး accuracy ကျဆင်းမှုမှ importance တွက်သည်; noise feature ၏ importance ≈ 0 စစ်သည်။

---

## Module 12 — `12_model_evaluation` (Model Evaluation — Model Evaluation — Metrics များကိုမှန်ကန်စွာဖတ်ခြင်း)

**Source lesson** — [model-evaluation](https://aiengineeringfromscratch.com/learn/ml-fundamentals/model-evaluation) (`SOURCE.md` တွင် အပြည့်အစုံ)။

**မဖြစ်မနေ ပါရမည့် အကြောင်းအရာ** — SOURCE.md ၏ အယူအဆအားလုံး (အောက်ပါ lab exercise များက
အဓိကအချက်များကို လက်တွေ့ကျင့်စေသည်)။ သမိုင်းနောက်ခံကို SOURCE.md တွင် ပါသည့်အတိုင်း
အတည်ပြုနိုင်သည့် အချက်များဖြင့်သာ ရေးရမည်။

**Lab ၄ ခု**
1. `stratified_kfold` — Stratified k-fold split (k=5) တွင် fold တိုင်း၏ class ratio တူညီကြောင်းနှင့် data point တိုင်း test တွင် တစ်ကြိမ်သာ ပါကြောင်း စစ်သည်။
2. `confusion_metrics` — Confusion matrix မှ precision, recall, F1, specificity တွက်ပြီး hand-computed တန်ဖိုးနှင့် စစ်သည်။
3. `roc_auc` — Threshold sweep ဖြင့် ROC curve ဆွဲပြီး trapezoidal AUC တွက်သည်; perfect classifier AUC = 1.0 စစ်သည်။
4. `regression_metrics` — MAE, RMSE, R² ကို တွက်ပြီး RMSE ≥ MAE နှင့် perfect prediction R² = 1.0 စစ်သည်။

---

## Module 13 — `13_bias_variance` (Bias-Variance Tradeoff — Bias-Variance Tradeoff — Overfitting နှင့် Underfitting)

**Source lesson** — [bias-variance](https://aiengineeringfromscratch.com/learn/ml-fundamentals/bias-variance) (`SOURCE.md` တွင် အပြည့်အစုံ)။

**မဖြစ်မနေ ပါရမည့် အကြောင်းအရာ** — SOURCE.md ၏ အယူအဆအားလုံး (အောက်ပါ lab exercise များက
အဓိကအချက်များကို လက်တွေ့ကျင့်စေသည်)။ သမိုင်းနောက်ခံကို SOURCE.md တွင် ပါသည့်အတိုင်း
အတည်ပြုနိုင်သည့် အချက်များဖြင့်သာ ရေးရမည်။

**Lab ၄ ခု**
1. `bias_variance_decomp` — Squared loss ၏ bias² + variance + noise decomposition ကို bootstrap model များဖြင့် တွက်ပြသည်။
2. `polynomial_overfit` — Degree 1, 3, 15 polynomial fit ၏ train/test error ကို နှိုင်းယှဉ်ပြီး overfitting ပြသည်။
3. `regularization_path` — Ridge λ တိုးလျှင် coefficient norm ကျုံ့ပြီး test error ၏ U-shape ကို ပြသည်။
4. `learning_curve` — Training set size တိုးလျှင် train/test error ချဉ်းကပ်ပုံ (learning curve) ကို တွက်ပြီး high-bias vs high-variance ခွဲခြားပြသည်။

---

## Module 14 — `14_hyperparameter_tuning` (Hyperparameter Tuning — Hyperparameter Tuning — Grid, Random, Bayesian)

**Source lesson** — [hyperparameter-tuning](https://aiengineeringfromscratch.com/learn/ml-fundamentals/hyperparameter-tuning) (`SOURCE.md` တွင် အပြည့်အစုံ)။

**မဖြစ်မနေ ပါရမည့် အကြောင်းအရာ** — SOURCE.md ၏ အယူအဆအားလုံး (အောက်ပါ lab exercise များက
အဓိကအချက်များကို လက်တွေ့ကျင့်စေသည်)။ သမိုင်းနောက်ခံကို SOURCE.md တွင် ပါသည့်အတိုင်း
အတည်ပြုနိုင်သည့် အချက်များဖြင့်သာ ရေးရမည်။

**Lab ၄ ခု**
1. `grid_search` — Parameter grid (k ∈ {1,3,5,7} × metric ∈ {euclid, manhattan}) ကို validation score ဖြင့် ရှာပြီး အကောင်းဆုံး combination ရွေးသည်။
2. `random_search` — Seed 42 ဖြင့် random search run ပြီး grid ထက် အနည်းဆုံး မဆိုးကြောင်းနှင့် budget တူညီကြောင်း စစ်သည်။
3. `early_stopping` — Validation loss မတိုးတော့လျှင် ရပ်တန့်သည့် training loop ကို simulate လုပ်ပြီး best epoch တွင် ရပ်ကြောင်း စစ်သည်။
4. `nested_cv` — Nested cross-validation (outer 3 × inner 3) ဖြင့် tuning bias မပါသော estimate ထုတ်ပြီး inner-only estimate နှင့် နှိုင်းယှဉ်သည်။

---

## Module 15 — `15_imbalanced_data` (Handling Imbalanced Data — Imbalanced Data — ရှားပါးသော Class ကိုကိုင်တွယ်ခြင်း)

**Source lesson** — [imbalanced-data](https://aiengineeringfromscratch.com/learn/ml-fundamentals/imbalanced-data) (`SOURCE.md` တွင် အပြည့်အစုံ)။

**မဖြစ်မနေ ပါရမည့် အကြောင်းအရာ** — SOURCE.md ၏ အယူအဆအားလုံး (အောက်ပါ lab exercise များက
အဓိကအချက်များကို လက်တွေ့ကျင့်စေသည်)။ သမိုင်းနောက်ခံကို SOURCE.md တွင် ပါသည့်အတိုင်း
အတည်ပြုနိုင်သည့် အချက်များဖြင့်သာ ရေးရမည်။

**Lab ၄ ခု**
1. `accuracy_trap` — 99:1 imbalanced data တွင် all-negative classifier ၏ accuracy = 0.99 ဖြစ်သော်လည်း recall = 0 ဖြစ်ကြောင်း ပြသည်။
2. `class_weights` — Weighted loss ဖြင့် minority class ကို အလေးပေးပြီး recall တိုးကြောင်း စစ်သည်။
3. `smote_toy` — SMOTE ၏ interpolation (x_new = x + λ(x_neighbor − x)) ကို implement လုပ်ပြီး synthetic point သည် segment ပေါ်တွင် ရှိကြောင်း စစ်သည်။
4. `threshold_tuning` — Threshold sweep ဖြင့် precision-recall trade-off ပြပြီး F1 အမြင့်ဆုံး threshold ရွေးသည်။

---

## Module 16 — `16_anomaly_detection` (Anomaly Detection — Anomaly Detection — ပုံမှန်မဟုတ်သည်ကိုရှာခြင်း)

**Source lesson** — [anomaly-detection](https://aiengineeringfromscratch.com/learn/ml-fundamentals/anomaly-detection) (`SOURCE.md` တွင် အပြည့်အစုံ)။

**မဖြစ်မနေ ပါရမည့် အကြောင်းအရာ** — SOURCE.md ၏ အယူအဆအားလုံး (အောက်ပါ lab exercise များက
အဓိကအချက်များကို လက်တွေ့ကျင့်စေသည်)။ သမိုင်းနောက်ခံကို SOURCE.md တွင် ပါသည့်အတိုင်း
အတည်ပြုနိုင်သည့် အချက်များဖြင့်သာ ရေးရမည်။

**Lab ၄ ခု**
1. `zscore_iqr` — Z-score (|z| > 3) နှင့် IQR (Q1 − 1.5·IQR, Q3 + 1.5·IQR) ဖြင့် outlier ရှာပြီး injected anomaly များ ဖမ်းမိကြောင်း စစ်သည်။
2. `isolation_forest_toy` — Random split tree ၏ path length ဖြင့် anomaly score တွက်ပြီး anomaly သည် normal ထက် path တိုကြောင်း စစ်သည်။
3. `lof_toy` — Local outlier factor ကို k-distance ratio ဖြင့် ခန့်မှန်းတွက်ပြီး local anomaly ဖမ်းမိကြောင်း စစ်သည်။
4. `contamination_choice` — Contamination parameter ပြောင်းလျှင် flagged count မည်သို့ပြောင်းကြောင်းနှင့် precision/recall trade-off ပြသည်။

---

## Module 17 — `17_time_series` (Time Series Fundamentals — Time Series — အချိန်အလိုက် Data ကို Model လုပ်ခြင်း)

**Source lesson** — [time-series](https://aiengineeringfromscratch.com/learn/ml-fundamentals/time-series) (`SOURCE.md` တွင် အပြည့်အစုံ)။

**မဖြစ်မနေ ပါရမည့် အကြောင်းအရာ** — SOURCE.md ၏ အယူအဆအားလုံး (အောက်ပါ lab exercise များက
အဓိကအချက်များကို လက်တွေ့ကျင့်စေသည်)။ သမိုင်းနောက်ခံကို SOURCE.md တွင် ပါသည့်အတိုင်း
အတည်ပြုနိုင်သည့် အချက်များဖြင့်သာ ရေးရမည်။

**Lab ၄ ခု**
1. `decompose_series` — Trend + seasonality + residual decomposition (moving average) ကို implement လုပ်ပြီး residual ၏ mean ≈ 0 စစ်သည်။
2. `lag_features` — Lag 1, 2, 7 feature matrix တည်ဆောက်ပြီး row အရေအတွက် = n − max_lag မှန်ကန်ကြောင်း စစ်သည်။
3. `walk_forward` — Expanding-window walk-forward validation တွင် train သည် အမြဲ test ထက် အရင်ဖြစ်ကြောင်း (leakage မရှိ) စစ်သည်။
4. `ar1_forecast` — AR(1) model φ ကို least squares ဖြင့် fit ပြီး one-step forecast ၏ error သည် naive persistence ထက် ငယ်ကြောင်း စစ်သည်။

---

## Module 18 — `18_ml_pipelines` (ML Pipelines — ML Pipelines — Reproducible Training လမ်းကြောင်း)

**Source lesson** — [ml-pipelines](https://aiengineeringfromscratch.com/learn/ml-fundamentals/ml-pipelines) (`SOURCE.md` တွင် အပြည့်အစုံ)။

**မဖြစ်မနေ ပါရမည့် အကြောင်းအရာ** — SOURCE.md ၏ အယူအဆအားလုံး (အောက်ပါ lab exercise များက
အဓိကအချက်များကို လက်တွေ့ကျင့်စေသည်)။ သမိုင်းနောက်ခံကို SOURCE.md တွင် ပါသည့်အတိုင်း
အတည်ပြုနိုင်သည့် အချက်များဖြင့်သာ ရေးရမည်။

**Lab ၄ ခု**
1. `pipeline_contract` — fit/transform/predict interface ရှိသော Pipeline class ကို တည်ဆောက်ပြီး transformer order မှန်ကန်ကြောင်း စစ်သည်။
2. `leakage_guard` — Scaler ကို train ပေါ်တွင်သာ fit လုပ်ခြင်းနှင့် full-data fit လုပ်ခြင်း၏ test score ကွာခြားချက်ကို ပြသည်။
3. `experiment_tracking` — Run တိုင်း၏ params, metrics, seed ကို dict log ထဲ မှတ်တမ်းတင်ပြီး reproducible run နှစ်ခု ရလဒ်တူကြောင်း စစ်သည်။
4. `version_repro` — Data version + code version hash ပေါင်းစပ်၍ run ID ထုတ်ပြီး တူညီသော input တွင် တူညီသော output စစ်သည်။

---

## Module 19 — `19_feature_stores` (Feature Stores and Training-Serving Skew — Feature Stores နှင့် Training-Serving Skew)

**Source lesson** — [feature-stores-and-training-serving-skew](https://aiengineeringfromscratch.com/learn/ml-fundamentals/feature-stores-and-training-serving-skew) (`SOURCE.md` တွင် အပြည့်အစုံ)။

**မဖြစ်မနေ ပါရမည့် အကြောင်းအရာ** — SOURCE.md ၏ အယူအဆအားလုံး (အောက်ပါ lab exercise များက
အဓိကအချက်များကို လက်တွေ့ကျင့်စေသည်)။ သမိုင်းနောက်ခံကို SOURCE.md တွင် ပါသည့်အတိုင်း
အတည်ပြုနိုင်သည့် အချက်များဖြင့်သာ ရေးရမည်။

**Lab ၄ ခု**
1. `point_in_time_join` — Event timestamp အလိုက် feature join လုပ်ပြီး future feature မပါကြောင်း (as-of join) စစ်သည်။
2. `training_serving_skew` — Training pipeline နှင့် serving pipeline တွင် transformation ကွဲလွဲမှုကို detect လုပ်သည့် parity test ရေးသည်။
3. `feature_versioning` — Feature definition version ပြောင်းလျှင် hash ပြောင်းကြောင်းနှင့် backfill run ၏ idempotency စစ်သည်။
4. `offline_online_parity` — Offline store နှင့် online store တွင် တူညီသော entity/timestamp အတွက် တူညီသော feature value ထုတ်ကြောင်း စစ်သည်။

---

## Module 20 — `20_ml_system_design` (ML System Design — From Problem to Deployed Model — ML System Design — Problem မှ Deployed Model အထိ)

**Source lesson** — [ml-system-design](https://aiengineeringfromscratch.com/learn/ml-fundamentals/ml-system-design) (`SOURCE.md` တွင် အပြည့်အစုံ)။

**မဖြစ်မနေ ပါရမည့် အကြောင်းအရာ** — SOURCE.md ၏ အယူအဆအားလုံး (အောက်ပါ lab exercise များက
အဓိကအချက်များကို လက်တွေ့ကျင့်စေသည်)။ သမိုင်းနောက်ခံကို SOURCE.md တွင် ပါသည့်အတိုင်း
အတည်ပြုနိုင်သည့် အချက်များဖြင့်သာ ရေးရမည်။

**Lab ၄ ခု**
1. `task_framing` — Problem statement မှ task type (classification/regression/ranking), metric, baseline ကို သတ်မှတ်သည့် decision table တည်ဆောက်သည်။
2. `baseline_first` — Majority-class baseline နှင့် simple model ကို နှိုင်းယှဉ်ပြီး baseline မကျော်လျှင် deploy မလုပ်ရကြောင်း စစ်သည်။
3. `latency_budget` — Model ၏ p95 latency ကို simulate လုပ်ပြီး budget (ဥပမာ 100ms) ကျော်လျှင် fallback ရွေးသည့် logic စစ်သည်။
4. `shadow_deploy` — Shadow deployment တွင် prediction နှစ်ခု (old/new) ကို log လုပ်ပြီး divergence rate တွက်သည်။

---

## Module 21 — `21_monitoring_and_drift` (Monitoring Models in Production — Data Drift and Concept Drift — Model Monitoring — Data Drift နှင့် Concept Drift)

**Source lesson** — [model-monitoring-and-drift](https://aiengineeringfromscratch.com/learn/ml-fundamentals/model-monitoring-and-drift) (`SOURCE.md` တွင် အပြည့်အစုံ)။

**မဖြစ်မနေ ပါရမည့် အကြောင်းအရာ** — SOURCE.md ၏ အယူအဆအားလုံး (အောက်ပါ lab exercise များက
အဓိကအချက်များကို လက်တွေ့ကျင့်စေသည်)။ သမိုင်းနောက်ခံကို SOURCE.md တွင် ပါသည့်အတိုင်း
အတည်ပြုနိုင်သည့် အချက်များဖြင့်သာ ရေးရမည်။

**Lab ၄ ခု**
1. `psi_drift` — Population Stability Index ကို bin proportion မှ တွက်ပြီး PSI > 0.2 တွင် drift flag ထကြောင်း စစ်သည်။
2. `ks_test` — Two-sample Kolmogorov–Smirnov statistic ကို empirical CDF မှ တွက်ပြီး distribution ပြောင်းလဲမှု ဖမ်းမိကြောင်း စစ်သည်။
3. `chi_square_categorical` — Categorical feature ၏ chi-square statistic တွက်ပြီး category frequency ပြောင်းလဲမှု detect လုပ်သည်။
4. `retrain_trigger` — Drift score + performance drop ပေါင်းစပ်၍ retrain trigger logic စစ်ပြီး window size ပြောင်းလဲမှု၏ effect ပြသည်။

---

