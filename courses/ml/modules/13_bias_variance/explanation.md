# Bias-Variance Tradeoff — Overfitting နှင့် Underfitting

## ဇာတ်လမ်းအစ

ဆေးရုံတစ်ခု၏ data team တွင် အလုပ်လုပ်သော ကိုအောင်သည် လူနာတစ်ဦး၏ ဆေးဝါးတုံ့ပြန်မှုကို ခန့်မှန်းသော model တစ်ခု တည်ဆောက်ခဲ့သည်။ ပထမဆုံး ကြိုးစားမှုတွင် linear regression (မျဉ်းဖြောင့်ဖြင့် ခန့်မှန်းသော နည်းလမ်း) ကို သုံးခဲ့သည်။ Training data ပေါ်တွင် error များနေသကဲ့သို့ test data ပေါ်တွင်လည်း error များနေသည်။ ထို့နောက် သူသည် degree-20 polynomial (ကွေးညွတ်နိုင်မှု အလွန်မြင့်သော ညီမျှခြင်း) သို့ ပြောင်းခဲ့သည်။ Training point ၁၅ ခုစလုံးကို မျဉ်းကွေးက တိတိကျကျ ဖြတ်သွားပြီး training error သုညနီးပါး ဖြစ်သွားသည်။ သို့သော် လူနာအသစ်များအတွက် ခန့်မှန်းချက်များသည် အရမ်းကွဲလွဲနေပြီး တစ်ခါတစ်ရံ မဖြစ်နိုင်သော တန်ဖိုးများပင် ထွက်လာသည်။

ဤအဖြစ်အပျက်သည် Machine Learning (စက်သင်ယူမှု — data မှ pattern ကို အလိုအလျောက် သင်ယူခြင်း) တွင် အတွေ့ရဆုံး ပြဿနာ ဖြစ်သည်။ ပထမ model သည် too simple ဖြစ်၍ အမှန်တကယ် pattern ကို မမိခြင်း — bias မြင့်ခြင်း — ဖြစ်သည်။ ဒုတိယ model သည် too complex ဖြစ်၍ training data ထဲရှိ noise (ကျပန်း ဆူညံသံ) ကိုပါ အလွတ်ကျက်ခြင်း — variance မြင့်ခြင်း — ဖြစ်သည်။ Model capacity တစ်ခုတည်းအောက်တွင် bias နှင့် variance နှစ်ခုလုံးကို တစ်ပြိုင်နက် အနည်းဆုံး ဖြစ်အောင် မလုပ်နိုင်ပါ။ Bias ကို နှိမ်လျှင် variance တက်လာပြီး variance ကို နှိမ်လျှင် bias တက်လာသည်။ ဤ tradeoff ကို နားလည်ခြင်းသည် model ကို complexity ပိုမြင့်အောင် လုပ်သင့်သလား၊ data ပိုယူသင့်သလား၊ regularization ပိုတင်းသင့်သလား ဆုံးဖြတ်နိုင်သော အသုံးအဝင်ဆုံး ရောဂါရှာဖွေရေး ကျွမ်းကျင်မှု ဖြစ်သည်။

ဤ module ၏ ရည်မှန်းချက်များမှာ — squared loss အောက်ရှိ bias-variance decomposition ကို derive လုပ်နိုင်ခြင်း၊ train/test error pattern ဖြင့် high bias နှင့် high variance ကို ခွဲခြားနိုင်ခြင်း၊ regularization (L1, L2, dropout, early stopping) က bias နှင့် variance ကို မည်သို့ လဲလှယ်ပေးသည်ကို ရှင်းပြနိုင်ခြင်း၊ complexity တိုးလာသည်နှင့်အမျှ tradeoff ကို လက်တွေ့စမ်းသပ်ပြနိုင်ခြင်း တို့ ဖြစ်သည်။

## သမိုင်းနောက်ခံ

Bias-variance decomposition သည် squared loss အတွက် ကိန်းဂဏန်းသဘောတရားအရ တိကျသော ခွဲခြမ်းမှု ဖြစ်သည်။ ယင်းကို neural network များအတွက် စနစ်တကျ လေ့လာခဲ့သော အဓိကစာတမ်းမှာ Geman, Bienenstock နှင့် Doursat တို့၏ "Neural Networks and the Bias/Variance Dilemma" (1992) ဖြစ်သည်။ ယင်းစာတမ်းက model complexity တိုးလျှင် bias ကျဆင်းပြီး variance တိုးလာသည့် dilemma ကို သင်္ချာဖြင့် ခိုင်မာစေခဲ့သည်။ Hastie, Tibshirani နှင့် Friedman တို့၏ The Elements of Statistical Learning (ပထမအကြိမ် 2001) Chapter 7 တွင် ဤ decomposition ကို model selection နှင့် assessment ၏ အခြေခံအဖြစ် ထည့်သွင်းထားသည်။

Regularization ဘက်တွင် Ridge regression (L2 penalty) ကို Hoerl နှင့် Kennard က 1970 တွင် တင်ပြခဲ့ပြီး Lasso (L1 penalty) ကို Tibshirani က 1996 တွင် တင်ပြခဲ့သည်။ Bagging (bootstrap aggregating) ကို Breiman က 1996 တွင် တင်ပြခဲ့ပြီး ယင်းသည် variance လျှော့ချရေး၏ လက်တွေ့အကျဆုံး ကိရိယာ ဖြစ်လာသည်။ SOURCE.md ၏ Further Reading တွင် ကိုးကားထားသော Belkin et al. (2019, arXiv:1812.11118) "Reconciling modern machine learning practice and the bias-variance trade-off" စာတမ်းက double descent ဖြစ်စဉ်ကို ဖော်ထုတ်ခဲ့ပြီး Nakkiran et al. (2019, arXiv:1912.02292) "Deep Double Descent" က epoch-wise နှင့် sample-wise double descent ကို ပြသခဲ့သည်။ ဤတွေ့ရှိချက်များကြောင့် classical tradeoff သည် မှားယွင်းသည်ဟု မဆိုနိုင်သော်လည်း overparameterized ခေတ်သစ် regime အတွက် မပြည့်စုံတော့ကြောင်း နားလည်လာကြသည်။

