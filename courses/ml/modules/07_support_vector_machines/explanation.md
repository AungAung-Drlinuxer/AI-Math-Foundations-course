# Module 07 — Support Vector Machines

## ဇာတ်လမ်းအစ

စက်ရုံတစ်ရုံ၏ အရည်အသွေးစစ်ဆေးသူတစ်ဦးသည် သတ္တုပြားများကို လက်ခံမည့်အုပ်စုနှင့် ပယ်မည့်အုပ်စုအဖြစ် ခွဲခြားရသည်။ ပြားတစ်ခုချင်းစီ၏ အထူနှင့် မာကျောတန်ဖိုးကို တိုင်းတာထားသဖြင့် ဂရပ်ပေါ်တွင် အမှတ်များအဖြစ် ချရေးနိုင်သည်။ လက်ခံမည့်ပြားများသည် ညာဘက်အပေါ်ပိုင်းတွင် စုနေပြီး ပယ်မည့်ပြားများသည် ဘယ်ဘက်အောက်ပိုင်းတွင် စုနေသည်။ အုပ်စုနှစ်ခုကြားတွင် မျဉ်းတစ်ကြောင်းဆွဲ၍ ခွဲခြားရန် လွယ်ကူသည်။ ပြဿနာမှာ ခွဲခြားနိုင်သည့် မျဉ်းသည် တစ်ကြောင်းတည်း မဟုတ်ခြင်း ဖြစ်သည်။ မျဉ်းအများအပြား ဆွဲနိုင်ပြီး အားလုံးသည် ရှိပြီးသား data ကို မှန်ကန်စွာ ခွဲခြားပေးသည်။

မနက်ဖြန် ထုတ်လုပ်မည့် ပြားအသစ်များအတွက် မည်သည့်မျဉ်းက အကောင်းဆုံး ဖြစ်မည်နည်း။ အုပ်စုနှစ်ခု၏ အမှတ်များနှင့် ဝေးဝေးနေသည့် မျဉ်းသည် အန္တရာယ်ကင်းဆုံး ဖြစ်သည်။ တိုင်းတာမှု အနည်းငယ်လွဲသွားသည့် ပြားအသစ်တစ်ခုသည် မျဉ်းအနီးတွင် ရောက်နေပါက မှားယွင်းစွာ ခွဲခြားခံရနိုင်သည်။ ထို့ကြောင့် အုပ်စုနှစ်ခုကြားတွင် လမ်းအကျယ်ဆုံး ဆွဲပေးသည့် မျဉ်းကို ရွေးရမည်။ ဤ "လမ်းအကျယ်ဆုံး" အယူအဆသည် Support Vector Machine (SVM) ၏ အသက် ဖြစ်သည်။ Machine Learning (စက်သင်ယူမှု — data မှ ပုံစံကို အလိုအလျောက် သင်ယူခြင်း) တွင် ဤနိယာမကို maximum margin principle ဟု ခေါ်သည်။

## သမိုင်းနောက်ခံ

SVM ၏ အမြစ်သည် ၁၉၆၀ ပြည့်လွှတ်နှစ်များတွင် Vladimir Vapnik နှင့် Alexey Chervonenkis တို့ ဆိုဗီယက်ပြည်ထောင်စု၌ တီထွင်ခဲ့သည့် statistical learning theory တွင် ရှိသည်။ ၎င်းတို့၏ အဓိကမေးခွန်းမှာ သင်ယူထားသော model တစ်ခုသည် မမြင်ဖူးသေးသည့် data ပေါ်တွင် မည်မျှ ယုံကြည်စိတ်ချရသနည်း ဟူ၍ ဖြစ်သည်။ ဤသီအိုရီမှ VC dimension ဟုခေါ်သော model complexity တိုင်းတာမှု ပေါ်ထွက်လာသည်။

