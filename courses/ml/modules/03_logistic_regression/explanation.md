# Logistic Regression — Classification ၏အခြေခံ

## ဇာတ်လမ်းအစ

ဆေးရုံတစ်ရုံ၏ ဓာတ်ခွဲခန်းတွင် ဆရာဝန်တစ်ဦးသည် အကျိတ် (tumor) ၏ အရွယ်အစားကို တိုင်းတာပြီး ၎င်းသည် malignant (အန္တရာယ်ရှိသော အမျိုးအစား) ဖြစ်နိုင်ချေကို ခန့်မှန်းလိုသည်။ လက်ထောက်က [Module 02](../02_linear_regression/explanation.md) တွင် သင်ခဲ့သော linear regression ကို အသုံးပြု၍ model တစ်ခု တည်ဆောက်ခဲ့သည်။ သို့သော် ထို model ၏ output သည် `0.3`၊ `1.7`၊ `-0.5` ကဲ့သို့သော ကိန်းများ ဖြစ်နေသည်။ `1.7` သည် အလွန်အန္တရာယ်ရှိသည်ဟု အဓိပ္ပာယ်ရသလော။ `-0.5` သည် အလွန်ဘေးကင်းသည်ဟု ဆိုလိုသလော။ Linear regression ၏ output တွင် အကန့်အသတ် မရှိသဖြင့် yes/no မေးခွန်းအတွက် တိုက်ရိုက် အသုံးမပြုနိုင်ပေ။

Classification (အတန်းအစား ခွဲခြားခြင်း) အတွက် လိုအပ်သည်မှာ `0` နှင့် `1` ကြားရှိ probability (ဖြစ်တန်စွမ်း) နှင့် ရှင်းလင်းသော ဆုံးဖြတ်ချက် ဖြစ်သည်။ Logistic regression သည် ဤပြဿနာကို ဖြေရှင်းပေးသည် — linear combination `wx + b` ကိုပင် သုံးသော်လည်း sigmoid function ဖြတ်သန်းပြီးနောက် output သည် (0, 1) အတွင်း ရောက်သွားသည်။ Threshold (များသောအားဖြင့် `0.5`) သတ်မှတ်၍ ဆုံးဖြတ်ချက် ချမှတ်နိုင်သည်။ အမည်တွင် regression ပါသော်လည်း logistic regression သည် classification algorithm ဖြစ်သည်။ အမည်သည် ၎င်းအသုံးပြုသော logistic (sigmoid) function မှ ဆင်းသက်လာခြင်း ဖြစ်သည်။

ဤ module ၏ သင်ယူမှု ရည်မှန်းချက်များမှာ — sigmoid နှင့် binary cross-entropy Loss (ဆုံးရှုံးမှု) ကို သုံး၍ logistic regression ကို သုညမှ ရေးနိုင်ခြင်း၊ confusion matrix, precision, recall, F1 ကို တွက်၍ အဓိပ္ပာယ်ဖွင့်နိုင်ခြင်း၊ classification အတွက် MSE ဘာကြောင့် မသင့်တော်ကြောင်း ရှင်းပြနိုင်ခြင်း၊ softmax ဖြင့် multi-class model တည်ဆောက်နိုင်ခြင်းတို့ ဖြစ်သည်။

## သမိုင်းနောက်ခံ

Logistic function ကို ပြင်သစ်သင်္ချာပညာရှင် Pierre François Verhulst က ၁၈၃၈ ခုနှစ်ဝန်းကျင်တွင် လူဦးရေ တိုးတက်မှုကို ပုံဖော်ရန် စတင် အသုံးပြုခဲ့သည်။ လူဦးရေသည် အရင်းအမြစ် ကန့်သတ်ချက်ကြောင့် အဆမတန် မတိုးဘဲ S ပုံသဏ္ဌာန် မျဉ်းကွေးအတိုင်း တိုးပွားသည်ဟု ယင်းက ဖော်ပြသည်။ "Logistic" ဟူသော အမည်ကို Verhulst ကိုယ်တိုင် ပေးခဲ့ခြင်း ဖြစ်သည်။

