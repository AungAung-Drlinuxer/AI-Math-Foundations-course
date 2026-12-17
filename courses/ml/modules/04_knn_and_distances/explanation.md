# K-Nearest Neighbors and Distances — KNN နှင့် Distance Metrics

## ဇာတ်လမ်းအစ

မြို့သစ်တစ်ခုသို့ ပြောင်းရွှေ့လာသူတစ်ဦးသည် မိမိနေအိမ်၏ ရပ်ကွက်အမျိုးအစားကို သိလိုသည်။ သူသည် မြို့တစ်မြို့လုံး၏ စည်းမျဉ်းစာအုပ်ကို လေ့လာမည့်အစား အနီးဆုံး အိမ် ၅ လုံးကို ကြည့်လိုက်သည် — ၅ လုံးထဲမှ ၄ လုံးက မိသားစုနေအိမ်များ ဖြစ်နေလျှင် မိမိရပ်ကွက်သည်လည်း မိသားစုရပ်ကွက် ဖြစ်နိုင်ခြေ များသည်။ ဤသည်မှာ K-Nearest Neighbors (KNN — အနီးဆုံး အိမ်နီးချင်း K ခုကို ကြည့်၍ ခန့်မှန်းသော algorithm) ၏ အနှစ်သာရ ဖြစ်သည်။

Dataset တစ်ခုရှိပြီး data point အသစ်တစ်ခု ရောက်လာသည်ဟု ဆိုကြပါစို့။ Linear regression သို့မဟုတ် SVM ကဲ့သို့ parameter များ သင်ယူမည့်အစား training point များထဲမှ အနီးဆုံး K ခုကို ရှာပြီး ၎င်းတို့အား ဆန္ဒမဲ ပေးခိုင်းလိုက်ခြင်း ဖြစ်သည်။ Training phase မရှိပေ။ သင်ယူရမည့် parameter မရှိပေ။ Minimize လုပ်ရမည့် Loss (ဆုံးရှုံးမှု) function မရှိပေ။ Training set တစ်ခုလုံးကို သိမ်းထားပြီး prediction အချိန်တွင် အကွာအဝေးများ တွက်ချက်ခြင်းသာ ဖြစ်သည်။

အလွန်ရိုးရှင်းလွန်း၍ အလုပ်မလုပ်နိုင်ဟု ထင်ရသည်။ သို့သော် KNN သည် အထူးသဖြင့် အသေးစားနှင့် အလတ်စား dataset များတွင် အံ့သြဖွယ် ကောင်းမွန်စွာ အလုပ်လုပ်သည်။ ၎င်းကို နက်နက်နဲနဲ နားလည်ခြင်းက အခြေခံကျသော အယူအဆများကို ဖွင့်ပြသည် — distance metric ရွေးချယ်မှု၊ curse of dimensionality (dimension မြင့်လာလျှင် အကွာအဝေး၏ အဓိပ္ပာယ် ပျောက်ဆုံးခြင်း)၊ lazy learning နှင့် eager learning ၏ ကွာခြားချက်။ ထို့ပြင် KNN သည် ခေတ်သစ် ဉာဏ်ရည်တု (Artificial Intelligence) တွင် အမည်အမျိုးမျိုးဖြင့် နေရာတိုင်း၌ ရှိနေသည် — vector database များသည် embedding များပေါ်တွင် KNN search လုပ်သည်၊ retrieval-augmented generation (RAG) သည် အနီးဆုံး document chunk K ခုကို ရှာသည်၊ recommendation system များသည် ဆင်တူသော user/item ကို ရှာသည်။ Algorithm သည် တူညီပြီး scale နှင့် data structureသာ ကွာခြားသည်။

သင်ယူမှု ရည်မှန်းချက်များမှာ — K နှင့် distance weighting ကို ချိန်ညှိနိုင်သော KNN classification/regression ကို သုညမှ ရေးနိုင်ခြင်း၊ L1, L2, cosine, Minkowski ကို နှိုင်းယှဉ်၍ data type အလိုက် ရွေးချယ်တတ်ခြင်း၊ curse of dimensionality ကို ရှင်းပြနိုင်ခြင်း၊ KD-tree တည်ဆောက်၍ brute-force ထက် မည်သည့်အခါ ပိုမြန်ကြောင်း သိရှိခြင်းတို့ ဖြစ်သည်။

## သမိုင်းနောက်ခံ