၁၉၉၂ ခုနှစ်တွင် Bernhard Boser၊ Isabelle Guyon နှင့် Vladimir Vapnik တို့သည် kernel trick ကို maximum margin classifier ပေါ်တွင် တင်၍ nonlinear boundary သင်ယူနိုင်ကြောင်း COLT conference တွင် တင်ပြခဲ့သည်။ ၁၉၉၅ ခုနှစ်တွင် Corinna Cortes နှင့် Vapnik တို့၏ "Support-Vector Networks" စာတမ်းက soft margin (margin ချိုးဖောက်မှုကို ခွင့်ပြုသည့် ပုံစံ) ကို မိတ်ဆက်ပေးခဲ့ပြီး ခေတ်သစ် SVM ၏ ပုံစံအတိုင်း ဖြစ်လာသည်။ ထိုနှစ်မှာပင် Vapnik ၏ "The Nature of Statistical Learning Theory" စာအုပ် ထွက်ရှိခဲ့သည်။ ၁၉၉၈ ခုနှစ်တွင် John Platt ၏ Sequential Minimal Optimization (SMO) algorithm က SVM training ကို လက်တွေ့အသုံးချနိုင်သည့် အမြန်နှုန်းအထိ ရောက်စေခဲ့သည်။ ၁၉၉၀ ပြည့်လွှတ်နှောင်းပိုင်းမှ ၂၀၁၀ ပြည့်လွှတ်နှစ်ဦးပိုင်းအထိ SVM သည် classification ၏ လွှမ်းမိုးသည့်နည်းလမ်း ဖြစ်ခဲ့သည်။ Deep learning တက်လာသောအခါ ပုံ၊ စာသား၊ အသံကဲ့သို့ raw data မှ feature ကိုယ်တိုင်သင်ယူနိုင်သည့် network များက SVM ကို ကျော်တက်သွားသည်။ သို့သော် sample နည်းသော data၊ TF-IDF ကဲ့သို့ high-dimensional sparse feature ရှိသော text classification နှင့် သီအိုရီအာမခံချက် လိုအပ်သည့် ပြဿနာများတွင် SVM သည် ယနေ့တိုင် ပထမတန်းစား ရွေးချယ်မှု ဖြစ်နေဆဲ ဖြစ်သည်။

## အခြေခံသဘောတရား

### Hyperplane နှင့် geometric margin

Label ကို `y_i ∈ {−1, +1}` ဟု သတ်မှတ်ပြီး feature vector ကို `x_i` ဟု ရေးသည်။ ခွဲခြားသည့် hyperplane ကို အောက်ပါအတိုင်း ရေးသည် —

```math
w^T x + b = 0
```

`w` သည် hyperplane နှင့် ထောင့်မှန်ကျသည့် weight vector (အလေးချိန်တန်ဖိုးများ) ဖြစ်ပြီး၊ `b` သည် bias (မျဉ်းကို ရွှေ့ပေးသည့် ကိန်း) ဖြစ်သည်။ အမှတ် `x_i` မှ hyperplane အထိ အကွာအဝေးမှာ —

```math
\text{distance} = \frac{\lvert w^T x_i + b \rvert}{\lVert w \rVert}
```

`‖w‖` သည် `w` ၏ Euclidean norm (အလျား) ဖြစ်သည်။ မှန်ကန်စွာ ခွဲခြားခံရသော အမှတ်အတွက် `y_i (w^T x_i + b) > 0` ဖြစ်သည်။ Margin ဆိုသည်မှာ hyperplane မှ ဘက်နှစ်ဖက်ရှိ အနီးဆုံးအမှတ်များအထိ အကွာအဝေး၏ နှစ်ဆ ဖြစ်သည်။

**Figure 1 — Maximum margin classifier ၏ ဖွဲ့စည်းပုံ**

```mermaid
flowchart TD
    D["Labelled data (y = ±1)"] --> H["Hyperplane w^T x + b = 0 ရှာခြင်း"]
    H --> M["Margin width = 2 / ||w|| တွက်ခြင်း"]
    M --> Q["minimize (1/2)||w||^2 subject to y_i(w^T x_i + b) >= 1"]
    Q --> S["Support vectors: y_i(w^T x_i + b) = 1 ဖြစ်သော အမှတ်များ"]
    S --> P["Prediction: sign(w^T x + b)"]
```

