# Module 02 — Linear Regression

## ဇာတ်လမ်းအစ

အိမ်ခြံမြေ အကျိုးဆောင်တစ်ဦးထံတွင် အိမ်အရွယ်အစားနှင့် ရောင်းချခဲ့သည့် ဈေးနှုန်းများ၏ data ရှိသည်။ အိမ်အသစ်တစ်လုံး၏ အရွယ်အစားကို ပေးလျှင် ဈေးနှုန်း ခန့်မှန်းပေးနိုင်ရန် လိုအပ်သည်။ Scatter plot ပေါ်တွင် မျက်စိဖြင့် မျဉ်းတစ်ကြောင်း ဆွဲကြည့်နိုင်သော်လည်း ထိုသို့လုပ်၍ မရပါ — မည်သည့် အရွယ်အစားမဆို ထည့်သွင်းလျှင် ဈေးနှုန်း ထွက်လာမည့် ဖော်မြူလာ လိုအပ်သည်။ Data နှင့် အကောင်းဆုံး ကိုက်ညီသော မျဉ်းဖြောင့်တစ်ကြောင်း လိုအပ်သည်။

Linear regression က ထိုမျဉ်းကို ပေးသည်။ ပိုအရေးကြီးသည်မှာ ၎င်းက ML training loop အပြည့်အစုံကို မိတ်ဆက်ပေးခြင်း ဖြစ်သည် — model သတ်မှတ်သည်၊ cost function သတ်မှတ်သည်၊ parameter များကို optimize လုပ်သည်။ ML algorithm တိုင်းသည် ဤ pattern အတိုင်း ဖြစ်သည်။ အရိုးရှင်းဆုံး case တွင် ကျွမ်းကျင်အောင် ကျင့်ထားလျှင် နေရာတိုင်းတွင် ဤ pattern ကို မှတ်မိလာမည်။ Demand forecasting၊ A/B test analysis၊ financial modeling တို့တွင် linear regression သည် production system များ၌ ယနေ့တိုင် အသုံးဝင်ပြီး regression task တိုင်း၏ baseline ဖြစ်သည်။

## သမိုင်းနောက်ခံ

Least squares နည်းလမ်း၏ အမြစ်သည် ၁၉ ရာစု အစောပိုင်း နက္ခတ္တဗေဒနှင့် မြေတိုင်းတာရေး ပြဿနာများမှ လာသည်။ Carl Friedrich Gauss က least squares နည်းလမ်းကို ၁၇၉၅ ခုနှစ်ဝန်းကျင်တွင် စတင် အသုံးပြုခဲ့ကြောင်း ကိုယ်တိုင် ပြောဆိုခဲ့ပြီး ၁၈၀၉ ခုနှစ်တွင် *Theoria motus corporum coelestium* ၌ ထုတ်ဝေခဲ့သည်။ Adrien-Marie Legendre က ၁၈၀၅ ခုနှစ်တွင် least squares ကို ပထမဆုံး ပုံနှိပ်ထုတ်ဝေခဲ့သည် — ဤဦးစားပေး အငြင်းပွားမှုသည် သိပ္ပံသမိုင်းတွင် ထင်ရှားသည်။ ဂြိုဟ်နှင့် ကြယ်များ၏ လမ်းကြောင်းကို တိုင်းတာမှု အမှားများကြားမှ ခန့်မှန်းရသည့် ပြဿနာက ဤနည်းလမ်းကို မွေးဖွားပေးခဲ့သည်။

"Regression" ဟူသော အမည်ကို Francis Galton က ၁၈၈၆ ခုနှစ်တွင် ပေးခဲ့သည် — မိဘနှင့် သားသမီး အရပ်အမောင်း ဆက်ဆံရေးကို လေ့လာရာတွင် သားသမီး၏ အရပ်သည် ပျမ်းမျှသို့ "regression to mediocrity" ဖြင့် ပြန်ဆုတ်လာကြောင်း တွေ့ရှိခဲ့ခြင်းမှ ဖြစ်သည်။ ယနေ့ "regression" သည် continuous တန်ဖိုး ခန့်မှန်းသည့် task အားလုံးကို ခေါ်ဆိုသည့် ဝေါဟာရ ဖြစ်လာသည်။ Gradient descent ၏ အမြစ်သည် ၁၈၄၇ ခုနှစ်တွင် Augustin-Louis Cauchy တင်ပြခဲ့သော steepest descent နည်းလမ်း ဖြစ်သည်။ ဤ module ၏ နည်းလမ်းများသည် ယနေ့ deep learning ၏ backpropagation နှင့် optimizer များ၏ တိုက်ရိုက် ဘိုးဘေးများ ဖြစ်သည်။

