# Hyperparameter Tuning — Grid, Random, Bayesian

## ဇာတ်လမ်းအစ

မမိုးသည် e-commerce ကုမ္ပဏီတစ်ခုတွင် recommendation model တစ်ခု တည်ဆောက်နေသည်။ သူမ၏ gradient boosting model တွင် learning rate, number of trees, max depth, min samples per leaf, subsample ratio နှင့် column sample ratio ဟူ၍ hyperparameter ၆ ခု ရှိသည်။ Hyperparameter ဆိုသည်မှာ training မစမီ ကိုယ်တိုင် သတ်မှတ်ပေးရသော knob များ ဖြစ်ပြီး model က data မှ သင်ယူသော weight များ မဟုတ်ပါ။ တစ်ခုချင်းစီအတွက် reasonable value ၅ ခုစီ ထားလျှင် grid တစ်ခုလုံးတွင် $5^6 = 15{,}625$ combination ရှိလာသည်။ Combination တစ်ခု train လုပ်ရန် ၁၀ စက္ကန့် ကြာလျှင် အားလုံးစမ်းရန် ၄၃ နာရီ ကုန်မည်။

Grid search သည် အ obvious ဆုံး နည်းလမ်း ဖြစ်သော်လည်း scale ကြီးလာလျှင် အဆိုးဆုံး ဖြစ်လာသည်။ Random search သည် compute နည်းနည်းဖြင့် ပိုကောင်းအောင် လုပ်နိုင်သည်။ Bayesian optimization သည် ယခင် evaluation များမှ သင်ယူပြီး နောက်ထပ် ဘယ်နေရာ ရှာရမည်ကို ဆုံးဖြတ်သဖြင့် ပို၍ပင် ထိရောက်သည်။ မည်သည့် strategy သုံးရမည်၊ မည်သည့် hyperparameter က အမှန်တကယ် အရေးကြီးသည်ကို သိခြင်းသည် GPU အချိန် ရက်ပေါင်းများစွာ ဖြုန်းခြင်းကို ကယ်တင်ပေးသည်။ ဤ module တွင် grid search, random search နှင့် Bayesian optimization ကို သုညမှ implement လုပ်ပြီး sample efficiency နှိုင်းယှဉ်ခြင်း၊ early stopping နှင့် nested cross-validation ဖြင့် validation set overfitting ရှောင်ခြင်း တို့ကို လေ့ကျင့်ရမည်။

## သမိုင်းနောက်ခံ

Hyperparameter tuning ၏ သီအိုရီ အမှတ်အသားမှာ Bergstra နှင့် Bengio တို့၏ "Random Search for Hyper-Parameter Optimization" (Journal of Machine Learning Research, 2012) ဖြစ်သည်။ ယင်းစာတမ်းက hyperparameter အများစုသည် low effective dimensionality ရှိကြောင်း — ပြဿနာတစ်ခုအတွက် hyperparameter ၆ ခုထဲမှ ၁–၂ ခုသာ အမှန်တကယ် အရေးပါကြောင်း — ပြသပြီး random search သည် grid search ထက် budget တူညီလျှင် ပိုကောင်းကြောင်း သက်သေပြခဲ့သည်။ Snoek, Larochelle နှင့် Adams တို့၏ "Practical Bayesian Optimization of Machine Learning Algorithms" (2012, arXiv:1206.2944) က Gaussian process surrogate ဖြင့် Bayesian optimization ကို ML tuning အတွက် လက်တွေ့ကျ စေခဲ့သည်။ Li et al. (2018) ၏ Hyperband စာတမ်းက bandit-based adaptive resource allocation ဖြင့် configuration များစွာကို budget အနည်းငယ်စီဖြင့် စမ်းပြီး အကောင်းဆုံးများကိုသာ budget တိုးပေးသော နည်းလမ်းကို တင်ပြခဲ့သည်။ Optuna framework (Akiba et al., 2019, arXiv:1907.10902) က pruning, distributed search နှင့် visualization တို့ကို ပေါင်းစပ်ပေးသော ခေတ်သစ် tuning library ဖြစ်လာသည်။ Probst et al. (2019) ၏ tunability သုတေသနက မည်သည့် hyperparameter က မည်မျှ အရေးကြီးသည်ကို random forest နှင့် gradient boosting ပေါ်တွင် စနစ်တကျ တိုင်းတာပြခဲ့သည်။ ယနေ့ ဤနည်းပညာများသည် AutoML system များနှင့် LLM training pipeline များ၏ အသည်းနှလုံး ဖြစ်နေသည်။

## အခြေခံသဘောတရား

### Parameters vs Hyperparameters

Parameter များသည် training အတွင်း သင်ယူရရှိသည် (weight, bias, split threshold)။ Hyperparameter များသည် training မစမီ သတ်မှတ်ရပြီး learning ဖြစ်စဉ်ကို ထိန်းချုပ်သည်။

| Hyperparameter | What it controls | Typical range |
|---|---|---|
| Learning rate | Step size per update | 0.001 to 1.0 |
| Number of trees/epochs | How long to train | 10 to 10,000 |
| Max depth | Model complexity | 1 to 30 |
| Regularization ($\lambda$) | Overfitting prevention | 0.0001 to 100 |
| Batch size | Gradient estimation noise | 16 to 512 |
| Dropout rate | Fraction of neurons dropped | 0.0 to 0.5 |

![Hyperparameter search grid — grid search ၏ combination များနှင့် random search ၏ ကျပန်း နမူနာများ](../../images/ch14_search_grid.svg)

