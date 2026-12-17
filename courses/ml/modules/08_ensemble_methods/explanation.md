# Module 08 — Ensemble Methods

## ဇာတ်လမ်းအစ

အာမခံကုမ္ပဏီတစ်ခု၏ ဆုံးဖြတ်ရေးကော်မတီတွင် ကျွမ်းကျင်သူ ငါးဦး ရှိသည်။ တစ်ဦးချင်းစီသည် ချို့ယွင်းချက် မကင်းပါ။ တစ်ဦးက စာရွက်စာတမ်းကို အလွန်အယုံလွယ်ပြီး အခြားတစ်ဦးက သံသယလွန်သည်။ သို့သော် ၎င်းတို့၏ အမှားများသည် တစ်ဦးနှင့်တစ်ဦး မတူညီကြပါ။ တစ်ဦးမှားသည့်ကိစ္စကို အခြားလေးဦးက မှန်ကန်စွာ မြင်နိုင်သည်။ မဲခွဲဆုံးဖြတ်လိုက်သောအခါ ကော်မတီ၏ ဆုံးဖြတ်ချက်သည် အဖွဲ့ဝင် မည်သူ့ထက်မဆို ပိုမှန်ကန်လာသည်။

Machine Learning (စက်သင်ယူမှု — data မှ ပုံစံကို အလိုအလျောက် သင်ယူခြင်း) တွင်လည်း ဤအတိုင်း ဖြစ်သည်။ Decision tree တစ်ခုတည်းသည် မြန်ပြီး ဖတ်လွယ်သော်လည်း overfitting (သင်ယူထားသော data ကိုသာ ကိုက်ညီပြီး data အသစ်တွင် မကောင်းခြင်း) ဖြစ်လွယ်သည်။ Linear model တစ်ခုတည်းက ရှုပ်ထွေးသော boundary တွင် underfitting ဖြစ်သည်။ ပြီးပြည့်စုံသော model တစ်ခု တည်ဆောက်ရန် ရက်ပေါင်းများစွာ အချိန်ပေးမည့်အစား မပြီးပြည့်စုံသော model များစွာကို ပေါင်းစပ်လိုက်လျှင် တစ်ခုချင်းစီထက် ပိုကောင်းသော ရလဒ် ရနိုင်သည်။ ဤသည်မှာ ensemble methods ဖြစ်ပြီး tabular data ၏ Kaggle competition များနှင့် production ML system အများစုကို လွှမ်းမိုးထားသည့် နည်းလမ်း ဖြစ်သည်။ အရေးကြီးဆုံးအချက်မှာ ၎င်းသည် ဥပမာစကား မဟုတ်ဘဲ သီအိုရီအရ သက်သေပြထားသော အချက် ဖြစ်ခြင်း ဖြစ်သည်။

## သမိုင်းနောက်ခံ

Ensemble ၏ သီအိုရီအမြစ်သည် ၁၉၈၈ ခုနှစ်တွင် Michael Kearns နှင့် Leslie Valiant တို့ တင်ပြခဲ့သော "weak learner များကို strong learner ဖြစ်အောင် ပေါင်းစပ်နိုင်သလော" ဟူသည့် မေးခွန်း ဖြစ်သည်။ ၁၉၉၀ ခုနှစ်တွင် Robert Schapire က ဖြစ်နိုင်ကြောင်း သက်သေပြခဲ့ပြီး ၁၉၉၅ ခုနှစ်တွင် Yoav Freund နှင့် Schapire တို့ AdaBoost (Adaptive Boosting) ကို တင်ပြကာ လက်တွေ့အသုံးချနိုင်သော ပထမဆုံး boosting algorithm ဖြစ်လာသည်။ ၎င်းတို့၏ "Boosting: Foundations and Algorithms" စာအုပ်သည် ဤနယ်ပယ်၏ အခြေခံကျမ်း ဖြစ်သည်။

