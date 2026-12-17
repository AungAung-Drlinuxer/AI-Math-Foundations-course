# Module 18 — ML Pipelines

## ဇာတ်လမ်းအစ

Data scientist တစ်ဦးသည် notebook တစ်ခုထဲတွင် data ကို load လုပ်ပြီး missing value များကို median ဖြင့် ဖြည့်ကာ feature များကို scale လုပ်ပြီး model train လုပ်သည်။ Accuracy ကောင်းသည်။ ထို့ကြောင့် ယင်းကို production သို့ ပို့လိုက်သည်။

တစ်လအကြာတွင် အခြားသူတစ်ဦးက model ကို ပြန်လည် train လုပ်ရာ ရလဒ်များ ကွဲလွဲနေသည်။ Median ကို test data အပါအဝင် dataset တစ်ခုလုံးပေါ်တွင် တွက်ထားခြင်း (data leakage) ကြောင့် ဖြစ်သည်။ Scaling parameter များကို သိမ်းမထားသဖြင့် inference တွင် မတူညီသော statistics ကို သုံးနေသည်။ Feature engineering code ကို training နှင့် serving အကြား copy-paste လုပ်ထားရာ copy နှစ်ခု ကွဲလွဲသွားသည်။ Categorical column တစ်ခုတွင် production ၌ encoder မမြင်ဖူးသော တန်ဖိုးအသစ် ပေါ်လာသည်။

ဤအရာများသည် စိတ်ကူးယဉ် မဟုတ်။ ML system များ production တွင် ပျက်စီးရသည့် အဖြစ်အများဆုံး အကြောင်းရင်းများ ဖြစ်သည်။ Pipeline သည် transformation step တိုင်းကို ordered, reproducible object တစ်ခုအဖြစ် ထုပ်ပိုးခြင်းဖြင့် ဤပြဿနာအားလုံးကို ဖြေရှင်းသည်။ Model တစ်ခုတည်းသည် product မဟုတ်။ Raw data မှ deployed prediction အထိ လမ်းကြောင်းတစ်ခုလုံးသာ product ဖြစ်သည်။

## သမိုင်းနောက်ခံ

Pipeline အယူအဆသည် software engineering ၏ Unix philosophy — အဆင့်ငယ်များကို ချိတ်ဆက်၍ လုပ်ငန်းစဉ်ကြီး တည်ဆောက်ခြင်း — မှ ဆင်းသက်လာသည်။ Machine Learning (စက်သင်ယူမှု — data မှ pattern သင်ယူသည့် နည်းပညာ) တွင်မူ ဤအယူအဆသည် production failure များမှ တဆင့် ပေါ်ထွက်လာသည်။ ၂၀၁၅ ခုနှစ်တွင် Google မှ Sculley et al. တို့၏ *Hidden Technical Debt in Machine Learning Systems* စာတမ်းသည် ML system တစ်ခု၏ code အများစုမှာ model မဟုတ်ဘဲ data collection, feature extraction, serving infrastructure ဖြစ်ကြောင်း ဖော်ထုတ်ခဲ့သည်။ ဤစာတမ်းသည် SOURCE ၏ Further Reading တွင်ပါဝင်ပြီး pipeline engineering ၏ အရေးပါပုံကို အသိအမှတ်ပြုစေခဲ့သည်။

scikit-learn သည် ၂၀၁၀ ပြည့်နှစ် ဝန်းကျင်တွင် `Pipeline` နှင့် နောက်ပိုင်း `ColumnTransformer` API များဖြင့် fit/transform contract ကို စံတစ်ခု ဖြစ်စေခဲ့သည်။ Experiment tracking အတွက် Databricks သည် ၂၀၁၈ ခုနှစ်တွင် MLflow ကို open-source အဖြစ် ထုတ်ဝေခဲ့သည်။ Data versioning အတွက် Iterative ကုမ္ပဏီသည် DVC (Data Version Control) ကို ၂၀၁၇ ခုနှစ် ဝန်းကျင်တွင် စတင်ခဲ့သည်။ ယနေ့ feature store, model registry, CI/CD for ML တို့သည် ဤ pipeline အယူအဆ၏ ဆက်လက်ဖွံ့ဖြိုးမှုများ ဖြစ်သည်။