၁၉၄၄ ခုနှစ်တွင် Joseph Berkson က log-odds ကို ကိုယ်စားပြုသော "logit" ဟူသော ဝေါဟာရကို မိတ်ဆက်ခဲ့ပြီး၊ ၁၉၅၈ ခုနှစ်တွင် David Cox က "The regression analysis of binary sequences" စာတမ်းဖြင့် binary outcome များအတွက် logistic regression ကို စနစ်တကျ ဖော်ထုတ်ခဲ့သည်။ ထို့နောက် ဆေးဘက်ဆိုင်ရာ သုတေသနနှင့် စီးပွားရေး ပညာရပ်များတွင် logistic regression သည် စံနည်းလမ်းတစ်ခု ဖြစ်လာခဲ့သည်။ ယနေ့ Machine Learning (စက်သင်ယူမှု — data မှ pattern ကို အလိုအလျောက် သင်ယူသော နည်းပညာ) တွင် ၎င်းသည် classification ၏ baseline model အဖြစ်နှင့် neural network ၏ output layer အခြေခံအဖြစ် ဆက်လက် တည်ရှိနေသည်။ (မှတ်ချက် — SOURCE.md တွင် သမိုင်းအပိုင်း မပါရှိသဖြင့် အထက်ပါ အချက်များသည် ကျယ်ပြန့်စွာ အသိအမှတ်ပြုထားသော သမိုင်းအချက်များ ဖြစ်သည်။)

## အခြေခံသဘောတရား

### Linear regression သည် classification အတွက် ဘာကြောင့် မအောင်မြင်သနည်း (Why Linear Regression Fails)

Study hours အလိုက် pass/fail (1/0) ကို ခန့်မှန်းသည်ဟု ဆိုကြပါစို့ —

```text
hours:  1   2   3   4   5   6   7   8   9   10
actual: 0   0   0   0   1   1   1   1   1   1
```

Linear fit တစ်ခုသည် hour 1 တွင် `-0.2`၊ hour 10 တွင် `1.3` ကဲ့သို့ တန်ဖိုးများ ထုတ်နိုင်သည်။ ဤတန်ဖိုးများသည် probability မဟုတ်ပေ — `0` အောက်နှင့် `1` အထက် ရောက်နေသည်။ ထို့ထက်ဆိုးသည်မှာ နာရီ ၅၀ စာဖတ်သူ outlier တစ်ဦးတည်းက မျဉ်းတစ်ကြောင်းလုံးကို ဆွဲယူသွားနိုင်ပြီး လူတိုင်း၏ prediction ကို ပြောင်းလဲစေနိုင်သည်။ Classification အတွက် လိုအပ်သော function ၏ ဂုဏ်သတ္တိများမှာ — (၁) output သည် 0 နှင့် 1 ကြား ဖြစ်ရမည်၊ (၂) boundary အနီးတွင် ပြတ်သားသော အကူးအပြောင်း ရှိရမည်၊ (၃) boundary နှင့် ဝေးသော outlier များကြောင့် ပုံပျက်ခြင်း မရှိရမည်။

### Sigmoid function

Sigmoid function သည် ဤဂုဏ်သတ္တိများကို ပြည့်မီစေသည် —

```math
\sigma(z) = \frac{1}{1 + e^{-z}}
```

ဤတွင် `z` သည် မည်သည့် real number မဆို ဖြစ်နိုင်ပြီး `e` သည် natural logarithm ၏ base ဖြစ်သည်။ ဂုဏ်သတ္တိများ —

- `z` ကြီးမား၍ positive ဖြစ်လျှင် `σ(z)` သည် `1` သို့ ချဉ်းကပ်သည်။
- `z` ကြီးမား၍ negative ဖြစ်လျှင် `σ(z)` သည် `0` သို့ ချဉ်းကပ်သည်။
- `z = 0` တွင် `σ(z) = 0.5` ဖြစ်သည်။
- Output သည် အမြဲတမ်း `0` နှင့် `1` ကြားတွင် ရှိသည်။
- Function သည် နေရာတိုင်းတွင် smooth ဖြစ်ပြီး differentiable ဖြစ်သည်။

Derivative တွင် အသုံးဝင်သော ပုံစံရှိသည် — `σ'(z) = σ(z)(1 − σ(z))`။ ဤဂုဏ်သတ္တိကြောင့် gradient တွက်ချက်မှုသည် လွယ်ကူ ထိရောက်သည်။

![sigmoid curve](../../images/ch03_sigmoid.svg)

*Figure — sigmoid မျဉ်းကွေးသည် မည်သည့် z ကိုမဆို (0, 1) အတွင်း ဖိသိပ်ပေးပုံ။ z = 0 တွင် output 0.5 ဖြစ်သည်။*

### Logistic regression = linear model + sigmoid

Model သည် linear regression ကဲ့သို့ `z = wx + b` ကို တွက်ပြီး sigmoid ဖြတ်သန်းသည်။ ဤတွင် `w` သည် Weight (အလေးချိန်တန်ဖိုး — feature တစ်ခုချင်း၏ လွှမ်းမိုးမှု)၊ `x` သည် input feature၊ `b` သည် bias ဖြစ်သည်။