*Figure — Search space ပေါ်ရှိ grid search ၏ ပုံသေ အကွက်များနှင့် random search ၏ ကျပန်း point များ။*

### Grid Search — အားလုံးစမ်းခြင်း

Grid search သည် သတ်မှတ်ထားသော value များ၏ combination တိုင်းကို evaluate လုပ်သည်။ Exhaustive ဖြစ်ပြီး နားလည်ရ လွယ်ကူသော်လည်း hyperparameter အရေအတွက်နှင့်အမျှ exponential တိုးလာသည်။

```text
Grid for 2 hyperparameters:

  learning_rate: [0.01, 0.1, 1.0]
  max_depth:     [3, 5, 7]

  Evaluations: 3 x 3 = 9 combinations

  (0.01, 3)  (0.01, 5)  (0.01, 7)
  (0.1,  3)  (0.1,  5)  (0.1,  7)
  (1.0,  3)  (1.0,  5)  (1.0,  7)
```

Grid search ၏ အခြေခံ အားနည်းချက် — hyperparameter တစ်ခုက အရေးကြီးပြီး အခြားတစ်ခုက မအရေးကြီးလျှင် evaluation အများစုသည် အလဟဿ ဖြစ်သည်။ Evaluation ၉ ကြိမ်မှ အရေးကြီးသော parameter ၏ unique value ၃ ခုသာ ရသည်။

### Random Search — ကျပန်း နမူနာယူခြင်း

Random search သည် grid အစား distribution များမှ hyperparameter ကို sample ယူသည်။ Budget ၉ ကြိမ်တူညီလျှင် hyperparameter တစ်ခုချင်းစီ၏ unique value ၉ ခုစီ ရသည်။ Bergstra & Bengio (2012) ၏ အဓိက တွေ့ရှိချက်များ —

- Hyperparameter အများစုသည် low effective dimensionality ရှိသည်။ ပြဿနာတစ်ခုအတွက် ၆ ခုထဲမှ ၁–၂ ခုသာ အရေးပါသည်။
- Grid search သည် မအရေးကြီးသော dimension များပေါ်တွင် evaluation ဖြုန်းသည်။
- Random search သည် budget တူညီလျှင် အရေးကြီးသော dimension များကို ပိုသိပ်သည်းစွာ ဖုံးအုပ်သည်။
- Random trial ၆၀ ဖြင့် optimum ၏ 5% အတွင်း point တစ်ခု တွေ့ရန် အခွင့်အလမ်း 95% ရှိသည် (search space ထဲတွင် ထို point ရှိလျှင်)။

### Bayesian Optimization — သင်ယူပြီး ရှာခြင်း

Random search သည် ရလဒ်များကို လျစ်လျူရှုသည်။ Learning rate မြင့်လျှင် diverge ဖြစ်ကြောင်း၊ depth 3 သည် depth 10 ထက် အမြဲသာကြောင်း မသင်ယူပါ။ Bayesian optimization သည် ယခင် evaluation များကို သုံးပြီး နောက်ထပ် ဘယ်နေရာ ရှာရမည်ကို ဆုံးဖြတ်သည်။

**Figure 1 — Bayesian optimization loop**

```mermaid
flowchart TD
    A[Search space သတ်မှတ်] --> B[Initial random points evaluate]
    B --> C[ရလဒ်များပေါ်တွင် surrogate model fit]
    C --> D[Acquisition function ဖြင့် နောက် point ရွေး]
    D --> E[ထို point တွင် model evaluate]
    E --> F{Budget ကုန်ပြီလား}
    F -->|မကုန်သေး| C
    F -->|ကုန်ပြီ| G[အကောင်းဆုံး hyperparameters ပြန်ပေး]
```

**ပုံရှင်းလင်းချက် (Figure 1):** Loop သည် random point အနည်းငယ်ဖြင့် စတင်ပြီး ရလဒ်များပေါ်တွင် surrogate model fit လုပ်သည်။ Acquisition function က နောက် evaluate လုပ်ရမည့် point ကို ရွေးပေးပြီး ထို point ၏ အမှန်တကယ် score ကို ပြန်ယူသည်။ Budget မကုန်မီ ဤ loop ဆက်လည်ပတ်သည်။ Surrogate fit ခြင်း၏ overhead သည် အမှန်တကယ် model train လုပ်ခြင်းနှင့် ယှဉ်လျှင် မပြောပလောက်ပါ။ ဤပုံသည် SOURCE.md ၏ Bayesian optimization flowchart ကို မြန်မာလို ပြန်ဆိုထားခြင်း ဖြစ်သည်။

အဓိက အစိတ်အပိုင်း နှစ်ခု —

**Surrogate model** — Evaluate လုပ်ရ ဈေးကြီးသော objective function ကို ခန့်မှန်းပေးသော ဈေးသက်သာသည့် model (များသောအားဖြင့် Gaussian process)။ Search space ၏ မည်သည့် point တွင်မဆို prediction နှင့် uncertainty estimate နှစ်ခုလုံး ပေးသည်။

**Acquisition function** — Exploitation (ကောင်းကြောင်း သိထားသော point အနီး ရှာခြင်း) နှင့် exploration (uncertainty မြင့်သောနေရာ ရှာခြင်း) ကို ချိန်ခွင်လျှာညှိပြီး နောက်ထပ် ဘယ်နေရာ evaluate လုပ်ရမည်ကို ဆုံးဖြတ်သည်။ အသုံးများသော ရွေးချယ်စရာများ —