Bagging (Bootstrap Aggregating) ကို Leo Breiman က ၁၉၉၆ ခုနှစ်တွင် တင်ပြခဲ့သည်။ Bootstrap sample များပေါ်တွင် model များစွာ သင်ပြီး average လုပ်ခြင်းက variance ကို လျော့ချကြောင်း ပြခဲ့သည်။ ၂၀၀၁ ခုနှစ်တွင် Breiman က bagging ပေါ်တွင် random feature subsampling ထပ်ထည့်၍ Random Forest ကို တင်ပြခဲ့သည်။ ထိုနှစ်မှာပင် Jerome Friedman ၏ "Greedy Function Approximation: A Gradient Boosting Machine" စာတမ်းက boosting ကို loss function မည်သည်အတွက်မဆို အသုံးချနိုင်အောင် ယေဘုယျပြုခဲ့သည်။ Stacking (Stacked Generalization) ကို David Wolpert က ၁၉၉၂ ခုနှစ်တွင် စတင်ခဲ့သည်။ ၂၀၁၆ ခုနှစ်တွင် Tianqi Chen နှင့် Carlos Guestrin တို့၏ XGBoost စာတမ်းက gradient boosting ကို system-level optimization များဖြင့် tabular data ၏ စံနည်းလမ်း ဖြစ်လာစေခဲ့သည်။ ယနေ့ production tabular ML အများစုသည် XGBoost၊ LightGBM ကဲ့သို့ gradient boosting library များပေါ်တွင် တည်ဆောက်ထားသည်။

## အခြေခံသဘောတရား

### Ensemble အဘယ်ကြောင့် အလုပ်လုပ်သနည်း

တစ်ခုနှင့်တစ်ခု independent ဖြစ်သော classifier `N` ခု ရှိပြီး တစ်ခုချင်းစီ၏ accuracy သည် `p > 0.5` ဖြစ်သည်ဟု ယူဆပါ။ Majority vote ၏ accuracy မှာ —

```math
P(\text{majority correct}) = \sum_{k > N/2} \binom{N}{k} p^k (1-p)^{N-k}
```

`N` သည် classifier အရေအတွက်၊ `k` သည် မှန်ကန်သော classifier အရေအတွက်၊ `p` သည် တစ်ခုချင်း၏ accuracy၊ `\binom{N}{k}` သည် combination count ဖြစ်သည်။ `p = 0.6` ဖြင့် တွက်ကြည့်လျှင် classifier ၂၁ ခု၏ majority vote accuracy သည် 0.8256 ဖြစ်ပြီး ၁၀၁ ခုဆိုလျှင် 0.9791 အထိ တက်လာသည် (binomial tail ကို တိုက်ရိုက်တွက်ထားသော တန်ဖိုးများ)။ Model များ၏ အမှားများ မတူညီသောအခါ အချင်းချင်း ချေဖျက်သွားခြင်း ဖြစ်သည်။

အဓိကလိုအပ်ချက်မှာ **diversity** (မတူညီသော အမှားပုံစံများ) ဖြစ်သည်။ Model အားလုံး တူညီသောအမှား လုပ်လျှင် ပေါင်းစပ်ခြင်းက အကျိုးမရှိပါ။ Diversity ဖန်တီးသည့် နည်းလမ်းများမှာ training subset ကွဲခြင်း (bagging)၊ feature subset ကွဲခြင်း (random forest)၊ အမှားကို အစဉ်လိုက်ပြင်ခြင်း (boosting) နှင့် model family ကွဲခြင်း (stacking) တို့ ဖြစ်သည်။

![Ensemble votes plate](../../images/ch08_ensemble_votes.svg)

*Figure — weak learner များ၏ မဲများကို ပေါင်းစပ်ခြင်းဖြင့် တစ်ခုချင်းထက် ပိုမှန်ကန်သော ဆုံးဖြတ်ချက် ရရှိပုံ။*

### Bagging (Bootstrap Aggregating)