**ပုံရှင်းလင်းချက် (Figure 1):** Data မှ hyperplane ရှာခြင်းသည် margin ကို အကြီးဆုံးဖြစ်အောင် လုပ်ခြင်းနှင့် ညီမျှသည်။ Margin width သည် `2/‖w‖` ဖြစ်သဖြင့် `‖w‖` ကို ငယ်အောင်လုပ်ခြင်းက margin ကို ကျယ်စေသည်။ Constraint `y_i(w^T x_i + b) ≥ 1` က အမှတ်တိုင်း မှန်ကန်သည့်ဘက်တွင် margin အပြင်ဘက်၌ ရှိနေစေသည်။ ဤ constraint ပေါ်တွင် ကပ်နေသော အမှတ်များသာ support vector ဖြစ်သည်။

### Maximum margin optimization

Margin width ကို အကြီးဆုံး ဖြစ်စေရန် —

```math
\begin{aligned}
\text{maximize} \quad & \frac{2}{\lVert w \rVert} \quad \text{(the margin width)} \\
\text{subject to} \quad & y_i (w^T x_i + b) \ge 1 \quad \text{for all } i
\end{aligned}
```

`2/‖w‖` ကို maximize လုပ်ခြင်းသည် `(1/2)‖w‖²` ကို minimize လုပ်ခြင်းနှင့် ညီမျှပြီး optimization အတွက် ပိုလွယ်ကူသည် —

```math
\begin{aligned}
\text{minimize} \quad & \frac{1}{2} \lVert w \rVert^2 \\
\text{subject to} \quad & y_i (w^T x_i + b) \ge 1 \quad \text{for all } i
\end{aligned}
```

ဤသည်မှာ convex quadratic program ဖြစ်ပြီး global solution တစ်ခုတည်းသာ ရှိသည်။ `y_i (w^T x_i + b) = 1` ဖြစ်နေသော အမှတ်များသည် support vector များ ဖြစ်ကြသည်။ ၎င်းတို့သာ decision boundary ကို ဆုံးဖြတ်သည်။ Support vector မဟုတ်သော အမှတ်တစ်ခုကို ရွှေ့လိုက်လျှင်သော်လည်းကောင်း ဖယ်လိုက်လျှင်သော်လည်းကောင်း boundary မပြောင်းလဲပါ။ ထို့ကြောင့် prediction အချိန်တွင် support vector များကိုသာ သိမ်းထားရန် လိုအပ်ပြီး training set တစ်ခုလုံး သိမ်းရန် မလိုပါ။ Support vector အရေအတွက် နည်းလေ generalization (မမြင်ဖူးသော data ပေါ်တွင် မှန်ကန်နိုင်စွမ်း) ကောင်းလေ ဖြစ်သည်ဟု သီအိုရီ bound က ဆိုသည်။

![SVM margin plate](../../images/ch07_svm_margin.svg)

*Figure — class နှစ်ခုကြား margin အကျယ်ဆုံး လမ်းကြောင်း၊ support vector များသည် margin ဘောင်ပေါ်တွင် ကပ်နေသည်။*

### Soft margin နှင့် C parameter

လက်တွေ့ data သည် ပြီးပြည့်စုံစွာ ခွဲခြား၍ရသည်မှာ ရှားသည်။ အမှတ်အချို့သည် boundary ၏ မှားသည့်ဘက်တွင်သော်လည်းကောင်း margin အတွင်း၌သော်လည်းကောင်း ရှိနေနိုင်သည်။ Soft margin formulation က slack variable `ξ_i` ဖြင့် ချိုးဖောက်မှုကို ခွင့်ပြုသည် —

```math
\begin{aligned}
\text{minimize} \quad & \frac{1}{2} \lVert w \rVert^2 + C \sum_i \xi_i \\
\text{subject to} \quad & y_i (w^T x_i + b) \ge 1 - \xi_i \\
& \xi_i \ge 0 \quad \text{for all } i
\end{aligned}
```

`ξ_i` သည် အမှတ် `i` က margin ကို မည်မျှချိုးဖောက်သည်ကို တိုင်းသည်။ `C` သည် trade-off ကို ထိန်းချုပ်သည် — `C` ကြီးလျှင် ချိုးဖောက်မှုကို ပြင်းပြင်းထန်ထန် ဒဏ်ပေးသဖြင့် margin ကျဉ်းပြီး misclassification နည်းသည်။ Overfitting (သင်ယူထားသော data ကိုသာ ကိုက်ညီပြီး data အသစ်ပေါ်တွင် မကောင်းခြင်း) ဖြစ်နိုင်သည်။ `C` ငယ်လျှင် ချိုးဖောက်မှု ပိုခွင့်ပြုသဖြင့် margin ကျယ်ပြီး misclassification များသည်။ Underfitting ဘက်သို့ ယိမ်းသည်။ `C` သည် regularization strength ၏ ပြောင်းပြန် ဖြစ်သည် — `C` ကြီးခြင်းသည် regularization နည်းခြင်း ဖြစ်သည်။