- **Expected Improvement (EI)** — လက်ရှိ အကောင်းဆုံးထက် မည်မျှ တိုးတက်မည်ကို မျှော်လင့်နိုင်သည်ကို တိုင်းတာသည်။
- **Upper Confidence Bound (UCB)** — Prediction ပေါင်း uncertainty ၏ ဆတိုးကိန်း။ UCB မြင့်လျှင် promising ဖြစ်ခြင်း သို့မဟုတ် မစူးစမ်းရသေးခြင်း ဖြစ်သည်။
- **Probability of Improvement (PI)** — ဤ point က လက်ရှိ အကောင်းဆုံးကို အနိုင်ရနိုင်ခြေ မည်မျှ ရှိသည်ကို တွက်ချက်သည်။

Bayesian optimization သည် random search ထက် evaluation ၂–၅ ဆ နည်းနည်းဖြင့် ပိုကောင်းသော hyperparameter များကို များသောအားဖြင့် တွေ့ရှိသည်။

### Early Stopping — စောစော ရပ်တန့်ခြင်း

Training run တိုင်း အဆုံးထိ ပြီးစရာ မလိုပါ။ Configuration တစ်ခုသည် epoch ၁၀ အကြာတွင် သိသိသာသာ ဆိုးနေလျှင် ရပ်ပြီး နောက်တစ်ခုသို့ ကူးရမည်။ ဤသည် hyperparameter search အတွက် early stopping ဖြစ်သည်။ Strategy များ —

- **Patience-based** — Validation loss သည် epoch $N$ ဆက်တိုက် မတိုးတက်လျှင် ရပ်သည်။
- **Median pruning** — Trial ၏ intermediate result သည် တူညီသော step တွင် ပြီးစီးခဲ့သော trial များ၏ median ထက် ဆိုးလျှင် ရပ်သည်။
- **Hyperband** — Configuration များစွာကို budget အနည်းငယ်စီ ခွဲပေးပြီး အကောင်းဆုံးများကိုသာ budget တဖြည်းဖြည်း တိုးပေးသည်။

Hyperband သည် အထူးထိရောက်သည်။ Configuration ၈၁ ခုကို epoch ၁ စီဖြင့် စတင်ပြီး top third ကို ဆက်ထားကာ epoch ၃ ပေး၊ ထပ်မံ top third ကို ဆက်ထားကာ ဆက်တိုးပေးသည်။ ဤနည်းသည် configuration အားလုံးကို full budget ဖြင့် evaluate လုပ်ခြင်းထက် ၁၀–၅၀ ဆ မြန်မြန် ကောင်းသော configuration ရှာတွေ့သည်။

### Learning Rate Schedulers

Learning rate သည် အမြဲတမ်း အရေးအကြီးဆုံး hyperparameter ဖြစ်သည်။ Fixed ထားမည့်အစား scheduler များက training အတွင်း ညှိပေးသည်။

| Scheduler | Formula | When to use |
|---|---|---|
| Step decay | Multiply by 0.1 every N epochs | Classic CNN training |
| Cosine annealing | $\text{lr} \cdot 0.5 \cdot (1 + \cos(\pi t / T))$ | Modern default |
| Warmup + decay | Linear increase then cosine decay | Transformers |
| One-cycle | Increase then decrease over one cycle | Fast convergence |
| Reduce on plateau | Reduce by factor when metric stalls | Safe default |

Cosine annealing formula တွင် $\text{lr}$ သည် base learning rate၊ $t$ သည် လက်ရှိ epoch၊ $T$ သည် total epoch ဖြစ်သည်။

### Hyperparameter Importance — အရေးပါမှု အဆင့်

Hyperparameter အားလုံး တူညီစွာ အရေးမပါပါ။ Random forests (Probst et al., 2019) နှင့် gradient boosting ပေါ်ရှိ သုတေသနက တစ်သမတ်တည်း ပုံစံများ ပြသသည် —

**High importance** — Learning rate (အမြဲ အရင် tune ရမည်)၊ number of estimators / epochs (tune လုပ်မည့်အစား early stopping သုံးရမည်)၊ regularization strength။

**Medium importance** — Max depth / layer အရေအတွက်၊ min samples per leaf / weight decay၊ subsample ratio။

**Low importance** — Max features (random forests အတွက်)၊ activation function ရွေးချယ်မှု၊ batch size (reasonable range အတွင်း)။

အရေးကြီးသော knob များကို အရင် tune ပြီး ကျန်တာကို default ထားရမည်။

### Practical Strategy — လက်တွေ့ မဟာဗျူဟာ

**Figure 2 — Coarse-to-fine tuning workflow**

```mermaid
flowchart TD
    A[Library defaults ဖြင့် စ] --> B[Coarse random search: trial 20-50]
    B --> C[အရေးကြီးသော hyperparameters ခွဲခြား]
    C --> D[Fine random/Bayesian search: trial 50-100၊ space ကျဉ်းထား]
    D --> E[Best hyperparameters ဖြင့် final model]
    E --> F[Training data အပြည့်ဖြင့် retrain]
```