Bagging သည် model တစ်ခုချင်းစီကို မတူညီသော bootstrap sample ပေါ်တွင် သင်ခြင်းဖြင့် diversity ဖန်တီးသည်။ Bootstrap sample ဆိုသည်မှာ မူရင်း data မှ အရွယ်အစားတူညီစွာ **with replacement** (တစ်ခုကို ထပ်ခါထပ်ခါ ရွေးနိုင်ခြင်း) ဆွဲထုတ်ထားသော sample ဖြစ်သည်။ Sample တစ်ခုတွင် မူရင်း data ၏ 63.2% ခန့်သာ unique အဖြစ် ပါဝင်သည် — အဘယ်ကြောင့်ဆိုသော် အမှတ်တစ်ခု မပါဝင်နိုင်ခြေ `(1 − 1/n)^n → 1/e ≈ 0.368` ဖြစ်သောကြောင့် ဖြစ်သည်။ ကျန် 36.8% ကို out-of-bag (OOB) sample ဟု ခေါ်ပြီး အပို holdout မလိုဘဲ အခမဲ့ validation set အဖြစ် သုံးနိုင်သည်။

**Figure 1 — Bagging ၏ လုပ်ငန်းစဉ်**

```mermaid
flowchart TD
    D["Training data (n rows)"] --> B1["Bootstrap sample 1"]
    D --> B2["Bootstrap sample 2"]
    D --> BN["Bootstrap sample N"]
    B1 --> M1["Tree 1"]
    B2 --> M2["Tree 2"]
    BN --> MN["Tree N"]
    M1 --> V["Average / majority vote"]
    M2 --> V
    MN --> V
    V --> P["Final prediction (variance လျော့)"]
```

**ပုံရှင်းလင်းချက် (Figure 1):** Bootstrap sample တိုင်းသည် မူရင်း data ၏ မတူညီသော ရွေးထုတ်မှု ဖြစ်သဖြင့် tree တိုင်း၏ overfitting ပုံစံ ကွဲပြားသည်။ Tree တစ်ခုချင်းသည် မိမိ sample ကို လွန်ကဲစွာ မှတ်မိသော်လည်း ထို noise များသည် တစ်ခုနှင့်တစ်ဦး မတူပါ။ Average လုပ်လိုက်သောအခါ noise ချေဖျက်ခံရပြီး bias မတိုးဘဲ variance ကျဆင်းသည်။ OOB sample များက validation ကို အခမဲ့ ပေးသည်။

Bagging သည် bias ကို သိသိသာသာ မတိုးစေဘဲ variance ကို လျော့ချသည်။ **Random Forest** သည် bagging ကို တစ်ဆင့်တိုးထားခြင်း ဖြစ်သည် — split တိုင်းတွင် feature အားလုံးအစား random subset ကိုသာ စဉ်းစားသည်။ Classification အတွက် candidate feature အရေအတွက်သည် ပုံမှန်အားဖြင့် `sqrt(n_features)` ဖြစ်ပြီး regression အတွက် `n_features / 3` ဖြစ်သည်။ ဤထပ်ဆောင်း randomness က tree များကြား correlation ကို ထပ်လျော့စေသည်။

### Boosting (Sequential Error Correction)

Boosting သည် model များကို အစဉ်လိုက် သင်သည်။ Model အသစ်တိုင်းသည် ယခင် model များ မှားခဲ့သော example များကို အာရုံစိုက်သည်။

**Figure 2 — Boosting ၏ အစဉ်လိုက် အမှားပြင်ခြင်း**

```mermaid
flowchart LR
    D["Data + sample weights"] --> M1["Weak model 1"]
    M1 --> E1["အမှားများ ရှာခြင်း"]
    E1 --> W1["မှားသော point များ၏ weight တိုးခြင်း"]
    W1 --> M2["Weak model 2"]
    M2 --> E2["အမှားများ ရှာခြင်း"]
    E2 --> W2["Weight ထပ်ညှိခြင်း"]
    W2 --> F["Weighted sum: H(x) = sign(sum alpha_t h_t(x))"]
```

**ပုံရှင်းလင်းချက် (Figure 2):** Round တိုင်းတွင် မှားယွင်းခံရသော sample များ၏ weight တိုးလာသဖြင့် နောက် model သည် ခက်ခဲသော example များကို ဦးစားပေး သင်ယူသည်။ ပိုမှန်ကန်သော model သည် alpha weight ပိုရသည်။ နောက်ဆုံး prediction သည် model အားလုံး၏ weighted sum ဖြစ်သည်။ ဤအစဉ်လိုက် ပြင်ဆင်မှုက bias ကို လျော့ချသည်။ သို့သော် round အလွန်များလျှင် noise ကိုပါ လိုက်ဖမ်းမိပြီး overfitting ဖြစ်နိုင်သည်။