## အခြေခံသဘောတရား

### The Model

Linear regression သည် input ($x$) နှင့် output ($y$) ကြား linear ဆက်ဆံရေး ရှိသည်ဟု ယူဆသည် —

```math
y = wx + b
```

- `w` (weight/slope) — $x$ တစ်ယူနစ် တိုးလျှင် $y$ မည်မျှ ပြောင်းလဲသည်ကို ဖော်ပြသည်။ Weight (အလေးချိန်တန်ဖိုး — model ၏ သင်ယူရမည့် parameter) ဖြစ်သည်။
- `b` (bias/intercept) — $x = 0$ ဖြစ်ချိန်တွင် $y$ ၏ တန်ဖိုး ဖြစ်သည်။

Feature များစွာ ရှိလျှင် —

```math
y = w_1 x_1 + w_2 x_2 + \cdots + w_n x_n + b
```

Vector form အနေဖြင့် $y = w^T x + b$ ဖြစ်သည်။ ဤတွင် $w$ သည် weight vector၊ $x$ သည် feature vector၊ $n$ သည် feature အရေအတွက် ဖြစ်သည်။ ရည်မှန်းချက်မှာ training example အားလုံးအတွက် predicted $y$ ကို actual $y$ နှင့် အနီးဆုံးဖြစ်စေမည့် $w$ နှင့် $b$ တန်ဖိုးများကို ရှာရန် ဖြစ်သည်။

![Regression line fit](../../images/ch02_regression_line.svg)

*Figure — data point များကြားမှ အကောင်းဆုံး ဖြတ်သွားသော regression မျဉ်းဖြောင့်။*

### The Cost Function (Mean Squared Error)

"အနီးဆုံး" ကို မည်သို့ တိုင်းတာမည်နည်း။ Prediction များ မည်မျှ မှားနေသည်ကို ကိန်းတစ်ခုတည်းဖြင့် ဖမ်းယူရမည်။ အသုံးအများဆုံး ရွေးချယ်မှုမှာ Mean Squared Error (MSE — prediction error များ၏ squared ပျမ်းမျှ) ဖြစ်သည် —

```math
\text{MSE} = \frac{1}{n} \sum (y_{\text{predicted}} - y_{\text{actual}})^2
```

ဤတွင် $n$ သည် sample အရေအတွက်၊ $y_{\text{predicted}}$ သည် model ၏ ခန့်မှန်းတန်ဖိုး၊ $y_{\text{actual}}$ သည် အမှန်တကယ်တန်ဖိုး ဖြစ်သည်။ အဘယ်ကြောင့် square လုပ်သနည်း — အကြောင်းရင်း နှစ်ခု ရှိသည်။ ပထမ၊ error ကြီးကို error သေးထက် ပိုပြင်းထန်စွာ penalty ပေးသည် (error 10 သည် error 1 ထက် ၁၀ ဆ မဟုတ်ဘဲ ၁၀၀ ဆ ပိုဆိုးသည်)။ ဒုတိယ၊ squared function သည် နေရာတိုင်းတွင် smooth ဖြစ်ပြီး differentiable ဖြစ်သဖြင့် optimization လွယ်ကူသည်။

Cost function သည် surface တစ်ခု ဖန်တီးသည်။ Weight $w$ နှင့် bias $b$ တစ်ခုစီအတွက် MSE surface သည် ခွက်ပုံ (convex paraboloid) ဖြစ်သည်။ ခွက်၏ အောက်ဆုံးသည် MSE အနည်းဆုံးဖြစ်သည့် နေရာ ဖြစ်သည်။ Training ဆိုသည်မှာ ထိုအောက်ဆုံးကို ရှာခြင်း ဖြစ်သည်။ Loss (ဆုံးရှုံးမှု — prediction နှင့် အမှန်တကယ်တန်ဖိုး ကွာဟချက်ကို တိုင်းတာသော function) ဟူသော ဝေါဟာရသည် cost function နှင့် အဓိပ္ပာယ်တူ ဖြစ်သည်။

### Gradient Descent

Gradient descent သည် ခွက်၏ အောက်ဆုံးကို တောင်ဆင်းသကဲ့သို့ အဆင့်ဆင့် လှမ်းချခြင်းဖြင့် ရှာသည်။

**Figure 1 — Gradient descent training loop**