**ပုံရှင်းလင်းချက် (Figure 2):** Workflow သည် library default များမှ စတင်သည် — ၎င်းတို့သည် အတွေ့ရကြီးသော practitioner များ ရွေးထားခြင်း ဖြစ်ပြီး လမ်း၏ 80% ခရီး ရောက်နေတတ်သည်။ Range ကျယ်ကျယ်ဖြင့် random trial ၂၀–၅၀ run ပြီး early stopping ဖြင့် ဆိုးသော run များကို မြန်မြန် သတ်ရမည်။ ရလဒ်များကို analyze လုပ်ပြီး မည်သည့် hyperparameter က performance နှင့် correlate ဖြစ်ကြောင်း ရှာကာ space ကို ကျဉ်းရမည်။ ထို့နောက် ကျဉ်းထားသော space ထဲတွင် Bayesian သို့မဟုတ် focused random search ဖြင့် trial ၅၀–၁၀၀ run ပြီး အကောင်းဆုံး hyperparameters ဖြင့် training data အပြည့်ပေါ်တွင် retrain လုပ်ရမည်။

### Cross-Validation Integration — nested CV

Validation split တစ်ခုတည်းပေါ်တွင် hyperparameter tune လုပ်ခြင်းသည် အန္တရာယ်ရှိသည်။ အကောင်းဆုံး hyperparameter သည် ထို validation fold အတိအကျကို overfit ဖြစ်သွားနိုင်သည်။ Nested cross-validation က loop နှစ်ခုဖြင့် ဖြေရှင်းသည် —

- **Outer loop (evaluation)** — Data ကို train+val နှင့် test ခွဲသည်။ Unbiased performance report လုပ်သည်။
- **Inner loop (tuning)** — Train+val ကို train နှင့် val ထပ်ခွဲပြီး အကောင်းဆုံး hyperparameter ရှာသည်။

Outer fold တစ်ခုချင်းစီသည် မိမိ၏ အကောင်းဆုံး hyperparameter ကို လွတ်လပ်စွာ ရှာပြီး outer score များသည် generalization performance ၏ unbiased estimate ဖြစ်သည်။ SOURCE.md ၏ sklearn ဥပမာတွင် `GridSearchCV` (learning_rate `[0.01, 0.05, 0.1]` × max_depth `[2, 3, 5]` × n_estimators `[50, 100, 200]`) ကို `cross_val_score(..., cv=5)` ဖြင့် အပြင်မှ ထပ်အုပ်ထားသည်။ ဤသည် outer fold ၅ × inner fold ၅ × grid point ၂၇ = model fit ၆၇၅ ကြိမ် ကုန်သော်လည်း ယုံကြည်ရသော performance estimate ပေးသည်။ Paper တွင် final result report လုပ်သည့်အခါ သို့မဟုတ် ဆုံးဖြတ်ချက်၏ stake မြင့်သည့်အခါ သုံးရမည်။

### Practical Tips — လက်တွေ့ အကြံပြုချက်များ

- **Learning rate ဖြင့် စပါ။** Gradient-based method များအတွက် အမြဲ အရေးအကြီးဆုံး ဖြစ်သည်။ Learning rate ဆိုးလျှင် ကျန်အရာအားလုံး အဓိပ္ပာယ် မရှိတော့ပါ။ အခြား knob များကို default ထားပြီး learning rate ကို အရင် sweep ရမည်။
- **Learning rate နှင့် regularization အတွက် log-uniform distribution သုံးပါ။** 0.001 နှင့် 0.01 ကြား ကွာခြားချက်သည် 0.1 နှင့် 1.0 ကြား ကွာခြားချက်နှင့် တူညီစွာ အရေးကြီးသည်။ Linear ရှာခြင်းသည် အကြီးဘက်ခြမ်းတွင် budget ဖြုန်းသည်။
- **n_estimators tune လုပ်မည့်အစား early stopping သုံးပါ။** Boosting နှင့် neural network အတွက် n_estimators / epochs ကို မြင့်မြင့်ထားပြီး early stopping က ရပ်ချိန် ဆုံးဖြတ်ခိုင်းရမည်။ ဤသည် search မှ hyperparameter တစ်ခုကို ဖယ်ထုတ်ပေးသည်။
- **Budget allocation။** Tuning budget ၏ 60% ကို အရေးအကြီးဆုံး hyperparameter ၂ ခုပေါ်တွင် သုံးပြီး ကျန် 40% ကို ကျန်အားလုံးပေါ်တွင် သုံးရမည်။ Top 2 က performance variation အများစုကို ဖြစ်စေသည်။
- **Scale matters။** Batch size ကို log scale ဖြင့် မရှာရ (16, 32, 64 သည် linear ပင် လုံလောက်သည်)။ Learning rate ကို အမြဲ log scale ဖြင့် ရှာရမည်။ Search distribution ကို hyperparameter ၏ သက်ရောက်ပုံနှင့် ကိုက်ညီအောင် ရွေးရမည်။

| Model Type | Top Hyperparameters | Recommended Search | Budget |
|---|---|---|---|
| Random Forest | n_estimators, max_depth, min_samples_leaf | Random search, 50 trials | Low (fast training) |
| Gradient Boosting | learning_rate, n_estimators, max_depth | Bayesian, 100 trials + early stopping | Medium |
| Neural Network | learning_rate, weight_decay, batch_size | Bayesian or random, 100+ trials | High (slow training) |
| SVM | C, gamma (RBF kernel) | Grid on log scale, 25-50 trials | Low (2 params) |
| Lasso/Ridge | alpha | 1D search on log scale, 20 trials | Very low |
| XGBoost | learning_rate, max_depth, subsample, colsample | Bayesian, 100-200 trials + early stopping | Medium |

သံသယရှိလျှင် — hyperparameter အရေအတွက်၏ ၂ ဆကို trial အနည်းဆုံး အရေအတွက်အဖြစ် ထားသော random search သုံးရမည် (ဥပမာ hyperparameter ၆ ခု = trial ၁၂ ခု အနည်းဆုံး)။ Random search trial ၅၀ သည် သေချာ design ရေးထားသော grid search ကို အနိုင်ရသည့် အကြိမ် များပြားသည်။

