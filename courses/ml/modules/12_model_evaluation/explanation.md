# Module 12 — Model Evaluation

## ဇာတ်လမ်းအစ

ငွေကြေးခဝါချမှု တားဆီးရေး အဖွဲ့တစ်ခုသည် fraud detection model တစ်ခု တည်ဆောက်ခဲ့သည်။ Transaction တစ်သိန်းတွင် fraud ဖြစ်သည်ဟု သံသယရှိရသည့် transaction မှာ တစ်ထောင်ခန့်သာ ရှိသည်။ Data scientist သည် model ကို train လုပ်ပြီး accuracy ကို တွက်ကြည့်သောအခါ 99% ရရှိသည်။ အစည်းအဝေးတွင် ဤကိန်းဂဏန်းသည် အောင်မြင်မှုအဖြစ် တင်ပြခံရသည်။ သို့သော် production တွင် deploy လုပ်ပြီး တစ်လအကြာတွင် fraud တစ်ခုမျှ မမိကြောင်း တွေ့ရသည်။ အကြောင်းရင်းမှာ ရိုးရှင်းသည် — model သည် transaction အားလုံးကို "ပုံမှန်" ဟု ခန့်မှန်းနေခြင်း ဖြစ်သည်။ Data ၏ 99% သည် ပုံမှန် ဖြစ်သောကြောင့် အားလုံးကို ပုံမှန်ဟု ခန့်မှန်းသော model သည် accuracy 99% ကို အလွယ်တကူ ရနိုင်သည်။ သို့သော် ၎င်းသည် အသုံးမဝင်သော model ဖြစ်သည်။

ဤဇာတ်လမ်း၏ သင်ခန်းစာမှာ — model တစ်ခု၏ တန်ဖိုးသည် ၎င်းကို တိုင်းတာသည့် metric ပေါ်တွင် မူတည်သည်။ Accuracy တစ်ခုတည်းသည် class အချိုးအစား မညီမျှသော data (Imbalanced Data — class အချိုးအစား မညီမျှခြင်း) တွင် လှည့်စားနိုင်သည်။ ထို့ပြင် training data ပေါ်တွင် တိုင်းတာခြင်း၊ test set ကို ထပ်ခါထပ်ခါ ကြည့်ပြီး model ပြင်ခြင်း၊ အချိန်စီးရီး data ကို random shuffle လုပ်ပြီး split ခြင်း — ဤအမှားများသည် metric မှန်သော်လည်း ရလဒ်ကို လိမ်ညာစေနိုင်သည်။ ဤ module တွင် evaluation ကို မှန်ကန်စွာ လုပ်နည်းနှင့် metric တစ်ခုချင်းစီ၏ အဓိပ္ပာယ်ကို သုညမှ တည်ဆောက်၍ လေ့လာမည်။

## သမိုင်းနောက်ခံ

Model evaluation ၏ အယူအဆများသည် နယ်ပယ် အသီးသီးမှ ပေါင်းစည်းလာခြင်း ဖြစ်သည်။ Cross-validation ၏ စနစ်တကျ ပုံစံကို M. Stone က 1974 ခုနှစ် စာတမ်း "Cross-Validatory Choice and Assessment of Statistical Predictions" တွင် တင်ပြခဲ့ပြီး Seymour Geisser က 1975 ခုနှစ်တွင် predictive sample reuse နည်းလမ်းအဖြစ် သီးခြား ဖွံ့ဖြိုးစေခဲ့သည်။ မူလပြဿနာမှာ — data နည်းပါးသောအခါ holdout set တစ်ခုတည်းအပေါ် မှီခိုခြင်းသည် estimate ကို မတည်မငြိမ် ဖြစ်စေသည်။ Data အားလုံးကို လှည့်လည် validate လုပ်ခြင်းဖြင့် ဤပြဿနာကို ဖြေရှင်းသည်။