Nearest neighbor ခန့်မှန်းနည်း၏ မူလအစသည် Evelyn Fix နှင့် Joseph Hodges ၏ ၁၉၅၁ ခုနှစ် US Air Force School of Aviation Medicine technical report ဖြစ်သည် (နောက်ပိုင်း ၁၉၈၉ တွင် ပြန်လည်ထုတ်ဝေခဲ့သည်)။ ၁၉၆၇ ခုနှစ်တွင် Thomas Cover နှင့် Peter Hart က "Nearest Neighbor Pattern Classification" စာတမ်းဖြင့် 1-nearest neighbor ၏ error rate သည် Bayes optimal error rate ၏ နှစ်ဆထက် မပိုကြောင်း သက်သေပြခဲ့သည် — ဤရလဒ်က KNN ကို သီအိုရီအရ ခိုင်မာစေခဲ့သည်။ ၁၉၇၇ ခုနှစ်တွင် Jerome Friedman, Jon Bentley နှင့် Raphael Finkel တို့က KD-tree ကို မိတ်ဆက်ခဲ့ပြီး logarithmic expected time ဖြင့် nearest neighbor ရှာဖွေနိုင်ကြောင်း ပြခဲ့သည်။ ၁၉၉၉ ခုနှစ်တွင် Beyer et al. ၏ "When Is 'Nearest Neighbor' Meaningful?" စာတမ်းက dimension မြင့်လာလျှင် nearest neighbor ၏ အဓိပ္ပာယ် ပျောက်ဆုံးပုံကို formal analysis ဖြင့် ဖော်ထုတ်ခဲ့သည်။ ယနေ့ Machine Learning (စက်သင်ယူမှု — data မှ pattern ကို အလိုအလျောက် သင်ယူသော နည်းပညာ) တွင် KNN သည် vector search ၏ အခြေခံအဖြစ် ဆက်လက် အသက်ဝင်နေသည်။

## အခြေခံသဘောတရား

### KNN အလုပ်လုပ်ပုံ (How KNN works)

Label ပါသော point များနှင့် query point အသစ်တစ်ခု ပေးထားလျှင် —

1. Query မှ dataset ၏ point တိုင်းသို့ အကွာအဝေး တွက်သည်။
2. အကွာအဝေးအလိုက် sort လုပ်သည်။
3. အနီးဆုံး K ခုကို ယူသည်။
4. Classification ဖြစ်လျှင် — K neighbors ၏ majority vote (အများစု ဆန္ဒမဲ)။
5. Regression ဖြစ်လျှင် — K neighbors ၏ တန်ဖိုးများကို average (သို့) weighted average ယူသည်။

**Figure 1 — KNN prediction ၏ အဆင့်များ**

```mermaid
flowchart TD
    Q[Query point] --> D[Compute distances to all training points]
    D --> S[Sort by distance]
    S --> K[Select K nearest]
    K --> C{Classification or Regression?}
    C -->|Classification| V[Majority vote]
    C -->|Regression| A[Average values]
    V --> P[Prediction]
    A --> P
```

**ပုံရှင်းလင်းချက် (Figure 1):** KNN တွင် fitting မရှိပေ — query ရောက်လာမှ အကွာအဝေး တွက်ချက်မှု စတင်သည်။ Point တိုင်းသို့ အကွာအဝေးတွက်ပြီး အနီးဆုံး K ခုကို ရွေးသည်။ Task အမျိုးအစားအလိုက် ဆန္ဒမဲ ရေတွက်ခြင်း သို့မဟုတ် ပျမ်းမျှယူခြင်း ပြုလုပ်သည်။ Gradient descent မရှိ၊ epoch မရှိပေ — ဤသည်မှာ algorithm တစ်ခုလုံး ဖြစ်သည်။

![KNN neighbors](../../images/ch04_knn_neighbors.svg)

*Figure — query point ၏ အနီးဆုံး neighbor K ခုကို ရွေး၍ majority vote ဖြင့် class ဆုံးဖြတ်ပုံ။*

### K ရွေးချယ်ခြင်း (Choosing K)

K သည် တစ်ခုတည်းသော hyperparameter ဖြစ်ပြီး bias-variance tradeoff ကို ထိန်းချုပ်သည် —

| K | အပြုအမူ |
|---|---|
| K = 1 | Boundary သည် point တိုင်းကို လိုက်ကွေးသည်။ Training error သုည။ Variance မြင့်သည်။ Overfitting (training data ကို လွန်ကဲစွာ အလွတ်ကျက်ခြင်း) ဖြစ်သည် |
| K သေးငယ် (3–5) | Local structure ကို အာရုံခံသည်။ ရှုပ်ထွေးသော boundary ကို ဖမ်းယူနိုင်သည် |
| K ကြီး | Boundary ချောမွေ့လာသည်။ Noise ကို ခံနိုင်ရည်ရှိသည်။ Underfitting ဖြစ်နိုင်သည် |
| K = N | Point တိုင်းအတွက် majority class ကိုသာ ခန့်မှန်းသည်။ Bias အမြင့်ဆုံး |

စတင်ရန် အသုံးများသော ရွေးချယ်မှုမှာ point N ခုပါသော dataset အတွက် `K = √N` ဖြစ်သည်။ Binary classification တွင် tie (မဲတူညီမှု) ရှောင်ရန် K ကို မကိန်း (odd) ထားသင့်သည်။

### Distance metrics — အကွာအဝေး တိုင်းတာနည်းများ

Distance function က "နီးသည်" ဟူသော အဓိပ္ပာယ်ကို သတ်မှတ်ပေးသည်။ Metric မတူလျှင် neighbor မတူ၊ prediction မတူ ဖြစ်လာသည်။

**L2 (Euclidean)** သည် default ဖြစ်သည် — မျဉ်းဖြောင့် အကွာအဝေး —