## အခြေခံသဘောတရား

### Pipeline ဆိုသည်မှာ

Pipeline သည် data transformation များ၏ ordered sequence နှင့် နောက်ဆုံးတွင် model တစ်ခု ဖြစ်သည်။ Step တိုင်းသည် ယခင် step ၏ output ကို input အဖြစ် ယူသည်။ Pipeline တစ်ခုလုံးကို training data ပေါ်တွင် တစ်ကြိမ်သာ fit လုပ်သည်။ Inference အချိန်တွင် ထို fitted pipeline ကပင် data အသစ်ကို transform လုပ်ပြီး prediction ထုတ်သည်။ Pipeline ၏ အာမခံချက်များမှာ —

- Transformation များသည် training data ပေါ်တွင်သာ fit ဖြစ်သည် (leakage မရှိ)။
- Inference တွင် တူညီသော transformation ကိုသာ သုံးသည်။
- Object တစ်ခုလုံးကို serialize လုပ်ပြီး artifact တစ်ခုအဖြစ် deploy လုပ်နိုင်သည်။
- Cross-validation တွင် pipeline ကို fold တိုင်း သီးခြား fit လုပ်သဖြင့် သိမ်မွေ့သော leakage ကို တားဆီးသည်။

![pipeline flow](../../images/ch18_pipeline_flow.svg)
*Figure — raw data မှ prediction အထိ pipeline ၏ အဆင့်ဆင့် စီးဆင်းပုံ။*

**Figure 1 — Pipeline ၏ အဆင့်များ**

```mermaid
flowchart LR
    A[Raw Data] --> B[Impute Missing Values]
    B --> C[Scale Numeric Features]
    C --> D[Encode Categoricals]
    D --> E[Train Model]
    E --> F[Prediction]
```

**ပုံရှင်းလင်းချက် (Figure 1):** Raw data သည် imputation, scaling, encoding အဆင့်များကို ဖြတ်သန်းပြီးမှ model ထဲ ရောက်သည်။ အဆင့်တိုင်း၏ parameter (median, mean, std, category list) ကို training data မှသာ သင်ယူသည်။ Inference တွင် ထို parameter များကို ပြန်မသင်ဘဲ transform သာ လုပ်သည်။ ဤအစဉ်သည် training နှင့် serving နှစ်ခုစလုံးတွင် တူညီရမည်။

### Data Leakage — တိတ်ဆိတ်သော လူသတ်သမား

Data leakage သည် test set သို့မဟုတ် အနာဂတ် data ၏ အချက်အလက်က training ကို ညစ်ညမ်းစေခြင်း ဖြစ်သည်။ Leaky (မှားယွင်းသော) နည်းလမ်း —

```python
scaler = StandardScaler()
X_scaled = scaler.fit_transform(X)   # X တွင် test data ပါနေသည်
X_train, X_test = X_scaled[:800], X_scaled[800:]
```

Scaler သည် test data ကို မြင်ထားသည်။ Mean နှင့် standard deviation တွင် test sample များ ပါဝင်နေသဖြင့် accuracy estimate ကို ဖောင်းပွစေသည်။ Correct နည်းလမ်း —

```python
X_train, X_test = X[:800], X[800:]
scaler = StandardScaler()
X_train_scaled = scaler.fit_transform(X_train)
X_test_scaled = scaler.transform(X_test)
```

Pipeline သုံးလျှင် ဤအချက်ကို သီးခြား စဉ်းစားစရာ မလိုတော့။ Pipeline က အလိုအလျောက် ကိုင်တွယ်ပေးသည်။