### AdaBoost

AdaBoost သည် ပထမဆုံး လက်တွေ့ကျသော boosting algorithm ဖြစ်ပြီး base learner အဖြစ် decision stump (depth-1 tree) ကို ပုံမှန်သုံးသည်။ Algorithm အဆင့်ဆင့် —

```text
1. Initialize sample weights: w_i = 1/N for all i

2. For t = 1 to T:
   a. Train weak learner h_t on weighted data
   b. Compute weighted error:
      err_t = sum(w_i * I(h_t(x_i) != y_i)) / sum(w_i)
   c. Compute model weight:
      alpha_t = 0.5 * ln((1 - err_t) / err_t)
   d. Update sample weights:
      w_i = w_i * exp(-alpha_t * y_i * h_t(x_i))
   e. Normalize weights to sum to 1

3. Final prediction: H(x) = sign(sum(alpha_t * h_t(x)))
```

`w_i` သည် sample `i` ၏ weight၊ `I(·)` သည် indicator function (မှန်လျှင် 1၊ မှားလျှင် 0)၊ `err_t` သည် round `t` ၏ weighted error၊ `alpha_t` သည် model ၏ vote weight၊ `h_t(x)` သည် weak learner ၏ prediction (±1)၊ `T` သည် round အရေအတွက် ဖြစ်သည်။ Error နည်းသော model သည် alpha ကြီးရသည်။ မှားယွင်းခံရသော sample ၏ weight တိုးလာသဖြင့် (`exp(+alpha)` မြှောက်ခံရသည်) နောက် model က ၎င်းတို့ကို အာရုံစိုက်သည်။ သီအိုရီအရ exponential loss ၏ upper bound သည် round တိုင်းတွင် `Z_t = 2√(err_t(1−err_t))` ဖြင့် မြှောက်ခံရပြီး `err_t < 0.5` ဖြစ်နေသမျှ တင်းတင်းကျပ်ကျပ် ကျဆင်းသည်။ Lab ၏ exercise 4 တွင် ဤ bound ကျဆင်းပုံကို တိုင်းတာထားသည်။

### Gradient Boosting

Gradient boosting သည် boosting ကို loss function မည်သည်အတွက်မဆို ယေဘုယျပြုသည်။ Sample weight ပြောင်းမည့်အစား model အသစ်တိုင်းကို လက်ရှိ ensemble ၏ residual (loss ၏ negative gradient) ပေါ်တွင် fit လုပ်သည်။

```text
1. Initialize: F_0(x) = argmin_c sum(L(y_i, c))

2. For t = 1 to T:
   a. Compute pseudo-residuals:
      r_i = -dL(y_i, F_{t-1}(x_i)) / dF_{t-1}(x_i)
   b. Fit a tree h_t to the residuals r_i
   c. Find optimal step size:
      gamma_t = argmin_gamma sum(L(y_i, F_{t-1}(x_i) + gamma * h_t(x_i)))
   d. Update:
      F_t(x) = F_{t-1}(x) + learning_rate * gamma_t * h_t(x)

3. Final prediction: F_T(x)
```

`F_t` သည် round `t` အပြီး ensemble prediction၊ `L` သည် loss function၊ `r_i` သည် pseudo-residual၊ `gamma_t` သည် step size ဖြစ်သည်။ Squared loss အတွက် pseudo-residual သည် ရိုးရိုး residual `r_i = y_i − F_{t−1}(x_i)` ဖြစ်သည် — tree တိုင်းသည် ယခင် ensemble ၏ အမှားများကို တိုက်ရိုက် fit လုပ်ခြင်း ဖြစ်သည်။ Learning rate (shrinkage) သည် tree တစ်ခုချင်း၏ contribution ကို ထိန်းချုပ်သည်။ Learning rate ငယ်လျှင် tree ပိုများလိုသော်လည်း generalization ပိုကောင်းသည်။ ပုံမှန်တန်ဖိုးများမှာ 0.01 မှ 0.3 ဖြစ်သည်။

### XGBoost — tabular data ကို အဘယ်ကြောင့် လွှမ်းမိုးသနည်း

