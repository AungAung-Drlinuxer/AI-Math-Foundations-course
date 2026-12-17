# Course Outline — ML Fundamentals: From Scratch to Production

ဤ course သည် module ၂၁ ခုဖြင့် တည်ဆောက်ထားသည်။ Module တိုင်းတွင် exercise ၄ ခုနှင့် lab ၁ ခု ပါဝင်သည်။
Source — [`aiengineeringfromscratch.com/phase/ml-fundamentals`](https://aiengineeringfromscratch.com/phase/ml-fundamentals)
(Phase 02: ML Fundamentals, lesson ၂၁ ခု, MIT)။

## သင်ယူသည့် လမ်းကြောင်း

အစဉ်သည် **fundamentals → classical algorithms → data quality → evaluation & tuning → production** ဖြစ်သည် —
source website ၏ အစဉ်မဟုတ်ဘဲ သင်ယူသူအတွက် ပြန်စီထားသော အစဉ်ဖြစ်သည်။
AI Math Foundations (courses/math) ပြီးလျှင် ဤ course ကို ဆက်လေ့လာနိုင်သည်။ JavaScript + TypeScript နှင့် MCP course များသည်
ဤ course ၏ model များကို app အဖြစ် တည်ဆောက်ရာတွင် ဆက်စပ်အသုံးဝင်သည်။

| # | Module | Source lesson | အဓိက အယူအဆ |
|---|---|---|---|
| 01 | [What Is Machine Learning — Machine Learning ၏ အခြေခံ — Learning Paradigms](modules/01_what_is_ml/README.md) | [what-is-machine-learning](https://aiengineeringfromscratch.com/learn/ml-fundamentals/what-is-machine-learning) | Learning paradigms, nearest centroid, splits, overfitting |
| 02 | [Linear Regression — Linear Regression — ပထမဆုံး Regression Model](modules/02_linear_regression/README.md) | [linear-regression](https://aiengineeringfromscratch.com/learn/ml-fundamentals/linear-regression) | MSE, gradient descent, normal equation, ridge, R² |
| 03 | [Logistic Regression — Logistic Regression — Classification ၏အခြေခံ](modules/03_logistic_regression/README.md) | [logistic-regression](https://aiengineeringfromscratch.com/learn/ml-fundamentals/logistic-regression) | Sigmoid, BCE, decision boundary, softmax, metrics |
| 04 | [K-Nearest Neighbors and Distances — KNN နှင့် Distance Metrics](modules/04_knn_and_distances/README.md) | [knn-and-distances](https://aiengineeringfromscratch.com/learn/ml-fundamentals/knn-and-distances) | KNN, distance metrics, scaling, KD-tree intuition |
| 05 | [Naive Bayes — Naive Bayes — Probabilistic Classification](modules/05_naive_bayes/README.md) | [naive-bayes](https://aiengineeringfromscratch.com/learn/ml-fundamentals/naive-bayes) | Bayes review, naive assumption, Laplace, log-space |
| 06 | [Decision Trees and Random Forests — Decision Trees နှင့် Random Forests](modules/06_decision_trees/README.md) | [decision-trees](https://aiengineeringfromscratch.com/learn/ml-fundamentals/decision-trees) | Gini/entropy, splits, stopping, random forest |
| 07 | [Support Vector Machines — Support Vector Machines — Maximum Margin](modules/07_support_vector_machines/README.md) | [support-vector-machines](https://aiengineeringfromscratch.com/learn/ml-fundamentals/support-vector-machines) | Maximum margin, hinge loss, C, kernel trick |
| 08 | [Ensemble Methods — Ensemble Methods — Bagging, Boosting, Stacking](modules/08_ensemble_methods/README.md) | [ensemble-methods](https://aiengineeringfromscratch.com/learn/ml-fundamentals/ensemble-methods) | Bagging, AdaBoost, gradient boosting, stacking |
| 09 | [Unsupervised Learning — Unsupervised Learning — Clustering နှင့် Dimensionality Reduction](modules/09_unsupervised_learning/README.md) | [unsupervised-learning](https://aiengineeringfromscratch.com/learn/ml-fundamentals/unsupervised-learning) | K-means, DBSCAN, GMM/EM, silhouette |
| 10 | [Feature Engineering & Selection — Feature Engineering — Data ကို Model နားလည်အောင်ပြင်ခြင်း](modules/10_feature_engineering/README.md) | [feature-engineering](https://aiengineeringfromscratch.com/learn/ml-fundamentals/feature-engineering) | Scaling, encoding, text features, imputation |
| 11 | [Feature Selection — Feature Selection — အရေးကြီးသော Feature များရွေးခြင်း](modules/11_feature_selection/README.md) | [feature-selection](https://aiengineeringfromscratch.com/learn/ml-fundamentals/feature-selection) | Variance, MI, RFE, L1, permutation importance |
| 12 | [Model Evaluation — Model Evaluation — Metrics များကိုမှန်ကန်စွာဖတ်ခြင်း](modules/12_model_evaluation/README.md) | [model-evaluation](https://aiengineeringfromscratch.com/learn/ml-fundamentals/model-evaluation) | Splits, k-fold, classification/regression metrics |
| 13 | [Bias-Variance Tradeoff — Bias-Variance Tradeoff — Overfitting နှင့် Underfitting](modules/13_bias_variance/README.md) | [bias-variance](https://aiengineeringfromscratch.com/learn/ml-fundamentals/bias-variance) | Decomposition, complexity, regularization, double descent |
| 14 | [Hyperparameter Tuning — Hyperparameter Tuning — Grid, Random, Bayesian](modules/14_hyperparameter_tuning/README.md) | [hyperparameter-tuning](https://aiengineeringfromscratch.com/learn/ml-fundamentals/hyperparameter-tuning) | Grid, random, Bayesian, early stopping |
| 15 | [Handling Imbalanced Data — Imbalanced Data — ရှားပါးသော Class ကိုကိုင်တွယ်ခြင်း](modules/15_imbalanced_data/README.md) | [imbalanced-data](https://aiengineeringfromscratch.com/learn/ml-fundamentals/imbalanced-data) | Accuracy trap, SMOTE, class weights, thresholds |
| 16 | [Anomaly Detection — Anomaly Detection — ပုံမှန်မဟုတ်သည်ကိုရှာခြင်း](modules/16_anomaly_detection/README.md) | [anomaly-detection](https://aiengineeringfromscratch.com/learn/ml-fundamentals/anomaly-detection) | Z-score, IQR, isolation forest, LOF |
| 17 | [Time Series Fundamentals — Time Series — အချိန်အလိုက် Data ကို Model လုပ်ခြင်း](modules/17_time_series/README.md) | [time-series](https://aiengineeringfromscratch.com/learn/ml-fundamentals/time-series) | Components, stationarity, lags, walk-forward, ARIMA |
| 18 | [ML Pipelines — ML Pipelines — Reproducible Training လမ်းကြောင်း](modules/18_ml_pipelines/README.md) | [ml-pipelines](https://aiengineeringfromscratch.com/learn/ml-fundamentals/ml-pipelines) | Pipeline contract, leakage, tracking, versioning |
| 19 | [Feature Stores and Training-Serving Skew — Feature Stores နှင့် Training-Serving Skew](modules/19_feature_stores/README.md) | [feature-stores-and-training-serving-skew](https://aiengineeringfromscratch.com/learn/ml-fundamentals/feature-stores-and-training-serving-skew) | Entities, point-in-time joins, skew, backfills |
| 20 | [ML System Design — From Problem to Deployed Model — ML System Design — Problem မှ Deployed Model အထိ](modules/20_ml_system_design/README.md) | [ml-system-design](https://aiengineeringfromscratch.com/learn/ml-fundamentals/ml-system-design) | Task framing, baselines, budgets, deployment patterns |
| 21 | [Monitoring Models in Production — Data Drift and Concept Drift — Model Monitoring — Data Drift နှင့် Concept Drift](modules/21_monitoring_and_drift/README.md) | [model-monitoring-and-drift](https://aiengineeringfromscratch.com/learn/ml-fundamentals/model-monitoring-and-drift) | PSI, KS, chi-square, windows, retraining triggers |

## Module အလိုက် ရည်ရွယ်ချက်

### Module 01 — What Is Machine Learning (Machine Learning ၏ အခြေခံ — Learning Paradigms)

- **ရည်ရွယ်ချက်** — Rules မရေးဘဲ Data မှ သင်ယူခြင်း။ Learning paradigms, nearest centroid, splits, overfitting ကို သုညမှ implement လုပ်၍ နားလည်သည်။
- **Source lesson** — [what-is-machine-learning](https://aiengineeringfromscratch.com/learn/ml-fundamentals/what-is-machine-learning) (`modules/01_what_is_ml/SOURCE.md` တွင် မူရင်းအပြည့်အစုံ)။
- **Lab** — exercise ၄ ခု (အမည်များကို `MODULE_SPEC.md` တွင် ကြည့်ပါ)။

### Module 02 — Linear Regression (Linear Regression — ပထမဆုံး Regression Model)

- **ရည်ရွယ်ချက်** — ပထမဆုံး regression model ကို သုညမှ။ MSE, gradient descent, normal equation, ridge, R² ကို သုညမှ implement လုပ်၍ နားလည်သည်။
- **Source lesson** — [linear-regression](https://aiengineeringfromscratch.com/learn/ml-fundamentals/linear-regression) (`modules/02_linear_regression/SOURCE.md` တွင် မူရင်းအပြည့်အစုံ)။
- **Lab** — exercise ၄ ခု (အမည်များကို `MODULE_SPEC.md` တွင် ကြည့်ပါ)။

### Module 03 — Logistic Regression (Logistic Regression — Classification ၏အခြေခံ)

- **ရည်ရွယ်ချက်** — Classification ၏ အခြေခံ။ Sigmoid, BCE, decision boundary, softmax, metrics ကို သုညမှ implement လုပ်၍ နားလည်သည်။
- **Source lesson** — [logistic-regression](https://aiengineeringfromscratch.com/learn/ml-fundamentals/logistic-regression) (`modules/03_logistic_regression/SOURCE.md` တွင် မူရင်းအပြည့်အစုံ)။
- **Lab** — exercise ၄ ခု (အမည်များကို `MODULE_SPEC.md` တွင် ကြည့်ပါ)။

### Module 04 — K-Nearest Neighbors and Distances (KNN နှင့် Distance Metrics)

- **ရည်ရွယ်ချက်** — အနီးဆုံး အိမ်နီးချင်းများဖြင့် ဆုံးဖြတ်ခြင်း။ KNN, distance metrics, scaling, KD-tree intuition ကို သုညမှ implement လုပ်၍ နားလည်သည်။
- **Source lesson** — [knn-and-distances](https://aiengineeringfromscratch.com/learn/ml-fundamentals/knn-and-distances) (`modules/04_knn_and_distances/SOURCE.md` တွင် မူရင်းအပြည့်အစုံ)။
- **Lab** — exercise ၄ ခု (အမည်များကို `MODULE_SPEC.md` တွင် ကြည့်ပါ)။

### Module 05 — Naive Bayes (Naive Bayes — Probabilistic Classification)

- **ရည်ရွယ်ချက်** — Probabilistic classification။ Bayes review, naive assumption, Laplace, log-space ကို သုညမှ implement လုပ်၍ နားလည်သည်။
- **Source lesson** — [naive-bayes](https://aiengineeringfromscratch.com/learn/ml-fundamentals/naive-bayes) (`modules/05_naive_bayes/SOURCE.md` တွင် မူရင်းအပြည့်အစုံ)။
- **Lab** — exercise ၄ ခု (အမည်များကို `MODULE_SPEC.md` တွင် ကြည့်ပါ)။

### Module 06 — Decision Trees and Random Forests (Decision Trees နှင့် Random Forests)

- **ရည်ရွယ်ချက်** — မေးခွန်းများဖြင့် ခွဲခြားသည့် သစ်ပင်။ Gini/entropy, splits, stopping, random forest ကို သုညမှ implement လုပ်၍ နားလည်သည်။
- **Source lesson** — [decision-trees](https://aiengineeringfromscratch.com/learn/ml-fundamentals/decision-trees) (`modules/06_decision_trees/SOURCE.md` တွင် မူရင်းအပြည့်အစုံ)။
- **Lab** — exercise ၄ ခု (အမည်များကို `MODULE_SPEC.md` တွင် ကြည့်ပါ)။

### Module 07 — Support Vector Machines (Support Vector Machines — Maximum Margin)

- **ရည်ရွယ်ချက်** — အကောင်းဆုံး နယ်နိမိတ်မျဉ်းကို ရှာခြင်း။ Maximum margin, hinge loss, C, kernel trick ကို သုညမှ implement လုပ်၍ နားလည်သည်။
- **Source lesson** — [support-vector-machines](https://aiengineeringfromscratch.com/learn/ml-fundamentals/support-vector-machines) (`modules/07_support_vector_machines/SOURCE.md` တွင် မူရင်းအပြည့်အစုံ)။
- **Lab** — exercise ၄ ခု (အမည်များကို `MODULE_SPEC.md` တွင် ကြည့်ပါ)။

### Module 08 — Ensemble Methods (Ensemble Methods — Bagging, Boosting, Stacking)

- **ရည်ရွယ်ချက်** — အားနည်းသော model များကို ပေါင်းစည်းခြင်း။ Bagging, AdaBoost, gradient boosting, stacking ကို သုညမှ implement လုပ်၍ နားလည်သည်။
- **Source lesson** — [ensemble-methods](https://aiengineeringfromscratch.com/learn/ml-fundamentals/ensemble-methods) (`modules/08_ensemble_methods/SOURCE.md` တွင် မူရင်းအပြည့်အစုံ)။
- **Lab** — exercise ၄ ခု (အမည်များကို `MODULE_SPEC.md` တွင် ကြည့်ပါ)။

### Module 09 — Unsupervised Learning (Unsupervised Learning — Clustering နှင့် Dimensionality Reduction)

- **ရည်ရွယ်ချက်** — Label မပါသော data ထဲက ပုံစံများ။ K-means, DBSCAN, GMM/EM, silhouette ကို သုညမှ implement လုပ်၍ နားလည်သည်။
- **Source lesson** — [unsupervised-learning](https://aiengineeringfromscratch.com/learn/ml-fundamentals/unsupervised-learning) (`modules/09_unsupervised_learning/SOURCE.md` တွင် မူရင်းအပြည့်အစုံ)။
- **Lab** — exercise ၄ ခု (အမည်များကို `MODULE_SPEC.md` တွင် ကြည့်ပါ)။

### Module 10 — Feature Engineering & Selection (Feature Engineering — Data ကို Model နားလည်အောင်ပြင်ခြင်း)

- **ရည်ရွယ်ချက်** — Data ကို model နားလည်အောင် ပြင်ခြင်း။ Scaling, encoding, text features, imputation ကို သုညမှ implement လုပ်၍ နားလည်သည်။
- **Source lesson** — [feature-engineering](https://aiengineeringfromscratch.com/learn/ml-fundamentals/feature-engineering) (`modules/10_feature_engineering/SOURCE.md` တွင် မူရင်းအပြည့်အစုံ)။
- **Lab** — exercise ၄ ခု (အမည်များကို `MODULE_SPEC.md` တွင် ကြည့်ပါ)။

### Module 11 — Feature Selection (Feature Selection — အရေးကြီးသော Feature များရွေးခြင်း)

- **ရည်ရွယ်ချက်** — အရေးကြီးသော feature များကို ရွေးခြင်း။ Variance, MI, RFE, L1, permutation importance ကို သုညမှ implement လုပ်၍ နားလည်သည်။
- **Source lesson** — [feature-selection](https://aiengineeringfromscratch.com/learn/ml-fundamentals/feature-selection) (`modules/11_feature_selection/SOURCE.md` တွင် မူရင်းအပြည့်အစုံ)။
- **Lab** — exercise ၄ ခု (အမည်များကို `MODULE_SPEC.md` တွင် ကြည့်ပါ)။

### Module 12 — Model Evaluation (Model Evaluation — Metrics များကိုမှန်ကန်စွာဖတ်ခြင်း)

- **ရည်ရွယ်ချက်** — Metrics များကို မှန်ကန်စွာ ဖတ်ခြင်း။ Splits, k-fold, classification/regression metrics ကို သုညမှ implement လုပ်၍ နားလည်သည်။
- **Source lesson** — [model-evaluation](https://aiengineeringfromscratch.com/learn/ml-fundamentals/model-evaluation) (`modules/12_model_evaluation/SOURCE.md` တွင် မူရင်းအပြည့်အစုံ)။
- **Lab** — exercise ၄ ခု (အမည်များကို `MODULE_SPEC.md` တွင် ကြည့်ပါ)။

### Module 13 — Bias-Variance Tradeoff (Bias-Variance Tradeoff — Overfitting နှင့် Underfitting)

- **ရည်ရွယ်ချက်** — Overfitting နှင့် underfitting ၏ မျှခြေ။ Decomposition, complexity, regularization, double descent ကို သုညမှ implement လုပ်၍ နားလည်သည်။
- **Source lesson** — [bias-variance](https://aiengineeringfromscratch.com/learn/ml-fundamentals/bias-variance) (`modules/13_bias_variance/SOURCE.md` တွင် မူရင်းအပြည့်အစုံ)။
- **Lab** — exercise ၄ ခု (အမည်များကို `MODULE_SPEC.md` တွင် ကြည့်ပါ)။

### Module 14 — Hyperparameter Tuning (Hyperparameter Tuning — Grid, Random, Bayesian)

- **ရည်ရွယ်ချက်** — Hyperparameter များကို စနစ်တကျ ရှာခြင်း။ Grid, random, Bayesian, early stopping ကို သုညမှ implement လုပ်၍ နားလည်သည်။
- **Source lesson** — [hyperparameter-tuning](https://aiengineeringfromscratch.com/learn/ml-fundamentals/hyperparameter-tuning) (`modules/14_hyperparameter_tuning/SOURCE.md` တွင် မူရင်းအပြည့်အစုံ)။
- **Lab** — exercise ၄ ခု (အမည်များကို `MODULE_SPEC.md` တွင် ကြည့်ပါ)။

### Module 15 — Handling Imbalanced Data (Imbalanced Data — ရှားပါးသော Class ကိုကိုင်တွယ်ခြင်း)

- **ရည်ရွယ်ချက်** — ရှားပါးသော class ကို ကိုင်တွယ်ခြင်း။ Accuracy trap, SMOTE, class weights, thresholds ကို သုညမှ implement လုပ်၍ နားလည်သည်။
- **Source lesson** — [imbalanced-data](https://aiengineeringfromscratch.com/learn/ml-fundamentals/imbalanced-data) (`modules/15_imbalanced_data/SOURCE.md` တွင် မူရင်းအပြည့်အစုံ)။
- **Lab** — exercise ၄ ခု (အမည်များကို `MODULE_SPEC.md` တွင် ကြည့်ပါ)။

### Module 16 — Anomaly Detection (Anomaly Detection — ပုံမှန်မဟုတ်သည်ကိုရှာခြင်း)

- **ရည်ရွယ်ချက်** — ပုံမှန်မဟုတ်သည်ကို ရှာဖွေခြင်း။ Z-score, IQR, isolation forest, LOF ကို သုညမှ implement လုပ်၍ နားလည်သည်။
- **Source lesson** — [anomaly-detection](https://aiengineeringfromscratch.com/learn/ml-fundamentals/anomaly-detection) (`modules/16_anomaly_detection/SOURCE.md` တွင် မူရင်းအပြည့်အစုံ)။
- **Lab** — exercise ၄ ခု (အမည်များကို `MODULE_SPEC.md` တွင် ကြည့်ပါ)။

### Module 17 — Time Series Fundamentals (Time Series — အချိန်အလိုက် Data ကို Model လုပ်ခြင်း)

- **ရည်ရွယ်ချက်** — အချိန်အလိုက် data ကို model လုပ်ခြင်း။ Components, stationarity, lags, walk-forward, ARIMA ကို သုညမှ implement လုပ်၍ နားလည်သည်။
- **Source lesson** — [time-series](https://aiengineeringfromscratch.com/learn/ml-fundamentals/time-series) (`modules/17_time_series/SOURCE.md` တွင် မူရင်းအပြည့်အစုံ)။
- **Lab** — exercise ၄ ခု (အမည်များကို `MODULE_SPEC.md` တွင် ကြည့်ပါ)။

### Module 18 — ML Pipelines (ML Pipelines — Reproducible Training လမ်းကြောင်း)

- **ရည်ရွယ်ချက်** — Reproducible training လမ်းကြောင်း။ Pipeline contract, leakage, tracking, versioning ကို သုညမှ implement လုပ်၍ နားလည်သည်။
- **Source lesson** — [ml-pipelines](https://aiengineeringfromscratch.com/learn/ml-fundamentals/ml-pipelines) (`modules/18_ml_pipelines/SOURCE.md` တွင် မူရင်းအပြည့်အစုံ)။
- **Lab** — exercise ၄ ခု (အမည်များကို `MODULE_SPEC.md` တွင် ကြည့်ပါ)။

### Module 19 — Feature Stores and Training-Serving Skew (Feature Stores နှင့် Training-Serving Skew)

- **ရည်ရွယ်ချက်** — Training နှင့် serving တူညီစေခြင်း။ Entities, point-in-time joins, skew, backfills ကို သုညမှ implement လုပ်၍ နားလည်သည်။
- **Source lesson** — [feature-stores-and-training-serving-skew](https://aiengineeringfromscratch.com/learn/ml-fundamentals/feature-stores-and-training-serving-skew) (`modules/19_feature_stores/SOURCE.md` တွင် မူရင်းအပြည့်အစုံ)။
- **Lab** — exercise ၄ ခု (အမည်များကို `MODULE_SPEC.md` တွင် ကြည့်ပါ)။

### Module 20 — ML System Design — From Problem to Deployed Model (ML System Design — Problem မှ Deployed Model အထိ)

- **ရည်ရွယ်ချက်** — Problem မှ deployed model အထိ။ Task framing, baselines, budgets, deployment patterns ကို သုညမှ implement လုပ်၍ နားလည်သည်။
- **Source lesson** — [ml-system-design](https://aiengineeringfromscratch.com/learn/ml-fundamentals/ml-system-design) (`modules/20_ml_system_design/SOURCE.md` တွင် မူရင်းအပြည့်အစုံ)။
- **Lab** — exercise ၄ ခု (အမည်များကို `MODULE_SPEC.md` တွင် ကြည့်ပါ)။

### Module 21 — Monitoring Models in Production — Data Drift and Concept Drift (Model Monitoring — Data Drift နှင့် Concept Drift)

- **ရည်ရွယ်ချက်** — Data drift နှင့် concept drift ကို စောင့်ကြည့်ခြင်း။ PSI, KS, chi-square, windows, retraining triggers ကို သုညမှ implement လုပ်၍ နားလည်သည်။
- **Source lesson** — [model-monitoring-and-drift](https://aiengineeringfromscratch.com/learn/ml-fundamentals/model-monitoring-and-drift) (`modules/21_monitoring_and_drift/SOURCE.md` တွင် မူရင်းအပြည့်အစုံ)။
- **Lab** — exercise ၄ ခု (အမည်များကို `MODULE_SPEC.md` တွင် ကြည့်ပါ)။