```mermaid
flowchart TD
    A[Initialize w and b randomly] --> B[Compute predictions: y_hat = wx + b]
    B --> C[Compute cost: MSE]
    C --> D[Compute gradients: dMSE/dw, dMSE/db]
    D --> E[Update parameters]
    E --> F{Cost low enough}
    F -->|No| B
    F -->|Yes| G[Done: optimal w and b found]
```

**ပုံရှင်းလင်းချက် (Figure 1):** Parameter များကို initialize လုပ်ပြီး prediction၊ cost၊ gradient တွက်ကာ parameter update လုပ်သည့် loop ဖြစ်သည်။
Gradient သည် parameter တစ်ခုချင်းအတွက် ဦးတည်ရာနှင့် လှမ်းရမည့် ပမာဏ နှစ်ခုလုံးကို ပြောပြသည်။
Cost လုံလောက်စွာ နိမ့်လာလျှင် loop မှ ထွက်ပြီး optimal $w$, $b$ ရရှိသည်။
ဤ loop သည် neural network training ၏ အခြေခံ ပုံစံအတိုင်း ဖြစ်သည်။

$\hat{y} = wx + b$ အတွက် MSE ၏ gradient များမှာ —

```math
\begin{aligned}
\frac{\partial \text{MSE}}{\partial w} &= \frac{2}{n} \sum (\hat{y} - y) \, x \\
\frac{\partial \text{MSE}}{\partial b} &= \frac{2}{n} \sum (\hat{y} - y)
\end{aligned}
```

ဤတွင် $\hat{y}$ သည် prediction၊ $y$ သည် actual target၊ $n$ သည် sample အရေအတွက် ဖြစ်သည်။ Update rule မှာ —

```math
\begin{aligned}
w &= w - \text{learning\_rate} \cdot \frac{\partial \text{MSE}}{\partial w} \\
b &= b - \text{learning\_rate} \cdot \frac{\partial \text{MSE}}{\partial b}
\end{aligned}
```

Learning rate (ခြေလှမ်းအရွယ် — parameter တစ်ခုချင်း မည်မျှ ပြောင်းလဲမည်ကို ထိန်းချုပ်သော scalar) သည် step size ကို ထိန်းချုပ်သည်။ ကြီးလွန်းလျှင် minimum ကို ကျော်လွန်ပြီး diverge ဖြစ်သည်။ သေးလွန်းလျှင် training အလွန်ကြာသည်။ ပုံမှန် စတင်တန်ဖိုးများမှာ 0.01, 0.001, 0.0001 ဖြစ်သည်။

### The Normal Equation (Closed-Form Solution)

Linear regression အတွက် iteration မလိုဘဲ optimal weight ကို တိုက်ရိုက်ပေးသော ဖော်မြူလာ ရှိသည် —

```math
w = (X^T X)^{-1} X^T y
```

ဤတွင် $X$ သည် design matrix (row တစ်ခုချင်းသည် sample တစ်ခု၊ column တစ်ခုချင်းသည် feature တစ်ခု — bias အတွက် ones column ထည့်ရသည်)၊ $y$ သည် target vector၊ $X^T$ သည် transpose၊ $(\cdot)^{-1}$ သည် matrix inverse ဖြစ်သည်။ Matrix တစ်ခု invert လုပ်ခြင်းဖြင့် $w$ ကို တစ်ဆင့်တည်း ဖြေရှင်းသည်။ Dataset သေးငယ်လျှင် အလွန်ကောင်းသည်။ Dataset ကြီးလျှင် (row သန်းပေါင်းများစွာ သို့မဟုတ် feature ထောင်ပေါင်းများစွာ) gradient descent ကို ပိုနှစ်သက်သည် — matrix inversion ၏ complexity သည် feature အရေအတွက်အလိုက် $O(n^3)$ ဖြစ်သောကြောင့် ဖြစ်သည်။

**Figure 2 — Normal equation နှင့် gradient descent ရွေးချယ်မှု လမ်းကြောင်း**

```mermaid
flowchart TD
    A[Linear regression problem] --> B{Feature count small}
    B -->|Yes, under a few hundred| C[Normal equation]
    C --> D[Build X^T X and X^T y]
    D --> E[Solve the linear system]
    E --> F[Exact weights in one shot]
    B -->|No, many features or rows| G[Gradient descent]
    G --> H[Iterate: gradient then update]
    H --> I{Converged}
    I -->|No| H
    I -->|Yes| J[Approximate optimal weights]
```