```math
d(a, b) = \sqrt{\sum_i (a_i - b_i)^2}
```

`a_i, b_i` သည် vector နှစ်ခု၏ coordinate များ ဖြစ်သည်။ Feature scale ကို အာရုံခံလွယ်သဖြင့် L2 နှင့် KNN မသုံးမီ feature များကို standardize လုပ်ရမည်။

**L1 (Manhattan)** သည် absolute difference များကို ပေါင်းသည် —

```math
d(a, b) = \sum_i \lvert a_i - b_i \rvert
```

Difference ကို square မလုပ်သဖြင့် L2 ထက် outlier ကို ပိုခံနိုင်ရည်ရှိသည်။

**Cosine distance** သည် vector နှစ်ခုကြား ထောင့်ကို တိုင်းတာပြီး magnitude ကို လျစ်လျူရှုသည် —

```math
d(a, b) = 1 - \frac{a \cdot b}{\lVert a \rVert \, \lVert b \rVert}
```

`a · b` သည် dot product၊ `‖a‖` သည် vector ၏ norm ဖြစ်သည်။ Text နှင့် embedding data အတွက် မရှိမဖြစ် ဖြစ်သည်။

**Minkowski** သည် parameter `p` ဖြင့် L1 နှင့် L2 ကို generalize လုပ်သည် —

```math
\begin{aligned}
& d(a, b) = \left( \sum_i \lvert a_i - b_i \rvert^p \right)^{1/p} \\[6pt]
& p=1\text{: Manhattan} \\
& p=2\text{: Euclidean} \\
& p \to \infty\text{: Chebyshev (max absolute difference)}
\end{aligned}
```

Data type အလိုက် ရွေးချယ်မှု —

| Data type | သင့်တော်သော metric | အကြောင်းရင်း |
|---|---|---|
| Numeric feature, scale တူညီ | L2 (Euclidean) | Default — spatial data အတွက် ကောင်းသည် |
| Numeric feature, outlier ပါ | L1 (Manhattan) | ကြီးမားသော difference ကို မချဲ့ကားပေ |
| Text embedding | Cosine | Magnitude သည် noise၊ direction သည် အဓိပ္ပာယ် |
| High-dimensional sparse | Cosine သို့မဟုတ် L1 | L2 သည် curse of dimensionality ကို ခံစားရသည် |
| Mixed types | Custom distance | Feature type အလိုက် metric ပေါင်းစပ်သည် |

### Weighted KNN

Standard KNN သည် neighbor K ခုလုံးကို တန်ဖိုးတူ ပေးသည်။ သို့သော် အကွာအဝေး 0.1 ရှိ neighbor သည် 5.0 ရှိ neighbor ထက် ပိုအရေးပါသင့်သည်။ Distance-weighted KNN သည် neighbor တစ်ခုချင်းကို အကွာအဝေး၏ inverse ဖြင့် အလေးပေးသည် —

```math
\begin{aligned}
& \text{weight}_i = \frac{1}{\text{distance}_i + \epsilon} \\[6pt]
& \text{For classification: weighted vote} \\
& \text{For regression: weighted average} = \frac{\sum_i w_i y_i}{\sum_i w_i}
\end{aligned}
```

`ε` (epsilon — အလွန်သေးငယ်သော ကိန်း) သည် query point သည် training point နှင့် အတိအကျ တူညီသောအခါ division by zero ကို ကာကွယ်သည်။ ဝေးသော neighbor များသည် မည်သို့ပင်ဖြစ်စေ အနည်းငယ်သာ ပါဝင်ဖြည့်ဆည်းပေးသဖြင့် weighted KNN သည် K ရွေးချယ်မှုကို ပို၍ ခံနိုင်ရည်ရှိသည်။

### Curse of dimensionality — dimension မြင့်ခြင်း၏ ကျိန်စာ

Dimension မြင့်လာလျှင် KNN ၏ စွမ်းဆောင်ရည် ကျဆင်းသည်။ ဤသည်မှာ သင်္ချာအရ ခိုင်မာသော အချက် ဖြစ်သည်။

**ပြဿနာ ၁ — အကွာအဝေးများ တူညီလာခြင်း။** Dimension တိုးလာလျှင် maximum distance နှင့် minimum distance ၏ ratio သည် 1 သို့ ချဉ်းကပ်လာသည်။ Point အားလုံးသည် query မှ တူညီစွာ "ဝေး" လာသည်။

```text
In d dimensions, for random uniform points:

d=2:    max_dist / min_dist = varies widely
d=100:  max_dist / min_dist ~ 1.01
d=1000: max_dist / min_dist ~ 1.001

When all distances are nearly equal, "nearest" is meaningless.
```

**ပြဿနာ ၂ — volume ပေါက်ကွဲခြင်း။** Data ၏ သတ်မှတ်အချိုးတစ်ခုကို ဖမ်းယူရန် search radius သည် feature space ၏ များစွာကြီးမားသော အပိုင်းကို လွှမ်းခြုံလာရသည်။ Dimension မြင့်သော "neighborhood" သည် space တစ်ခုလုံးနီးပါး ဖြစ်လာသည်။