### sklearn Pipeline ၏ fit/predict contract

sklearn ၏ `Pipeline` သည် transformer များနှင့် estimator ကို ချိတ်ဆက်ပေးသည်။ `pipe.fit(X_train, y_train)` ခေါ်လျှင် scaler က X_train ပေါ်တွင် `fit_transform` လုပ်ပြီး model က scaled X_train ပေါ်တွင် `fit` လုပ်သည်။ `pipe.predict(X_test)` ခေါ်လျှင် scaler က `transform` (fit_transform မဟုတ်) လုပ်ပြီး model က `predict` လုပ်သည်။ Scaler သည် fitting အတွင်း test data ကို ဘယ်တော့မျှ မမြင်။ ဤအချက်သည် pipeline ၏ အနှစ်သာရ ဖြစ်သည်။

### ColumnTransformer — Column အလိုက် မတူညီသော Preprocessing

လက်တွေ့ dataset များတွင် numeric နှင့် categorical column များ ရောနှောပါဝင်ပြီး မတူညီသော preprocessing လိုအပ်သည်။ `ColumnTransformer` သည် numeric branch (median imputation + scaling) နှင့် categorical branch (most-frequent imputation + one-hot encoding) ကို သီးခြား လုပ်ဆောင်ပြီး ရလဒ်များကို ပေါင်းစပ်သည်။ `OneHotEncoder(handle_unknown="ignore")` သည် production အတွက် အရေးကြီးသည်။ Model မမြင်ဖူးသော category အသစ် (ဥပမာ မြို့အသစ်) ပေါ်လာလျှင် crash မဖြစ်ဘဲ zero vector ထုတ်ပေးသည်။

### Experiment Tracking

Pipeline က training ကို reproducible ဖြစ်စေသော်လည်း experiment အချင်းချင်း မည်သည့် hyperparameter၊ မည်သည့် dataset version၊ မည်သည့် metric၊ မည်သည့် code ဖြင့် run ခဲ့ကြောင်း မှတ်တမ်းတင်ရန် လိုအပ်သည်။ MLflow သည် run တိုင်းကို parameters, metrics, artifacts, model အပြည့်အစုံဖြင့် မှတ်တမ်းတင်သည်။ `mlflow.log_param("max_depth", 5)`၊ `mlflow.log_metric("accuracy", accuracy)` ကဲ့သို့ ခေါ်ဆိုမှုများဖြင့် run များကို နှိုင်းယှဉ်နိုင်ပြီး မည်သည့် experiment ကိုမဆို ပြန်လည် reproduce လုပ်နိုင်သည်။ Weights & Biases (wandb) သည် hosted dashboard ဖြင့် တူညီသော လုပ်ဆောင်ချက်ကို ပေးသည်။

### Model Versioning

Experiment tracking ပြီးလျှင် model version များကို စီမံရသည်။ MLflow Model Registry သည် version tracking (model တိုင်း version number ရသည်)၊ stage transition ("Staging", "Production", "Archived")၊ approval workflow (production သို့ တရားဝင် promote လုပ်ရသည်)၊ rollback (ယခင် version သို့ ချက်ချင်း ပြန်ပြောင်းနိုင်သည်) တို့ကို ပေးသည်။

### Data Versioning with DVC

Code ကို git ဖြင့် version လုပ်သည်။ Data ကိုလည်း version လုပ်သင့်သော်လည်း git သည် file ကြီးများကို မကိုင်တွယ်နိုင်။ DVC သည် ဤပြဿနာကို ဖြေရှင်းသည် —

```text
dvc init
dvc add data/training.csv
git add data/training.csv.dvc data/.gitignore
git commit -m "Track training data"
dvc push
```