**ပုံရှင်းလင်းချက် (Figure 2):** Feature အရေအတွက် နည်းသော ပြဿနာတွင် normal equation လမ်းကြောင်းသည် linear system ကို တစ်ဆင့်တည်း ဖြေပြီး exact weight များကို ပေးသည်။
Feature များသော သို့မဟုတ် data ကြီးသော ပြဿနာတွင် gradient descent လမ်းကြောင်းသည် gradient တွက်ပြီး update လုပ်သည့် iteration ဖြင့် အနီးစပ်ဆုံး weight များကို ရှာသည်။
လမ်းကြောင်း နှစ်ခုလုံးသည် MSE အနည်းဆုံးဖြစ်စေသည့် တူညီသော ရည်မှန်းချက်သို့ ဦးတည်သည်။
ရွေးချယ်မှုသည် computational cost နှင့် dataset အရွယ်အစားအပေါ် မူတည်သည်။

### Multiple Linear Regression

Feature များစွာဖြင့် model သည် —

```math
y = w_1 x_1 + w_2 x_2 + \cdots + w_n x_n + b
```

ဖြစ်လာသည်။ အားလုံး အတူတူပင် အလုပ်လုပ်သည် — MSE သည် cost function၊ gradient descent သည် weight အားလုံးကို တစ်ပြိုင်နက် update လုပ်သည်။ ကွာခြားချက်မှာ မျဉ်းအစား hyperplane ကို fit လုပ်ခြင်း ဖြစ်သည်။

Feature scaling သည် ဤနေရာတွင် အရေးကြီးသည်။ Feature တစ်ခုက 0 မှ 1 အတွင်း၊ အခြားတစ်ခုက 0 မှ 1,000,000 အတွင်း ရှိလျှင် cost surface သည် ရှည်လျားကျဉ်းမြောင်းသွားပြီး gradient descent ဒုက္ခရောက်သည်။ Training မလုပ်မီ feature များကို standardize လုပ်ရမည် (mean နုတ်၊ standard deviation ဖြင့် စား)။

### Polynomial Regression

ဆက်ဆံရေးသည် linear မဟုတ်လျှင် မည်သို့လုပ်မည်နည်း။ Polynomial feature များ ဖန်တီးခြင်းဖြင့် linear regression ကိုပင် ဆက်သုံးနိုင်သည် —

```math
y = w_1 x + w_2 x^2 + w_3 x^3 + b
```

ဤသည်မှာ "linear" regression ပင် ဖြစ်သည် — model သည် weight များ ($w_1, w_2, w_3$) အလိုက် linear ဖြစ်သည်။ $x$ ၏ nonlinear feature များကို သုံးနေခြင်းသာ ဖြစ်သည်။ Degree မြင့်သော polynomial သည် curve ပိုရှုပ်ထွေးကို fit လုပ်နိုင်သော်လည်း Overfitting (training data ၏ noise ကို မှတ်သားပြီး data အသစ်တွင် ကျရှုံးခြင်း) ဖြစ်နိုင်ခြေ မြင့်သည်။ Point ၁၀ ခုရှိသော dataset တွင် degree-10 polynomial သည် point တိုင်းကို ဖြတ်သွားမည် ဖြစ်သော်လည်း data အသစ်တွင် ညံ့ဖျင်းစွာ ခန့်မှန်းမည်။

### R-Squared Score

MSE သည် မည်မျှ မှားနေသည်ကို ပြောသော်လည်း ဂဏန်းသည် $y$ ၏ scale အပေါ် မူတည်နေသည်။ R-squared ($R^2$) သည် scale-independent ဖြစ်သော တိုင်းတာမှုကို ပေးသည် —

```math
\begin{aligned}
R^2 &= 1 - \frac{\text{sum of squared residuals}}{\text{sum of squared deviations from mean}} \\
&= 1 - \frac{SS_{\text{res}}}{SS_{\text{tot}}}
\end{aligned}
```

ဤတွင် $SS_{\text{res}} = \sum (y - \hat{y})^2$ သည် residual များ၏ squared ပေါင်းလဒ်၊ $SS_{\text{tot}} = \sum (y - \bar{y})^2$ သည် mean $\bar{y}$ မှ ကွာဟချက်များ၏ squared ပေါင်းလဒ် ဖြစ်သည်။

- $R^2 = 1.0$ — prediction အပြည့်အဝ မှန်ကန်သည်
- $R^2 = 0.0$ — model သည် mean ကို အမြဲ ခန့်မှန်းခြင်းထက် မသာပါ
- $R^2 < 0.0$ — model သည် mean ခန့်မှန်းခြင်းထက်ပင် ဆိုးသည်

### Regularization Preview (Ridge Regression)