**ပြဿနာ ၃ — ထောင့်များ လွှမ်းမိုးခြင်း။** Dimension d ရှိ unit hypercube တွင် volume အများစုသည် အလယ်ဗဟိုမဟုတ်ဘဲ ထောင့်များအနီးတွင် စုပြုံနေသည်။ Cube အတွင်း ရေးဆွဲထားသော စက်လုံး၏ volume အချိုးသည် d တိုးလာလျှင် ပျောက်ကွယ်လု ဖြစ်လာသည်။

လက်တွေ့ အကျိုးဆက် — KNN သည် feature ၂၀–၅၀ ခန့်အထိ ကောင်းစွာ အလုပ်လုပ်သည်။ ထိုထက်ကျော်လျှင် dimensionality reduction (PCA, UMAP, t-SNE) ပြုလုပ်ပြီးမှ KNN သုံးရမည်၊ သို့မဟုတ် data ၏ intrinsic dimension နိမ့်မှုကို အသုံးချသော tree-based search structure သုံးရမည်။

### KD-tree — မြန်ဆန်သော nearest neighbor ရှာဖွေမှု

Brute-force KNN သည် query တိုင်းအတွက် training point တိုင်းသို့ အကွာအဝေး တွက်သဖြင့် query တစ်ခုလျှင် `O(n·d)` ဖြစ်သည်။ Dataset ကြီးလျှင် အလွန်နှေးသည်။ KD-tree သည် space ကို feature axis အလိုက် recursively ပိုင်းခြားသည် — level တိုင်းတွင် dimension တစ်ခု၏ median တန်ဖိုး၌ split လုပ်သည်။

**Figure 2 — KD-tree ၏ space ပိုင်းခြားပုံ**

```mermaid
flowchart TD
    R["Split on x1 at 5.0"] -->|"x1 <= 5.0"| L["Split on x2 at 3.0"]
    R -->|"x1 > 5.0"| RR["Split on x2 at 7.0"]
    L -->|"x2 <= 3.0"| LL["Leaf: 3 points"]
    L -->|"x2 > 3.0"| LR["Leaf: 4 points"]
    RR -->|"x2 <= 7.0"| RL["Leaf: 2 points"]
    RR -->|"x2 > 7.0"| RRR["Leaf: 5 points"]
```

**ပုံရှင်းလင်းချက် (Figure 2):** Root node သည် x1 ၏ median 5.0 တွင် space ကို နှစ်ခြမ်း ခွဲသည်။ သား node များသည် x2 ၏ median ဖြင့် ထပ်ခွဲသည်။ Nearest neighbor ရှာရာတွင် query ပါသော leaf သို့ ဆင်းသွားပြီးနောက် ပိုနီးသော point ပါနိုင်သည့် အခြား partition များကိုသာ backtrack လုပ်၍ စစ်ဆေးသည်။ Dimension နိမ့်လျှင် query time သည် ပျမ်းမျှ `O(log n)` ဖြစ်သည်။ သို့သော် dimension မြင့်လာလျှင် (d > 20) backtracking က branch များကို ဖယ်ထုတ်နိုင်မှု နည်းလာသဖြင့် `O(n)` သို့ ပြန်ကျဆင်းသည်။

### Ball tree — moderate dimension အတွက် ပိုကောင်းသည်

Ball tree သည် axis-aligned box များအစား nested hypersphere (အလွှာလွှာ စက်လုံး) များဖြင့် data ကို ပိုင်းခြားသည်။ Node တိုင်းတွင် subtree ၏ point အားလုံးကို ငုံထားသော ball (center + radius) ရှိသည်။ KD-tree ထက်သာသော အချက်များ — dimension အလတ်စား (~50 အထိ) တွင် ပိုကောင်းခြင်း၊ axis နှင့် မညီသော structure ကို ကိုင်တွယ်နိုင်ခြင်း၊ bounding volume ပိုကျပ်သဖြင့် search အတွင်း branch ပိုများများ prune လုပ်နိုင်ခြင်း။ KD-tree နှင့် ball tree နှစ်ခုလုံးသည် exact algorithm ဖြစ်သည်။ Point သန်းချီ၊ dimension ရာချီရှိသော အလွန်ကြီးမားသော search အတွက်မူ approximate nearest neighbor နည်းလမ်းများ (HNSW, IVF, product quantization) ကို သုံးသည်။

### Lazy learning နှင့် eager learning

KNN သည် lazy learner ဖြစ်သည် — training အချိန်တွင် အလုပ်မလုပ်ဘဲ prediction အချိန်တွင် အလုပ်အားလုံး လုပ်သည်။ အခြား algorithm အများစု (linear regression, SVM, neural network) သည် eager learner ဖြစ်သည် — training အချိန်တွင် တွက်ချက်မှုကြီးမားစွာ လုပ်ပြီး compact model တည်ဆောက်ကာ prediction မြန်ဆန်သည်။