DVC သည် data အစစ်ကို remote storage (S3, GCS, Azure) တွင် သိမ်းပြီး git ထဲတွင် hash မှတ်တမ်းတင်ထားသော `.dvc` file ငယ်ကိုသာ ထားသည်။ Git commit တစ်ခု checkout လုပ်လျှင် `dvc checkout` က ထို commit သုံးခဲ့သော data အတိအကျကို ပြန်ယူပေးသည်။ ထို့ကြောင့် git commit တိုင်းသည် code နှင့် data နှစ်ခုစလုံးကို pin လုပ်ထားပြီး full reproducibility ရသည်။

### Reproducible Experiments

Reproducible experiment တစ်ခုအတွက် အချက် လေးချက် လိုအပ်သည်။

1. **Fixed random seeds** — numpy, random, framework (torch, sklearn) တို့၏ seed ကို သတ်မှတ်သည်။
2. **Pinned dependencies** — requirements.txt သို့မဟုတ် poetry.lock တွင် version အတိအကျ။
3. **Versioned data** — DVC ကဲ့သို့သော နည်းလမ်း။
4. **Config files** — hyperparameter အားလုံးကို config ထဲတွင် ထားပြီး hardcode မလုပ်ရ။

### From Notebook to Production Pipeline

Notebook မှ production သို့ တိုးတက်မှု လမ်းကြောင်းမှာ — (1) notebook exploration, (2) function များ extract လုပ်ခြင်း, (3) Pipeline object တည်ဆောက်ခြင်း, (4) hyperparameter များကို YAML/JSON config သို့ ရွှေ့ခြင်း, (5) experiment tracking ထည့်ခြင်း, (6) data validation (schema, distribution, missing value pattern စစ်ခြင်း), (7) transformer unit test နှင့် pipeline integration test ရေးခြင်း, (8) serialize လုပ်ပြီး API (FastAPI, Flask) ဖြင့် wrap ကာ containerize လုပ်ခြင်း ဖြစ်သည်။

**Figure 2 — Notebook မှ Production သို့**

```mermaid
flowchart TD
    A[Jupyter Notebook] --> B[Extract functions]
    B --> C[Build Pipeline object]
    C --> D[Config for hyperparameters]
    D --> E[Experiment tracking]
    E --> F[Data validation]
    F --> G[Tests]
    G --> H[Package for deployment]
```

**ပုံရှင်းလင်းချက် (Figure 2):** Notebook သည် စမ်းသပ်မှုအတွက် ကောင်းသော်လည်း production အတွက် မလုံလောက်။ Function extract လုပ်ခြင်းမှစ၍ pipeline, config, tracking, validation, test အဆင့်များကို တစ်ဆင့်ချင်း ထည့်သွင်းရသည်။ နောက်ဆုံးအဆင့်တွင် pipeline တစ်ခုလုံးကို artifact တစ်ခုအဖြစ် package လုပ်ပြီး deploy လုပ်သည်။ အဆင့်တိုင်းသည် reproducibility ကို တိုးမြှင့်ပေးသည်။

### Build It — သုညမှ တည်ဆောက်ခြင်း

SOURCE ၏ Build It အပိုင်းသည် အဆင့် လေးဆင့်ဖြင့် pipeline ကို သုညမှ တည်ဆောက်သည်။ Step 1 တွင် custom transformer (`fit` က mean/std တွက်၊ `transform` က `(X - means) / stds` လုပ်၊ std သုညဖြစ်လျှင် 1.0 ဖြင့် အစားထိုး)။ Step 2 တွင် `PipelineFromScratch` class — fit တွင် transformer အားလုံးကို `fit_transform` ဖြင့် ဖြတ်သန်းပြီး model ကို fit၊ predict တွင် transformer အားလုံးကို `transform` သာ လုပ်ပြီး model က predict။ Step 3 တွင် cross-validation ၌ pipeline ကို fold တိုင်း သီးခြား fit လုပ်ခြင်းဖြင့် leakage တားဆီးပုံ။ Step 4 တွင် sklearn ၏ `ColumnTransformer` နှင့် production pipeline အပြည့်အစုံ။ Ship It အပိုင်းတွင် `code/pipeline.py` (scratch မှ sklearn အထိ) နှင့် pipeline တည်ဆောက်/debug လုပ်ရန် prompt တို့ကို ထုတ်ပေးသည်။ ဤ module ၏ lab သည် Step 1–3 ကို standard library ဖြင့် ကိုယ်တိုင် implement လုပ်ထားခြင်း ဖြစ်သည်။