## အခြေခံသဘောတရား

### Bias — စနစ်တကျ လွဲမှားမှု

Bias သည် model ၏ ပျမ်းမျှ prediction သည် အမှန်တကယ်တန်ဖိုးမှ မည်မျှ ဝေးကွာသည်ကို တိုင်းတာသည်။ Distribution တစ်ခုတည်းမှ ဆွဲယူထားသော training set များစွာပေါ်တွင် model အမျိုးအစားတူကို ထပ်ခါထပ်ခါ train လုပ်ပြီး prediction များကို ပျမ်းမျှယူလျှင် ထိုပျမ်းမျှနှင့် အမှန်တကယ်တန်ဖိုးကြား ကွာဟချက်သည် bias ဖြစ်သည်။ Bias မြင့်ခြင်းသည် model က အမှန်တကယ် pattern ကို မမိနိုင်လောက်အောင် တောင့်တင်းလွန်းခြင်း ဖြစ်သည်။ Parabola ပေါ်တွင် မျဉ်းဖြောင့် fit လုပ်လျှင် data မည်မျှပေးပေး ကွေးညွတ်မှုကို ဘယ်တော့မှ မမိနိုင်ပါ။ ယင်းကို underfitting ဟုခေါ်သည်။

```text
High bias (underfitting):
  Model always predicts roughly the same wrong thing.
  Training error: HIGH
  Test error: HIGH
  Gap between them: SMALL
```

### Variance — training data အပေါ် အာရုံခံနိုင်မှု

Variance သည် training subset ပြောင်းလဲလိုက်လျှင် prediction မည်မျှ ပြောင်းလဲသည်ကို တိုင်းတာသည်။ Training set အနည်းငယ် ပြောင်းလဲရုံဖြင့် model ကြီးမားစွာ ပြောင်းလဲလျှင် variance မြင့်သည်။ Variance မြင့်ခြင်းသည် model က underlying signal မဟုတ်ဘဲ training data ထဲရှိ noise ကို fit လုပ်နေခြင်း ဖြစ်သည်။ Degree-20 polynomial သည် training point တိုင်းကို ဖြတ်သွားသော်လည်း point များကြားတွင် အကြီးအကျယ် တုန်ခါနေမည်။ ယင်းကို Overfitting (training data ရှိ noise ကိုပါ အလွတ်ကျက်၍ data အသစ်ပေါ်တွင် မအောင်မြင်ခြင်း) ဟုခေါ်သည်။

```text
High variance (overfitting):
  Model fits training data perfectly but fails on new data.
  Training error: LOW
  Test error: HIGH
  Gap between them: LARGE
```

### The Decomposition — error ခွဲခြမ်းခြင်း

Point $x$ တစ်ခုအတွက် squared loss (ဆုံးရှုံးမှုကို နှစ်ထပ်ကိန်းဖြင့် တိုင်းတာခြင်း) အောက်တွင် expected prediction error သည် အောက်ပါအတိုင်း တိတိကျကျ ခွဲထွက်သည် —

```math
\begin{aligned}
& \text{Expected Error} = \text{Bias}^2 + \text{Variance} + \text{Irreducible Noise} \\[6pt]
& \text{where:} \\
& \quad \text{Bias}^2 = (\mathbb{E}[\hat{f}(x)] - f(x))^2 \\
& \quad \text{Variance} = \mathbb{E}[(\hat{f}(x) - \mathbb{E}[\hat{f}(x)])^2] \\
& \quad \text{Noise} = \mathbb{E}[(y - f(x))^2] \quad (\sigma^2)
\end{aligned}
```

Variable တစ်ခုချင်းစီ၏ အဓိပ္ပာယ် —

- $f(x)$ — အမှန်တကယ် data-generating function (အမှန်တကယ် ဖြစ်ပေါ်စေသော လုပ်ဆောင်ချက်)
- $\hat{f}(x)$ — model ၏ prediction (ခန့်မှန်းချက်)
- $\mathbb{E}[\ldots]$ — training set အမျိုးမျိုးပေါ်မှ ယူသော expectation (ပျမ်းမျှမျှော်လင့်တန်ဖိုး)
- $y$ — observed label (အမှန်တကယ် function ပေါင်း noise ဖြင့် ဖြစ်ပေါ်လာသော တန်ဖိုး)
- $\sigma^2$ — noise ၏ variance

Noise term သည် irreducible ဖြစ်သည် — မည်သည့် model မျှ noisy data ပေါ်တွင် $\sigma^2$ ထက် ပိုကောင်းအောင် မလုပ်နိုင်ပါ။ ကျွန်ုပ်တို့၏ အလုပ်မှာ $\text{bias}^2$ နှင့် variance ကြား မှန်ကန်သော ချိန်ခွင်လျှာကို ရှာရန် ဖြစ်သည်။

![Bias-variance tradeoff — complexity တိုးလာသည်နှင့်အမျှ bias ကျဆင်းပြီး variance တိုးလာပုံ](../../images/ch13_bias_variance.svg)

*Figure — Bias-variance tradeoff: complexity နှင့် error အမျိုးအစားများ၏ ဆက်နွယ်မှု။*

### Model Complexity vs Error — U-shaped curve

Complexity နည်းလျှင် bias မြင့်ပြီး variance နိမ့်သည်။ Complexity များလွန်းလျှင် bias နိမ့်ပြီး variance မြင့်သည်။ Total error သည် အလယ်တွင် အနိမ့်ဆုံး ဖြစ်သော U-shaped curve ဖြစ်သည် —

| Complexity | Bias | Variance | Total Error |
|---|---|---|---|
| Too low | HIGH | LOW | HIGH (underfitting) |
| Just right | MODERATE | MODERATE | LOWEST |
| Too high | LOW | HIGH | HIGH (overfitting) |

### Regularization as Bias-Variance Control

Regularization သည် variance လျှော့ရန် bias ကို တမင် တိုးပေးခြင်း ဖြစ်သည်။ Model ကို ကန့်သတ်ပေးခြင်းဖြင့် noise ကို လိုက်မမီနိုင်အောင် တားဆီးသည်။