### Build It — သုညမှ တည်ဆောက်ခြင်း (Step 1–4)

SOURCE.md ၏ `code/tuning.py` သည် grid search, random search နှင့် simple Bayesian optimizer ကို scratch မှ implement လုပ်ထားသည်။

**Step 1 — Grid search from scratch။** `grid_search(model_fn, param_grid, X_train, y_train, X_val, y_val)` သည် `itertools.product(*values)` ဖြင့် combination တိုင်းကို လှည့်ပြီး `model_fn(**params)` ဖြင့် model ဆောက်ကာ fit လုပ်၊ validation score တွက်သည်။ Score အကောင်းဆုံး combination ကို `best_params` အဖြစ် မှတ်ပြီး evaluation အရေအတွက် `n_evals` ပြန်ပေးသည်။

**Step 2 — Random search from scratch။** `random_search(..., n_iter=50, seed=42)` သည် `np.random.RandomState(seed)` ဖြင့် deterministic နမူနာယူကာ `param_distributions` မှ sample လုပ်သည်။ Iteration တိုင်းတွင် model fit ပြီး score နှိုင်းယှဉ်ကာ အကောင်းဆုံးကို မှတ်သည်။

**Step 3 — Bayesian optimization (simplified)။** `SimpleBayesianOptimizer` class သည် observed (hyperparameter, score) pair များပေါ်တွင် Gaussian process fit လုပ်သည်။ Kernel မှာ $\exp(-0.5 \cdot \text{dists} / \text{length\_scale}^2)$ ဖြစ်ပြီး Cholesky decomposition ဖြင့် mean $\mu$ နှင့် variance ကို တွက်သည်။ Expected Improvement မှာ $z = (\mu - \text{best\_y}) / (\sigma + 10^{-10})$ ဖြင့် $\text{EI} = \sigma (z \cdot \Phi(z) + \phi(z))$ ဖြစ်သည် ($\Phi$ = normal CDF, $\phi$ = normal PDF)။ `suggest()` သည် observed point `n_initial=5` မပြည့်မီ random ပြန်ပေးပြီး ပြည့်လျှင် candidate ၅၀၀ ထဲမှ EI အမြင့်ဆုံး point ရွေးပေးသည်။ `observe(params, score)` က ရလဒ်အသစ် မှတ်တမ်းတင်သည်။ အစောပိုင်းတွင် point အများစု၏ uncertainty မြင့်သဖြင့် optimizer သည် explore လုပ်ပြီး နောက်ပိုင်းတွင် promising region ပေါ် အာရုံစိုက်သည်။

**Step 4 — Compare all methods။** Synthetic objective `-(np.log10(lr) + 2)**2 - (depth - 4)**2 + 10` ပေါ်တွင် method သုံးခုလုံးကို run သည်။ ဤ objective ၏ optimum မှာ lr = 0.01 (log10 = −2) နှင့် depth = 4 တွင် score 10 ဖြစ်သည်။ Grid သည် learning_rate `[0.001, 0.01, 0.1, 1.0]` × max_depth `[2, 3, 4, 5, 6, 7, 8]` = ၂၈ ကြိမ် evaluate လုပ်သည်။ Random search သည် log_float 0.001–1.0 နှင့် int 2–8 distribution မှ ၂၈ ကြိမ် sample ယူသည်။ Bayesian optimizer သည် `n_initial=5` ဖြင့် ၂၈ ကြိမ် run သည်။ Budget တူညီလျှင် Bayesian optimization သည် ဆိုးကြောင်း ထင်ရှားသော region များတွင် evaluation မဖြုန်းသဖြင့် အကောင်းဆုံး score ကို အမြန်ဆုံး တွေ့လေ့ရှိသည်။ Random search သည် grid ထက် နေရာပို ဖုံးအုပ်သည်။ Grid search သည် hyperparameter အလွန်နည်းပြီး exhaustive လုပ်နိုင်သည့်အခါမှသာ နိုင်သည်။

### Use It — Optuna နှင့် sklearn

**Optuna in practice** — Optuna သည် serious tuning အတွက် အကြံပြုထားသော library ဖြစ်ပြီး pruning, distributed search, visualization တို့ကို out of the box ထောက်ပံ့သည်။ `objective(trial)` function ထဲတွင် `trial.suggest_float("learning_rate", 1e-4, 1e-1, log=True)`၊ `trial.suggest_int("n_estimators", 50, 500)`၊ `trial.suggest_int("max_depth", 2, 10)` တို့ဖြင့် space သတ်မှတ်ပြီး `GradientBoostingRegressor` fit လုပ်ကာ validation MSE ပြန်ပေးသည်။ `study = optuna.create_study(direction="minimize")` နှင့် `study.optimize(objective, n_trials=100)` ဖြင့် run သည်။ အဓိက feature များ — `suggest_float(..., log=True)` (log scale လိုသော parameter)၊ `suggest_int` (integer)၊ `suggest_categorical` (discrete choice)၊ built-in MedianPruner၊ `study.trials_dataframe()` (analysis)။