**Figure 1 — Logistic regression ၏ prediction လမ်းကြောင်း**

```mermaid
flowchart LR
    X[Input features x] --> L["Linear: z = wx + b"]
    L --> S["Sigmoid: p = 1/(1+e^-z)"]
    S --> D{"p >= 0.5?"}
    D -->|Yes| P[Predict 1]
    D -->|No| N[Predict 0]
```

**ပုံရှင်းလင်းချက် (Figure 1):** Input feature များသည် linear အဆင့်တွင် score `z` အဖြစ် ပေါင်းစပ်ခံရသည်။ Sigmoid က ထို score ကို probability `p` အဖြစ် ပြောင်းလဲပေးသည်။ နောက်ဆုံးအဆင့်တွင် threshold `0.5` နှင့် နှိုင်းယှဉ်၍ class 1 သို့မဟုတ် class 0 ဟု ဆုံးဖြတ်သည်။ Output `p` ကို `P(y=1|x)` — input `x` သည် class 1 ဖြစ်နိုင်ချေ — အဖြစ် အဓိပ္ပာယ်ဖွင့်သည်။ Decision boundary သည် `wx + b = 0` ဖြစ်သော နေရာဖြစ်ပြီး ထိုနေရာတွင် sigmoid output သည် အတိအကျ `0.5` ဖြစ်သည်။

### Binary cross-entropy Loss (ဆုံးရှုံးမှု)

Logistic regression အတွက် MSE ကို မသုံးနိုင်ပေ။ Sigmoid နှင့် MSE ပေါင်းလျှင် local minimum များစွာပါသော non-convex cost surface ဖြစ်လာသည်။ ထို့ကြောင့် binary cross-entropy (log loss) ကို သုံးရမည် —

```math
\text{Loss} = -\frac{1}{n} \sum \left( y \log(p) + (1-y) \log(1-p) \right)
```

ဤတွင် `n` သည် sample အရေအတွက်၊ `y` သည် အမှန်တကယ် label (0 သို့မဟုတ် 1)၊ `p` သည် model ၏ probability output ဖြစ်သည်။ အလုပ်လုပ်ပုံ —

- `y=1` ဖြစ်ပြီး `p` သည် `1` နှင့် နီးလျှင် loss သည် `0` နီးပါး ဖြစ်သည် (မှန်ကန်၍ ကုန်ကျစရိတ် နည်းသည်)။
- `y=1` ဖြစ်ပြီး `p` သည် `0` နှင့် နီးလျှင် loss သည် အလွန်ကြီးမားသည် (မှားယွင်း၍ ပြင်းထန်စွာ အပြစ်ပေးခံရသည်)။
- `y=0` ဖြစ်ပြီး `p` သည် `0` နှင့် နီးလျှင် loss သည် `0` နီးပါး ဖြစ်သည်။
- `y=0` ဖြစ်ပြီး `p` သည် `1` နှင့် နီးလျှင် loss သည် အလွန်ကြီးမားသည်။

ဤ Loss function သည် logistic regression အတွက် convex ဖြစ်သဖြင့် local minimum တိုင်းသည် global minimum ဖြစ်ပြီး gradient descent သည် ဆိုးရွားသော အဖြေတွင် ပိတ်မိခြင်း မရှိပေ။ သို့သော် perfectly separable data ပေါ်တွင် weight များ ကြီးထွားလာသည်နှင့်အမျှ loss သည် ဆက်လက် ကျဆင်းနေသဖြင့် finite minimum မရှိပေ။ L2 regularization က ဤပြဿနာကို ဖြေရှင်းပေးပြီး minimum ကို unique ဖြစ်စေသည်။

### Gradient descent ဖြင့် သင်ယူခြင်း

Sigmoid နှင့် binary cross-entropy ပေါင်းစပ်မှု၏ gradient သည် သန့်ရှင်းသော ပုံစံရှိသည် —

```math
\begin{aligned}
\frac{\partial L}{\partial w} &= \frac{1}{n} \sum (p - y) \, x \\
\frac{\partial L}{\partial b} &= \frac{1}{n} \sum (p - y)
\end{aligned}
```

ဤတွင် `L` သည် Loss၊ `p − y` သည် prediction error ဖြစ်သည်။ ပုံစံသည် linear regression ၏ gradient နှင့် တူညီနေသည်။ ကွာခြားချက်မှာ `p = σ(wx + b)` ဖြစ်ခြင်းသာ ဖြစ်သည် — sigmoid က nonlinearity ထည့်ပေးသော်လည်း update rule မပြောင်းလဲပေ။