## နည်းလမ်း နှိုင်းယှဉ်ချက်

| နည်းလမ်း | အသုံးချမှု | အားသာချက် | အားနည်းချက် |
|---|---|---|---|
| Notebook ထဲတွင် manual preprocessing | အမြန် စမ်းသပ်မှု၊ exploration | ရေးရလွယ်၊ ပြင်ရမြန် | Leakage ဖြစ်လွယ်၊ train/serve skew၊ reproduce မရ |
| sklearn Pipeline + ColumnTransformer | Production training/serving | Fit-on-train အာမခံ၊ serialize လုပ်နိုင်၊ CV per fold | Learning curve ရှိ၊ custom step ရေးရန် contract လိုက်နာရမည် |
| Pipeline + MLflow tracking + DVC | Team တစ်ခုလုံး၏ experiment စီမံခန့်ခွဲမှု | Run တိုင်း မှတ်တမ်းပြည့်၊ data/code pin၊ rollback လွယ် | Infrastructure ထပ်ထည့်ရ၊ setup အချိန်ယူရ |

## AI နှင့် ဆက်စပ်မှု (AI Connection)

ယနေ့ ML system များတွင် pipeline သည် feature store ၏ အခြေခံ ဖြစ်သည် — feature transformation တစ်ခုတည်းကို offline training နှင့် online serving နှစ်ခုစလုံးတွင် သုံးခြင်းဖြင့် training/serving skew ကို တားဆီးသည်။ Model monitoring system များသည် pipeline artifact ၏ version ကို မှတ်တမ်းတင်ထားမှသာ drift ဖြစ်သောအခါ မည်သည့် preprocessing ဖြင့် ထုတ်ထားသော feature ကို စစ်ရမည် သိနိုင်သည်။ LLM evaluation pipeline များတွင်လည်း prompt template, tokenizer version, sampling seed တို့ကို pin လုပ်ထားမှသာ benchmark ရလဒ်များ reproducible ဖြစ်သည်။ Agent tool calling တွင် tool output ကို preprocessing pipeline ဖြင့် စနစ်တကျ ပြင်ဆင်ခြင်းသည် ဤ module ၏ fit/transform contract အတိုင်း ဖြစ်သည်။ Embeddings/RAG system များတွင် embedding model version နှင့် chunking pipeline ကို version လုပ်ထားခြင်းသည် index နှင့် query အကြား ကိုက်ညီမှုကို ထိန်းသိမ်းပေးသည်။

## လက်တွေ့ဥပမာ

အောက်ပါ snippet သည် leaky scaler (data အားလုံးပေါ် fit) နှင့် clean scaler (train ပေါ်သာ fit) ၏ ကွာခြားချက်ကို ပြသည်။