ROC (Receiver Operating Characteristic) curve ၏ ဇစ်မြစ်သည် ဒုတိယကမ္ဘာစစ်အတွင်း radar signal detection ဖြစ်သည်။ Radar operator များသည် signal တစ်ခုကို "ရန်သူ" နှင့် "noise" အဖြစ် ခွဲခြားရာတွင် threshold ပြောင်းလဲမှုက hit rate နှင့် false alarm rate ကို မည်သို့ ပြောင်းစေသည်ကို စစ်ဆေးရန် ဤ curve ကို သုံးခဲ့သည်။ 1950–1970 ခုနှစ်များတွင် ဆေးဘက်ဆိုင်ရာ ရောဂါရှာဖွေမှု (radiology) နယ်ပယ်သို့ ရောက်ရှိလာပြီး ယနေ့ ML classification ၏ စံတိုင်းတာမှု ဖြစ်လာသည်။ ROC-AUC ၏ rank-based တွက်နည်းသည် Mann–Whitney U statistic (1947) နှင့် သင်္ချာအရ တူညီသည်။ F1 score သည် information retrieval နယ်ပယ်မှ လာသည် — C. J. van Rijsbergen ၏ 1979 ခုနှစ် စာအုပ် "Information Retrieval" တွင် precision နှင့် recall ၏ harmonic mean အဖြစ် စနစ်တကျ သုံးစွဲခဲ့သည်။ ယနေ့တွင် ဤ metric များသည် model monitoring dashboard၊ AutoML evaluation၊ LLM benchmark အားလုံး၏ အခြေခံ ဖြစ်နေသည်။

## အခြေခံသဘောတရား

### Train, Validation, Test — split သုံးခု၏ တာဝန်

Data ကို အပိုင်းသုံးပိုင်း ခွဲရမည်။ အပိုင်းတိုင်း၏ တာဝန်သည် မတူညီပါ။

- **Train set** — model ၏ parameter များကို သင်ယူရန်။ ဥပမာ 60%။
- **Validation set** — hyperparameter ရွေးရန်နှင့် model အမျိုးအစား နှိုင်းယှဉ်ရန်။ ဥပမာ 20%။
- **Test set** — နောက်ဆုံး အရည်အသွေး စစ်ရန်။ တစ်ကြိမ်သာ သုံးရမည်။ ဥပမာ 20%။

Test set ကို ထပ်ခါထပ်ခါ ကြည့်ပြီး model ပြင်လျှင် test set သည် validation set အဖြစ် ပြောင်းသွားပြီး estimate သည် optimistic ဖြစ်လာသည်။ Test set သည် single-use ဖြစ်သည်ဟု မှတ်ရမည်။ အချိန်စီးရီး data တွင် random shuffle မလုပ်ရ — အတိတ်က အနာဂတ်ကို ခန့်မှန်းရမည် ဖြစ်သဖြင့် အချိန်အစဉ်အတိုင်း split ရမည်။

### K-Fold Cross-Validation

Validation set တစ်ခုတည်းသည် data နည်းသောအခါ မတည်မငြိမ် ဖြစ်သည်။ K-fold cross-validation တွင် data ကို fold `k` ခု ခွဲပြီး fold တစ်ခုချင်းစီကို validation အဖြစ် လှည့်လည် သုံးသည်။ ကျန် fold `k − 1` ခုဖြင့် train လုပ်သည်။ Score `k` ခု၏ ပျမ်းမျှသည် ပိုမို ခိုင်မာသော estimate ဖြစ်သည်။

$$\text{CV score} = \frac{1}{k} \sum_{i=1}^{k} \text{score}(M_{-i}, D_i)$$

ဤတွင် `k` သည် fold အရေအတွက်၊ `M_{-i}` သည် fold `i` မှလွဲ၍ ကျန် data ဖြင့် train လုပ်ထားသော model၊ `D_i` သည် validation fold `i`၊ `score` သည် ရွေးချယ်ထားသော metric ဖြစ်သည်။ `k = 5` သို့မဟုတ် `k = 10` သည် အသုံးများသော တန်ဖိုးများ ဖြစ်သည်။

**Stratified K-fold** — class အချိုးအစား မညီမျှသော data တွင် fold တိုင်း၌ class ratio ကို မူရင်း data နှင့် တူညီအောင် ထိန်းသည်။ Fraud 1% ရှိသော data တွင် random split လုပ်လျှင် validation fold တစ်ခု၌ fraud sample လုံးဝ မပါနိုင်သည်။ Stratification က ဤပြဿနာကို ဖြေရှင်းသည်။ Lab exercise 3 တွင် class-0 sample ၉၀ နှင့် class-1 sample ၁၀ ကို stratified fold ၅ ခု ခွဲသောအခါ fold တိုင်း၌ positive ၂ ခုစီ တိတိကျကျ ပါဝင်သည်။ Naive random split ၏ fold အလိုက် positive အရေအတွက်မှာ `[2, 1, 4, 2, 1]` ဖြစ်ပြီး မညီမျှကြောင်း တွေ့ရသည်။

### Confusion Matrix နှင့် Classification Metrics

Binary classification တွင် prediction လေးမျိုး ရှိသည် —

| | Predicted Positive | Predicted Negative |
|---|---|---|
| **Actually Positive** | True Positive (TP) | False Negative (FN) |
| **Actually Negative** | False Positive (FP) | True Negative (TN) |