- **L2 (Ridge)** — Weight (အလေးချိန်တန်ဖိုး) အားလုံးကို သုညဘက်သို့ ကျုံ့စေသည်။ Feature အားလုံးကို ဆက်ထားသော်လည်း ၎င်းတို့၏ လွှမ်းမိုးမှုကို လျှော့ချသည်။
- **L1 (Lasso)** — Weight အချို့ကို သုည အတိအကျ ဖြစ်စေပြီး feature selection လုပ်ပေးသည်။
- **Dropout** — Training အတွင်း neuron များကို ကျပန်း ပိတ်ထားခြင်းဖြင့် redundant representation များကို အတင်းအကျပ် ဖြစ်စေသည်။
- **Early stopping** — Model က training data ကို အပြည့်အဝ fit မလုပ်မီ training ကို ရပ်တန့်ခြင်း။

Regularization strength (lambda၊ dropout rate၊ epoch အရေအတွက်) သည် bias-variance curve ပေါ်တွင် မည်သည့်နေရာ၌ ရပ်နေသည်ကို တိုက်ရိုက် ထိန်းချုပ်သည်။ Regularization များလေ bias များလေ၊ variance နည်းလေ ဖြစ်သည်။

### Double Descent — ခေတ်သစ် အမြင်

Classical theory အရ sweet spot ကျော်လွန်ပြီးနောက် complexity တိုးလျှင် အမြဲ ဆိုးသည်ဟု ဆိုသည်။ သို့သော် 2019 နောက်ပိုင်း သုတေသနများက မမျှော်လင့်ထားသော အချက်ကို ပြသခဲ့သည်။ Model capacity ကို interpolation threshold (training data ကို အပြည့်အဝ fit လုပ်နိုင်လောက်သော parameter အရေအတွက် ရောက်သည့်နေရာ) ထက် အများကြီး ကျော်လွန်အောင် ဆက်တိုးလျှင် test error သည် ထပ်မံ ကျဆင်းလာနိုင်သည်။

| Regime | Parameters vs Samples | Behavior |
|---|---|---|
| Underparameterized | $p \ll n$ | Classical tradeoff applies |
| Interpolation threshold | $p \sim n$ | Variance peaks, test error spikes |
| Overparameterized | $p \gg n$ | Implicit regularization kicks in, test error drops |

ဤ double descent ဖြစ်စဉ်က parameter အရေအတွက် training example ထက် များစွာ ပိုသော neural network များ အဘယ်ကြောင့် generalize ကောင်းနေသည်ကို ရှင်းပြသည်။ အကြောင်းရင်းမှာ — interpolation threshold တွင် model သည် training point တိုင်းကို ဖြတ်သွားရန် တစ်ခုတည်းသော ဖြေရှင်းချက်သို့ အတင်းအကျပ် တွန်းပို့ခံရပြီး data အနည်းငယ် ပြောင်းလဲရုံဖြင့် fit ကြီးမားစွာ ပြောင်းလဲသဖြင့် variance ထိပ်ဆုံး ရောက်သည်။ Threshold ကျော်လွန်သွားလျှင် data ကို perfect fit လုပ်နိုင်သော ဖြေရှင်းချက် များစွာ ရှိလာပြီး learning algorithm (ဥပမာ implicit regularization ပါသော gradient descent) က ၎င်းတို့ထဲမှ အရိုးရှင်းဆုံးကို ရွေးတတ်သည်။ ဤ implicit bias ကြောင့် overparameterized model များ generalize ကောင်းခြင်း ဖြစ်သည်။ Double descent သည် linear model၊ decision tree နှင့် neural network အားလုံးတွင် ဖြစ်ပွားနိုင်ပြီး data တိုးခြင်း (sample-wise) နှင့် epoch တိုးခြင်း (epoch-wise) ကြောင့်လည်း ဖြစ်နိုင်သည်။ Regularization က ထိပ်ဆုံး spike ကို ချောမွေ့စေသော်လည်း ဖျောက်မပစ်နိုင်ပါ။ လက်တွေ့အရ — neural network သို့မဟုတ် ကြီးမားသော tree ensemble သုံးလျှင် threshold အနီးတွင် မရပ်ရ။ Explicit regularization ဖြင့် threshold အောက် ဝေးဝေးတွင် နေခြင်း သို့မဟုတ် threshold ကို ဝေးဝေး ကျော်သွားခြင်း နှစ်ခုမှ တစ်ခုကို ရွေးရမည်။

### Diagnosing Your Model — ရောဂါရှာဖွေခြင်း

**Figure 1 — Train/test error pattern ဖြင့် ရောဂါရှာဖွေခြင်း**

```mermaid
flowchart TD
    A[Train error နှင့် test error ကို နှိုင်းယှဉ်] --> B{Gap ကြီးသလား}
    B -->|ကြီးသည်| C[High variance - overfitting]
    B -->|မကြီးပါ| D{Error နှစ်ခုလုံး မြင့်သလား}
    D -->|မြင့်သည်| E[High bias - underfitting]
    D -->|မမြင့်ပါ| F[Good fit]
    C --> G[Data ပိုယူ / Regularize / Model ရိုးရှင်းအောင်လုပ်]
    E --> H[Feature ပိုထည့် / Complex model / Regularization လျှော့]
    F --> I[Deploy]
```

**ပုံရှင်းလင်းချက် (Figure 1):** Train error နှင့် test error ကြား gap ကြီးလျှင် variance ပြဿနာ ဖြစ်ပြီး data ပိုယူခြင်း၊ regularization တိုးခြင်း၊ model ရိုးရှင်းအောင် လုပ်ခြင်းဖြင့် ဖြေရှင်းရမည်။ Gap မကြီးဘဲ error နှစ်ခုလုံး မြင့်လျှင် bias ပြဿနာ ဖြစ်ပြီး feature ပိုထည့်ခြင်း သို့မဟုတ် model complexity ပိုမြင့်အောင် လုပ်ခြင်းဖြင့် ဖြေရှင်းရမည်။ Error နှစ်ခုလုံး နိမ့်လျှင် good fit ဖြစ်၍ deploy လုပ်နိုင်သည်။ ဤ decision tree သည် SOURCE.md ၏ diagnostic flowchart ကို မြန်မာလို ပြန်ဆိုထားခြင်း ဖြစ်သည်။