XGBoost (eXtreme Gradient Boosting) သည် gradient boosting ကို engineering optimization များဖြင့် မြန်ဆန်၊ တိကျပြီး overfitting ခံနိုင်အောင် ပြုလုပ်ထားသည် — leaf weight များပေါ်တွင် L1/L2 penalty ပါသော regularized objective၊ first derivative သာမက second derivative ကိုပါ သုံးသော second-order approximation (split ဆုံးဖြတ်ချက် ပိုကောင်း)၊ missing value အတွက် အကောင်းဆုံး direction ကို သင်ယူသော sparsity-aware split၊ random forest ကဲ့သို့ column subsampling၊ distributed data ပေါ်တွင် split point ရှာသော weighted quantile sketch နှင့် CPU cache line အတွက် optimize လုပ်ထားသော cache-aware block structure တို့ ဖြစ်သည်။ Tabular data တွင် XGBoost (နှင့် ၎င်း၏ ဆက်ခံသူ LightGBM) သည် neural network များကို တသမတ်တည်း ကျော်လွန်နေဆဲ ဖြစ်သည်။ Data သည် row နှင့် column ဇယားအဖြစ် ဆံ့လျှင် gradient boosting ဖြင့် စတင်သင့်သည်။

### Stacking (Meta-Learning)

Stacking သည် base model များ၏ prediction များကို meta-learner ၏ input feature အဖြစ် သုံးသည်။ Random forest၊ SVM၊ logistic regression သုံးခု၏ prediction ကို meta-learner က ပေါင်းစပ်ပေးသည်။ Meta-learner သည် မည်သည့် input အတွက် မည်သည့် base model ကို ယုံကြည်ရမည်ကို သင်ယူသည် — region တစ်ခုတွင် random forest ပိုကောင်းပြီး အခြား region တွင် SVM ပိုကောင်းလျှင် ထိုအတိုင်း routing လုပ်တတ်လာသည်။ Leakage (test အချက်အလက် training ထဲ စိမ့်ဝင်ခြင်း) ရှောင်ရန် base model prediction များကို training set ပေါ်တွင် cross-validation ဖြင့် ထုတ်ရမည်။ Base model သင်ထားသော data ပေါ်တွင် meta-feature ထုတ်ခြင်းကို လုံးဝ မလုပ်ရပါ။

### Voting

အရိုးရှင်းဆုံး ensemble ဖြစ်သည် — prediction များကို တိုက်ရိုက် ပေါင်းစပ်ခြင်း ဖြစ်သည်။

- **Hard voting** — class label များပေါ်တွင် majority vote။
- **Soft voting** — predicted probability များကို average လုပ်ပြီး average အမြင့်ဆုံး class ကို ရွေးခြင်း။ Confidence အချက်အလက်ကို သုံးသဖြင့် ပုံမှန်အားဖြင့် ပိုကောင်းသည်။

## နည်းလမ်း နှိုင်းယှဉ်ချက်

| နည်းလမ်း | လျော့ချသည့် error | အကောင်းဆုံးအသုံးချမှု | သတိထားရန် |
|---|---|---|---|
| Bagging / Random Forest | Variance | Noise များသော data၊ feature များခြင်း | Bias ကို မကူညီပါ |
| AdaBoost | Bias | သန့်ရှင်းသော data၊ ရိုးရှင်းသော base learner | Outlier နှင့် noise ကို အာရုံခံလွယ် |
| Gradient Boosting | Bias | Tabular data၊ competition | Training နှေး၊ tuning မလုပ်လျှင် overfitting လွယ် |
| XGBoost / LightGBM | နှစ်ခုလုံး | Production tabular ML | Hyperparameter များပြား |
| Stacking | နှစ်ခုလုံး | နောက်ဆုံး 1–2% accuracy လိုချင်ခြင်း | ရှုပ်ထွေး၊ meta-learner overfitting အန္တရာယ် |
| Voting | Variance | Diverse model များကို အမြန်ပေါင်းစပ်ခြင်း | Model များ diverse ဖြစ်မှသာ အကျိုးရှိ |