ဤ table မှ metric အားလုံး ဆင်းသက်လာသည် —

$$\text{Accuracy} = \frac{TP + TN}{TP + TN + FP + FN}$$

$$\text{Precision} = \frac{TP}{TP + FP}$$

$$\text{Recall} = \frac{TP}{TP + FN}$$

$$F_1 = \frac{2 \cdot \text{Precision} \cdot \text{Recall}}{\text{Precision} + \text{Recall}}$$

ဤတွင် `TP` သည် positive ဟု ခန့်မှန်းပြီး မှန်သော အရေအတွက်၊ `FP` သည် positive ဟု ခန့်မှန်းပြီး မှားသော အရေအတွက်၊ `FN` သည် negative ဟု ခန့်မှန်းပြီး မှားသော အရေအတွက်၊ `TN` သည် negative ဟု ခန့်မှန်းပြီး မှန်သော အရေအတွက် ဖြစ်သည်။

- **Accuracy** — ခန့်မှန်းချက် အားလုံးထဲမှ မှန်သော အချိုး။ Class မညီမျှလျှင် လှည့်စားနိုင်သည်။
- **Precision** — positive ဟု ခန့်မှန်းသမျှထဲမှ အမှန်တကယ် positive ဖြစ်သော အချိုး။ False positive ကုန်ကျစရိတ် မြင့်သောအခါ သုံးသည် (ဥပမာ — spam filter က အရေးကြီး email ကို spam ဟု မှားသတ်မှတ်ခြင်း)။
- **Recall** — အမှန်တကယ် positive အားလုံးထဲမှ မိသော အချိုး။ False negative ကုန်ကျစရိတ် မြင့်သောအခါ သုံးသည် (ဥပမာ — ကင်ဆာ screening တွင် tumor ကို လွတ်သွားခြင်း)။
- **F1** — precision နှင့် recall ၏ harmonic mean။ နှစ်ခုလုံး မျှတစွာ လိုအပ်သောအခါ သုံးသည်။ Harmonic mean ဖြစ်သဖြင့် တစ်ခုခု သုညနီးပါး နိမ့်လျှင် F1 လည်း နိမ့်သည် — ဤသည်မှာ arithmetic mean ထက် ပိုတင်းကျပ်သော စစ်ဆေးမှု ဖြစ်သည်။

Precision နှင့် recall သည် threshold ပေါ်မူတည်၍ ဆန့်ကျင်ဘက် လားရာသို့ ရွေ့သည်။ Threshold လျှော့လျှင် positive ပိုမိသဖြင့် recall တက်သော်လည်း false positive များလာ၍ precision ကျသည်။ Threshold တိုးလျှင် ပြောင်းပြန် ဖြစ်သည်။

### AUC-ROC — threshold မှီခိုမှု မရှိသော တိုင်းတာမှု

ROC curve သည် threshold အမျိုးမျိုးတွင် True Positive Rate (TPR = recall) ကို False Positive Rate (FPR = FP / (FP + TN)) နှင့် ဆွဲထားသော curve ဖြစ်သည်။ AUC (Area Under the Curve) သည် ၎င်း၏ အောက်ခံ ဧရိယာ ဖြစ်သည်။ AUC = 1.0 သည် perfect separation၊ AUC = 0.5 သည် random guessing ဖြစ်သည်။

AUC ၏ အဓိပ္ပာယ်ဖွင့်ဆိုချက်သည် လက်တွေ့ကျသည် — positive sample တစ်ခုနှင့် negative sample တစ်ခုကို random ရွေးလိုက်လျှင် model က positive ကို score ပိုပေးနိုင်မည့် probability ဖြစ်သည်။ ဤအဓိပ္ပာယ်ကြောင့် rank-based formula ဖြင့် တွက်နိုင်သည် (Mann–Whitney U) —

$$\text{AUC} = \frac{\sum_{i \in \text{pos}} \text{rank}(s_i) - \frac{n_{pos}(n_{pos}+1)}{2}}{n_{pos} \cdot n_{neg}}$$

ဤတွင် `s_i` သည် sample `i` ၏ score၊ `rank(s_i)` သည် score အားလုံးကို ငယ်စဉ်ကြီးလိုက် စီထားသောအခါ sample `i` ၏ အဆင့် (score တူလျှင် ပျမ်းမျှ အဆင့်)၊ `n_pos` နှင့် `n_neg` သည် positive/negative sample အရေအတွက် ဖြစ်သည်။ Lab exercise 2 တွင် ဤ formula ကို threshold sweep ဖြင့် ရသော trapezoidal ဧရိယာနှင့် cross-check လုပ်ထားသည်။