Feature များစွာ ရှိလျှင် model သည် weight ကြီးများ ပေးခြင်းဖြင့် overfit ဖြစ်နိုင်သည်။ Ridge regression (L2 regularization) သည် penalty တစ်ခု ထပ်ထည့်သည် —

```math
\text{Cost} = \text{MSE} + \lambda \sum w_i^2
```

ဤတွင် $\lambda$ သည် regularization strength ကို ထိန်းချုပ်သော hyperparameter၊ $w_i$ သည် feature $i$ ၏ weight ဖြစ်သည်။ Penalty term သည် weight ကြီးများကို တားဆီးသည်။ $\lambda$ မြင့်လေ weight သေးလေ၊ regularization များလေ ဖြစ်သည်။ အသေးစိတ်ကို နောက် module များတွင် လေ့လာရမည် — ယခုအဆင့်တွင် ၎င်းရှိကြောင်းနှင့် အဘယ်ကြောင့် အထောက်အကူဖြစ်ကြောင်း သိထားရမည်။

### Build It — Code အဆင့်ဆင့်

SOURCE.md ၏ Build It အပိုင်းတွင် အဆင့် ၆ ဆင့် ပါဝင်သည်။ **Step 1** — `random.seed(42)` ဖြင့် data ဖန်တီးသည်: `TRUE_W = 3.0`, `TRUE_B = 7.0`, `N_SAMPLES = 100`, `X = [random.uniform(0, 10) for _ in range(N_SAMPLES)]`, `y = [TRUE_W * x + TRUE_B + random.gauss(0, 2.0) for x in X]`။ **Step 2** — `LinearRegression` class (learning_rate=0.01 default) တွင် `predict`, `compute_cost`, `compute_gradients`, `fit` (epochs=1000), `r_squared` method များ ပါဝင်ပြီး gradient descent ဖြင့် train လုပ်သည်။ **Step 3** — `LinearRegressionNormal` class သည် covariance/variance ratio ဖြင့် closed-form ဖြေရှင်းသည် (`w = numerator / denominator`, `b = y_mean - w * x_mean`)။ **Step 4** — `MultipleLinearRegression` သည် house size, bedrooms, age feature သုံးခုဖြင့် price (`50 * size + 10000 * bedrooms - 1000 * age + 50000 + noise`) ကို fit လုပ်ပြီး standardize လုပ်ထားသည်။ **Step 5** — `PolynomialRegression` သည် degree 2 နှင့် degree 5 ကို `y = 0.5x^2 - 2x + 3 + noise` data ပေါ်တွင် နှိုင်းယှဉ်သည် — degree 2 သည် true curve ကို ကောင်းစွာ fit လုပ်ပြီး degree 5 သည် training data ကို အနည်းငယ် ပိုကောင်းစွာ fit လုပ်သော်လည်း overfitting အန္တရာယ် ရှိသည်။ **Step 6** — `RidgeRegression` သည် `alpha=0.1` ဖြင့် L2 penalty ထည့်ပြီး weight များ သေးငယ်သွားကြောင်း (shrunk toward zero) ပြသသည်။ Code အပြည့်အစုံကို SOURCE.md တွင် ဖတ်နိုင်သည်။ Lab ၏ exercise များသည် ဤအဆင့်များ၏ အနှစ်သာရကို သုညမှ ပြန်လည် အကောင်အထည်ဖော်သည်။

### Use It နှင့် Ship It

Production တွင် scikit-learn ၏ `LinearRegression`, `Ridge`, `PolynomialFeatures`, `StandardScaler` ကို သုံးသည် (SOURCE.md တွင် code အပြည့် ပါသည်)။ From-scratch implementation နှင့် scikit-learn သည် ရလဒ်တူညီသည် — ကွာခြားချက်မှာ scikit-learn က edge case၊ numerical stability၊ performance optimization များကို ကိုင်တွယ်ပေးခြင်း ဖြစ်သည်။ Production အတွက် library ကို သုံးရမည်၊ နားလည်ရန် from-scratch version ကို သုံးရမည်။ Ship It အဆင့်တွင် ဤ lesson သည် `outputs/skill-regression.md` — ပြဿနာအလိုက် regression approach ရွေးချယ်နည်း skill — ကို ထုတ်ပေးသည်။ Key Terms အပြည့်အစုံကို [vocabulary.md](vocabulary.md) တွင်၊ လေ့ကျင့်ခန်းများကို [exercise.md](exercise.md) တွင် ကြည့်ရမည်။ Further reading အတွက် ISLR (statlearning.com, chapters 3 နှင့် 6)၊ ESL (hastie.su.domains/ElemStatLearn)၊ Stanford CS229 lecture notes နှင့် scikit-learn linear model documentation တို့ကို အကြံပြုသည်။