Production tabular problem အများစုအတွက် အစဉ်လိုက် ကြိုးစားရမည့် နည်းဗျူဟာမှာ — (၁) LightGBM သို့မဟုတ် XGBoost ကို default parameter ဖြင့် စမ်းခြင်း၊ (၂) `n_estimators`၊ `learning_rate`၊ `max_depth`၊ `min_child_weight` တို့ကို tune လုပ်ခြင်း၊ (၃) နောက်ဆုံး 0.5% လိုလျှင် diverse model ၃–၅ ခုဖြင့် stacking တည်ဆောက်ခြင်း၊ (၄) အဆင့်တိုင်းတွင် cross-validation သုံးခြင်း ဖြစ်သည်။ Tabular data ပေါ်တွင် neural network (TabNet၊ NODE စသည်) သည် research ဆက်လုပ်နေသော်လည်း well-tuned XGBoost ကို ကျော်လွန်ခဲသည်။

## AI နှင့် ဆက်စပ်မှု (AI Connection)

ယနေ့ ဉာဏ်ရည်တု (Artificial Intelligence) system များတွင် ensemble အယူအဆသည် နေရာတိုင်း၌ ရှိနေသည်။ Tabular prediction (churn၊ fraud၊ credit scoring) ၏ production stack သည် gradient boosting ပေါ်တွင် တည်ဆောက်ထားလေ့ရှိပြီး feature store မှ feature များကို တိုက်ရိုက် စားသုံးသည်။ Model monitoring တွင် model အများအပြား၏ prediction ကွဲလွဲမှု (disagreement) ကို uncertainty signal အဖြစ် သုံးနိုင်သည် — ensemble member များ သဘောကွဲလျှင် ထို input ကို human review သို့ ပို့သင့်သည်။ LLM evaluation တွင် judge model များစွာ၏ vote ကို ပေါင်းစပ်ခြင်း (LLM-as-judge ensemble) သည် judge တစ်ခုတည်း၏ bias ကို လျော့ချပေးသည်။ Agent tool calling တွင်လည်း router model များစွာ၏ soft vote ဖြင့် tool ရွေးချယ်မှု တည်ငြိမ်အောင် လုပ်နိုင်သည်။ Embedding similarity ဖြင့် ရလာသော candidate များကို rerank သည့် two-stage retrieval သည် stacking ၏ "model ပေါ်တွင် model" ဖွဲ့စည်းပုံနှင့် သဘောတူသည်။ Diversity သည် ဤအားလုံး၏ အသက် ဖြစ်သည် — တူညီသောအမှား လုပ်သည့် model များ ပေါင်းစပ်ခြင်းက အကျိုးမရှိပါ။

## လက်တွေ့ဥပမာ

အောက်ပါ snippet သည် majority vote ၏ binomial formula ကို တွက်ခြင်း၊ squared-loss residual fitting ဖြင့် gradient boosting stump ၃ ဆင့် run ခြင်းနှင့် hard/soft voting ကွာခြားပုံကို ပြသသည်။ Standard library သာ သုံးထားသည်။

```python
import math
from math import comb

# Majority vote of independent weak classifiers (binomial tail).
for N in (21, 101):
    p = 0.6
    acc = sum(comb(N, k) * p ** k * (1 - p) ** (N - k) for k in range(N // 2 + 1, N + 1))
    print(f"N={N:3d}, p=0.6 -> majority vote accuracy = {acc:.4f}")

# Gradient boosting: fit squared-loss residuals with 3 regression stumps.
X = [[float(i)] for i in range(10)]
y = [0.0, 0.5, 1.0, 1.5, 4.0, 4.5, 5.0, 5.5, 8.0, 8.5]


def fit_stump(X, r):
    best = None
    for t in [x[0] for x in X][1:]:
        left = [r[i] for i in range(len(X)) if X[i][0] < t]
        right = [r[i] for i in range(len(X)) if X[i][0] >= t]
        if not left or not right:
            continue
        ml, mr = sum(left) / len(left), sum(right) / len(right)
        sse = sum((v - ml) ** 2 for v in left) + sum((v - mr) ** 2 for v in right)
        if best is None or sse < best[0]:
            best = (sse, t, ml, mr)
    return best[1], best[2], best[3]


F = [sum(y) / len(y)] * len(y)
lr = 0.5
stumps = []
for t in range(3):
    mse = sum((y[i] - F[i]) ** 2 for i in range(len(y))) / len(y)
    print(f"round {t}: MSE = {mse:.4f}")
    r = [y[i] - F[i] for i in range(len(y))]
    thr, ml, mr = fit_stump(X, r)
    stumps.append((thr, ml, mr))
    F = [F[i] + lr * (ml if X[i][0] < thr else mr) for i in range(len(y))]
mse = sum((y[i] - F[i]) ** 2 for i in range(len(y))) / len(y)
print(f"round 3: MSE = {mse:.4f}")

# Hard voting vs soft voting on three models' outputs for one sample.
hard_votes = [1, 1, -1]
probs = [0.51, 0.51, 0.40]  # P(class +1) per model
hard = 1 if sum(hard_votes) > 0 else -1
soft = 1 if sum(probs) / len(probs) > 0.5 else -1
print(f"hard voting -> {hard:+d}, soft voting (avg p = {sum(probs) / 3:.4f}) -> {soft:+d}")
```