**Figure 2 — Logistic regression training loop**

```mermaid
flowchart TD
    A[Initialize w=0, b=0] --> B["Forward pass: z = wx+b, p = sigmoid(z)"]
    B --> C[Compute loss: binary cross-entropy]
    C --> D["Gradients: dw = (1/n) * sum((p-y)*x)"]
    D --> E[Update: w = w - lr*dw, b = b - lr*db]
    E --> F{Converged?}
    F -->|No| B
    F -->|Yes| G[Model trained]
```

**ပုံရှင်းလင်းချက် (Figure 2):** Weight နှင့် bias ကို သုညမှ စတင်သည်။ Forward pass တွင် probability များ တွက်ပြီး Loss ကို တိုင်းတာသည်။ Gradient က Loss လျှော့ချမည့် ဦးတည်ချက်ကို ညွှန်ပြသဖြင့် learning rate `lr` ဖြင့် ချိန်ညှီ၍ parameter များကို update လုပ်သည်။ Loss သည် ထပ်မံ မကျဆင်းတော့သည့်အခါ သင်ယူမှု ပြီးဆုံးသည်။ Convex ဖြစ်သောကြောင့် ဤ loop သည် global minimum ဆီသို့သာ ဦးတည်သည်။

### Decision boundary

Feature နှစ်ခုပါသော 2D input အတွက် decision boundary သည် အောက်ပါ မျဉ်းဖြစ်သည် —

```math
w_1 x_1 + w_2 x_2 + b = 0
```

`w1, w2` သည် feature တစ်ခုချင်း၏ Weight၊ `x1, x2` သည် feature တန်ဖိုးများ၊ `b` သည် bias ဖြစ်သည်။ မျဉ်း၏ တစ်ဖက်ရှိ point များကို class 1၊ အခြားတစ်ဖက်ကို class 0 ဟု ခွဲခြားသည်။ Logistic regression သည် အမြဲတမ်း linear decision boundary ကိုသာ ထုတ်ပေးသည်။ ကွေးသော boundary လိုအပ်လျှင် polynomial feature (`x1², x2², x1x2`) ထည့်ခြင်း သို့မဟုတ် nonlinear model သုံးခြင်း ပြုလုပ်ရမည်။

### Softmax ဖြင့် multi-class classification

Binary logistic regression သည် class နှစ်ခုအတွက်သာ ဖြစ်သည်။ Class `k` ခုအတွက် softmax function ကို သုံးရသည် —

```math
\text{softmax}(z_i) = \frac{e^{z_i}}{\sum_j e^{z_j}}
```

`z_i` သည် class `i` ၏ score ဖြစ်ပြီး class တစ်ခုချင်းစီတွင် မိမိကိုယ်ပိုင် Weight vector ရှိသည်။ Softmax က score များကို ပေါင်းလဒ် `1` ဖြစ်သော probability များအဖြစ် ပြောင်းလဲပေးပြီး အမြင့်ဆုံး probability ရှိသော class ကို prediction အဖြစ် ရွေးသည်။ Loss function သည် categorical cross-entropy ဖြစ်လာသည် —

```math
\text{Loss} = -\frac{1}{n} \sum \sum_k y_k \log(p_k)
```

ဤတွင် `y_k` သည် true class အတွက် `1`၊ အခြား class များအတွက် `0` ဖြစ်သည် (one-hot encoding — class ကို binary vector အဖြစ် ကိုယ်စားပြုခြင်း)။ လက်တွေ့တွင် `exp` overflow မရှောင်နိုင်သဖြင့် score များထဲမှ အမြင့်ဆုံးကို နုတ်ပြီးမှ exponent ယူသော numerically stable ပုံစံကို သုံးရမည်။

### Evaluation metrics — တိုင်းတာမှုများ

Accuracy တစ်ခုတည်းဖြင့် မလုံလောက်ပေ။ Negative 95%၊ positive 5% ရှိသော dataset တွင် အမြဲတမ်း negative ဟု ခန့်မှန်းသော model သည် accuracy 95% ရသော်လည်း အသုံးမဝင်ပေ။ ဤသည်မှာ Imbalanced Data (class အချိုးအစား မညီမျှသော data) ၏ ထောင်ချောက် ဖြစ်သည်။

**Confusion matrix** —

| | Predicted Positive | Predicted Negative |
|---|---|---|
| Actually Positive | True Positive (TP) | False Negative (FN) |
| Actually Negative | False Positive (FP) | True Negative (TN) |

**Precision** — positive ဟု ခန့်မှန်းထားသည်များထဲမှ အမှန်တကယ် positive ဖြစ်သော အချိုး —