```python
import random


class StandardScaler:
    def fit(self, X):
        cols = list(zip(*X))
        self.means = [sum(c) / len(c) for c in cols]
        self.stds = []
        for c, mu in zip(cols, self.means):
            sd = (sum((v - mu) ** 2 for v in c) / len(c)) ** 0.5
            self.stds.append(sd if sd > 0 else 1.0)
        return self

    def transform(self, X):
        return [[(v - m) / s for v, m, s in zip(r, self.means, self.stds)] for r in X]


rng = random.Random(42)
X = [[rng.uniform(0, 10), rng.uniform(1000, 5000)] for _ in range(100)]
X_train, X_test = X[:80], X[80:]

leaky = StandardScaler().fit(X)          # WRONG: saw the test rows
clean = StandardScaler().fit(X_train)    # RIGHT: train rows only

print(f"leaky scaler mean (col 2) = {leaky.means[1]:.2f}")
print(f"clean scaler mean (col 2) = {clean.means[1]:.2f}")
print(f"test row 0 raw      = [{X_test[0][0]:.2f}, {X_test[0][1]:.2f}]")
print(f"test row 0 (clean)  = [{clean.transform(X_test)[0][0]:.4f}, {clean.transform(X_test)[0][1]:.4f}]")
print(f"test row 0 (leaky)  = [{leaky.transform(X_test)[0][0]:.4f}, {leaky.transform(X_test)[0][1]:.4f}]")
```

တကယ် run ရလဒ် —

```text
leaky scaler mean (col 2) = 2889.31
clean scaler mean (col 2) = 2881.10
test row 0 raw      = [0.71, 3524.41]
test row 0 (clean)  = [-1.3623, 0.5913]
test row 0 (leaky)  = [-1.3784, 0.5765]
```

Scaler ၏ mean သည် ကွဲလွဲနေပြီး test row တစ်ခုတည်း၏ transformed value ပင် မတူညီတော့။ I.i.d. data တွင် ဤကွာခြားချက်သည် ငယ်နိုင်သော်လည်း target encoding ကဲ့သို့သော preprocessing တွင် leakage ၏ သက်ရောက်မှု ကြီးမားသည် — lab ၏ exercise_3 တွင် leaky CV RMSE 2.584313 နှင့် clean CV RMSE 3.302101 ကွာခြားကြောင်း တွေ့ရသည်။

## သတိထားရမည့်အချက်များ

SOURCE ၏ Common Pipeline Mistakes ဇယားအတိုင်း —

- **Split မလုပ်မီ data အားလုံးပေါ် fit လုပ်ခြင်း** — data leakage ဖြစ်သည်။ Pipeline ကို cross_val_score ဖြင့် သုံးရမည်။
- **Feature engineering ကို pipeline ပြင်ပတွင် လုပ်ခြင်း** — train နှင့် serve တွင် transform မတူတော့။ Transform အားလုံးကို Pipeline ထဲ ထည့်ရမည်။
- **Unknown category ကို မကိုင်တွယ်ခြင်း** — production တွင် တန်ဖိုးအသစ်ကြောင့် crash ဖြစ်သည်။ `OneHotEncoder(handle_unknown="ignore")` သုံးရမည်။
- **Column name hardcode လုပ်ခြင်း** — schema ပြောင်းလျှင် ပျက်စီးသည်။ Config မှ column name list ကို သုံးရမည်။
- **Data validation မရှိခြင်း** — data ဆိုးပေါ်တွင် prediction မှားနေသော်လည်း တိတ်ဆိတ်စွာ ဆက်လုပ်နေသည်။ Prediction မတိုင်မီ schema check ထည့်ရမည်။
- **Training/serving skew** — production တွင် model သည် မတူညီသော feature မြင်ရသည်။ Pipeline object တစ်ခုတည်းကို နှစ်နေရာစလုံးတွင် သုံးရမည်။
- **Seed မသတ်မှတ်ခြင်း** — run တိုင်း ရလဒ်ကွဲပြီး နှိုင်းယှဉ်၍ မရတော့။ Random seed, dependency version, data version, config လေးချက်စလုံး pin လုပ်ရမည်။

## မိမိကိုယ်ကို စစ်ဆေးခြင်း

၁။ Pipeline တစ်ခု၏ အဓိက အာမခံချက် လေးချက်မှာ အဘယ်နည်း။
အဖြေ — Transformer များ training data ပေါ်သာ fit ဖြစ်ခြင်း၊ inference တွင် တူညီသော transform သုံးခြင်း၊ object တစ်ခုလုံး serialize လုပ်နိုင်ခြင်း၊ cross-validation တွင် fold တိုင်း pipeline သီးခြား fit ဖြစ်ခြင်း။