### Hinge loss

Soft margin SVM ကို constraint မပါသော ပုံစံဖြင့် ပြန်ရေးနိုင်သည် —

```math
\text{minimize} \quad \frac{1}{2} \lVert w \rVert^2 + C \sum_i \max(0, 1 - y_i (w^T x_i + b))
```

`max(0, 1 − y_i f(x_i))` ကို hinge loss ဟု ခေါ်သည်။ `f(x) = w^T x + b` သည် model ၏ raw score ဖြစ်သည်။ အမှတ်သည် မှန်ကန်စွာ ခွဲခြားခံရပြီး margin အပြင်ဘက်တွင် ရှိလျှင် (`y f(x) ≥ 1`) Loss (ဆုံးရှုံးမှု) သုည ဖြစ်သည်။ Margin အတွင်း ရောက်နေလျှင်သော်လည်းကောင်း မှားယွင်းနေလျှင်သော်လည်းကောင်း linear penalty ပေးသည်။ Logistic loss နှင့် နှိုင်းယှဉ်ချက် —

```math
\begin{aligned}
\text{Hinge:} \quad & \max(0, 1 - y f(x)) && \text{Hard cutoff at margin} \\
\text{Logistic:} \quad & \log(1 + \exp(-y f(x))) && \text{Smooth, never exactly zero}
\end{aligned}
```

Hinge loss သည် sparse solution ထုတ်ပေးသည် — support vector များသာ contribution ရှိသည်။ Logistic loss သည် အမှတ်တိုင်းကို သုံးသဖြင့် logistic regression တွင် အမှတ်တိုင်း boundary ကို သြဇာသက်ရောက်သည်။

### Gradient descent ဖြင့် သင်ယူခြင်း

Constrained QP ကို မဖြေဘဲ hinge loss + L2 regularization ပေါ်တွင် gradient descent (subgradient descent) run နိုင်သည် —

```math
\begin{aligned}
& L(w, b) = \frac{\lambda}{2} \lVert w \rVert^2 + \frac{1}{n} \sum_i \max(0, 1 - y_i (w^T x_i + b)) \\[6pt]
& \text{If } y_i (w^T x_i + b) \ge 1\text{:} \quad \frac{\partial L}{\partial w} = \lambda w, \quad \frac{\partial L}{\partial b} = 0 \\
& \text{If } y_i (w^T x_i + b) < 1\text{:} \quad \frac{\partial L}{\partial w} = \lambda w - y_i x_i, \quad \frac{\partial L}{\partial b} = -y_i
\end{aligned}
```

`λ` သည် regularization strength၊ `n` သည် sample အရေအတွက် ဖြစ်သည်။ Hinge loss သည် `y f(x) = 1` တွင် ချိုးကွေးနေသဖြင့် gradient အစား subgradient သုံးသည်။ ဤသည်မှာ primal formulation ဖြစ်ပြီး epoch တစ်ခုလျှင် `O(n·d)` (`d` = feature အရေအတွက်) ကုန်ကျသည်။ Text classification ကဲ့သို့ sparse high-dimensional data အတွက် အလွန်မြန်သည်။

### Dual formulation နှင့် kernel trick

Lagrangian dual (KKT condition များဖြင့်) သည် အောက်ပါအတိုင်း ဖြစ်သည် —

```math
\begin{aligned}
\text{maximize} \quad & \sum_i \alpha_i - \frac{1}{2} \sum_{i,j} \alpha_i \alpha_j y_i y_j (x_i \cdot x_j) \\
\text{subject to} \quad & 0 \le \alpha_i \le C \\
& \sum_i \alpha_i y_i = 0
\end{aligned}
```