```math
\text{Precision} = \frac{TP}{TP + FP}
```

**Recall** (sensitivity) — အမှန်တကယ် positive များထဲမှ ဖမ်းမိသော အချိုး —

```math
\text{Recall} = \frac{TP}{TP + FN}
```

**F1 score** — precision နှင့် recall ၏ harmonic mean —

```math
F_1 = 2 \cdot \frac{\text{Precision} \cdot \text{Recall}}{\text{Precision} + \text{Recall}}
```

ဦးစားပေးရမည့် အခြေအနေများ — false positive ကုန်ကျစရိတ်ကြီးလျှင် (spam filter — တရားဝင် email ကို ပိတ်ဆို့မိခြင်း) precision ကို ဦးစားပေးရမည်။ False negative ကုန်ကျစရိတ်ကြီးလျှင် (ကင်ဆာ စစ်ဆေးခြင်း — အကျိတ်ကို လွတ်သွားခြင်း) recall ကို ဦးစားပေးရမည်။ မျှတသော metric တစ်ခုတည်း လိုလျှင် F1 ကို သုံးရမည်။

### Build It — သုညမှ တည်ဆောက်ခြင်း အဆင့် ၆ ဆင့်

Source lesson ၏ Build It အပိုင်းသည် အောက်ပါ အဆင့်များဖြင့် ဖွဲ့စည်းထားသည် —

1. **Sigmoid function နှင့် data generation** — numerically stable sigmoid (`z` ကို ±500 အတွင်း clamp) ရေးပြီး class 0 center (2, 2)၊ class 1 center (5, 5) ရှိ Gaussian sample ၂၀၀ ခုကို seed 42 ဖြင့် ထုတ်သည်။
2. **Logistic regression from scratch** — `LogisticRegression` class တွင် `predict_proba`, `predict`, `compute_loss`, `fit`, `accuracy` method များ ပါဝင်သည်။ 80/20 train/test split ဖြင့် learning rate 0.1, epoch ၁၀၀၀ သင်ယူသည်။
3. **Confusion matrix နှင့် metrics** — TP/TN/FP/FN ကို ရေတွက်ပြီး accuracy, precision, recall, F1 ကို သုညမှ တွက်သည်။
4. **Decision boundary analysis** — `w1*x1 + w2*x2 + b = 0` မျဉ်းကို ထုတ်ပြပြီး boundary အနီးရှိ point များ၏ probability ကို စစ်ဆေးသည်။
5. **Multi-class softmax** — center (1, 1), (5, 1), (3, 5) ရှိ class ၃ ခု၊ class တစ်ခုလျှင် sample ၅၀ ဖြင့် softmax regression ကို သင်ယူသည်။
6. **Threshold tuning** — threshold 0.3, 0.4, 0.5, 0.6, 0.7 တို့တွင် metrics ဇယား ထုတ်၍ precision/recall tradeoff ကို လေ့လာသည်။

### Use It နှင့် Ship It

Scikit-learn ၏ `LogisticRegression` သည် တူညီသော decision boundary နှင့် metrics ကို ထုတ်ပေးသည်။ Library က solver option များ (liblinear, lbfgs, saga)၊ automatic regularization၊ multi-class strategy များ (one-vs-rest, multinomial) နှင့် numerical stability optimization များ ထပ်ပေါင်းပေးသည်။ Ship It အပိုင်းအရ ဤ lesson သည် `code/logistic_regression.py` (Python) နှင့် `code/main.rs` (Rust, stdlib only — `rustc --edition 2021 code/main.rs && ./main` ဖြင့် run) တို့ကို ထုတ်ပေးသည်။

### Exercises နှင့် Key Terms (source ၏ တိုးချဲ့လေ့ကျင့်ခန်းများ)

Source lesson ၏ exercise များမှာ — (၁) linearly separable မဟုတ်သော data (concentric circles) တွင် logistic regression ကျရှုံးပုံကို ပြပြီး polynomial feature ထည့်၍ accuracy တိုးတက်ကြောင်း ပြရန်၊ (၂) 3-class softmax model အတွက် per-class precision/recall တွက်၍ အခက်ခဲဆုံး class ရှာရန်၊ (၃) threshold ၁၀၀ ဖြင့် ROC curve ဆွဲပြီး trapezoidal rule ဖြင့် AUC တွက်ရန် ဖြစ်သည်။ Key terms အားလုံးကို [vocabulary.md](vocabulary.md) တွင် စုစည်းထားသည်။

## နည်းလမ်း နှိုင်းယှဉ်ချက်