| Symptom | Diagnosis | Fix |
|---|---|---|
| High train error, high test error | Bias | More features, complex model, less regularization |
| Low train error, high test error | Variance | More data, regularization, simpler model, dropout |
| Low train error, low test error | Good fit | Ship it |
| Train error decreasing, test error increasing | Overfitting in progress | Early stopping |

### Practical Strategies — လက်တွေ့ မဟာဗျူဟာများ

Bias ပြဿနာ ဖြစ်လျှင် — polynomial သို့မဟုတ် interaction feature ထည့်ခြင်း၊ ပို flexible ဖြစ်သော model (linear အစား tree ensemble) သုံးခြင်း၊ regularization strength လျှော့ခြင်း၊ converge မဖြစ်သေးလျှင် ပိုကြာကြာ train လုပ်ခြင်း တို့ ပြုလုပ်ရမည်။ Variance ပြဿနာ ဖြစ်လျှင် — training data ပိုယူခြင်း၊ bagging (random forests) သုံးခြင်း၊ regularization တိုးခြင်း (higher lambda, more dropout)၊ noisy feature ဖယ်ထုတ်ခြင်း (feature selection)၊ cross-validation ဖြင့် စောစော ဖမ်းမိအောင် ကြည့်ခြင်း တို့ ပြုလုပ်ရမည်။

### Ensemble Methods and Variance Reduction

Ensemble method များသည် variance တိုက်ဖျက်ရေး၏ လက်တွေ့အကျဆုံး ကိရိယာ ဖြစ်သည်။ **Bagging (Bootstrap Aggregating)** သည် training data ၏ bootstrap sample အမျိုးမျိုးပေါ်တွင် model များစွာကို train လုပ်ပြီး prediction များကို ပျမ်းမျှယူသည်။ Model တစ်ခုချင်းစီ၏ variance မြင့်သော်လည်း ပျမ်းမျှ၏ variance များစွာ နိမ့်သွားသည်။ Random forests သည် decision tree များအပေါ် bagging သုံးထားခြင်း ဖြစ်သည်။ သင်္ချာအရ — variance $\sigma^2$ ရှိသော independent prediction $N$ ခုကို ပျမ်းမျှယူလျှင် ပျမ်းမျှ၏ variance သည် $\sigma^2 / N$ ဖြစ်သည်။ Model များသည် အမှန်တကယ် independent မဟုတ်သဖြင့် (data ဆင်တူများကို မြင်ရသောကြောင့်) လျှော့ချမှုသည် $1/N$ ထက် နည်းသော်လည်း သိသာထင်ရှားဆဲ ဖြစ်သည်။

**Boosting** သည် model များကို အစဉ်လိုက် တည်ဆောက်ပြီး model အသစ်တိုင်းက ယခင် ensemble ၏ error များအပေါ် အာရုံစိုက်ခြင်းဖြင့် bias လျှော့ချသည်။ Gradient boosting နှင့် AdaBoost သည် အဓိက ဥပမာများ ဖြစ်သည်။ Model အလွန်အကျွံ ထည့်လျှင် boosting သည် overfit ဖြစ်နိုင်သဖြင့် early stopping သို့မဟုတ် regularization လိုအပ်သည်။

| Method | Primary Effect | Bias Change | Variance Change |
|---|---|---|---|
| Bagging | Reduces variance | No change | Decreases |
| Boosting | Reduces bias | Decreases | Can increase |
| Stacking | Reduces both | Depends on meta-learner | Depends on base models |
| Dropout | Implicit bagging | Slight increase | Decreases |

လက်တွေ့ စည်းမျဉ်း — base model ၏ variance မြင့်လျှင် (deep tree, high-degree polynomial) bagging သုံးရမည်။ Bias မြင့်လျှင် (shallow stump, simple linear model) boosting သုံးရမည်။

### Learning Curves — သင်ယူမှု မျဉ်းကွေးများ

Learning curve သည် training set size အလိုက် training error နှင့် validation error ကို plot လုပ်ခြင်း ဖြစ်သည်။ Train/test တစ်ကြိမ်တည်း နှိုင်းယှဉ်ခြင်းထက် ပိုအသုံးဝင်သည် — model ၏ trajectory ကို ပြသပြီး data ပိုယူလျှင် အထောက်အကူ ဖြစ်မဖြစ်ကို ပြောပြနိုင်သောကြောင့် ဖြစ်သည်။

| Scenario | Training Error | Validation Error | Gap | What It Means | What to Do |
|---|---|---|---|---|---|
| High bias | High | High | Small | Model cannot capture the pattern | More features, complex model, less regularization |
| High variance | Low | High | Large | Model memorizes training data | More data, regularization, simpler model |
| Good fit | Moderate | Moderate | Small | Model generalizes well | Ship it |
| High variance, improving | Low | Decreasing with more data | Shrinking | Variance problem that data can fix | Collect more data |
| High bias, flat | High | High and flat | Small and flat | More data will NOT help | Change model architecture |

အဓိက ထိုးထွင်းသိမြင်မှု — curve နှစ်ခုလုံး plateau ဖြစ်နေပြီး gap သေးငယ်သော်လည်း error နှစ်ခုလုံး မြင့်နေလျှင် data ပိုယူခြင်းသည် အသုံးမဝင်ပါ။ Model ပိုကောင်းအောင် ပြောင်းရမည်။ Gap ကြီးပြီး ဆက်ကျုံ့နေလျှင် data ပိုယူခြင်းသည် အထောက်အကူ ဖြစ်မည်။

**Figure 2 — Learning curve မှ ဆုံးဖြတ်ချက် ချခြင်း**

```mermaid
flowchart TD
    A[Model underperforming] --> B[Learning curve ထုတ်]
    B --> C{Train နှင့် val ကြား gap}
    C -->|Gap ကြီး၊ val ဆက်ဆင်းနေ| D[Data ပိုယူလျှင် အထောက်အကူ ဖြစ်မည်]
    C -->|Gap သေး၊ နှစ်ခုလုံး မြင့်| E[Data ပိုယူ၍ မရပါ]
    C -->|Gap ကြီး၊ val ပြားနေ| F[Regularize လုပ် သို့မဟုတ် ရိုးရှင်းအောင်လုပ်]
    E --> G[Validation curve ထုတ်]
    G --> H[Complexity ပိုမြင့်သော model စမ်း]
```

