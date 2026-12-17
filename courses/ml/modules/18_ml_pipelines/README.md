# Module 18 — ML Pipelines (ML Pipelines — Reproducible Training လမ်းကြောင်း)

> Source lesson — [ml-pipelines](https://aiengineeringfromscratch.com/learn/ml-fundamentals/ml-pipelines)။ မူရင်း English lesson ကို [SOURCE.md](SOURCE.md) တွင် သိမ်းထားသည်။
> Type — Build။ Lab — exercise ၄ ခု (standard library သာ)။

## ရည်ရွယ်ချက်

Notebook ထဲတွင် အလုပ်လုပ်သော model တစ်ခုသည် production တွင် ပျက်စီးတတ်သည့် အကြောင်းရင်းများကို နားလည်ပြီး pipeline ဖြင့် ဖြေရှင်းနိုင်ရန် ဖြစ်သည်။ ဤ module ပြီးလျှင် —

- Imputation, scaling, encoding နှင့် model training ကို ordered, reproducible object တစ်ခုအဖြစ် ချိတ်ဆက်နိုင်ရမည်။
- Data leakage (test အချက်အလက် training ထဲ ရောက်ခြင်း) ကို ဖော်ထုတ်နိုင်ပြီး transformer များကို training data ပေါ်တွင်သာ fit လုပ်ခြင်းဖြင့် တားဆီးနိုင်ရမည်။
- Numeric နှင့် categorical column များကို မတူညီသော preprocessing ဖြင့် ကိုင်တွယ်သည့် ColumnTransformer အယူအဆကို implement လုပ်နိုင်ရမည်။
- Seed, dependency, data version, config တို့ဖြင့် reproducible experiment ကို တည်ဆောက်နိုင်ရမည်။

ဤ course ၏ သမိုင်းအချက်များနှင့် သင်္ချာဖော်မြူလာများကို စစ်ဆေးထားသည်။ သို့သော် library version နှင့် API များသည် ပြောင်းလဲနိုင်သဖြင့် run မီ မိမိ version ၏ official documentation ကို စစ်ပါ။

## လိုအပ်ချက်

- Module 10 — feature scaling နှင့် encoding အခြေခံ ([explanation](../10_feature_engineering/explanation.md))
- Module 12 — cross-validation နှင့် metrics ([explanation](../12_model_evaluation/explanation.md))
- Module 14 — hyperparameter tuning အယူအဆ ([explanation](../14_hyperparameter_tuning/explanation.md))
- Python class, method, list ရေးနိုင်ခြင်း

## ပါဝင်သည့် အကြောင်းအရာ

| အပိုင်း | Source heading | အကျဉ်းချုပ် |
|---|---|---|
| 1 | The Problem / What a Pipeline Is | Notebook မှ production သို့ ကူးပြောင်းရာတွင် ပျက်စီးတတ်ပုံ၊ pipeline ၏ အာမခံချက်များ |
| 2 | Data Leakage: The Silent Killer | Leaky နှင့် correct preprocessing ၏ ကွာခြားချက် |
| 3 | sklearn Pipeline | fit/predict ၏ အဆင့်ဆင့် လုပ်ဆောင်ပုံ |
| 4 | ColumnTransformer | Numeric/categorical branch ခွဲခြင်း၊ handle_unknown="ignore" |
| 5 | Experiment Tracking | MLflow, wandb ဖြင့် params/metrics/artifacts မှတ်တမ်းတင်ခြင်း |
| 6 | Model Versioning / Data Versioning with DVC | Model registry, stage transition, rollback; DVC hash |
| 7 | Reproducible Experiments | Seed, pinned dependencies, versioned data, config |
| 8 | From Notebook to Production Pipeline | ရှစ်ဆင့် တိုးတက်မှု လမ်းကြောင်း |
| 9 | Common Pipeline Mistakes | Leakage, skew, unknown category, schema validation |
| 10 | Build It / Ship It | Custom transformer, pipeline from scratch, CV with pipeline, production pipeline |

## Lab exercise များ

| # | Exercise | တစ်လိုင်း ရည်ရွယ်ချက် |
|---|---|---|
| 1 | `pipeline_fit_transform` | Scaler+model chain တွင် fit သည် train ပေါ်သာ၊ transform သည် နှစ်ခုစလုံး၊ predict တွင် refit မရှိကြောင်း စစ်ခြင်း |
| 2 | `column_transformer_sim` | Numeric scaling + categorical one-hot branch ပေါင်းစပ် matrix စစ်ခြင်း၊ unknown category ကို zero vector ဖြင့် ကိုင်တွယ်ခြင်း |
| 3 | `leakage_free_preprocessing` | Fit-on-all နှင့် fit-per-fold CV ၏ score ကွာခြားချက်ကို ပြခြင်း |
| 4 | `pipeline_reproducibility` | Seeded pipeline နှစ်ကြိမ် run ၍ prediction များ byte-wise တူကြောင်း စစ်ခြင်း |

## ဖိုင်စာရင်း

| ဖိုင် | အလုပ်တာဝန် |
|---|---|
| `README.md` | ဤဖိုင် |
| `explanation.md` | အဓိက သင်ခန်းစာ |
| `exercise.md` | Exercise ၄ ခု၏ လိုအပ်ချက်များ |
| `solution.md` | အဖြေ ၄ ခု (တကယ် run ရလဒ်နှင့်တကွ) |
| `lab.py` | Offline lab — standard library သာ |
| `vocabulary.md` | ဝေါဟာရဇယား |
| `quiz.md` | ရွေးချယ်ဖြေ မေးခွန်း ၆ ခု |
| `SOURCE.md` | မူရင်း English lesson (ဖတ်ရုံသာ) |

## Lab ကို run ခြင်း

Course root (`courses/ml`) မှ —

```bash
python3 modules/18_ml_pipelines/lab.py
```

မျှော်မှန်းရလဒ် — exercise တိုင်းအတွက် `[OK]` လိုင်း ၄ လိုင်းနှင့် နောက်ဆုံးတွင် —

```text
[PASS] All 4/4 exercises passed successfully.
```

## မူရင်းရင်းမြစ်

- Source lesson — https://aiengineeringfromscratch.com/learn/ml-fundamentals/ml-pipelines ([SOURCE.md](SOURCE.md) တွင် cache လုပ်ထားသည်)
- scikit-learn Pipeline docs — https://scikit-learn.org/stable/modules/compose.html
- MLflow documentation — https://mlflow.org/docs/latest/index.html
- DVC documentation — https://dvc.org/doc
- Sculley et al., *Hidden Technical Debt in Machine Learning Systems* (2015)