**Optuna with pruning** — Pruning သည် မျှော်လင့်ချက် မရှိသော trial များကို စောစော ရပ်စေပြီး compute အများအကြီး သက်သာစေသည်။ `trial.report(mean_score, step=0)` ဖြင့် intermediate metric report လုပ်ပြီး `trial.should_prune()` ဖြင့် ရပ်သင့်မရပ်သင့် စစ်ကာ ရပ်လျှင် `optuna.TrialPruned()` raise လုပ်သည်။ `MedianPruner(n_startup_trials=10, n_warmup_steps=5)` သည် trial အနည်းဆုံး ၁၀ ခု အပြည့်ပြီးမှ pruning စတင်စေပြီး intermediate value သည် တူညီ step ရှိ completed trial များ၏ median ထက် ဆိုးလျှင် ရပ်သည်။ ဤနည်းသည် total compute ၏ 40–60% ကို များသောအားဖြင့် သက်သာစေသည်။

**sklearn's built-in tuners** — Quick experiment အတွက် `GridSearchCV`, `RandomizedSearchCV`, `HalvingRandomSearchCV` တို့ ရှိသည်။ `RandomizedSearchCV` တွင် `loguniform(1e-4, 0.5)` (scipy.stats) ကို learning rate အတွက်၊ `randint(2, 10)` ကို integer hyperparameter အတွက် သုံးပြီး `n_iter=100, cv=5, random_state=42, n_jobs=-1` ဖြင့် run သည်။ `n_jobs=-1` က CPU core အားလုံးဖြင့် parallelize လုပ်သည်။

**Common mistakes** — (၁) **Preprocessing leakage**: scaler ကို cross-validation မတိုင်မီ dataset အပြည့်ပေါ်တွင် fit လုပ်လျှင် validation fold ၏ သတင်းအချက်အလက် training ထဲ စိမ့်ဝင်သွားသည်။ Preprocessing ကို `Pipeline` ထဲ ထည့်ပြီး training fold ပေါ်တွင်သာ fit ရမည်။ (၂) **Validation set overfitting**: trial ထောင်ချီ run လုပ်ခြင်းသည် validation set ပေါ်တွင် effectively train လုပ်နေခြင်း ဖြစ်သည်။ Final estimate အတွက် nested CV သုံးရမည် သို့မဟုတ် tuning အတွင်း ဘယ်တော့မှ မထိသော test set သီးသန့် ဖယ်ထားရမည်။ (၃) **Range ကျဉ်းလွန်းခြင်း**: best value သည် search space ၏ အစွန်းတွင် ရှိနေလျှင် လုံလောက်အောင် မကျယ်သေးပါ။ Optimum သည် range အပြင်တွင် ရှိနိုင်သည်။ (၄) **Interaction effects လျစ်လျူရှုခြင်း**: boosting တွင် learning rate နှင့် n_estimators ပြင်းထန်စွာ interact ဖြစ်သည် — learning rate နိမ့်လျှင် estimator ပိုလိုသည်။ သီးခြားစီ tune လုပ်ခြင်းသည် အတူတကွ tune လုပ်ခြင်းထက် ဆိုးသည်။ (၅) **Iterative model အတွက် early stopping မသုံးခြင်း**: n_estimators / epochs ကို မြင့်မြင့်ထားပြီး early stopping သုံးခြင်းသည် iteration အရေအတွက်ကို hyperparameter အဖြစ် tune လုပ်ခြင်းထက် strictly ပိုကောင်းသည်။

## နည်းလမ်း နှိုင်းယှဉ်ချက်

| နည်းလမ်း | အသုံးချမှု | အားသာချက် | အားနည်းချက် |
|---|---|---|---|
| Grid Search | Hyperparameter ၁–၂ ခုသာ ရှိသော သေးငယ်သည့် space (ဥပမာ SVM ၏ C, gamma) | Exhaustive ဖြစ်၍ reproducible၊ နားလည်ရ လွယ်သည် | Dimension တိုးလျှင် exponential cost၊ မအရေးကြီးသော dimension တွင် budget ဖြုန်းသည် |
| Random Search | Hyperparameter များသော ပြဿနာ အများစု၊ coarse phase | Budget တူလျှင် အရေးကြီး dimension ပိုသိပ်သည်း၊ parallelize လွယ်၊ implement လွယ် | ယခင်ရလဒ်မှ မသင်ယူပါ၊ကျပန်းမှုဆန်သော ကွဲလွဲမှု ရှိသည် |
| Bayesian Optimization | Train ရ ဈေးကြီးသော model (neural network, boosting)၊ fine phase | Evaluation ၂–၅ ဆ နည်းနည်းဖြင့် ပိုကောင်းသော result၊ exploration/exploitation ချိန်ညှိပြီးသား | Surrogate fit overhead၊ implement ရှုပ်ထွေး၊ parallelize ခက်သည် |
| Hyperband / Pruning | Trial များစွာနှင့် iterative training | ဆိုးသော trial များကို စောစော သတ်၍ compute 40–60% သက်သာ | Intermediate metric လိုသည်၊ luck ဆိုးသော config စောစော သတ်ခံရနိုင်သည် |

## AI နှင့် ဆက်စပ်မှု (AI Connection)