## နည်းလမ်း နှိုင်းယှဉ်ချက်

| နည်းလမ်း | အသုံးချမှု | အားသာချက် | အားနည်းချက် |
|---|---|---|---|
| Gradient descent | Feature များစွာ / data ကြီးမားသော regression၊ iterative training လိုသည့် model အားလုံး | Feature အရေအတွက်အလိုက် scale ကောင်း၊ memory သက်သာ၊ mini-batch/SGD အဖြစ် တိုးချဲ့နိုင် | Learning rate ချိန်ညှိရ၊ iteration လို၊ convergence နှေးနိုင် |
| Normal equation | Feature နည်းသော (ရာဂဏန်းအောက်) သေးငယ်သည့် regression | Iteration မလို၊ hyperparameter မလို၊ exact solution တစ်ဆင့်တည်း | Matrix inversion $O(n^3)$၊ feature များလျှင် နှေး၊ singular matrix တွင် ကျရှုံး |
| Polynomial regression | Nonlinear ဆက်ဆံရေးကို linear framework ဖြင့် fit လုပ်ခြင်း | Linear math ကိုပင် သုံးနိုင်၊ curve fit နိုင် | Degree မြင့်လျှင် overfitting၊ feature scale ပြဿနာ ပိုဆိုး |
| Ridge regression | Feature များသော / collinear feature ရှိသော regression | Weight ကျုံ့စေပြီး overfitting လျှော့၊ numerical stability တိုး | $\lambda$ ချိန်ညှိရ၊ bias အနည်းငယ် ထပ်တိုး၊ weight ကို သုညအထိ မပို့ (L1 ကဲ့သို့ sparse မဖြစ်) |

## AI နှင့် ဆက်စပ်မှု (AI Connection)

Linear regression ၏ training loop သည် ယနေ့ ML system အားလုံး၏ အရိုးအစု ဖြစ်သည်။ Neural network တစ်ခု၏ layer တိုင်းသည် အခြေခံအားဖြင့် $y = Wx + b$ ပင် ဖြစ်ပြီး backpropagation သည် ဤ module တွင် တွက်ခဲ့သော partial derivative များကို chain rule ဖြင့် layer အားလုံးသို့ ဖြန့်ဝေခြင်း ဖြစ်သည်။ Production တွင် feature standardization သည် feature store ၏ transformation pipeline အဖြစ် စံပြုထားပြီး training-serving skew ကို ကာကွယ်ရန် train statistics ဖြင့်သာ transform လုပ်ရသည့် စည်းမျဉ်းသည် ဤ module ၏ scaling သင်ခန်းစာမှ တိုက်ရိုက် ဆင်းသက်လာသည်။ Model monitoring တွင် baseline regression model ၏ R² ကျဆင်းမှုသည် drift ၏ ပထမဆုံး သတိပေးချက် ဖြစ်လေ့ရှိသည်။ LLM evaluation တွင်လည်း score များကို scale-independent ဖြစ်အောင် တိုင်းတာရန်နှင့် baseline (mean predictor ကဲ့သို့) နှင့် နှိုင်းယှဉ်ရန် R² ၏ အတွေးအခေါ်ကို သုံးသည်။ Agent tool calling တွင် numerical prediction tool များ၏ အရည်အသွေးကို MSE နှင့် R² ဖြင့် စစ်ဆေးခြင်းသည် ဤ module ၏ metric များ၏ တိုက်ရိုက်အသုံးချမှု ဖြစ်သည်။

## လက်တွေ့ဥပမာ

အောက်ပါ snippet သည် SOURCE ၏ Build It Step 1–2 အတိုင်း `y = 3x + 7 + noise` data ကို gradient descent ဖြင့် fit လုပ်ခြင်း ဖြစ်သည် —

```python
import random

rng = random.Random(42)
TRUE_W, TRUE_B, N = 3.0, 7.0, 100
X = [rng.uniform(0, 10) for _ in range(N)]
y = [TRUE_W * x + TRUE_B + rng.gauss(0, 2.0) for x in X]

w, b, lr = 0.0, 0.0, 0.005
for epoch in range(1000):
    preds = [w * x + b for x in X]
    dw = (2 / N) * sum((p - t) * x for p, t, x in zip(preds, y, X))
    db = (2 / N) * sum(p - t for p, t in zip(preds, y))
    w -= lr * dw
    b -= lr * db

cost = sum((w * x + b - t) ** 2 for x, t in zip(X, y)) / N
y_mean = sum(y) / N
ss_res = sum((t - (w * x + b)) ** 2 for x, t in zip(X, y))
ss_tot = sum((t - y_mean) ** 2 for t in y)
r2 = 1 - ss_res / ss_tot
print(f"Learned: y = {w:.4f}x + {b:.4f}")
print(f"True:    y = {TRUE_W}x + {TRUE_B}")
print(f"Final MSE = {cost:.4f}")
print(f"R-squared = {r2:.4f}")
```