**ပုံရှင်းလင်းချက် (Figure 2):** Model ၏ စွမ်းဆောင်ရည် မလုံလောက်လျှင် ပထမဆုံး learning curve ထုတ်ရမည်။ Gap ကြီးပြီး validation error ဆက်ဆင်းနေလျှင် data ပိုယူခြင်းသည် ဖြေရှင်းချက် ဖြစ်သည်။ Gap သေးပြီး error နှစ်ခုလုံး မြင့်နေလျှင် data ပိုယူ၍ မရသဖြင့် validation curve ထုတ်ကာ complexity ပိုမြင့်သော model ကို စမ်းရမည်။ Gap ကြီးသော်လည်း validation error ပြားနေလျှင် regularization တိုးခြင်း သို့မဟုတ် model ရိုးရှင်းအောင် လုပ်ခြင်း လိုအပ်သည်။ ဤ flow သည် SOURCE.md ၏ "How to Generate Learning Curves" ရှိ decision flowchart ကို မြန်မာလို ပြန်ဆိုထားခြင်း ဖြစ်သည်။

### How to Generate Learning Curves — နည်းလမ်း နှစ်ခု

**Approach 1 — training set size ပြောင်း၊ model ပုံသေ။** Model နှင့် hyperparameter များကို ပုံသေထားပြီး training data ၏ subset အကြီးအငယ် အမျိုးမျိုးပေါ်တွင် train လုပ်ကာ size တစ်ခုချင်းစီ၌ training error နှင့် validation error တိုင်းတာသည်။ ဤသည် standard learning curve ဖြစ်ပြီး data ပိုလိုသလား ဆိုသည်ကို ဖြေပေးသည်။

**Approach 2 — model complexity ပြောင်း၊ data ပုံသေ။** Data ကို ပုံသေထားပြီး complexity parameter (polynomial degree, tree depth, layer အရေအတွက်) ကို sweep လုပ်ကာ complexity တစ်ခုချင်းစီ၌ error တိုင်းတာသည်။ ဤသည် validation curve ဖြစ်ပြီး bias-variance tradeoff ကို တိုက်ရိုက် ပြသသည်။ Model ပြောင်းသင့်သလား ဆိုသည်ကို ဖြေပေးသည်။ နည်းလမ်း နှစ်ခုသည် အပြန်အလှန် ဖြည့်စွက်ပေးသဖြင့် ဆုံးဖြတ်ချက် မချမီ နှစ်ခုလုံး run သင့်သည်။

### Build It — စမ်းသပ်မှု တည်ဆောက်ပုံ (Step 1–5)

SOURCE.md ၏ `code/bias_variance.py` သည် decomposition စမ်းသပ်မှု အပြည့်အစုံကို run သည်။ အဆင့်များမှာ —

1. **Step 1 — Known function မှ synthetic data ထုတ်ခြင်း။** $f(x) = \sin(1.5x) + 0.5x$ ကို Gaussian noise ဖြင့် ပေါင်းထည့်သည်။ Default မှာ `n_samples=30`၊ `noise_std=0.5`၊ `x_range=(-3, 3)` ဖြစ်သည်။ အမှန်တကယ် function ကို သိထားသဖြင့် bias နှင့် variance ကို တိတိကျကျ တွက်နိုင်သည်။
2. **Step 2 — Bootstrap sampling နှင့် polynomial fitting။** Degree တစ်ခုချင်းစီအတွက် bootstrap training set ၂၀၀ ဆွဲယူပြီး polynomial fit လုပ်ကာ fixed test grid ပေါ်ရှိ prediction များကို မှတ်တမ်းတင်သည်။ `fit_polynomial` သည် design matrix $X$ ၏ column များကို $x^d$ ($d = 0 \ldots \text{degree}$) ဖြင့် တည်ဆောက်ပြီး `lam > 0` ဖြစ်လျှင် $(X^T X + \lambda I) w = X^T y$ ကို ဖြေရှင်းသည် (intercept ၏ penalty ကို သုညထားသည်)။
3. **Step 3 — Bias², Variance decomposition တွက်ခြင်း။** Test point တစ်ခုချင်းစီ၌ prediction ၂၀၀ စု ရရှိသဖြင့် `mean_pred` သည် $\mathbb{E}[\hat{f}(x)]$ ၏ ခန့်မှန်း၊ `bias_sq` သည် ပျမ်းမျှ prediction နှင့် truth ကြား squared gap၊ `variance` သည် bootstrap sample များကြား prediction ပြန့်ကျဲမှု၊ `total_error` သည် $\text{bias}^2 + \text{variance} + \text{noise}$ နှင့် ခန့်မှန်းခြေ တူညီရမည်။
4. **Step 4 — Learning curves။** Degree 5 ကို ပုံသေထားပြီး sizes `[10, 15, 20, 30, 50, 75, 100, 150, 200, 300]` အလိုက် seed ၅၀ စီဖြင့် train/test error ပျမ်းမျှယူသည်။ High-variance model (degree 5, small data) တွင် training error နိမ့်ရာမှ တက်လာပြီး test error မြင့်ရာမှ ဆင်းလာကာ gap ကျုံ့သည်။ High-bias model (degree 1) တွင် error နှစ်ခုလုံး မြင့်သော တန်ဖိုးတစ်ခုသို့ လျင်မြန်စွာ converge ဖြစ်ပြီး data ပိုယူ၍ မရပါ။
5. **Step 5 — Regularization sweep။** Degree 15 ကို ပုံသေထားပြီး Ridge strength ကို alphas `[0.001, 0.005, 0.01, 0.05, 0.1, 0.5, 1.0, 5.0, 10.0, 50.0, 100.0]` အတိုင်း sweep လုပ်သည်။ Alpha နိမ့်လျှင် variance လွှမ်းမိုးပြီး alpha မြင့်လျှင် model သည် near-constant function ဖြစ်သွားကာ bias လွှမ်းမိုးသည်။ အကောင်းဆုံး alpha သည် ဤ extreme နှစ်ခုကြားတွင် ရှိသည်။ Degree ပြောင်းခြင်းကဲ့သို့ U-curve ပင် ဖြစ်သော်လည်း discrete အစား continuous knob ဖြင့် ထိန်းခြင်း ဖြစ်သည်။