### Regression Metrics

Regression တွင် prediction သည် ကိန်းတန်ဖိုး ဖြစ်သဖြင့် error ကို တိုက်ရိုက် တိုင်းသည် —

$$\text{MSE} = \frac{1}{n} \sum_{i=1}^{n} (y_i - \hat{y}_i)^2, \qquad \text{RMSE} = \sqrt{\text{MSE}}$$

$$\text{MAE} = \frac{1}{n} \sum_{i=1}^{n} |y_i - \hat{y}_i|$$

$$R^2 = 1 - \frac{SS_{res}}{SS_{tot}}, \qquad SS_{res} = \sum_i (y_i - \hat{y}_i)^2, \qquad SS_{tot} = \sum_i (y_i - \bar{y})^2$$

ဤတွင် `n` သည် sample အရေအတွက်၊ `y_i` သည် အမှန်တကယ် တန်ဖိုး၊ `\hat{y}_i` သည် model ၏ ခန့်မှန်းတန်ဖိုး၊ `\bar{y}` သည် `y` များ၏ ပျမ်းမျှ ဖြစ်သည်။ MSE သည် error ကြီးများကို quadratic အလိုက် ပြစ်ဒဏ်ပေးသဖြင့် outlier ကို အလွန် အာရုံခံသည်။ RMSE သည် target နှင့် unit တူညီသဖြင့် ဖတ်ရ လွယ်သည်။ MAE သည် error အားလုံးကို linear အလိုက် သဘောထားသဖြင့် outlier ပိုခံနိုင်သည်။ R² = 1.0 သည် perfect၊ R² = 0.0 သည် ပျမ်းမျှ ခန့်မှန်းခြင်းထက် မသာ၊ R² အနုတ် ဖြစ်လျှင် ပျမ်းမျှထက်ပင် ဆိုးသည်။

### Learning Curves နှင့် Validation Curves

Learning curve သည် training set size အလိုက် training score နှင့် validation score ကို ဆွဲသည်။ Curve နှစ်ခုလုံး နိမ့်သော တန်ဖိုးတစ်ခု၌ စုဆုံလျှင် **high bias (underfitting)** ဖြစ်ပြီး data ထပ်ထည့်ခြင်းက မကူညီ — model ပို complex လုပ်ရမည်။ Training score မြင့်ပြီး validation score နိမ့်ကာ gap ကြီးလျှင် **high variance (overfitting — training data ၏ noise ကိုပါ မှတ်သား၍ data အသစ်တွင် မမှန်ခြင်း)** ဖြစ်ပြီး data ထပ်ထည့်ခြင်းက ကူညီနိုင်သည်။ Validation curve သည် hyperparameter အလိုက် score ကို ဆွဲသည် — validation score အမြင့်ဆုံး ရောက်သော နေရာသည် optimal hyperparameter ဖြစ်သည်။

## နည်းလမ်း နှိုင်းယှဉ်ချက်

| Metric | တိုင်းတာသည့်အရာ | အသုံးချမှု | အားသာချက် | အားနည်းချက် |
|---|---|---|---|---|
| Accuracy | မှန်သော ခန့်မှန်းချက် အချိုး | Balanced class | ရိုးရှင်း၊ ဖတ်လွယ် | Imbalanced data တွင် လှည့်စား |
| Precision | Positive ခန့်မှန်းချက်၏ မှန်ကန်မှု | False positive ကုန်ကျစရိတ် မြင့် (spam) | Alert quality ကို ထိန်း | Recall နိမ့်နိုင် |
| Recall | Positive အားလုံးထဲမှ မိသော အချိုး | False negative ကုန်ကျစရိတ် မြင့် (ရောဂါရှာဖွေ) | လွတ်သွားမှုကို ထိန်း | False positive များနိုင် |
| F1 | Precision/recall ၏ harmonic mean | နှစ်ဖက် မျှတလိုသောအခါ | တစ်ဖက်သတ် နိမ့်မှုကို ပြစ်ဒဏ်ပေး | TN ကို လုံးဝ မထည့်စဉ်းစား |
| AUC-ROC | Ranking အရည်အသွေး (threshold မမှီခို) | Class separation စစ်ရန် | Threshold ရွေးစရာ မလို | Imbalance တွင် optimistic ဖြစ်လွယ် |
| PR-AUC | Precision–recall curve ဧရိယာ | Imbalanced data (fraud 1%) | Minority class အပေါ် အာရုံစိုက် | Random baseline သည် prevalence ပေါ်မူတည် |
| MSE / RMSE | Squared error ပျမ်းမျှ | Outlier နည်းသော regression | Error ကြီးကို ပြစ်ဒဏ်ပေး | Outlier ကြောင့် လွှမ်းမိုးခံရ |
| MAE | Absolute error ပျမ်းမျှ | Outlier များသော regression | Robust | Gradient သုညနားတွင် မချောမွေ့ |