တကယ် run ရလဒ် —

```text
Learned: y = 3.1433x + 6.5432
True:    y = 3.0x + 7.0
Final MSE = 3.6976
R-squared = 0.9566
```

Learned weight 3.1433 သည် true 3.0 နှင့် နီးစပ်ပြီး bias 6.5432 သည် true 7.0 နှင့် နီးစပ်သည် — noise std 2.0 ကြောင့် ကွာဟချက် အနည်းငယ် ရှိခြင်းသည် ပုံမှန် ဖြစ်သည်။ MSE 3.6976 သည် noise variance (4.0) ဝန်းကျင်တွင် ရှိနေခြင်းက model သည် noise floor အထိ ဆင်းသက်ပြီးဖြစ်ကြောင်း ပြသသည်။

## သတိထားရမည့်အချက်များ

- **Learning rate ကြီးလွန်းခြင်း** — minimum ကို ကျော်လွန်ပြီး loss တက်ကာ diverge ဖြစ်သည်။ Lab ၏ exercise_3 တွင် lr 0.5 သည် step ၃ ဆင့်အတွင်း diverge ဖြစ်ကြောင်း ကိုယ်တိုင် တွေ့ရမည်။ Loss curve ကို အမြဲ စောင့်ကြည့်ရမည်။
- **Feature scaling မလုပ်ခြင်း** — scale ကွာသော feature များဖြင့် cost surface ရှည်လျားကျဉ်းမြောင်းသွားပြီး convergence အလွန်နှေးသည်။ Standardize လုပ်ပြီးမှ train ရမည်။
- **Scaling leakage** — scaler ကို train + test အားလုံးပေါ်တွင် fit လုပ်လျှင် test ၏ အချက်အလက် training ထဲ ဝင်သွားသည်။ Train ပေါ်တွင်သာ fit လုပ်ရမည် ([Module 18](../18_ml_pipelines/explanation.md))။
- **Polynomial degree မြင့်လွန်းခြင်း** — training R² တိုးသော်လည်း test R² ကျနိုင်သည်။ Overfitting ၏ လက္ခဏာ ဖြစ်သည် ([Module 13](../13_bias_variance/explanation.md))။
- **R² ကို training data ပေါ်တွင်သာ တွက်ခြင်း** — training R² သည် အမြဲ optimistic ဖြစ်သည်။ Held-out data ပေါ်တွင် တွက်မှ generalization ကို သိရမည်။
- **Normal equation ၏ singular matrix** — feature များ collinear ဖြစ်လျှင် သို့မဟုတ် sample ထက် feature များလျှင် $X^T X$ invert လုပ်၍ မရပါ။ Ridge က ဤပြဿနာကို ဖြေရှင်းပေးသည်။
- **Outlier ၏ လွှမ်းမိုးမှု** — MSE သည် error ကြီးကို squared penalty ပေးသဖြင့် outlier တစ်ခုတည်းက မျဉ်းတစ်ကြောင်းလုံးကို ဆွဲယူသွားနိုင်သည်။ လိုအပ်လျှင် MAE ကဲ့သို့ robust loss စဉ်းစားရမည်။

## မိမိကိုယ်ကို စစ်ဆေးခြင်း

1. **မေးခွန်း — MSE တွင် error ကို အဘယ်ကြောင့် square လုပ်သနည်း။**
   အဖြေ — Error ကြီးကို ပိုပြင်းထန်စွာ penalty ပေးရန်နှင့် function ကို နေရာတိုင်း smooth, differentiable ဖြစ်စေပြီး optimization လွယ်ကူစေရန် ဖြစ်သည်။
2. **မေးခွန်း — Learning rate ကြီးလွန်းလျှင် မည်သို့ဖြစ်သနည်း။**
   အဖြေ — Update step သည် minimum ကို ကျော်လွန်ပြီး loss တက်လာကာ diverge ဖြစ်သည်။ Lab exercise_3 တွင် lr 0.5 ဖြင့် ဤအဖြစ်ကို တွေ့ရသည်။