ယနေ့ ML system များတွင် hyperparameter tuning သည် production pipeline ၏ မရှိမဖြစ် အစိတ်အပိုင်း ဖြစ်သည်။ Feature store မှ feature set ပြောင်းလဲတိုင်း model ၏ complexity knob များကို ပြန်ညှိရပြီး model monitoring က performance ကျဆင်းမှု တွေ့လျှင် retraining pipeline ထဲတွင် automated tuning (Optuna study ကဲ့သို့) ပြန် run လေ့ရှိသည်။ LLM နယ်ပယ်တွင် learning rate, weight decay, batch size တို့၏ tuning သည် training run တစ်ခု၏ ဒေါ်လာ သိန်းချီ ကုန်ကျစရိတ်ကို ဆုံးဖြတ်သဖြင့် Bayesian optimization နှင့် Hyperband ကဲ့သို့ sample-efficient နည်းလမ်းများသည် တိုက်ရိုက် ငွေကြေးသက်သာစေသည်။ Agent tool calling တွင်လည်း tool ရွေးချယ်မှု threshold, retrieval top-k, reranker weight ကဲ့သို့ knob များသည် hyperparameter များပင် ဖြစ်ပြီး LLM evaluation benchmark ပေါ်တွင် အလွန်အကျွံ tune လုပ်ခြင်းသည် validation set overfitting ဖြစ်သဖြင့် nested evaluation protocol လိုအပ်သည်။ Embeddings/RAG system များ၏ chunk size နှင့် embedding dimension ရွေးချယ်မှုသည်ပင် bias-variance နှင့် tuning budget ပြဿနာ ဖြစ်သည်။

## လက်တွေ့ဥပမာ

အောက်ပါ snippet သည် ဤ module ၏ `lab.py` ထဲရှိ helper များကို import လုပ်ပြီး k-Nearest Neighbors ၏ k ကို 3-fold cross-validation ဖြင့် sweep ပြသည်။ Module directory ထဲမှ run ရမည် —

```python
import random
from lab import make_blobs, cv_accuracy

rng = random.Random(42)
xs, ys = make_blobs(rng)
for k in (1, 3, 5, 7):
    score = cv_accuracy(xs, ys, k, "euclid")
    print(f"k={k}: 3-fold CV accuracy={score:.4f}")
```

တကယ် run ရလဒ် —

```text
k=1: 3-fold CV accuracy=0.8500
k=3: 3-fold CV accuracy=0.9167
k=5: 3-fold CV accuracy=0.9333
k=7: 3-fold CV accuracy=0.9000
```

k=1 သည် noise အပေါ် အာရုံလွန်ကဲပြီး k=7 သည် class boundary ကို ဝေဝါးစေသည်။ k=5 သည် sweet spot ဖြစ်သည်။ ဤ sweep သည် hyperparameter တစ်ခုတည်း၏ 1D search ဖြစ်ပြီး grid search ၏ အရိုးရှင်းဆုံး ပုံစံ ဖြစ်သည်။ Lab ၏ exercise_1 တွင် metric dimension ထပ်ထည့်ပြီး exercise_4 တွင် ဤရွေးချယ်မှုကို test set ပေါ်တွင် လုပ်ခြင်း၏ အန္တရာယ်ကို ပြထားသည်။

## သတိထားရမည့်အချက်များ

- **Validation set overfitting။** Trial ထောင်ချီ run လျှင် အကောင်းဆုံး score သည် ကျပန်းကောင်းသော noise ဖြစ်နိုင်သည်။ Nested CV သို့မဟုတ် မထိထားသော test set ဖြင့် final estimate ထုတ်ရမည်။
- **Preprocessing leakage။** Scaler/encoder ကို CV မတိုင်မီ data အပြည့်ပေါ်တွင် fit လုပ်ခြင်းသည် leakage ဖြစ်သည်။ Pipeline ထဲ ထည့်ရမည်။
- **Search range အစွန်းတွင် best ရောက်နေခြင်း။** Best value သည် boundary ပေါ် ရောက်လျှင် range ကို ချဲ့ရမည် — optimum အပြင်ရောက်နေနိုင်သည်။
- **Linear scale ဖြင့် learning rate ရှာခြင်း။** Log scale မသုံးလျှင် budget အများစုသည် အကြီးဘက်ခြမ်းတွင် ဖြုန်းပြီး သေးငယ်သော အရေးကြီး region ကို လွတ်သွားသည်။
- **Interaction မထည့်ခြင်း။** Learning rate နှင့် n_estimators ကို သီးခြား tune လျှင် ပေါင်းစပ် အကောင်းဆုံးကို လွတ်နိုင်သည်။
- **Wrong metric ဖြင့် ရွေးချယ်ခြင်း။** Imbalanced Data (class အချိုးအစား မညီမျှသော data) တွင် accuracy ဖြင့် tune လျှင် precision/recall ပျက်နိုင်သည်။ Metric ကို objective နှင့် ကိုက်ညီအောင် ရွေးရမည်။
- **Tuning ပြီးနောက် full data ဖြင့် retrain မလုပ်ခြင်း။** Best hyperparameters ရပြီးလျှင် training data အပြည့်ဖြင့် retrain လုပ်မှ final model ၏ capacity အပြည့် ရမည်။

## မိမိကိုယ်ကို စစ်ဆေးခြင်း

1. Hyperparameter ၆ ခု၊ တစ်ခုချင်းစီ value ၅ ခုရှိလျှင် grid search ၏ combination အရေအတွက် မည်မျှ ဖြစ်ပြီး တစ်ခုလျှင် ၁၀ စက္ကန့်ကြာလျှင် စုစုပေါင်း အချိန် မည်မျှ ကြာသနည်း။
   **အဖြေ —** $5^6 = 15{,}625$ combination ဖြစ်ပြီး $15{,}625 \times 10$ စက္ကန့် ≈ ၄၃ နာရီ ကြာသည်။ ဤ exponential cost ကြောင့် grid search သည် scale ကြီးလျှင် မဖြစ်နိုင်တော့ပါ။