`α_i` သည် အမှတ် `i` ၏ Lagrange multiplier ဖြစ်သည်။ Dual တွင် data သည် dot product `x_i · x_j` အဖြစ်သာ ပါဝင်သည်။ ဤအချက်သည် kernel trick ၏ သော့ချက် ဖြစ်သည် — dot product တိုင်းကို kernel function `K(x_i, x_j)` ဖြင့် အစားထိုးလိုက်လျှင် high-dimensional space သို့ တကယ်ပြောင်းစရာမလိုဘဲ nonlinear boundary သင်ယူနိုင်သည်။

```math
\begin{aligned}
\text{Linear kernel:} \quad & K(x, z) = x \cdot z \\
\text{Polynomial kernel:} \quad & K(x, z) = (x \cdot z + c)^d \\
\text{RBF (Gaussian):} \quad & K(x, z) = \exp(-\gamma \lVert x - z \rVert^2)
\end{aligned}
```

`c` သည် polynomial ၏ constant၊ `d` သည် degree၊ `γ` သည် RBF ၏ width parameter ဖြစ်သည်။ RBF kernel သည် infinite-dimensional space သို့ map လုပ်သည်။ Input space တွင် နီးကပ်သော အမှတ်များ၏ kernel value သည် 1 နား ကပ်ပြီး ဝေးသော အမှတ်များ၏ value သည် 0 နား ကပ်သည်။ Degree `d`၊ dimension `D` ရှိသော polynomial kernel ၏ explicit feature space သည် `O(D^d)` dimension ရှိသော်လည်း `K(x, z)` ကို `O(D)` အချိန်ဖြင့် တွက်နိုင်သည်။

**Figure 2 — Kernel trick ၏ လုပ်ငန်းစဉ်**

```mermaid
flowchart LR
    A["Input space: 2D data, circular boundary, linear ခွဲ၍မရ"] --> B["Kernel K(x,z) = phi(x) . phi(z) တွက်ခြင်း"]
    B --> C["Feature space: dot product များသာ လိုအပ်"]
    C --> D["Dual SVM ဖြေခြင်း"]
    D --> E["Nonlinear decision boundary"]
```

**ပုံရှင်းလင်းချက် (Figure 2):** Input space တွင် မျဉ်းဖြင့် ခွဲ၍မရသော data သည် feature space တွင် ခွဲ၍ရနိုင်သည်။ Kernel trick ၏ ထူးခြားချက်မှာ `phi(x)` ကို တကယ်တွက်စရာ မလိုခြင်း ဖြစ်သည်။ Dot product `phi(x)·phi(z)` ကို kernel function ဖြင့် တိုက်ရိုက်တွက်နိုင်သဖြင့် dimension အလွန်မြင့်သော space ၏ ကုန်ကျစရိတ်ကို ရှောင်နိုင်သည်။ Lab ၏ kernel သက်သေအဖြစ် `(x·z + 1)²` ကို explicit feature map ၏ dot product နှင့် တိုက်ကြည့်နိုင်သည်။

### SVM for regression (SVR)

Support Vector Regression သည် data ပတ်လည်တွင် အကျယ် `ε` ရှိသော tube ကို fit လုပ်သည်။ Tube အတွင်းရှိ အမှတ်များ၏ loss သုည ဖြစ်ပြီး tube အပြင်ဘက် အမှတ်များကို linear penalty ပေးသည် —

```math
\begin{aligned}
\text{minimize} \quad & \frac{1}{2} \lVert w \rVert^2 + C \sum_i (\xi_i + \xi_i^*) \\
\text{subject to} \quad & y_i - (w^T x_i + b) \le \epsilon + \xi_i \\
& (w^T x_i + b) - y_i \le \epsilon + \xi_i^* \\
& \xi_i, \xi_i^* \ge 0
\end{aligned}
```

`ε` သည် tube အကျယ်၊ `ξ_i` နှင့် `ξ_i*` သည် tube ၏ အထက်ဘက်နှင့် အောက်ဘက် ချိုးဖောက်မှုများ ဖြစ်သည်။ Tube ကျယ်လျှင် support vector နည်းပြီး fit ချောမွေ့သည်။ Tube ကျဉ်းလျှင် support vector များပြီး fit တင်းကျပ်သည်။

### Deep learning နှင့် နှိုင်းယှဉ်ချက်၊ SVM ယနေ့ အနိုင်ရသည့်နေရာ