| Aspect | Lazy (KNN) | Eager (SVM, neural net) |
|---|---|---|
| Training time | O(1) — data သိမ်းရုံ | O(n · epochs) |
| Prediction time | O(n · d) per query | O(d) သို့မဟုတ် O(parameters) |
| Memory at prediction | Training set တစ်ခုလုံး | Model parameter သာ |
| Data အသစ်နှင့် လိုက်လျောညီထွေဖြစ်မှု | Point ချက်ချင်း ထည့်နိုင် | Model ပြန်သင်ရသည် |
| Decision boundary | Implicit — query တိုင်းအတွက် တွက်သည် | Explicit — training ပြီးလျှင် ပုံသေ |

Lazy learning သင့်တော်သော အခြေအနေများ — dataset မကြာခဏ ပြောင်းလဲခြင်း (retrain မလိုဘဲ point ထည့်/ဖယ်နိုင်ခြင်း)၊ query အနည်းငယ်သာ လိုခြင်း၊ training time သုည လိုချင်ခြင်း၊ brute-force ရှာဖွေမှု မြန်ဆန်လောက်အောင် dataset သေးငယ်ခြင်း။

### KNN regression

Majority vote အစား neighbor K ခု၏ target တန်ဖိုးများကို ပျမ်းမျှယူသည် —

```math
\begin{aligned}
& \text{prediction} = \frac{1}{K} \sum_{i \in K \text{ nearest neighbors}} y_i \\[6pt]
& \text{Or with distance weighting:} \\
& \text{prediction} = \frac{\sum_i w_i y_i}{\sum_i w_i} \quad \text{where } w_i = \frac{1}{\text{distance}_i + \epsilon}
\end{aligned}
```

KNN regression ၏ prediction သည် piecewise-constant (weighting ပါလျှင် piecewise-smooth) ဖြစ်သည်။ Training data ၏ range ကျော်၍ extrapolate မလုပ်နိုင်ပေ — training target အားလုံး 0 မှ 100 ကြား ဖြစ်လျှင် KNN သည် 200 ဟု မည်သည့်အခါမျှ ခန့်မှန်းမည် မဟုတ်ပေ။

### Build It — သုညမှ တည်ဆောက်ခြင်း အဆင့် ၄ ဆင့်

Source lesson ၏ Build It အပိုင်း —

1. **Distance functions** — L1, L2, cosine, Minkowski ကို implement လုပ်သည် (Norms and Distances သင်ခန်းစာနှင့် တိုက်ရိုက် ချိတ်ဆက်သည်)။
2. **KNN classifier and regressor** — K, distance metric, distance weighting, task (classification/regression) ကို ချိန်ညှိနိုင်သော `KNN` class။ `fit` သည် data သိမ်းရုံသာ ဖြစ်သည်။
3. **KD-tree** — Dimension တစ်ခုချင်း၏ median ဖြင့် recursively split လုပ်သော tree။ Query တွင် leaf သို့ဆင်းပြီး backtrack လုပ်သည်။ အပြည့်အစုံ implementation ကို source ၏ `code/knn.py` (Python) နှင့် `code/knn.ts` (TypeScript — `npx tsx code/knn.ts` ဖြင့် run) တွင် ကြည့်နိုင်သည်။
4. **Feature scaling** — 0 မှ 1000 range ရှိ feature သည် 0 မှ 1 range ရှိ feature ကို လွှမ်းမိုးသွားသဖြင့် standardization (z-score) မဖြစ်မနေ လိုအပ်သည်။ Mean နုတ်ပြီး standard deviation ဖြင့် စားခြင်း ဖြစ်သည်။

### Use It

Scikit-learn တွင် `Pipeline([StandardScaler(), KNeighborsClassifier(n_neighbors=5)])` ဖြင့် scaling နှင့် KNN ကို တွဲသုံးသည်။ Dataset ကြီး၍ dimension နိမ့်လျှင် KD-tree/ball tree ကို အလိုအလျောက် သုံးပြီး dimension မြင့်လျှင် brute force သို့ ပြန်ကျသည် (`algorithm` parameter ဖြင့် ထိန်းချုပ်နိုင်သည်)။ Vector သန်းချီအတွက် FAISS, Annoy သို့မဟုတ် vector database ကို သုံးသည် — `faiss.IndexFlatL2(dimension)` တည်ဆောက်ပြီး `index.add(embeddings)`, `index.search(query_vectors, k=5)` ဖြင့် ရှာဖွေသည်။

### Exercises, Key Terms နှင့် Further Reading