2. Random search သည် grid search ထက် အဘယ်ကြောင့် ပိုကောင်းတတ်သနည်း။
   **အဖြေ —** Hyperparameter အများစုသည် low effective dimensionality ရှိ၍ ၁–၂ ခုသာ အရေးပါသည်။ Grid သည် မအရေးကြီးသော dimension တွင် evaluation ဖြုန်းပြီး အရေးကြီး dimension ၏ unique value နည်းနည်းသာ ရသည်။ Random search သည် budget တူလျှင် အရေးကြီး dimension ကို ပိုသိပ်သည်းစွာ ဖုံးအုပ်သည်။
3. Bayesian optimization ၏ surrogate model နှင့် acquisition function တို့၏ အခန်းကဏ္ဍကို ရှင်းပြပါ။
   **အဖြေ —** Surrogate model (များသောအားဖြင့် Gaussian process) သည် ဈေးကြီးသော objective ကို ဈေးသက်သာစွာ ခန့်မှန်းပြီး prediction နှင့် uncertainty ပေးသည်။ Acquisition function (EI, UCB, PI) သည် ထိုနှစ်ခုကို သုံးပြီး exploitation နှင့် exploration ချိန်ခွင်လျှာညှိကာ နောက် evaluate လုပ်ရမည့် point ရွေးပေးသည်။
4. Nested cross-validation တွင် outer loop နှင့် inner loop တို့၏ တာဝန် ကွာခြားချက်မှာ အဘယ်နည်း။
   **အဖြေ —** Inner loop သည် train+val data ပေါ်တွင် hyperparameter ရွေးချယ်ရေး (tuning) တာဝန်ယူသည်။ Outer loop သည် inner loop မမြင်ဖူးသော test fold ပေါ်တွင် evaluate လုပ်ပြီး unbiased performance estimate ထုတ်သည်။ Test fold သည် selection ထဲ မပါဝင်သဖြင့် optimistic bias မရှိပါ။

## Technical review notes

- **စစ်ဆေးခဲ့သည့်အချက်များ —** $5^6 = 15{,}625$၊ ၄၃ နာရီ၊ grid 3×3=9၊ random trial ၆၀ ၏ 95%/5% claim၊ Hyperband ၈၁ configuration နှင့် top-third scheme၊ cosine annealing formula $\text{lr} \cdot 0.5 \cdot (1 + \cos(\pi t / T))$၊ nested CV ၏ ၅×၅×၂၇=၆၇၅ fit၊ synthetic objective ၏ optimum (lr=0.01, depth=4, score=10)၊ budget ၂၈ ကြိမ်၊ Optuna ၏ `n_startup_trials=10, n_warmup_steps=5` တို့ကို SOURCE.md အတိုင်း တိုက်ဆိုင်စစ်ဆေးထားသည်။ Synthetic objective ၏ optimum ကို ကိုယ်တိုင် တွက်အတည်ပြုထားသည် — $\log_{10}(0.01) = -2$ ဖြစ်၍ term နှစ်ခုလုံး သုည ဖြစ်ကာ score 10 ရသည်။
- **သမိုင်းအချက်များ —** Bergstra & Bengio (2012, JMLR)၊ Snoek et al. (2012, arXiv:1206.2944)၊ Li et al. Hyperband (2018, JMLR)၊ Optuna (arXiv:1907.10902)၊ Probst et al. (2019, JMLR) တို့သည် SOURCE ၏ Further Reading တွင် ပါသည့်အတိုင်း ဖြစ်ပြီး အသိအမှတ်ပြုထားသော စာတမ်းများ ဖြစ်သည်။
- **Lab ၏ design —** Lab သည် k-Nearest Neighbors (k နှင့် distance metric) ကို model အဖြစ် သုံးထားသည်။ Exercise_4 တွင် class နှစ်ခု ထပ်နေသော (spread=2.0) data ကို တမင် သုံးထားသည် — မှားယွင်း protocol (test fold ပေါ်တွင် k ရွေးခြင်း) ၏ optimistic bias ကို မြင်သာစေရန် ဖြစ်သည်။ တကယ် run ရလဒ်တွင် wrong estimate 0.8167 နှင့် nested estimate 0.7667 ကွာခြားပြီး bias 0.0500 ဖြစ်သည်။
- **မသေချာသေးသည့်နေရာ —** "Bayesian optimization သည် evaluation ၂–၅ ဆ နည်းနည်းဖြင့် ပိုကောင်းသည်" နှင့် "pruning သည် compute 40–60% သက်သာသည်" ဆိုသော ကိန်းများသည် SOURCE ၏ များသောအားဖြင့် ဆိုသော ခန့်မှန်းချက်များ ဖြစ်ပြီး ပြဿနာအလိုက် ကွဲပြားနိုင်သည်။ Lab တွင် ဤကိန်းများကို အတည်မပြုထားပါ။
- **Further Reading —** [Bergstra & Bengio 2012](https://jmlr.org/papers/v13/bergstra12a.html) · [Snoek et al. 2012](https://arxiv.org/abs/1206.2944) · [Hyperband 2018](https://jmlr.org/papers/v18/16-558.html) · [Optuna](https://arxiv.org/abs/1907.10902) · [Probst et al. 2019](https://jmlr.org/papers/v20/18-444.html)။ SOURCE ၏ Exercises ၅ ခု (grid vs random seed ၁၀ မျိုး၊ Hyperband scratch၊ cosine scheduler၊ Optuna + breast cancer dataset၊ EI exploration/exploitation plot) ကို extension အဖြစ် ဆက်လုပ်နိုင်သည်။