SVM သည် feature engineering လိုအပ်ပြီး kernel training သည် `O(n²)` မှ `O(n³)` အထိ ကုန်ကျသည်။ Deep learning သည် raw data မှ feature ကိုယ်တိုင်သင်ယူပြီး SGD ဖြင့် epoch တစ်ခုလျှင် `O(n)` သာ ကုန်ကာ GPU acceleration ကြောင့် data ကြီးများ (>100k) တွင် အသာစီးရသည်။ SVM ယနေ့ အနိုင်ရသည့် အခြေအနေများမှာ sample ရာဂဏန်းမှ ထောင်ဂဏန်းအနိမ့်ပိုင်းသာရှိသော data၊ TF-IDF text ကဲ့သို့ high-dimensional sparse data၊ margin bound ကဲ့သို့ သင်္ချာအာမခံချက် လိုအပ်သော အလုပ်၊ training အချိန် အနည်းဆုံးလိုသော linear classification နှင့် one-class SVM ဖြင့် anomaly detection တို့ ဖြစ်သည်။

## နည်းလမ်း နှိုင်းယှဉ်ချက်

| နည်းလမ်း | အသုံးချမှု | အားသာချက် | အားနည်းချက် |
|---|---|---|---|
| Linear SVM (primal) | Text classification၊ sparse feature များသော data | `O(n·d)` per epoch၊ မြန်၊ sparse solution | Nonlinear boundary မရ |
| Kernel SVM — RBF (dual) | Sample နည်းပြီး boundary ရှုပ်ထွေးသော data | Smooth boundary မည်သည်ကိုမဆို သင်ယူနိုင် | `O(n²)`–`O(n³)` training၊ `γ` နှင့် `C` tuning လို |
| Kernel SVM — polynomial | Feature interaction အရေးကြီးသော data | Degree `d` ဖြင့် complexity ထိန်းနိုင် | Degree မြင့်လျှင် numerical မတည်ငြိမ်၊ overfitting လွယ် |
| Logistic regression | Probability လိုအပ်သော classification | Calibrated probability၊ ရိုးရှင်း | Loss သုညမဖြစ်သဖြင့် support vector sparsity မရ |
| SVR (ε-tube) | Noise ရှိသော regression | Tube အတွင်း noise ကို လျစ်လျူရှုနိုင် | `ε`၊ `C` နှစ်ခု tuning လို |

## AI နှင့် ဆက်စပ်မှု (AI Connection)

ယနေ့ ဉာဏ်ရည်တု (Artificial Intelligence) system များတွင် SVM ၏ အယူအဆများသည် နေရာအများအပြား၌ ဆက်လက်ရှင်သန်နေသည်။ Embedding vector များပေါ်တွင် linear SVM ဖြင့် classifier သင်ယူခြင်းသည် LLM embedding မှ downstream task (ဥပမာ sentiment၊ intent classification) ဆီသို့ အသက်သာဆုံး လမ်းကြောင်း ဖြစ်သည်။ RAG system ၏ retrieval ရလဒ်များကို rerank သည့်အခါ dot product similarity သည် linear kernel ၏ သဘောတရား ကိုယ်တိုင် ဖြစ်သည်။ One-class SVM သည် model monitoring တွင် input drift နှင့် anomaly ဖမ်းသည့် ကိရိယာအဖြစ် သုံးနိုင်သည်။ Margin ၏ "ယုံကြည်မှု" သဘောတရားသည် LLM evaluation တွင် confidence-based routing (သေချာလျှင် auto-accept၊ မသေချာလျှင် human review) design နှင့် တိုက်ရိုက် ဆက်စပ်နေသည်။ Feature store မှ ထုတ်ပေးသော scaled feature များပေါ်တွင် linear SVM သည် baseline classifier အဖြစ် စံထားလောက်သည့် မြန်နှုန်းနှင့် တည်ငြိမ်မှုကို ပေးသည်။

## လက်တွေ့ဥပမာ

အောက်ပါ snippet သည် linear SVM ကို သုညမှ သင်ယူပြီး support vector အနီးစပ်ဆုံး အမှတ်များကို ဖော်ထုတ်ကာ polynomial kernel ၏ kernel trick ကို explicit feature map ဖြင့် သက်သေပြသည်။ Standard library သာ သုံးထားသည်။