3. **မေးခွန်း — Normal equation ကို မည်သည့်အချိန်တွင် gradient descent ထက် ပိုသုံးသင့်သနည်း။**
   အဖြေ — Feature အရေအတွက် နည်းသော (ရာဂဏန်းအောက်) သေးငယ်သည့် dataset တွင် ဖြစ်သည် — iteration မလိုဘဲ exact solution တစ်ဆင့်တည်း ရသောကြောင့် ဖြစ်သည်။ Feature များလျှင် $O(n^3)$ inversion ကြောင့် gradient descent ပိုကောင်းသည်။
4. **မေးခွန်း — $R^2 = 0$ ဆိုသည်မှာ အဘယ်အဓိပ္ပာယ်နည်း။**
   အဖြေ — Model သည် target ၏ mean ကို အမြဲ ခန့်မှန်းခြင်းထက် မသာပါဟု ဆိုလိုသည်။ $R^2 < 0$ ဖြစ်လျှင် mean ခန့်မှန်းခြင်းထက်ပင် ဆိုးသည်။

## Technical review notes

- သမိုင်းအချက်များ — Legendre (1805, ပထမဆုံး ပုံနှိပ်ထုတ်ဝေ)၊ Gauss (1795 ဝန်းကျင် အသုံးပြု၊ 1809 ထုတ်ဝေ)၊ Galton (1886, "regression to mediocrity")၊ Cauchy (1847, steepest descent) — တို့သည် ကျယ်ပြန့်စွာ အတည်ပြုနိုင်သည့် အချက်များ ဖြစ်သည်။ SOURCE.md တွင် သမိုင်းအပိုင်း မပါရှိပါ။ Gauss နှင့် Legendre ၏ ဦးစားပေး အငြင်းပွားမှု အသေးစိတ်ကို သမိုင်းပညာရှင်များအကြား ဆွေးနွေးဆဲ ဖြစ်သဖြင့် အတိအကျ မဆုံးဖြတ်ဘဲ ဖော်ပြထားသည်။
- SOURCE ၏ ဖော်မြူလာအားလုံး (MSE, gradient, update rule, normal equation, polynomial form, R², Ridge cost) ကို မူရင်းအတိုင်း ထိန်းထားပြီး variable တိုင်းကို မြန်မာလို ရှင်းပြထားသည်။
- SOURCE ၏ normal equation ရှင်းလင်းချက်တွင် "matrix inversion is O(n³) in the number of features" ဟု ရေးထားသည် — ဤနေရာတွင် $n$ သည် feature အရေအတွက်ကို ရည်ညွှန်းပြီး sample အရေအတွက် မဟုတ်ကြောင်း ရှင်းလင်းစွာ ဖော်ပြထားသည်။
- SOURCE ၏ Build It code သည် module-level `random.seed(42)` သုံးသည်။ Lab စည်းမျဉ်းအရ `random.Random(42)` instance သာ သုံးထားသည် — RNG stream တူညီသဖြင့် Step 1–2 ၏ ရလဒ် semantics မပြောင်းပါ။ လက်တွေ့ဥပမာ snippet ကို `random.Random(42)` ဖြင့် run ပြီး ရလဒ်အစစ် ကူးထည့်ထားသည်။
- Lab exercise_2 ၏ data သည် brief အတိုင်း `y = 2x + 1 + noise` (std 0.5) ဖြစ်ပြီး x range ကို [0, 4] သတ်မှတ်ထားသည် — ဤ range တွင် lr 0.05 converge ပြီး lr 0.5 diverge ဖြစ်ကာ exercise_3 ၏ သုံးမျိုးစလုံး သရုပ်ပြနိုင်သည်။ x ∈ [0, 10] တွင်မူ lr 0.05 ပင် diverge ဖြစ်ကြောင်း စမ်းသပ်တွေ့ရှိခဲ့သည် (learning rate ၏ safe range သည် feature scale အပေါ် မူတည်ကြောင်း လက်တွေ့ သက်သေ)။
- Lab exercise_4 တွင် normal equation ကို matrix inverse မတွက်ဘဲ ကိုယ်ပိုင် Gaussian elimination (partial pivoting) ဖြင့် ဖြေရှင်းထားသည် — သင်္ချာအရ တူညီပြီး numerical stability ပိုကောင်းသည်။
- MODULE_SPEC ၏ lab အမည်စာရင်းသည် per-module brief နှင့် အနည်းငယ် ကွဲလွဲသည် (brief တွင် learning_rate_experiment ပါဝင်သည်) — brief ၏ exact lab plan ကို လိုက်နာထားသည်။