Source ၏ တိုးချဲ့ exercise များမှာ — K=1, 5, 15, N ဖြင့် decision boundary ပြောင်းလဲပုံ ကြည့်ရန်၊ dimension 2 မှ 500 အထိ max/min distance ratio တွက်၍ curse of dimensionality ကို မြင်သာအောင် ပြရန်၊ TF-IDF text classification တွင် L1/L2/cosine နှိုင်းယှဉ်ရန်၊ KD-tree နှင့် brute force ၏ query time ကို dataset size/dimension အလိုက် တိုင်းတာရန်၊ `y = sin(x) + noise` ပေါ်တွင် weighted KNN regressor တည်ဆောက်ရန် ဖြစ်သည်။ Key terms အားလုံးကို [vocabulary.md](vocabulary.md) တွင် စုစည်းထားသည်။ Further Reading အဖြစ် Cover & Hart (1967) ၏ nearest neighbor စာတမ်း၊ Friedman/Bentley/Finkel (1977) ၏ KD-tree စာတမ်း၊ Beyer et al. (1999) ၏ curse of dimensionality analysis၊ scikit-learn Nearest Neighbors documentation နှင့် FAISS library တို့ကို SOURCE.md တွင် ညွှန်းထားသည်။

## နည်းလမ်း နှိုင်းယှဉ်ချက်

| နည်းလမ်း | အသုံးချမှု | အားသာချက် | အားနည်းချက် |
|---|---|---|---|
| Brute-force KNN | Dataset သေးငယ်/အလတ်စား၊ dimension နိမ့် | Exact ရလဒ်၊ implement ရ လွယ်၊ data အသစ် ချက်ချင်း ထည့်နိုင် | Query တိုင်း O(n·d) — data ကြီးလျှင် နှေးသည် |
| KD-tree KNN | Dimension နိမ့် (~20 အောက်) dataset ကြီး | ပျမ်းမျှ O(log n) query၊ exact | Dimension မြင့်လျှင် O(n) သို့ ကျဆင်း၊ tree တည်ဆောက်ရသည် |
| Ball tree KNN | Dimension အလတ်စား (~50 အထိ) | KD-tree ထက် branch ပို prune နိုင်၊ exact | တည်ဆောက်မှု ကုန်ကျစရိတ်ရှိ၊ အလွန်မြင့်သော dimension တွင် မလုံလောက် |
| Approximate NN (HNSW, IVF) | Vector သန်းချီ၊ dimension ရာချီ (embeddings) | အလွန်မြန်ဆန်၊ scale ကြီးနိုင် | Approximate ဖြစ်၍ အနီးဆုံးအစစ် လွတ်နိုင်၊ index tuning လိုအပ် |

## AI နှင့် ဆက်စပ်မှု (AI Connection)

KNN ၏ အယူအဆသည် ခေတ်သစ် AI system များ၏ အသည်းနှလုံးတွင် ရှိသည်။ RAG (retrieval-augmented generation) pipeline တွင် document chunk များကို embedding vector အဖြစ် ပြောင်းပြီး vector database (FAISS, pgvector, Milvus) ထဲ သိမ်းကာ query embedding ၏ အနီးဆုံး chunk K ခုကို cosine similarity ဖြင့် ရှာဖွေသည် — ဤသည်မှာ KNN search ပင် ဖြစ်သည်။ Feature store မှ ထွက်သော feature vector များ၏ training/serving parity စစ်ဆေးရာတွင်လည်း distance တိုင်းတာမှုကို သုံးသည်။ Model monitoring တွင် embedding space ၏ distribution drift ကို nearest-neighbor distance ဖြန့်ဖြူးမှု ပြောင်းလဲခြင်းဖြင့် ဖမ်းယူနိုင်သည်။ LLM evaluation တွင် semantic similarity စစ်ဆေးခြင်း၊ agent ၏ memory retrieval တွင် ဆက်စပ်သော အတွေ့အကြုံဟောင်း ရှာဖွေခြင်းတို့သည် အားလုံး nearest neighbor search ၏ အသုံးချမှုများ ဖြစ်သည်။ Curse of dimensionality ကို နားလည်ခြင်းက embedding dimension ရွေးချယ်မှုနှင့် ANN index ရွေးချယ်မှုတို့ကို လမ်းညွှန်ပေးသည်။

## လက်တွေ့ဥပမာ

အောက်ပါ snippet သည် distance metric သုံးမျိုး၊ KNN vote နှင့် feature scaling ၏ သက်ရောက်မှုကို ပြသည်။ ဤသည်မှာ တကယ် run ထားသော code ဖြစ်သည် —