```python
import math


def dot(a, b):
    return sum(x * y for x, y in zip(a, b))


def train_svm(X, y, lr=0.01, lam=0.01, epochs=500):
    w, b = [0.0] * len(X[0]), 0.0
    for _ in range(epochs):
        for i in range(len(X)):
            m = y[i] * (dot(w, X[i]) + b)
            if m >= 1:
                w = [wj - lr * lam * wj for wj in w]
            else:
                w = [wj - lr * (lam * wj - y[i] * X[i][j]) for j, wj in enumerate(w)]
                b += lr * y[i]
    return w, b


X = [[2.0, 2.0], [3.0, 3.0], [3.0, 1.0], [-2.0, -2.0], [-3.0, -3.0], [-1.0, -3.0]]
y = [1, 1, 1, -1, -1, -1]
w, b = train_svm(X, y)
print(f"w = [{w[0]:.4f}, {w[1]:.4f}], b = {b:.4f}")
print(f"margin width = 2/||w|| = {2 / math.sqrt(dot(w, w)):.4f}")
for i, x in enumerate(X):
    m = y[i] * (dot(w, x) + b)
    tag = "support vector" if abs(m - 1.0) < 0.05 else ""
    print(f"  x={x}, y*f(x)={m:.4f} {tag}")


def phi(x):
    x1, x2 = x
    return [x1 * x1, x2 * x2, math.sqrt(2) * x1 * x2,
            math.sqrt(2) * x1, math.sqrt(2) * x2, 1.0]


x, z = [1.0, 2.0], [3.0, -1.0]
K = (dot(x, z) + 1.0) ** 2
print(f"kernel trick: K(x,z) = (x.z + 1)^2 = {K:.4f}")
print(f"explicit map: phi(x).phi(z)        = {dot(phi(x), phi(z)):.4f}")
```

တကယ် run ရလဒ် —

```text
w = [0.2809, 0.2622], b = -0.0000
margin width = 2/||w|| = 5.2051
  x=[2.0, 2.0], y*f(x)=1.0861
  x=[3.0, 3.0], y*f(x)=1.6292
  x=[3.0, 1.0], y*f(x)=1.1048
  x=[-2.0, -2.0], y*f(x)=1.0861
  x=[-3.0, -3.0], y*f(x)=1.6292
  x=[-1.0, -3.0], y*f(x)=1.0675
kernel trick: K(x,z) = (x.z + 1)^2 = 4.0000
explicit map: phi(x).phi(z)        = 4.0000
```

Subgradient descent သည် အနီးစပ်ဆုံးဖြေသာ ရောက်သဖြင့် `y*f(x)` တန်ဖိုးများသည် 1 ထက် အနည်းငယ်ကြီးနေသည်။ အနီးဆုံးအမှတ် `[2, 2]` နှင့် `[-2, -2]` တို့သည် support vector နားတွင် ရှိနေသည်။ Kernel ၏ တန်ဖိုး 4.0000 နှစ်ဖက်တူညီခြင်းက kernel trick ကို သက်သေပြသည်။ လက်တွေ့တွင် scikit-learn ၏ `SVC(kernel="rbf", C=1.0)` နှင့် `LinearSVC` ကို `StandardScaler` နှင့် pipeline ဖွဲ့၍ သုံးသည် (အသေးစိတ်ကို `SOURCE.md` ၏ Use It အပိုင်းတွင် ကြည့်ပါ)။

## သတိထားရမည့်အချက်များ

- **Feature scaling မလုပ်ခြင်း** — margin သည် `‖w‖` ပေါ်တွင် မူတည်သဖြင့် feature magnitude မတူလျှင် geometry ပျက်သည်။ SVM မသင်မီ feature များကို scale လုပ်ရမည်။
- **C ရွေးမှားခြင်း** — C အလွန်ကြီးလျှင် outlier တစ်ခုတည်းကြောင့် boundary လိမ်သွားနိုင်သည် (overfitting)။ C အလွန်ငယ်လျှင် underfitting ဖြစ်သည်။ Cross-validation ဖြင့် ရွေးရမည်။
- **Kernel SVM ၏ scale ကန့်သတ်ချက်** — Sample သိန်းချီရှိလျှင် dual solver နှေးသည်။ LinearSVC (primal) သို့ ပြောင်းရမည်။
- **Hinge loss သည် probability မထုတ်ပေးခြင်း** — `w·x + b` သည် score သာဖြစ်ပြီး calibrated probability မဟုတ်ပါ။ Probability လိုလျှင် Platt scaling ကဲ့သို့ calibration ထပ်လုပ်ရမည်။
- **Leakage** — Scaler ကို train data ပေါ်တွင်သာ fit လုပ်ရမည်။ Test data ၏ statistics ပါသွားလျှင် evaluation score မှားယွင်းစွာ မြင့်တက်မည်။
- **Drift** — Production တွင် input distribution ပြောင်းသွားလျှင် support vector နားရှိ margin သည် အရင်ကဲ့သို့ ယုံကြည်၍ မရတော့ပါ။ Margin ဖြန့်ကျက်မှုကို monitor လုပ်သင့်သည်။