### Use It — လက်တွေ့ အသုံးချခြင်း

sklearn တွင် `learning_curve` နှင့် `validation_curve` တို့က ဤ diagnostic များကို bootstrap loop ကိုယ်တိုင်ရေးစရာ မလိုအောင် အလိုအလျောက် လုပ်ပေးသည်။ **Validation curve** အတွက် `PolynomialFeatures` + `Ridge(alpha=0.01)` pipeline ကို degree 1 မှ 15 အထိ sweep လုပ်ပြီး `validation_curve(..., cv=5, scoring="neg_mean_squared_error")` ခေါ်သည်။ Validation score သည် train score ထက် အဆိုးဆုံး ဖြစ်နေသောနေရာတွင် variance လွှမ်းမိုးပြီး နှစ်ခုလုံး ဆိုးနေသောနေရာတွင် bias လွှမ်းမိုးသည်။ **Learning curve** အတွက် `learning_curve(pipe, X, y, train_sizes=np.linspace(0.1, 1.0, 10), cv=5)` က train size အလိုက် error ပြန်ပေးသည်။ **Cross-validation with regularization sweep** အတွက် degree 10 ပုံသေ pipeline ကို alphas `[0.001, 0.01, 0.1, 1.0, 10.0, 100.0]` ဖြင့် `cross_val_score(..., cv=5)` run လျှင် alpha နိမ့်လျှင် high variance၊ alpha မြင့်လျှင် high bias ဟူသော tradeoff ပင် ပြန်တွေ့ရမည်။

**Complete diagnostic workflow** — လက်တွေ့တွင် အောက်ပါအစဉ်အတိုင်း run ရမည်။ (၁) Model train လုပ်ပြီး train/test error တွက်သည်။ (၂) နှစ်ခုလုံး မြင့်လျှင် bias ပြဿနာ ဖြစ်၍ အဆင့် ၄ သို့ ကျော်သွားသည်။ (၃) Train နိမ့်ပြီး test မြင့်လျှင် variance ပြဿနာ ဖြစ်၍ learning curve ထုတ်ကာ data ပိုယူလျှင် ရမရ ကြည့်သည်။ မရလျှင် regularize လုပ်သည်။ (၄) အဓိက complexity parameter ကို sweep သော validation curve ထုတ်ပြီး sweet spot ရှာသည်။ (၅) Sweet spot တွင် learning curve ထုတ်သည်။ Gap ကြီးဆဲ ဖြစ်လျှင် data ပိုလိုသည် သို့မဟုတ် regularization လိုသည်။ (၆) Ridge/Lasso ကို alpha အမျိုးမျိုးဖြင့် `cross_val_score` run ပြီး cross-validated error အနိမ့်ဆုံး alpha ကို ရွေးသည်။ Tabular dataset အများစုအတွက် ၁၀–၁၅ မိနစ် computeသာ ကုန်ပြီး ခန့်မှန်းရင်း နာရီများစွာ ဖြုန်းခြင်းကို ကယ်တင်ပေးသည်။ ဤ lesson ၏ Ship It ထွက်ကုန်မှာ `outputs/prompt-model-diagnostics.md` ဖြစ်သည်။

## နည်းလမ်း နှိုင်းယှဉ်ချက်

Bias-variance tradeoff ကို ထိန်းချုပ်သော နည်းလမ်းများကို အောက်ပါအတိုင်း နှိုင်းယှဉ်နိုင်သည် —

| နည်းလမ်း | အသုံးချမှု | အားသာချက် | အားနည်းချက် |
|---|---|---|---|
| Model complexity လျှော့ခြင်း (degree/depth ကျုံ့) | Variance မြင့်နေသော model | ရိုးရှင်းပြီး တိုက်ရိုက် ထိရောက်သည် | လွန်လျှင် underfitting ဖြစ်သွားနိုင်သည် |
| Ridge (L2) regularization | Feature အားလုံး ဆက်လိုချင်သော high-variance model | Continuous knob ဖြင့် ညင်သာစွာ ထိန်းနိုင်သည်၊ feature မဖယ်ရ | Bias တိုးလာသည်၊ lambda ရွေးရန် CV လိုသည် |
| Lasso (L1) regularization | Noisy feature များသော sparse problem | Feature selection အလိုအလျောက် လုပ်ပေးသည် | Correlated feature များကြား ရွေးချယ်မှု မတည်ငြိမ်နိုင် |
| Bagging / Random Forest | Deep tree ကဲ့သို့ high-variance base model | Variance သိသိသာသာ လျှော့သည်၊ bias မတိုးသလောက် | Compute ပိုကုန်သည်၊ interpretability လျော့သည် |
| Boosting | High-bias base model (stump, linear) | Bias လျှော့ချမှု အားကောင်းသည် | Model များလွန်းလျှင် overfit ဖြစ်နိုင်၍ early stopping လိုသည် |
| Early stopping | Iterative training (boosting, neural net) | Training အချိန် သက်သာပြီး overfitting ကို စောစော တားသည် | Validation set ရှိရမည်၊ patience ရွေးရသည် |
| Data ပိုစုခြင်း | Gap ကြီးပြီး learning curve ဆင်းနေသော model | Variance ပြဿနာကို အရင်းအမြစ်မှ ဖြေရှင်းသည် | ကုန်ကျစရိတ် မြင့်သည်၊ high-bias တွင် အသုံးမဝင် |

## AI နှင့် ဆက်စပ်မှု (AI Connection)