```python
import math
from collections import Counter

def l2(a, b):
    return math.sqrt(sum((ai - bi) ** 2 for ai, bi in zip(a, b)))

def l1(a, b):
    return sum(abs(ai - bi) for ai, bi in zip(a, b))

def cosine(a, b):
    dot = sum(ai * bi for ai, bi in zip(a, b))
    na = math.sqrt(sum(ai ** 2 for ai in a))
    nb = math.sqrt(sum(bi ** 2 for bi in b))
    if na == 0 or nb == 0:
        return 1.0
    return 1.0 - dot / (na * nb)

def knn_classify(X_train, y_train, q, k, dist=l2):
    order = sorted(range(len(X_train)), key=lambda i: (dist(q, X_train[i]), i))
    idx = order[:k]
    counts = Counter(y_train[i] for i in idx)
    best = max(counts.values())
    tied = {c for c, v in counts.items() if v == best}
    for i in idx:
        if y_train[i] in tied:
            return y_train[i], idx

print(f"L2((3,4),(0,0)) = {l2([3,4],[0,0]):.4f}")
print(f"L1((3,4),(0,0)) = {l1([3,4],[0,0]):.4f}")
print(f"cosine((1,0),(0,1)) = {cosine([1,0],[0,1]):.4f}")

X = [[0.0,0.0],[1.0,0.0],[0.0,1.0],[5.0,5.0],[6.0,5.0],[5.0,6.0]]
y = [0, 0, 0, 1, 1, 1]
q = [0.4, 0.2]
for k in (1, 3, 5):
    pred, idx = knn_classify(X, y, q, k)
    print(f"k={k}: neighbors = {idx}, prediction = {pred}")

Xs = [[20.0,0.90],[21.0,0.85],[22.0,0.95],[80.0,0.10],[81.0,0.15],[82.0,0.05]]
ys = [1, 1, 1, 0, 0, 0]
qs = [79.0, 0.92]
n, d = len(Xs), 2
means = [sum(row[j] for row in Xs)/n for j in range(d)]
stds = [max(1e-10,(sum((row[j]-means[j])**2 for row in Xs)/n)**0.5) for j in range(d)]
Xz = [[(row[j]-means[j])/stds[j] for j in range(d)] for row in Xs]
qz = [(qs[j]-means[j])/stds[j] for j in range(d)]
raw_pred, raw_idx = knn_classify(Xs, ys, qs, 3)
sc_pred, sc_idx = knn_classify(Xz, ys, qz, 3)
print(f"unscaled: neighbors = {raw_idx}, prediction = {raw_pred}")
print(f"scaled:   neighbors = {sc_idx}, prediction = {sc_pred}")
```

တကယ် run ရလဒ် —

```text
L2((3,4),(0,0)) = 5.0000
L1((3,4),(0,0)) = 7.0000
cosine((1,0),(0,1)) = 1.0000
k=1: neighbors = [0], prediction = 0
k=3: neighbors = [0, 1, 2], prediction = 0
k=5: neighbors = [0, 1, 2, 3, 4], prediction = 0
unscaled: neighbors = [3, 4, 5], prediction = 0
scaled:   neighbors = [2, 4, 1], prediction = 1
```

Query ၏ score 0.92 သည် class 1 ကို ညွှန်ပြနေသော်လည်း scale ကြီးမားသော income feature ကြောင့် unscaled KNN သည် class 0 ဟု မှားယွင်းစွာ ခန့်မှန်းသည်။ Standardization ပြုလုပ်ပြီးနောက် neighbor စာရင်း ပြောင်းလဲသွားပြီး မှန်ကန်သော class 1 ကို ရရှိသည်။

## သတိထားရမည့်အချက်များ

- **Feature scaling မလုပ်ခြင်း** — scale ကြီးသော feature တစ်ခုတည်းက အကွာအဝေးကို လွှမ်းမိုးသွားသည်။ KNN မသုံးမီ standardization မဖြစ်မနေ လုပ်ရမည်။ Scaler ကို train data ပေါ်တွင်သာ fit လုပ်ရမည် — test data ပါ ထည့်၍ fit လုပ်လျှင် leakage ဖြစ်သည်။
- **K = 1 ၏ ထောင်ချောက်** — train accuracy 1.0 ရခြင်းသည် model ကောင်းခြင်း မဟုတ်၊ data ကို အလွတ်ကျက်ခြင်းသာ ဖြစ်သည်။ Test/validation ဖြင့်သာ K ရွေးရမည်။
- **Tie handling** — binary classification တွင် K မကိန်း ထားခြင်းဖြင့် tie ရှောင်နိုင်သည်။ Tie ဖြစ်လာလျှင် အနီးဆုံး neighbor ၏ class ကို ဦးစားပေးခြင်းကဲ့သို့ deterministic စည်းမျဉ်း သတ်မှတ်ရမည်။
- **Cosine ၏ zero vector** — norm သုညဖြစ်လျှင် division by zero ဖြစ်နိုင်သဖြင့် guard ထည့်ရမည် (ဤ lab တွင် distance 1.0 ပြန်ပေးသည်)။
- **Curse of dimensionality** — feature ၅၀ ကျော်လျှင် dimensionality reduction မပါဘဲ KNN မသုံးသင့်ပေ။ Distance metric ရွေးမှားလျှင်လည်း (ဥပမာ text တွင် L2) ရလဒ် ညံ့ဖျင်းသည်။
- **Extrapolation မရခြင်း** — KNN regression သည် training target ၏ range ကျော်၍ မခန့်မှန်းနိုင်ပေ။ Trend ရှိသော time series တွင် သတိထားရမည်။
- **Prediction cost** — lazy learner ဖြစ်၍ query များပြားသော production တွင် brute-force သည် latency budget ကို ကျော်လွန်စေနိုင်သည်။ KD-tree, ball tree သို့မဟုတ် ANN index လိုအပ်သည်။
- **Memory** — training set တစ်ခုလုံးကို serving အချိန်တွင် သိမ်းထားရသဖြင့် data ကြီးလျှင် memory cost မြင့်သည်။

## မိမိကိုယ်ကို စစ်ဆေးခြင်း