တကယ် run ရလဒ် —

```text
N= 21, p=0.6 -> majority vote accuracy = 0.8256
N=101, p=0.6 -> majority vote accuracy = 0.9791
round 0: MSE = 8.3025
round 1: MSE = 3.4975
round 2: MSE = 1.3723
round 3: MSE = 0.6092
hard voting -> +1, soft voting (avg p = 0.4733) -> -1
```

Stump ၃ ဆင့်ဖြင့်ပင် MSE သည် 8.30 မှ 0.61 အထိ ကျဆင်းသည် — tree တိုင်းက ယခင် ensemble ၏ residual ကို fit လုပ်သောကြောင့် ဖြစ်သည်။ Voting ဥပမာတွင် model နှစ်ခုက 0.51 ဖြင့် အနည်းငယ်သာ ယုံကြည်ပြီး တတိယ model က 0.40 ဖြင့် ဆန့်ကျင်သော်လည်း hard vote က +1 ကို ရွေးသည်။ Soft vote က average 0.4733 < 0.5 ဖြစ်သဖြင့် −1 ကို ရွေးသည် — confidence အချက်အလက်က ဆုံးဖြတ်ချက်ကို ပြောင်းလဲစေနိုင်ကြောင်း ပြသသည်။

## သတိထားရမည့်အချက်များ

- **Diversity မရှိခြင်း** — Model အားလုံး တူညီသောအမှား လုပ်လျှင် ensemble က အကျိုးမရှိပါ။ Bootstrap၊ feature subsampling သို့မဟုတ် model family ကွဲပြားမှုဖြင့် diversity ဖန်တီးရမည်။
- **Stacking leakage** — Base model ကို သင်ထားသော data ပေါ်တွင် meta-feature ထုတ်လျှင် meta-learner သည် overfit ဖြစ်သည်။ Cross-validation ဖြင့် out-of-fold prediction ထုတ်ရမည်။
- **Boosting ၏ noise sensitivity** — AdaBoost သည် mislabelled outlier ၏ weight ကို ဆက်တိုက်တိုးပေးသဖြင့် noise ကို လိုက်ဖမ်းမိနိုင်သည်။ Noisy label ရှိလျှင် bagging ဘက်က ပိုလုံခြုံသည်။
- **Round များလွန်းခြင်း** — Boosting round အလွန်များလျှင် overfitting ဖြစ်နိုင်သည်။ Validation loss ဖြင့် early stopping လုပ်သင့်သည်။
- **Wrong metric** — Imbalanced Data (class အချိုးအစား မညီမျှသော data) တွင် accuracy တစ်ခုတည်းကို ကြည့်ခြင်းက လမ်းလွဲစေသည်။ Precision/recall ကိုပါ တိုင်းရမည်။
- **OOB estimate ကို မှားနားလည်ခြင်း** — Out-of-bag error သည် validation ခန့်မှန်းချက်သာ ဖြစ်ပြီး production drift ကို အစားထိုး monitoring မလုပ်နိုင်ပါ။

## မိမိကိုယ်ကို စစ်ဆေးခြင်း