ROC-AUC နှင့် PR-AUC ၏ ကွာခြားချက်သည် အရေးကြီးသည်။ ROC curve ၏ FPR သည် negative အားလုံးကို denominator လုပ်သဖြင့် negative သိန်းချီ ရှိသောအခါ false positive ရာချီ ထပ်တိုးသော်လည်း FPR သည် အနည်းငယ်သာ တက်သည်။ ထို့ကြောင့် imbalanced data တွင် ROC-AUC သည် မြင့်နေနိုင်သည်။ PR curve သည် positive ခန့်မှန်းချက်များကိုသာ ကြည့်သဖြင့် ဤပြဿနာကို ဖော်ထုတ်သည်။ Lab exercise 4 တွင် positive 1% သာ ရှိသော data ၌ ROC-AUC = 0.7922 ဖြစ်သော်လည်း PR-AUC = 0.0465 သာ ရှိသည် (random baseline = 0.0100)။ Model သည် baseline ထက် ကောင်းသော်လည်း "ကောင်းသည်" ဟု ပြောရန် ဝေးသေးကြောင်း PR-AUC က ပြသည်။

**Figure 1 — Evaluation pipeline — split မှ metric ဆုံးဖြတ်ချက်အထိ**

```mermaid
flowchart TD
    A[Data အားလုံး] --> B{အချိန်စီးရီး ဖြစ်သလား}
    B -- ဖြစ်သည် --> C[အချိန်အစဉ်အတိုင်း split]
    B -- မဖြစ် --> D[Stratified shuffle split]
    C --> E[Train / Validation / Test]
    D --> E
    E --> F[Train set ဖြင့် model train]
    F --> G[K-fold CV ဖြင့် hyperparameter ရွေး]
    G --> H{Metric ရွေးချယ်}
    H -- Balanced --> I[Accuracy / F1]
    H -- Imbalanced --> J[PR-AUC / Recall]
    H -- Regression --> K[RMSE / MAE / R2]
    I --> L[Test set ဖြင့် တစ်ကြိမ်သာ စစ်]
    J --> L
    K --> L
    L --> M[Deploy + monitoring]
```

**ပုံရှင်းလင်းချက် (Figure 1):** Pipeline ၏ ပထမ အဆင့်သည် split နည်းလမ်း ရွေးခြင်း ဖြစ်သည် — အချိန်စီးရီး data တွင် random shuffle လုပ်လျှင် အနာဂတ် data က အတိတ်ကို ခန့်မှန်းရာတွင် ပါဝင်သွားပြီး leakage ဖြစ်သည်။ Preprocessing (scaling, imputation) အားလုံးသည် split ပြီးမှ train set ပေါ်တွင်သာ fit လုပ်ရမည်။ Metric ရွေးချယ်မှုသည် data ၏ class ratio နှင့် business ကုန်ကျစရိတ်ပေါ် မူတည်သည်။ Test set ကို နောက်ဆုံး တစ်ကြိမ်သာ သုံးခြင်းသည် estimate ၏ ယုံကြည်ရမှုကို ထိန်းသိမ်းသည်။

![ROC curve plate](../../images/ch12_roc_curve.svg)

*Figure — ROC curve — threshold အလိုက် TPR နှင့် FPR ရွေ့လျားပုံ၊ diagonal သည် random guessing (AUC = 0.5)။*

**Figure 2 — Confusion matrix မှ metric များ ဆင်းသက်ပုံ**

```mermaid
flowchart LR
    P[Predictions + Labels] --> CM[Confusion Matrix]
    CM --> TP[TP]
    CM --> FP[FP]
    CM --> FN[FN]
    CM --> TN[TN]
    TP --> PR[Precision = TP / TP+FP]
    FP --> PR
    TP --> RC[Recall = TP / TP+FN]
    FN --> RC
    PR --> F1[F1 = harmonic mean]
    RC --> F1
    TP --> ACC[Accuracy]
    TN --> ACC
    FP --> ACC
    FN --> ACC
```