1. KNN ကို lazy learner ဟု ခေါ်ရခြင်း၏ အကြောင်းရင်းသည် အဘယ်နည်း။
   **အဖြေ** — training အချိန်တွင် data သိမ်းဆည်းခြင်းသာ ပြုလုပ်ပြီး တွက်ချက်မှုအားလုံး (distance, sort, vote) ကို prediction အချိန်မှသာ လုပ်ဆောင်သောကြောင့် ဖြစ်သည်။
2. Point (3, 4) မှ origin (0, 0) သို့ Euclidean distance နှင့် Manhattan distance တို့သည် မည်မျှစီနည်း။
   **အဖြေ** — Euclidean သည် `√(9+16) = 5`၊ Manhattan သည် `3+4 = 7` ဖြစ်သည်။ Manhattan သည် အမြဲတမ်း Euclidean ထက် မငယ်ပေ။
3. K ကို 1 မှ 15 သို့ တိုးလိုက်လျှင် decision boundary နှင့် variance မည်သို့ ပြောင်းလဲသနည်း။
   **အဖြေ** — boundary သည် ချောမွေ့လာပြီး variance ကျဆင်းသည်၊ bias တိုးလာသည်။ K အလွန်ကြီးလျှင် underfitting ဖြစ်နိုင်သည်။
4. Text embedding များအတွက် cosine distance ကို ဘာကြောင့် L2 ထက် ပိုသုံးသနည်း။
   **အဖြေ** — embedding ၏ magnitude သည် အဓိပ္ပာယ်မဲ့ noise ဖြစ်တတ်ပြီး direction က semantic အဓိပ္ပာယ်ကို သယ်ဆောင်သောကြောင့် ဖြစ်သည်။ Cosine သည် magnitude ကို လျစ်လျူရှု၍ ထောင့်ကိုသာ တိုင်းတာသည်။

## Technical review notes

- SOURCE.md ၏ ဖော်မြူလာအားလုံး (L2, L1, cosine, Minkowski, weighted KNN, KNN regression) နှင့် ကိန်းဂဏန်းများ (d=100 တွင် ratio ~1.01, d=1000 တွင် ~1.001, feature 20–50, KD-tree d>20, ball tree ~50) ကို မူရင်းအတိုင်း ထိန်းသိမ်းထားသည်။
- သမိုင်းအချက်များ — Cover & Hart (1967), Friedman/Bentley/Finkel (1977), Beyer et al. (1999) တို့သည် SOURCE.md ၏ Further Reading တွင် ပါရှိပြီး စစ်ဆေးထားသည်။ Fix & Hodges (1951) သည် SOURCE တွင် မပါသော်လည်း ကျယ်ပြန့်စွာ အသိအမှတ်ပြုထားသော အချက်ဖြစ်၍ ထည့်သွင်းထားသည် — ၎င်းတို့၏ report သည် ၁၉၅၁ တွင် ရေးသားခဲ့ပြီး ၁၉၈၉ တွင်မှ journal အဖြစ် ပြန်လည်ထုတ်ဝေခဲ့ကြောင်း မှတ်သားထားသည်။
- Lab သည် brief ၏ lab plan (distance_metrics, knn_predict, k_sweep, standardize_effect) အတိုင်း ဖြစ်ပြီး MODULE_SPEC ၏ lab အမည်ဟောင်းများ (euclidean_and_manhattan, scaling_matters, leave_one_out) နှင့် ကွဲပြားသည် — brief ကို ဦးစားပေးထားသည်။ Triangle inequality နှင့် Chebyshev သည် MODULE_SPEC တွင် ပါသော်လည်း brief ၏ plan တွင် မပါသဖြင့် lab တွင် မထည့်ဘဲ သီအိုရီအပိုင်း၌ Minkowski ၏ p→∞ limit အဖြစ် ဖော်ပြထားသည်။
- Tie handling စည်းမျဉ်း (မဲတူလျှင် အနီးဆုံး tied neighbor ၏ class) သည် ဤ lab ၏ design ဆုံးဖြတ်ချက် ဖြစ်သည် — scikit-learn က class label အငယ်ဆုံးကို ရွေးသည့် စည်းမျဉ်း သုံးသဖြင့် library နှင့် အမြဲတူညီမည် မဟုတ်ပေ။
- `လက်တွေ့ဥပမာ` snippet နှင့် lab.py ကို ကိုယ်တိုင် run ပြီး ရလဒ်အစစ်များကိုသာ ကူးထည့်ထားသည်။ Exercise_4 ၏ scaled neighbor စာရင်း `[2, 4, 1]` သည် snippet ရလဒ်နှင့် တူညီသည်။
- SOURCE ၏ KD-tree step သည် pseudocode skeleton သာ ပေးထားသဖြင့် ဤ module ၏ lab တွင် KD-tree ကို မထည့်ဘဲ brute-force KNN ကိုသာ implement လုပ်ထားသည် (brief ၏ plan အတိုင်း)။ KD-tree ၏ သီအိုရီနှင့် complexity ကို အပြည့်အစုံ ဖော်ပြထားသည်။