ယနေ့ ML system များတွင် bias-variance အယူအဆသည် နေရာတိုင်း၌ ရှိနေသည်။ Model monitoring dashboard များသည် training metric နှင့် production metric ကြား gap ကို စောင့်ကြည့်ခြင်းဖြင့် overfitting နှင့် drift ကို ခွဲခြားရန် ဤ module ၏ diagnostic logic ကို တိုက်ရိုက် သုံးသည်။ Feature store မှ feature အသစ်များ ထည့်သွင်းခြင်းသည် bias လျှော့ချရေး နည်းလမ်း ဖြစ်ပြီး feature selection နှင့် regularization သည် variance ထိန်းချုပ်ရေး ဖြစ်သည်။ LLM evaluation တွင်လည်း benchmark အနည်းငယ်ပေါ်တွင်သာ အလွန်အကျွံ tune လုပ်ခြင်းသည် validation set overfitting ပင် ဖြစ်ပြီး held-out evaluation set များစွာ သုံးခြင်းသည် variance လျှော့ချရေးပင် ဖြစ်သည်။ Embeddings/RAG system များတွင် retrieval depth နှင့် reranker complexity သည် bias-variance knob များ ဖြစ်ပြီး agent tool calling တွင် tool အရေအတွက် များလွန်းလျှင် agent ၏ ဆုံးဖြတ်ချက် variance တက်လာတတ်သည်။ Double descent သည် parameter ဘီလီယံချီသော LLM များ training data ထက် များစွာ ပိုကြီးသော်လည်း generalize ကောင်းနေခြင်း၏ သီအိုရီဆိုင်ရာ ရှင်းလင်းချက် တစ်ခု ဖြစ်သည်။

## လက်တွေ့ဥပမာ

အောက်ပါ snippet သည် ဤ module ၏ `lab.py` ထဲရှိ helper များကို import လုပ်ပြီး degree 1/3/15 ၏ train/test error ကို တိုက်ရိုက် နှိုင်းယှဉ်ပြသည်။ Module directory ထဲမှ run ရမည် —

```python
import random
from lab import make_data, fit_poly, predict_poly, mse

rng = random.Random(42)
xs, ys = make_data(rng, 30)          # training set: 30 noisy points
xte, yte = make_data(rng, 200)       # held-out test set: 200 noisy points
for degree in (1, 3, 15):
    w = fit_poly(xs, ys, degree)
    train = mse(predict_poly(xs, w), ys)
    test = mse(predict_poly(xte, w), yte)
    print(f"degree {degree:>2}: train MSE={train:.4f}  test MSE={test:.4f}")
```

တကယ် run ရလဒ် —

```text
degree  1: train MSE=0.5219  test MSE=0.7675
degree  3: train MSE=0.2178  test MSE=0.4083
degree 15: train MSE=0.1266  test MSE=473.1109
```

Degree 1 သည် error နှစ်ခုလုံး မြင့်သဖြင့် underfitting ဖြစ်သည်။ Degree 3 သည် error နှစ်ခုလုံး နိမ့်ပြီး gap သေးငယ်သဖြင့် sweet spot ဖြစ်သည်။ Degree 15 သည် training error အနိမ့်ဆုံး ဖြစ်သော်လည်း test error 473 ကျော်အထိ ပေါက်ကွဲသွားသည် — overfitting ၏ ရှင်းလင်းသော သက်သေ ဖြစ်သည်။ Noise floor $\sigma^2 = 0.25$ ဖြစ်သဖြင့် degree 3 ၏ test MSE 0.4083 သည် floor နှင့် နီးကပ်စွာ ရှိနေသည်။

## သတိထားရမည့်အချက်များ

- **Single split ကို အလွန်အကျွံ ယုံကြည်ခြင်း။** Train/test တစ်ကြိမ်တည်း ခွဲထားသော error သည် ကျပန်းကွဲလွဲမှု များနိုင်သည်။ Cross-validation ဖြင့် အတည်ပြုရမည်။
- **Test set ပေါ်တွင် model ရွေးချယ်ခြင်း (leakage)။** Test error ကို ကြည့်ပြီး degree ရွေးလျှင် test set သည် validation ဖြစ်သွားပြီး estimate သည် optimistic ဖြစ်လာသည်။ Module 14 ၏ nested cross-validation ကို ကြည့်ရမည်။
- **Noise floor ကို မေ့ခြင်း။** Test MSE သည် $\sigma^2$ အောက် မည်သည့်နည်းနှင့်မျှ မဆင်းနိုင်ပါ။ Floor နှင့် နီးကပ်နေလျှင် model ကို ဆက်ပြင်နေခြင်းသည် အချည်းနှီး ဖြစ်နိုင်သည်။
- **High-bias model အတွက် data ပိုစုခြင်း။** Learning curve နှစ်ခုလုံး plateau ဖြစ်နေလျှင် data ပိုယူခြင်းသည် error မလျှော့နိုင်ပါ။ Model architecture ပြောင်းရမည်။
- **Interpolation threshold အနီးတွင် ရပ်နေခြင်း။** Parameter အရေအတွက် sample အရေအတွက်နှင့် နီးကပ်နေသောနေရာသည် variance အမြင့်ဆုံး ဖြစ်နိုင်သဖြင့် double descent regime တွင် ထိုနေရာကို ရှောင်ရမည်။
- **Unregularized high-degree fit ၏ numerical instability။** Degree မြင့်သော polynomial သည် domain အစွန်းများတွင် အကြီးအကျယ် တုန်ခါနိုင်ပြီး condition number ဆိုးရွားနိုင်သည်။ Ridge penalty အနည်းငယ် ထည့်ခြင်းက တည်ငြိမ်စေသည်။
- **Wrong metric။** Decomposition သည် squared loss အတွက် တိကျသည်။ Classification ၏ 0-1 loss တွင် အလားတူ ခွဲခြမ်းမှု ရှိသော်လည်း ပုံစံ ကွဲပြားသည်။

## မိမိကိုယ်ကို စစ်ဆေးခြင်း

1. Training error နိမ့်ပြီး test error မြင့်ကာ gap ကြီးနေလျှင် မည်သည့်ပြဿနာ ဖြစ်ပြီး ပထမဆုံး မည်သို့ ပြင်သင့်သနည်း။
   **အဖြေ —** High variance (overfitting) ဖြစ်သည်။ Data ပိုယူခြင်း၊ regularization တိုးခြင်း၊ model ရိုးရှင်းအောင် လုပ်ခြင်း တို့မှ စတင်ရမည်။