1. **Bagging နှင့် boosting သည် မည်သည့် error component ကို လျော့ချသနည်း။** — Bagging က variance၊ boosting က bias ဖြစ်သည်။ Stacking နှင့် XGBoost က နှစ်ခုလုံးကို ကိုင်တွယ်နိုင်သည်။
2. **Bootstrap sample တစ်ခုတွင် unique sample မည်မျှပါသနည်း။** — 63.2% ခန့် ဖြစ်သည်။ ကျန် 36.8% သည် out-of-bag sample များ ဖြစ်ပြီး အခမဲ့ validation အဖြစ် သုံးနိုင်သည်။
3. **AdaBoost တွင် မှားယွင်းခံရသော sample ၏ weight မည်သို့ပြောင်းသနည်း။** — `exp(−alpha·y·h)` တွင် `y·h = −1` ဖြစ်သဖြင့် `exp(+alpha) > 1` ဖြင့် မြှောက်ခံရပြီး weight တိုးလာသည်။ နောက် model က ထို sample ကို အာရုံစိုက်သည်။
4. **Squared loss အတွက် gradient boosting ၏ pseudo-residual သည် အဘယ်နည်း။** — ရိုးရိုး residual `r_i = y_i − F_{t−1}(x_i)` ဖြစ်သည်။ Loss ၏ negative gradient သည် squared loss တွင် residual နှင့် ညီမျှသောကြောင့် ဖြစ်သည်။

## Technical review notes

- Source ၏ ဖော်မြူလာများ (binomial majority vote, AdaBoost algorithm, gradient boosting algorithm) ကို မူရင်းအတိုင်း ထိန်းသိမ်းထားပြီး variable အဓိပ္ပာယ်အားလုံးကို မြန်မာလို ရှင်းထားသည်။
- **Source ၏ ကိန်းဂဏန်း ပြင်ဆင်ချက်** — SOURCE တွင် "21 classifiers each with 60% accuracy → about 74%, 101 classifiers → 84%" ဟု ရေးထားသည်။ Binomial tail ကို တိုက်ရိုက်တွက်စစ်သောအခါ အမှန်တန်ဖိုးများမှာ 0.8256 (N=21) နှင့် 0.9791 (N=101) ဖြစ်သည်။ မှန်ကန်သော တွက်ချက်ထားသည့် တန်ဖိုးများဖြင့် အစားထိုးရေးထားသည်။
- Source ၏ Build It code သည် numpy ကို သုံးထားသည်။ Lab စည်းမျဉ်းအရ standard library သာ သုံးရသဖြင့် pure Python ဖြင့် ပြန်ရေးထားသည် (stump ၏ polarity search၊ weighted error၊ alpha update အားလုံး သဘောတရား တူညီ)။
- Lab exercise 4 တွင် training error သည် round တိုင်း တင်းကျပ်စွာ ကျဆင်းသည်ဟု မဆိုနိုင်ပါ (ဥပမာ round 10 တွင် အနည်းငယ်ပြန်တက်သည်)။ သီအိုရီအရ တင်းကျပ်စွာ ကျဆင်းသည်မှာ exponential loss ၏ upper bound `Π Z_t` ဖြစ်သဖြင့် ထို bound ကို assert လုပ်ထားသည်။
- သမိုင်းအချက်များ — Freund & Schapire AdaBoost (1995), Breiman bagging (1996) နှင့် random forest (2001), Friedman gradient boosting (2001), Wolpert stacking (1992), Chen & Guestrin XGBoost (2016) တို့သည် အသိအမှတ်ပြု အချက်များ ဖြစ်သည်။ Schapire (1990) ၏ boosting ဖြစ်နိုင်ကြောင်း သက်သေနှင့် Kearns–Valiant (1988) မေးခွန်းသည် ထပ်ဖြည့်ထားသော စံအချက်များ ဖြစ်သည်။
- Source ၏ Step 4 (sklearn နှင့် နှိုင်းယှဉ်ခြင်း) ကို lab တွင် မထည့်ပါ — third-party library တားမြစ်ထားသောကြောင့် ဖြစ်သည်။ ထိုအပိုင်း၏ သဘောတရားကို ဤ explanation ၏ production stack အပိုင်းတွင် ဖော်ပြထားသည်။