| နည်းလမ်း | အသုံးချမှု | အားသာချက် | အားနည်းချက် |
|---|---|---|---|
| Linear regression + threshold | Regression တန်ဖိုးကို အတင်းအကျပ် 0/1 ဖြတ်ခြင်း | ရေးရ လွယ်ကူသည် | Output သည် probability မဟုတ်၊ outlier ကြောင့် မျဉ်းရွေ့သည်၊ non-convex ပြဿနာ |
| Logistic regression (binary) | Yes/no ဆုံးဖြတ်ချက်၊ probability လိုအပ်သော task | Convex Loss၊ calibrated probability၊ interpretable Weight | Linear boundary သာ၊ feature engineering လိုအပ် |
| Softmax regression (multi-class) | Class ၃ ခုနှင့်အထက် ခွဲခြားခြင်း | Probability ပေါင်းလဒ် 1၊ class အားလုံး တစ်ပြိုင်နက် သင်ယူ | Class များပြားလျှင် parameter များပြား၊ stable implementation လိုအပ် |
| Logistic regression + polynomial features | ကွေးသော boundary လိုအပ်သည့် 2D ပြဿနာ | Nonlinear boundary ရနိုင်သည် | Overfitting (training data ကို လွန်ကဲစွာ အလွတ်ကျက်၍ data အသစ်တွင် ညံ့ဖျင်းခြင်း) အန္တရာယ် တိုးလာသည် |

## AI နှင့် ဆက်စပ်မှု (AI Connection)

ယနေ့ ဉာဏ်ရည်တု (Artificial Intelligence) system များတွင် logistic regression ၏ အယူအဆများသည် နေရာတိုင်း၌ ရှိနေသည်။ Neural network ၏ binary output layer သည် sigmoid + cross-entropy ပင် ဖြစ်ပြီး multi-class output layer သည် softmax + categorical cross-entropy ဖြစ်သည်။ LLM ၏ next-token prediction သည် vocabulary တစ်ခုလုံးအပေါ် softmax ဖြန့်ဖြူးမှု ဖြစ်သည်။ Model monitoring တွင် calibrated probability သည် အရေးကြီးသည် — probability 0.9 ဟု ပြောသော prediction များ၏ 90% ခန့် မှန်ကန်နေခြင်း ရှိမရှိကို စစ်ဆေးရပြီး drift ဖြစ်ပေါ်လာလျှင် threshold ပြန်ညှိရသည်။ Feature store မှ feature များသည် logistic regression ကဲ့သို့ interpretable model ၏ Weight များဖြင့် တိုက်ရိုက် အဓိပ္ပာယ်ဖွင့်နိုင်သဖြင့် credit scoring, fraud detection, churn prediction ကဲ့သို့ regulated လုပ်ငန်းများတွင် ယနေ့တိုင် ပထမရွေးချယ်မှု ဖြစ်နေသည်။ Agent tool calling တွင်လည်း "ဤ tool ကို ခေါ်သင့်/မခေါ်သင့်" binary ဆုံးဖြတ်ချက်ကို logistic-style classifier ဖြင့် စစ်ထုတ်လေ့ ရှိသည်။

## လက်တွေ့ဥပမာ

အောက်ပါ snippet သည် logistic regression ကို standard library ဖြင့် သုညမှ သင်ယူပြီး threshold tuning ပြုလုပ်သည်။ ဤသည်မှာ တကယ် run ထားသော code ဖြစ်သည် —