## မိမိကိုယ်ကို စစ်ဆေးခြင်း

1. **Margin ဆိုသည်မှာ အဘယ်နည်း။** — Hyperplane မှ ဘက်နှစ်ဖက်ရှိ အနီးဆုံးအမှတ်များအထိ အကွာအဝေး၏ နှစ်ဆ ဖြစ်သည်။ Canonical scale တွင် `2/‖w‖` ဖြင့် တွက်သည်။
2. **Support vector မဟုတ်သော အမှတ်တစ်ခုကို ဖယ်လိုက်လျှင် boundary ပြောင်းမည်လော။** — မပြောင်းပါ။ Boundary ကို support vector များသာ ဆုံးဖြတ်သည်။
3. **C ကြီးလျှင် margin နှင့် error မည်သို့ပြောင်းသနည်း။** — Margin ကျဉ်းပြီး training misclassification နည်းသည်။ Overfitting အန္တရာယ် တိုးသည်။
4. **Kernel trick သည် အဘယ်ကြောင့် အသုံးဝင်သနည်း။** — Dual problem တွင် dot product သာ ပါဝင်သဖြင့် high-dimensional feature map ကို တကယ်မတွက်ဘဲ kernel function ဖြင့် အစားထိုးနိုင်သောကြောင့် ဖြစ်သည်။

## Technical review notes

- Source ၏ ဖော်မြူလာအားလုံး (distance, QP, soft margin, hinge loss, gradients, dual, kernels, SVR) ကို မူရင်းအတိုင်း ထိန်းသိမ်းထားသည်။ Variable အဓိပ္ပာယ်အားလုံးကို မြန်မာလို ထပ်ရှင်းထားသည်။
- သမိုင်းအချက်များ — Cortes & Vapnik (1995), Vapnik ၏ စာအုပ် (1995), Platt SMO (1998) တို့သည် SOURCE ၏ Further Reading တွင် ပါရှိသည်။ Boser, Guyon & Vapnik (1992) COLT စာတမ်းနှင့် Vapnik–Chervonenkis theory ၏ ၁၉၆၀ နောက်ခံသည် ထပ်ဖြည့်ထားသော အသိအမှတ်ပြု အချက်များ ဖြစ်သည်။
- Source ၏ Step 2 code တွင် `b -= lr * (-y[i])` ဟု ရေးထားသည်ကို `b += lr * y[i]` (သင်္ချာအရ ညီမျှ) ဖြင့် ရှင်းလင်းစွာ ပြန်ရေးထားသည်။
- Subgradient descent သည် တိကျသော QP ဖြေကဲ့သို့ `y*f(x) = 1` အတိအကျ မရောက်နိုင်ပါ။ ထို့ကြောင့် support vector identification တွင် tolerance သုံးရသည် (ဥပမာ output တွင် 1.0675–1.0861)။ ဤအချက်ကို လက်တွေ့ဥပမာတွင် ဖွင့်ဟထားသည်။
- Source တွင် သမိုင်းခေါင်းစဉ် သီးသန့်မပါသဖြင့် အထက်ပါ အတည်ပြုနိုင်သည့် အချက်များဖြင့်သာ ရေးထားသည်။ VC theory ၏ တိကျသော စတင်ခုနှစ် (1963 vs 1968 စာတမ်းများ) ကို မသေချာသဖြင့် ဆယ်စုနှစ်အဆင့်သာ ဖော်ပြထားသည်။