2. Expected error decomposition ၏ အစိတ်အပိုင်း သုံးခုကို အမည်တပ်ပြီး မည်သည့်အပိုင်းကို model က မလျှော့နိုင်ကြောင်း ပြောပါ။
   **အဖြေ —** Bias², Variance, Irreducible Noise ($\sigma^2$) ဖြစ်သည်။ Noise သည် data-generating process ကိုယ်တိုင်၏ ကျပန်းမှု ဖြစ်၍ မည်သည့် model မျှ မဖယ်ရှားနိုင်ပါ။
3. Learning curve နှစ်ခုလုံး မြင့်သော တန်ဖိုးတစ်ခုတွင် plateau ဖြစ်နေပြီး gap သေးငယ်နေလျှင် data ပိုယူခြင်းသည် အဘယ်ကြောင့် အသုံးမဝင်သနည်း။
   **အဖြေ —** ယင်းသည် high bias ၏ လက္ခဏာ ဖြစ်သည်။ Model ၏ capacity က pattern ကို မမိနိုင်ခြင်း ဖြစ်သဖြင့် data မည်မျှပေးပေး error မကျပါ။ Feature ပိုထည့်ခြင်း သို့မဟုတ် model complexity ပိုမြင့်အောင် လုပ်ခြင်းသာ ဖြေရှင်းနိုင်သည်။
4. Bagging က variance ကို အဘယ်ကြောင့် လျှော့ချနိုင်သနည်း။ Independent prediction $N$ ခု၏ ပျမ်းမျှ variance ကို ဖော်ပြပါ။
   **အဖြေ —** Prediction များကို ပျမ်းမျှယူခြင်းက ကျပန်းတုန်ခါမှုများကို အချင်းချင်း ဖျက်သိမ်းစေသည်။ Independent ဖြစ်လျှင် ပျမ်းမျှ၏ variance သည် $\sigma^2 / N$ ဖြစ်သည်။ လက်တွေ့တွင် model များ correlated ဖြစ်သဖြင့် လျှော့ချမှု ယင်းထက် နည်းသော်လည်း သိသာသည်။

## Technical review notes

- **စစ်ဆေးခဲ့သည့်အချက်များ —** Decomposition ဖော်မြူလာ၊ variable အဓိပ္ပာယ်များ၊ $f(x) = \sin(1.5x) + 0.5x$၊ `n_samples=30`၊ `noise_std=0.5`၊ `x_range=(-3, 3)`၊ bootstrap ၂၀၀၊ alphas list၊ sizes list တို့ကို SOURCE.md အတိုင်း တိုက်ဆိုင်စစ်ဆေးထားသည်။ Lab ၏ identity assert သည် total = bias² + variance ကို 1e-9 အတွင်း အတည်ပြုသည် (noise ကို test label မဟုတ်ဘဲ true function နှင့် နှိုင်းယှဉ်သောကြောင့် ခွဲခြမ်းမှုတွင် noise term မပါဝင်ပါ။ Noisy label နှင့် နှိုင်းယှဉ်လျှင် $\sigma^2 = 0.25$ ထပ်ပေါင်းရမည်)။
- **သမိုင်းအချက်များ —** Geman/Bienenstock/Doursat (1992)၊ ESL (2001)၊ Hoerl & Kennard (1970)၊ Tibshirani (1996)၊ Breiman bagging (1996) တို့သည် အသိအမှတ်ပြုထားသော အချက်များ ဖြစ်သည်။ SOURCE.md ကိုယ်တိုင်တွင် သမိုင်းအပိုင်း သီးသန့် မပါဝင်သဖြင့် ဤအချက်များကို well-established literature မှ ဖြည့်စွက်ထားသည်။ Belkin et al. (arXiv:1812.11118) နှင့် Nakkiran et al. (arXiv:1912.02292) ကို SOURCE ၏ Further Reading အတိုင်း ကိုးကားထားသည်။
- **ပြင်ဆင်ထားပုံ —** Lab exercise_1 တွင် SOURCE ၏ degree 15 အစား degree 5 ကို decomposition အတွက် သုံးထားသည်။ အကြောင်းရင်းမှာ unregularized degree-15 fit သည် fixed grid ၏ အစွန်းများ၌ variance အလွန်ကြီးမားလွန်း၍ bias/variance နှိုင်းယှဉ်ချက်ကို ဖုံးကွယ်သွားသောကြောင့် ဖြစ်သည်။ Degree 15 ၏ overfitting ကို exercise_2 (degree sweep) နှင့် exercise_3 (ridge path) တွင် ဆက်လက် ပြသထားသည်။ ထို့ပြင် lab ၏ polynomial fit သည် numerical conditioning အတွက် $u = x/3$ scaling သုံးပြီး `lam=1e-8` jitter ဖြင့် SOURCE ၏ `lstsq` branch ကို အစားထိုးထားသည် — သင်္ချာသဘောတရား မပြောင်းလဲပါ။
- **မသေချာသေးသည့်နေရာ —** Double descent ၏ implicit regularization ရှင်းလင်းချက်သည် သုတေသန နယ်ပယ်တွင် ဆက်လက် ဆွေးနွေးဆဲ ဖြစ်ပြီး ဤနေရာတွင် SOURCE ၏ ရှင်းလင်းချက်အတိုင်းသာ တင်ပြထားသည်။
- **Further Reading —** [Elements of Statistical Learning, Ch. 7](https://hastie.su.domains/ElemStatLearn/) · [Belkin et al. 2019](https://arxiv.org/abs/1812.11118) · [Nakkiran et al. 2019](https://arxiv.org/abs/1912.02292) · [Fortmann-Roe: Understanding the Bias-Variance Tradeoff](http://scott.fortmann-roe.com/docs/BiasVariance.html)။ SOURCE ၏ Exercises ၅ ခု (noise_std=0 စမ်းသပ်ခြင်း၊ n=300 တိုးခြင်း၊ lambda sweep၊ sin(x) သို့ ပြောင်းခြင်း၊ bagging wrapper) ကို lab ၏ extension အဖြစ် ဆက်လုပ်နိုင်သည်။