```python
import math
import random

def sigmoid(z):
    z = max(-500.0, min(500.0, z))
    return 1.0 / (1.0 + math.exp(-z))

def bce_loss(y, probs):
    total = 0.0
    for yi, p in zip(y, probs):
        p = max(1e-15, min(1 - 1e-15, p))
        total += yi * math.log(p) + (1 - yi) * math.log(1 - p)
    return -total / len(y)

rng = random.Random(42)
X, y = [], []
for _ in range(100):
    X.append([rng.gauss(2, 1), rng.gauss(2, 1)]); y.append(0)
for _ in range(100):
    X.append([rng.gauss(5, 1), rng.gauss(5, 1)]); y.append(1)
combined = list(zip(X, y)); rng.shuffle(combined)
X = [r for r, _ in combined]; y = [l for _, l in combined]

w = [0.0, 0.0]; b = 0.0; lr = 0.1; n = len(y)
for epoch in range(500):
    dw = [0.0, 0.0]; db = 0.0
    for i in range(n):
        p = sigmoid(w[0] * X[i][0] + w[1] * X[i][1] + b)
        err = p - y[i]
        dw[0] += err * X[i][0]; dw[1] += err * X[i][1]; db += err
    w[0] -= lr * dw[0] / n; w[1] -= lr * dw[1] / n; b -= lr * db / n

probs = [sigmoid(w[0] * x[0] + w[1] * x[1] + b) for x in X]
preds = [1 if p >= 0.5 else 0 for p in probs]
acc = sum(p == t for p, t in zip(preds, y)) / n
print(f"sigmoid(0) = {sigmoid(0):.4f}, sigmoid(2) = {sigmoid(2):.4f}, sigmoid(-2) = {sigmoid(-2):.4f}")
print(f"loss after 500 steps = {bce_loss(y, probs):.4f}")
print(f"weights = [{w[0]:.4f}, {w[1]:.4f}], bias = {b:.4f}")
print(f"train accuracy = {acc:.4f}")
for t in (0.3, 0.5, 0.7):
    pred_t = [1 if p >= t else 0 for p in probs]
    tp = sum(1 for a, c in zip(y, pred_t) if a == 1 and c == 1)
    fp = sum(1 for a, c in zip(y, pred_t) if a == 0 and c == 1)
    fn = sum(1 for a, c in zip(y, pred_t) if a == 1 and c == 0)
    prec = tp / (tp + fp) if tp + fp else 0.0
    rec = tp / (tp + fn) if tp + fn else 0.0
    print(f"threshold {t}: precision = {prec:.4f}, recall = {rec:.4f}")
```

တကယ် run ရလဒ် —

```text
sigmoid(0) = 0.5000, sigmoid(2) = 0.8808, sigmoid(-2) = 0.1192
loss after 500 steps = 0.1918
weights = [0.6436, 0.6560], bias = -4.2457
train accuracy = 0.9850
threshold 0.3: precision = 0.8000, recall = 1.0000
threshold 0.5: precision = 0.9802, recall = 0.9900
threshold 0.7: precision = 1.0000, recall = 0.9700
```

Threshold လျှော့လျှင် recall တိုးပြီး precision ကျဆင်းသည်။ Threshold မြှင့်လျှင် precision တိုးပြီး recall ကျဆင်းသည်။ ဤ tradeoff ကို နားလည်ခြင်းသည် production တွင် ဆုံးဖြတ်ချက် ချမှတ်ရာ၌ အခြေခံကျသည်။

## သတိထားရမည့်အချက်များ

- **MSE ကို sigmoid နှင့် မတွဲရ** — non-convex surface ဖြစ်လာပြီး gradient descent သည် local minimum တွင် ပိတ်မိနိုင်သည်။ Binary cross-entropy ကိုသာ သုံးရမည်။
- **Numerical stability** — `p` သည် 0 သို့မဟုတ် 1 နှင့် အလွန်နီးလျှင် `log(0)` ဖြစ်လာနိုင်သည်။ Probability ကို `1e-15` ဝန်းကျင်ဖြင့် clip လုပ်ခြင်း၊ sigmoid ၏ `z` ကို clamp လုပ်ခြင်း၊ softmax တွင် max score နုတ်ခြင်းတို့ မဖြစ်မနေ လိုအပ်သည်။
- **Accuracy ထောင်ချောက်** — Imbalanced Data တွင် accuracy မြင့်ခြင်းသည် model ကောင်းခြင်း မဟုတ်ပေ။ Precision, recall, F1 ကို အမြဲ တွဲဖက်ကြည့်ရမည်။
- **Threshold သည် 0.5 ပင် ဖြစ်စရာ မလို** — business cost အလိုက် 0.3 သို့မဟုတ် 0.7 သို့ ပြောင်းရမည်။ Validation data ပေါ်တွင်သာ threshold ရွေးချယ်ရမည် — test data ဖြင့် ရွေးလျှင် leakage ဖြစ်သည်။
- **Linear boundary ၏ ကန့်သတ်ချက်** — data သည် linearly separable မဟုတ်လျှင် accuracy နိမ့်နေမည်။ Polynomial feature သို့မဟုတ် nonlinear model လိုအပ်သည်။
- **Separable data တွင် weight မထိန်းချုပ်လျှင် ကြီးထွားနေမည်** — L2 regularization မပါလျှင် finite minimum မရှိပေ။ Scikit-learn က default အားဖြင့် regularization ထည့်ပေးသည်။
- **Feature scale** — scale ကွာခြားသော feature များသည် gradient descent ၏ convergence ကို နှေးစေသဖြင့် standardization ပြုလုပ်သင့်သည်။
- **Drift** — production တွင် data ဖြန့်ဖြူးမှု ပြောင်းလဲလာလျှင် (data drift) calibration နှင့် threshold ပျက်ယွင်းနိုင်သဖြင့် model monitoring လိုအပ်သည်။

