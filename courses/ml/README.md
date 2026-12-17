# ML Fundamentals: From Scratch to Production

![cover](images/cover.svg)

Machine learning ကို library ခေါ်ရုံဖြင့် သင်ယူလျှင် `fit` နှင့် `predict` ကြားတွင် ဘာဖြစ်နေသည်ကို မမြင်ရပါ။
ဤ course သည် classical algorithm တိုင်းကို **standard library Python ဖြင့် သုညမှ** တည်ဆောက်စေသည် —
gradient descent တစ်ဆင့်ချင်း၊ Gini impurity တစ်ကိန်းချင်း၊ point-in-time join တစ်ကြောင်းချင်း။
ထို့ပြင် model တစ်ခုကို production တွင် မည်သို့ တိုင်းတာ၊ စောင့်ကြည့်၊ ပြန်လည်သင်ယူစေသည်အထိ လိုက်ပါသည်။

ဤ course သည် [`rohitg00/ai-engineering-from-scratch`](https://github.com/rohitg00/ai-engineering-from-scratch)
(MIT) ၏ **Phase 02: ML Fundamentals** (lesson ၂၁ ခု) ကို အခြေခံပြီး မြန်မာဘာသာဖြင့် အသစ်ရေးထားသည့်
လေ့လာရေး material ဖြစ်သည်။ Module ၂၁ ခု၊ exercise ၈၄ ခု၊ lab ၂၁ ခု ပါဝင်သည်။
Module တိုင်းတွင် မူရင်း English lesson အပြည့်အစုံကို `SOURCE.md` ဖြင့် ထားရှိပြီး
`LESSON_MAP.json` တွင် sha256 checksum ဖြင့် မှတ်တမ်းတင်ထားသည်။

## ဘယ်သူအတွက် ဖြစ်သလဲ

- AI Math Foundations (သို့) တူညီသော သင်္ချာအခြေခံ (vector, matrix, derivative, probability) ရှိပြီးသူ
- `sklearn` ကို သုံးဖူးသော်လည်း algorithm အတွင်းပိုင်းကို နားလည်လိုသူ
- Model evaluation၊ leakage, drift စသည့် production အမှားများကို ရှောင်လိုသူ

## လိုအပ်ချက် (Prerequisites)

- Python 3.10+ — lab များတွင် standard library သာ သုံးသဖြင့် `pip install` မလိုပါ
- `courses/math` ၏ Module 01–04 (vector/matrix, derivative/gradient, probability/Bayes, information/loss) ကို သိထားရန် အကြံပြုသည်
- Terminal တွင် `python3 modules/01_what_is_ml/lab.py` ကို run နိုင်ရုံ
- GPU၊ dataset download၊ internet မလိုပါ

## လေ့လာရေး အစီအစဉ် (Learning path)

အစီအစဉ်သည် သင်ယူမှု အစဉ်လိုက်ဖြစ်သည် — source website ၏ lesson အစီအစဉ်နှင့် မတူညီပါ။

1. **Fundamentals** — Module 01 (ML ၏ အခြေခံ၊ train/test split၊ overfitting)
2. **Classical algorithms** — Module 02–09 (regression, classification, trees, SVM, ensembles, clustering)
3. **Data quality** — Module 10–11 (feature engineering/selection)၊ 15–16 (imbalance, anomalies)
4. **Evaluation & tuning** — Module 12–14 (metrics, bias-variance, tuning)၊ 17 (time series)
5. **Production** — Module 18–21 (pipelines, feature stores, system design, monitoring/drift)

## Module စာရင်း

| # | Module | Source lesson | Lab exercises |
|---|---|---|---|
| 01 | [Machine Learning ၏ အခြေခံ — Learning Paradigms](modules/01_what_is_ml/README.md) | what-is-machine-learning | 4 |
| 02 | [Linear Regression — ပထမဆုံး Regression Model](modules/02_linear_regression/README.md) | linear-regression | 4 |
| 03 | [Logistic Regression — Classification ၏အခြေခံ](modules/03_logistic_regression/README.md) | logistic-regression | 4 |
| 04 | [KNN နှင့် Distance Metrics](modules/04_knn_and_distances/README.md) | knn-and-distances | 4 |
| 05 | [Naive Bayes — Probabilistic Classification](modules/05_naive_bayes/README.md) | naive-bayes | 4 |
| 06 | [Decision Trees နှင့် Random Forests](modules/06_decision_trees/README.md) | decision-trees | 4 |
| 07 | [Support Vector Machines — Maximum Margin](modules/07_support_vector_machines/README.md) | support-vector-machines | 4 |
| 08 | [Ensemble Methods — Bagging, Boosting, Stacking](modules/08_ensemble_methods/README.md) | ensemble-methods | 4 |
| 09 | [Unsupervised Learning — Clustering နှင့် Dimensionality Reduction](modules/09_unsupervised_learning/README.md) | unsupervised-learning | 4 |
| 10 | [Feature Engineering — Data ကို Model နားလည်အောင်ပြင်ခြင်း](modules/10_feature_engineering/README.md) | feature-engineering | 4 |
| 11 | [Feature Selection — အရေးကြီးသော Feature များရွေးခြင်း](modules/11_feature_selection/README.md) | feature-selection | 4 |
| 12 | [Model Evaluation — Metrics များကိုမှန်ကန်စွာဖတ်ခြင်း](modules/12_model_evaluation/README.md) | model-evaluation | 4 |
| 13 | [Bias-Variance Tradeoff — Overfitting နှင့် Underfitting](modules/13_bias_variance/README.md) | bias-variance | 4 |
| 14 | [Hyperparameter Tuning — Grid, Random, Bayesian](modules/14_hyperparameter_tuning/README.md) | hyperparameter-tuning | 4 |
| 15 | [Imbalanced Data — ရှားပါးသော Class ကိုကိုင်တွယ်ခြင်း](modules/15_imbalanced_data/README.md) | imbalanced-data | 4 |
| 16 | [Anomaly Detection — ပုံမှန်မဟုတ်သည်ကိုရှာခြင်း](modules/16_anomaly_detection/README.md) | anomaly-detection | 4 |
| 17 | [Time Series — အချိန်အလိုက် Data ကို Model လုပ်ခြင်း](modules/17_time_series/README.md) | time-series | 4 |
| 18 | [ML Pipelines — Reproducible Training လမ်းကြောင်း](modules/18_ml_pipelines/README.md) | ml-pipelines | 4 |
| 19 | [Feature Stores နှင့် Training-Serving Skew](modules/19_feature_stores/README.md) | feature-stores-and-training-serving-skew | 4 |
| 20 | [ML System Design — Problem မှ Deployed Model အထိ](modules/20_ml_system_design/README.md) | ml-system-design | 4 |
| 21 | [Model Monitoring — Data Drift နှင့် Concept Drift](modules/21_monitoring_and_drift/README.md) | model-monitoring-and-drift | 4 |

အသေးစိတ် အစီအစဉ်နှင့် lesson link များသည် [`COURSE_OUTLINE.md`](COURSE_OUTLINE.md) တွင် ရှိသည်။

## ဖိုင်တည်ဆောက်ပုံ

```
courses/ml/
├── README.md                 # ဤဖိုင်
├── COURSE_TITLE.md           # course အမည် သတ်မှတ်ချက် (single source)
├── COURSE_OUTLINE.md         # module ၂၁ ခု၏ အစီအစဉ်၊ lesson link၊ ရည်ရွယ်ချက်
├── MODULE_SPEC.md            # module တိုင်း၏ မဖြစ်မနေ ပါရမည့် အကြောင်းအရာ နှင့် lab ၄ ခု
├── WRITING_RULES.md          # အရေးအသား စည်းမျဉ်း နှင့် register
├── LESSON_MAP.json           # source slug ↔ module folder mapping (sha256 ပါ)
├── GLOSSARY.md               # course တစ်ခုလုံး၏ ဝေါဟာရပေါင်းချုပ် (web app /ml/glossary/)
├── verify_course.py          # စာမူ စည်းမျဉ်း စစ်ဆေးသူ
├── run_all_labs.py           # lab ၂၁ ခုလုံးကို run စစ်သူ
├── scripts/make_figures.py   # SVG plate ပုံများ ဖန်တီးသူ
├── images/                   # cover + plate ပုံ ၂၂ ပုံ, CREDITS.md
└── modules/
    ├── 01_what_is_ml/
    │   ├── SOURCE.md         # မူရင်း English lesson (provenance — မပြင်ရ)
    │   ├── README.md         # ရည်ရွယ်ချက်၊ လိုအပ်ချက်၊ အကြောင်းအရာ၊ exercise စာရင်း
    │   ├── explanation.md    # ဇာတ်လမ်း → သမိုင်း → သဘောတရား → ဥပမာ → သတိပြုချက် → self-check
    │   ├── exercise.md       # exercise ၄ ခု
    │   ├── solution.md       # အဖြေ ၄ ခု (တကယ် run ရလဒ်နှင့်တကွ)
    │   ├── vocabulary.md     # module ၏ technical term များ — မြန်မာ ရှင်းလင်းချက်နှင့်တကွ
    │   ├── quiz.md           # ရွေးချယ်ဖြေ မေးခွန်း ၆ ခု (web app တွင် interactive)
    │   └── lab.py            # exercise ၄ ခုကို assert ဖြင့် စစ်သည့် ကုဒ်
    └── ... 21_monitoring_and_drift/
```

## လေ့ကျင့်နည်း

၁။ **ဇာတ်လမ်းကို အရင်ဖတ်ပါ** — `explanation.md` ၏ `## ဇာတ်လမ်းအစ` နှင့် `## သမိုင်းနောက်ခံ` ကို ဖတ်ပါ။
၂။ **ပုံကို ကြည့်ပါ** — SVG plate နှင့် Mermaid figure များကို ကြည့်၍ caption နှင့် `ပုံရှင်းလင်းချက်` ကို ဖတ်ပါ။
၃။ **Lab ကို run ပါ** — `python3 modules/<folder>/lab.py` ကို run ပါ။ Exercise ၄ ခု အောင်မြင်သည်ကို `[OK]` လိုင်းများဖြင့် တွေ့ရမည်။
၄။ **Exercise ကို ကိုယ်တိုင်လုပ်ပါ** — `exercise.md` ကို ဖတ်၍ ကိုယ်တိုင် ရေးပါ။ ပြီးမှ `solution.md` နှင့် နှိုင်းယှဉ်ပါ။
၅။ **Self-check နှင့် quiz ကို ဖြေပါ** — အဖြေမကြည့်မီ ကိုယ်တိုင်ဖြေပါ။

```bash
# lab အားလုံး တစ်ခါတည်း စစ်ခြင်း
python3 run_all_labs.py

# တစ်ခုချင်း
python3 modules/01_what_is_ml/lab.py
python3 modules/02_linear_regression/lab.py

# စာမူ စည်းမျဉ်း စစ်ခြင်း
python3 verify_course.py
```

## ဤ course ၏ ထူးခြားချက်

- **Algorithm တိုင်းကို သုညမှ ရေးသည်** — gradient descent၊ Gini split၊ kernel trick၊ EM၊ PSI drift၊
  point-in-time join အားလုံးကို standard library ဖြင့် implement လုပ်ပြီး assert ဖြင့် စစ်သည်။
  `sklearn` ၏ `fit()` နောက်ကွယ်ကို မြင်နိုင်သည်။
- **Production discipline** — data leakage၊ training-serving skew၊ drift monitoring ကို
  သဘောတရားအဆင့်သာမက run နိုင်သော lab ဖြင့် ကျင့်သည်။
- **ကိုယ်တိုင်ရေးထားသည့် ပုံများ** — SVG plate ၂၂ ပုံ (cover, ch01–ch21) ကို `scripts/make_figures.py` ဖြင့်
  သင်္ချာမှ တိုက်ရိုက် ဖန်တီးထားသည်။ ပြင်ပပုံ မပါဝင်ပါ။
- **Offline lab များ** — GPU၊ internet၊ dataset မလိုပါ။

## Source နှင့် ဆက်စပ်မှု

| အချက် | တန်ဖိုး |
|---|---|
| Source repository | https://github.com/rohitg00/ai-engineering-from-scratch |
| Phase folder | `phases/02-ml-fundamentals/` |
| Course site | https://aiengineeringfromscratch.com/phase/ml-fundamentals |
| License | MIT |
| Source lessons | ၂၁ |
| ဤ course ၏ module | ၂၁ (01–21) |
| Exercises | ၈၄ |
| Labs | ၂၁ |

## အရေးကြီးသော သတိပြုချက်များ

- Lab များတွင် `float` ကိန်းများကို နှိုင်းယှဉ်သည့်အခါ tolerance (`abs(a - b) < 1e-9`) ကို သုံးထားသည်။
- Code များသည် သင်ယူရန် ရေးထားသည့် ရိုးရှင်းသော implementation များဖြစ်သည်။ ထုတ်လုပ်မှုတွင်
  `scikit-learn`၊ `XGBoost`၊ `NumPy` စသည့် library များကို သုံးသည်။
- သမိုင်းအချက်များကို SOURCE.md တွင် ပါသည့်အတိုင်း အတည်ပြုနိုင်သော အချက်များဖြင့်သာ ရေးထားသည်။
- ဤ course သည် AI Engineering learning path ၏ ဒုတိယအဆင့်ဖြစ်သည် — AI Math Foundations ပြီးမှ
  ဆက်လက်လေ့လာရန် အကြံပြုသည်။ JavaScript + TypeScript Foundations နှင့် MCP Full Course တို့သည်
  engineering/agent ဘက်ခြမ်း၏ ဆက်လက်လမ်းကြောင်းများ ဖြစ်သည်။