**ပုံရှင်းလင်းချက် (Figure 2):** Metric အားလုံးသည် confusion matrix ၏ ဆဲလ် လေးခုမှ ဆင်းသက်သည်။ Precision သည် predicted positive column ကို ကြည့်ပြီး recall သည် actual positive row ကို ကြည့်သည်။ Accuracy သည် ဆဲလ် လေးခုလုံးကို သုံးသဖြင့် TN များလွန်းသော imbalanced data တွင် TN က လွှမ်းမိုးသွားသည်။ F1 သည် TN ကို လုံးဝ မသုံး — minority class ၏ အရည်အသွေးကိုသာ တိုင်းလိုသောအခါ ဤအချက်က အားသာချက် ဖြစ်သည်။ Threshold ပြောင်းလျှင် ဆဲလ် လေးခု၏ တန်ဖိုးများ ရွေ့ပြီး metric အားလုံး လိုက်ပြောင်းသည်။

## လက်တွေ့ဥပမာ

အောက်ပါ snippet သည် confusion matrix မှ metric လေးခုကို သုညမှ တွက်သည်။ Sample ၁၀ ခု — positive ၆ ခု၊ negative ၄ ခု။ Model သည် positive ၄ ခု မိပြီး ၂ ခု လွတ်သည်။ Negative ၁ ခုကို positive ဟု မှားခန့်မှန်းသည်။

```python
def confusion_counts(y_true, y_pred):
    tp = sum(1 for t, p in zip(y_true, y_pred) if t == 1 and p == 1)
    tn = sum(1 for t, p in zip(y_true, y_pred) if t == 0 and p == 0)
    fp = sum(1 for t, p in zip(y_true, y_pred) if t == 0 and p == 1)
    fn = sum(1 for t, p in zip(y_true, y_pred) if t == 1 and p == 0)
    return tp, tn, fp, fn

def accuracy(y_true, y_pred):
    tp, tn, fp, fn = confusion_counts(y_true, y_pred)
    total = tp + tn + fp + fn
    return (tp + tn) / total if total else 0.0

def precision(y_true, y_pred):
    tp, tn, fp, fn = confusion_counts(y_true, y_pred)
    return tp / (tp + fp) if (tp + fp) else 0.0

def recall(y_true, y_pred):
    tp, tn, fp, fn = confusion_counts(y_true, y_pred)
    return tp / (tp + fn) if (tp + fn) else 0.0

def f1_score(y_true, y_pred):
    p, r = precision(y_true, y_pred), recall(y_true, y_pred)
    return 2 * p * r / (p + r) if (p + r) else 0.0

y_true = [1, 1, 1, 1, 1, 1, 0, 0, 0, 0]
y_pred = [1, 1, 1, 1, 0, 0, 1, 0, 0, 0]
tp, tn, fp, fn = confusion_counts(y_true, y_pred)
print(f"TP={tp} TN={tn} FP={fp} FN={fn}")
print(f"accuracy={accuracy(y_true, y_pred):.4f} precision={precision(y_true, y_pred):.4f}")
print(f"recall={recall(y_true, y_pred):.4f} f1={f1_score(y_true, y_pred):.4f}")
```

တကယ် run ရလဒ် —

```text
TP=4 TN=3 FP=1 FN=2
accuracy=0.7000 precision=0.8000
recall=0.6667 f1=0.7273
```

လက်တွက်ဖြင့် စစ်ဆေးနိုင်သည် — accuracy = (4+3)/10 = 0.7၊ precision = 4/(4+1) = 0.8၊ recall = 4/(4+2) = 2/3 ≈ 0.6667၊ F1 = 2 · 0.8 · (2/3) / (0.8 + 2/3) = 8/11 ≈ 0.7273။ Precision (0.8) သည် recall (0.667) ထက် မြင့်သည် — model သည် positive ဟု ပြောလျှင် တော်တော် မှန်သော်လည်း positive အားလုံးကို မမိသေး။ F1 သည် နှစ်ခုကြားတွင် ရှိသည်။ Zero-division guard (`if (tp + fp) else 0.0`) သည် positive ခန့်မှန်းချက် လုံးဝ မရှိသော အခြေအနေတွင် crash မဖြစ်အောင် ကာကွယ်သည်။

Lab exercise 4 ၏ imbalance ဥပမာကိုလည်း ဤနေရာတွင် ပြန်ဖော်ပြသည် — positive 10/1000 (1%) ရှိသော data တွင် weak signal ရှိသည့် model ၏ တကယ် run ရလဒ်မှာ ROC-AUC = 0.7922၊ PR-AUC = 0.0465 (random baseline = 0.0100) ဖြစ်သည်။ ROC-AUC တစ်ခုတည်း ကြည့်လျှင် "ကောင်းသော model" ဟု ထင်ရသော်လည်း PR-AUC က အမှန်တရားကို ဖော်ထုတ်သည်။