## မိမိကိုယ်ကို စစ်ဆေးခြင်း

1. Logistic regression ၏ output ကို linear regression ၏ output ထက် classification အတွက် ပိုသင့်တော်စေသော အချက်သည် အဘယ်နည်း။
   **အဖြေ** — sigmoid က output ကို (0, 1) အတွင်း ဖိသိပ်ပေးသဖြင့် probability အဖြစ် အဓိပ္ပာယ်ဖွင့်နိုင်ပြီး boundary အနီးတွင်သာ ပြတ်သားသော အကူးအပြောင်း ရှိသည်။
2. `p = 0.5` ဖြစ်သော sample တစ်ခု၏ binary cross-entropy Loss သည် မည်မျှနည်း။
   **အဖြေ** — `−log(0.5) = ln 2 ≈ 0.6931` ဖြစ်သည်။ Label 0 ဖြစ်စေ 1 ဖြစ်စေ တူညီသည်။
3. Cancer screening တွင် precision နှင့် recall မည်သည်ကို ဦးစားပေးသင့်သနည်း။
   **အဖြေ** — recall ဖြစ်သည်။ အမှန်တကယ် ရောဂါရှိသူကို လွတ်သွားခြင်း (false negative) ၏ ကုန်ကျစရိတ်သည် false positive ထက် များစွာ ကြီးမားသောကြောင့် ဖြစ်သည်။
4. Logistic regression ၏ decision boundary သည် အဘယ်ကြောင့် မျဉ်းဖြောင့် ဖြစ်နေသနည်း။
   **အဖြေ** — boundary သည် `wx + b = 0` ဟူသော linear equation ဖြစ်သောကြောင့် ဖြစ်သည်။ Sigmoid သည် probability ကိုသာ ပုံဖော်ပြီး boundary ၏ ပုံသဏ္ဌာန်ကို မပြောင်းလဲစေပေ။

## Technical review notes

- SOURCE.md ၏ ဖော်မြူလာအားလုံး (sigmoid, BCE, gradient, softmax, categorical cross-entropy, precision/recall/F1) ကို မူရင်းအတိုင်း ထိန်းသိမ်းထားသည်။ ကိန်းဂဏန်းများ (center (2,2)/(5,5), sample ၂၀၀, lr 0.1, epoch ၁၀၀၀, threshold 0.3–0.7) သည်လည်း မူရင်းအတိုင်း ဖြစ်သည်။
- သမိုင်းအပိုင်းကို SOURCE.md တွင် မပါရှိသဖြင့် ထည့်သွင်းထားသည် — Verhulst (၁၈၃၈ ဝန်းကျင်, logistic function), Berkson (၁၉၄၄, "logit"), Cox (၁၉၅၈, binary regression စာတမ်း)။ ဤအချက်များသည် စံအသိအမှတ်ပြု သမိုင်းဖြစ်သော်လည်း Verhulst ၏ တိကျသော ပထမဆုံးထုတ်ဝေနှစ် (၁၈၃၈ နှင့် ၁၈၄၅ ကြား ကွဲလွဲမှုရှိသော) ကြောင့် "ဝန်းကျင်" ဟု ရေးထားသည်။
- Lab သည် brief ၏ lab plan (sigmoid_and_logloss, logistic_gradient_step, train_logistic_separable, decision_boundary_threshold) အတိုင်း ရေးထားပြီး MODULE_SPEC ၏ lab အမည်ဟောင်းများနှင့် ကွဲပြားသည် — brief ကို ဦးစားပေးထားသည်။ MODULE_SPEC ၏ အနှစ်သာရ (BCE ln 2, separable accuracy ≥ 0.9, boundary, precision/recall) အားလုံး ဖုံးအုပ်ပြီး ဖြစ်သည်။
- `လက်တွေ့ဥပမာ` snippet နှင့် lab.py ကို ကိုယ်တိုင် run ပြီး ရလဒ်အစစ်များကိုသာ ကူးထည့်ထားသည်။ Snippet ၏ train accuracy 0.9850 သည် lab exercise_3 ၏ ရလဒ်နှင့် တူညီသည် (data generation တူညီသောကြောင့် ဖြစ်သည်)။
- SOURCE.md ၏ "F1 = balanced accuracy" ဟူသော အလွယ်ခေါ်ဝေါ်မှုသည် တိကျသော ဝေါဟာရ မဟုတ်ပေ — balanced accuracy သည် (sensitivity + specificity)/2 ဖြစ်ပြီး F1 နှင့် မတူပေ။ Vocabulary တွင် F1 ကို harmonic mean အဖြစ်သာ ဖော်ပြထားသည်။