၂။ `pipe.predict(X_test)` ခေါ်သောအခါ scaler သည် အဘယ်ကြောင့် `fit_transform` မဟုတ်ဘဲ `transform` ကိုသာ ခေါ်သနည်း။
အဖြေ — Test data ၏ statistics ကို သင်ယူမိလျှင် leakage ဖြစ်သောကြောင့် ဖြစ်သည်။ Training တွင် သင်ယူထားသော parameter ဖြင့်သာ transform လုပ်ရမည်။

၃။ `handle_unknown="ignore"` သည် production တွင် ဘာကြောင့် အရေးကြီးသနည်း။
အဖြေ — Training တွင် မမြင်ဖူးသော category အသစ် ပေါ်လာလျှင် crash မဖြစ်ဘဲ zero vector ထုတ်ပေးသောကြောင့် ဖြစ်သည်။

၄။ Reproducible experiment အတွက် လိုအပ်သော အချက် လေးချက်မှာ အဘယ်နည်း။
အဖြေ — Fixed random seeds, pinned dependencies, versioned data, config files (hyperparameter များ hardcode မလုပ်ခြင်း)။

## Technical review notes

- **စစ်ဆေးခဲ့သည့်အချက်များ** — လက်တွေ့ဥပမာ snippet နှင့် lab ၏ exercise ၄ ခုလုံးကို ကိုယ်တိုင် run ပြီး ရလဒ်များကို ကူးထည့်ထားသည်။ Exercise_3 ၏ leaky/clean RMSE ကွာခြားချက် (0.717788) ကို assert ဖြင့် စစ်ဆေးထားသည်။ Exercise_4 ၏ sha256 fingerprint တူညီမှုကို byte-wise စစ်ဆေးထားသည်။
- **သမိုင်းအချက်များ** — Sculley et al. (2015) စာတမ်းကို SOURCE ၏ Further Reading မှ တိုက်ရိုက် ကိုးကားသည်။ MLflow (Databricks, 2018) နှင့် DVC (Iterative, 2017 ဝန်းကျင်)၊ scikit-learn ၏ ၂၀၁၀ ဝန်းကျင် ပထမ release တို့သည် အသိအမှတ်ပြုထားသည့် အချက်များ ဖြစ်သော်လည်း API မိတ်ဆက်သည့် version အတိအကျကို မဖော်ပြထားပါ။
- **ပြင်ဆင်ထားပုံ** — SOURCE ၏ code သည် numpy/sklearn/mlflow ကို သုံးသည်။ Lab စည်းမျဉ်းအရ standard library သာ သုံးရသဖြင့် StandardScaler, RidgeModel (gradient descent ဖြင့် L2 regression), Pipeline, ColumnTransformer simulation တို့ကို pure Python ဖြင့် ပြန်ရေးထားသည်။ Fit/transform contract ၏ semantics သည် မူရင်းအတိုင်း ဖြစ်သည်။ Exercise_3 တွင် scaler leakage သည် i.i.d. data ပေါ်တွင် အလွန်သေးငယ်သဖြင့် target encoding leakage ဖြင့် အစားထိုး ပြသထားသည် — ယင်းသည် ပိုကြီးမားပြီး ပိုအန္တရာယ်ရှိသော leakage ပုံစံ ဖြစ်သည်။
- **မသေချာသေးသည့်နေရာ** — MLflow Model Registry ၏ stage transition အမည်များသည် version အလိုက် ပြောင်းလဲနိုင်သည် (ဥပမာ အသစ်တွင် alias-based workflow)။ DVC command များသည်လည်း version အလိုက် ကွဲနိုင်သဖြင့် run မီ official documentation ကို စစ်ရမည်။