**AI Connection** — ယနေ့ production ML system များတွင် evaluation သည် deploy ပြီးလျှင် ပြီးဆုံးသွားသော အလုပ် မဟုတ်။ Model monitoring dashboard များသည် precision/recall ကို အချိန်နှင့်အမျှ track လုပ်ပြီး data drift ကြောင့် metric ကျဆင်းမှုကို alert ပေးသည်။ LLM evaluation တွင်လည်း ဤအယူအဆများ တိုက်ရိုက် အသုံးဝင်သည် — agent tool calling ၏ မှန်ကန်မှုကို precision (ခေါ်သင့်မှ ခေါ်သလား) နှင့် recall (ခေါ်သင့်တာ ခေါ်သလား) ဖြင့် တိုင်းသည်။ RAG system ၏ retrieval အဆင့်ကို recall ဖြင့်၊ generation အဆင့်ကို groundedness metric ဖြင့် ခွဲတိုင်းသည်။ Feature store တွင် feature တစ်ခု ထည့်တိုင်း cross-validation ဖြင့် အကျိုးရှိမှုကို စစ်ခြင်းသည် Module 11 ၏ selection နှင့် ဤ module ၏ evaluation ပေါင်းစပ်မှု ဖြစ်သည်။

## သတိထားရမည့်အချက်များ

- **Data leakage** — split မလုပ်မီ data အားလုံးပေါ်တွင် scaler fit လုပ်ခြင်း၊ target မှ ဆင်းသက်သော feature ထည့်ခြင်း၊ အချိန်စီးရီးတွင် အနာဂတ် data ပါဝင်ခြင်း။ Split first, then preprocess ကို အမြဲ လိုက်နာရမည်။
- **Class imbalance တွင် accuracy မသုံးရ** — 99% negative data တွင် always-negative model သည် accuracy 99% ရသည်။ Precision, recall, F1, PR-AUC ကို သုံးရမည်။ Lab exercise 1 တွင် ဤအချက်ကို တကယ် run ဖြင့် ပြထားသည် — accuracy = 0.9900 ဖြစ်သော်လည်း recall = 0.0000 ဖြစ်သည်။
- **ROC-AUC သည် imbalance တွင် optimistic ဖြစ်နိုင်** — PR-AUC ဖြင့် cross-check လုပ်ရမည်။ PR-AUC ၏ random baseline သည် positive prevalence (ဤ lab တွင် 0.01) ဖြစ်ပြီး ROC ၏ 0.5 နှင့် မတူ။
- **Wrong metric** — ရောဂါရှာဖွေမှုတွင် accuracy optimize လုပ်ခြင်း၊ outlier များသော data တွင် RMSE သုံးခြင်း။ Business ကုန်ကျစရိတ် (FP တစ်ခု၏ တန်ဖိုး၊ FN တစ်ခု၏ တန်ဖိုး) မှ metric ကို ဆင်းသက်စေရမည်။
- **Non-stratified split** — minority sample နည်းသောအခါ validation fold တစ်ခု၌ minority လုံးဝ မပါနိုင်။ Stratified K-fold သုံးရမည်။
- **Testing too often** — test set ကို ကြည့်တိုင်း model ပြင်လျှင် test set ပေါ်တွင် overfit ဖြစ်သည်။ Test set သည် single-use ဖြစ်သည်။
- **Tied scores** — AUC တွက်ရာတွင် score တူသော pair များကို 0.5 အဖြစ် ရေတွက်ရမည်။ မထည့်လျှင် AUC သည် တစ်ဖက်သတ် လွဲသည်။
- **R² အနုတ် ဖြစ်နိုင်** — test set ပေါ်တွင် R² သည် အနုတ် ဖြစ်လျှင် model သည် ပျမ်းမျှ ခန့်မှန်းခြင်းထက် ဆိုးသည်။ ဤသည်မှာ bug မဟုတ်ဘဲ သင်္ချာအရ ဖြစ်နိုင်သော ရလဒ် ဖြစ်သည်။

## မိမိကိုယ်ကို စစ်ဆေးခြင်း

**မေးခွန်း 1။** Positive 1% သာ ရှိသော fraud data တွင် always-negative model ၏ accuracy နှင့် recall မှာ အဘယ်နည်း။
**အဖြေ 1။** Accuracy = 0.99၊ recall = 0.00။ Accuracy သည် မြင့်သော်လည်း model သည် fraud တစ်ခုမျှ မမိ။ ဤအခြေအနေတွင် recall နှင့် PR-AUC သည် အဓိပ္ပာယ်ရှိသော metric များ ဖြစ်သည်။

**မေးခွန်း 2။** TP=4, FP=1, FN=2, TN=3 ဖြစ်လျှင် precision, recall, F1 ကို တွက်ပါ။
**အဖြေ 2။** Precision = 4/5 = 0.8၊ recall = 4/6 ≈ 0.6667၊ F1 = 2·0.8·(2/3)/(0.8+2/3) = 8/11 ≈ 0.7273။

**မေးခွန်း 3။** Learning curve တွင် training score နှင့် validation score နှစ်ခုလုံး နိမ့်သော တန်ဖိုး၌ စုဆုံနေသည်။ ရောဂါမှာ အဘယ်နည်း၊ ကုစားနည်းမှာ အဘယ်နည်း။
**အဖြေ 3။** High bias (underfitting) ဖြစ်သည်။ Data ထပ်ထည့်ခြင်းက မကူညီ။ Model ကို ပို complex လုပ်ရမည် (feature ထည့်၊ model capacity တိုး၊ regularization လျှော့)။

**မေးခွန်း 4။** AUC-ROC = 0.5 ရသော model ၏ အဓိပ္ပာယ်မှာ အဘယ်နည်း။
**အဖြေ 4။** Model သည် positive ကို negative ထက် score ပိုပေးနိုင်မည့် probability သည် 50% ဖြစ်သည် — random guessing နှင့် တူညီသည်။ Ranking အရည်အသွေး လုံးဝ မရှိသေးဟု ဆိုလိုသည်။

## Technical review notes

- Confusion matrix မှ metric formula အားလုံးကို SOURCE.md အတိုင်း ထိန်းထားပြီး lab exercise 1 တွင် လက်တွက်တန်ဖိုး (F1 = 8/11) ဖြင့် assert စစ်ထားသည်။
- Rank-based AUC formula သည် Mann–Whitney U statistic နှင့် တူညီကြောင်း သင်္ချာအရ မှန်ကန်သည်။ Lab exercise 2 တွင် threshold sweep trapezoidal ဧရိယာနှင့် cross-check လုပ်ထားပြီး ကွာခြားမှု 1e-9 အောက် ဖြစ်သည်။ Tied score များကို average rank (0.5 pair credit) ဖြင့် ကိုင်တွယ်ထားသည်။
- PR-AUC ကို average precision formula `Σ (R_n − R_{n−1}) · P_n` ဖြင့် တွက်ထားသည်။ Trapezoidal interpolation မပါသဖြင့် scikit-learn ၏ `average_precision_score` နှင့် တူညီသော convention ဖြစ်သည်။
- Stratified K-fold တွင် class တစ်ခုချင်းစီကို သီးခြား shuffle ပြီး round-robin deal လုပ်သဖြင့် fold size ညီမျှမှုနှင့် class ratio ထိန်းသိမ်းမှု နှစ်ခုလုံး ရသည်။ Sample အရေအတွက် k ဖြင့် မစားပြတ်လျှင် fold size ၁ ခု ကွာနိုင်သည် — ဤ lab တွင် 100/5 = 20 တိတိကျကျ ဖြစ်သည်။
- သမိုင်းအချက်များ — Stone (1974)၊ Geisser (1975)၊ van Rijsbergen (1979)၊ Mann–Whitney (1947) တို့သည် အသိအမှတ်ပြုထားသည့် အချက်များ ဖြစ်သည်။ ROC ၏ radar ဇစ်မြစ်သည် စစ်အတွင်း signal detection သုတေသနမှ လာကြောင်း မှတ်တမ်းများအရ ခိုင်မာသည်။ သို့သော် တိကျသော ပထမဆုံး စာတမ်းနှစ်ကို မဖော်ပြဘဲ ခေတ်ကာလအဖြစ်သာ ဖော်ပြထားသည်။
- SOURCE.md ၏ "AUC = 0.5 means random guessing" ဆိုသော အချက်သည် finite sample တွင် အတိအကျ မဟုတ်နိုင် — random scorer ၏ AUC သည် 0.5 ဝန်းကျင်တွင် ပြန့်နှံ့သည်။ Lab exercise 2 တွင် random scorer ၏ AUC = 0.4596 ရရှိပြီး 0.4–0.6 အတွင်း ရှိကြောင်း assert ဖြင့် စစ်ထားသည်။
- Source ၏ code သည် global `random.seed()` သုံးသည်။ ဤ course ၏ lab သည် reproducibility အတွက် `random.Random(42)` instance ကိုသာ သုံးသည်။