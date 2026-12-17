# Module 11 — Feature Selection (Feature Selection — အရေးကြီးသော Feature များရွေးခြင်း)

## ဇာတ်လမ်းအစ

ချမ်းမြေ့သည် online စတိုးတစ်ခု၏ data team တွင် အလုပ်လုပ်သည်။ ဝယ်ယူသူ တစ်ဦးချင်းစီ၏ purchase prediction အတွက် feature ၅၀၀ ပါသော dataset တစ်ခု ရှိသည် — ဝင်ရောက်ကြည့်သည့် အကြိမ်အရေအတွက်၊ နောက်ဆုံး login အချိန်၊ cart ထဲရှိ ပစ္စည်းအရေအတွက်၊ အရောင်ကြိုက်နှစ်သက်မှု စသည်ဖြင့်။ Model သည် training တွင် accuracy ၀.၉၇ ရသော်လည်း data အသစ်တွင် ၀.၆၈ သို့ ကျဆင်းသည်။ Training သည် နာရီဝက်ကြာပြီး မည်သည့် feature က ဆုံးဖြတ်ချက်ကို လွှမ်းမိုးသည်ကို မည်သူမျှ မရှင်းပြနိုင်။

ချမ်းမြေ့သည် feature ထပ်ထည့်ကြည့်သည်။ ရလဒ် ပိုဆိုးလာသည်။ Feature ၅၀၀ ထဲတွင် အမှန်တကယ် အသုံးဝင်သည်မှာ ၁၂ ခုသာ ဖြစ်ပြီး ကျန်သည်မှာ noise၊ ထပ်နေသော copy များ၊ တန်ဖိုး မပြောင်းလဲသော column များ ဖြစ်နေသည်။ ဤသည်မှာ curse of dimensionality ၏ လက်တွေ့မျက်နှာစာ ဖြစ်သည် — feature များလေ feature space ၏ ထုထည် ကြီးလေ၊ data point များ sparse ဖြစ်လေ၊ အမှန်တကယ် pattern ရှာရန် လိုအပ်သော data ပမာဏ exponential အလိုက် တိုးလေ ဖြစ်သည်။

အဖြေမှာ feature ပိုထည့်ခြင်း မဟုတ်၊ မှန်ကန်သော feature များကိုသာ ရွေးခြင်း ဖြစ်သည်။ ဤ module တွင် ထိုရွေးချယ်မှုကို လုပ်ဆောင်သည့် နည်းလမ်းများကို သုညမှ တည်ဆောက်မည်။ ရည်မှန်းချက်မှာ အချက်အလက် အားလုံးကို သုံးရန် မဟုတ်၊ မှန်ကန်သော အချက်အလက်ကို သုံးရန် ဖြစ်သည်။

## သမိုင်းနောက်ခံ

Feature selection ၏ သီအိုရီအခြေခံသည် information theory မှ လာသည်။ **Claude Shannon (1948)** ၏ "A Mathematical Theory of Communication" သည် entropy နှင့် mutual information ကို တည်ထောင်ခဲ့သည်။ Variable တစ်ခုက အခြားတစ်ခုအကြောင်း မည်မျှ ပြောပြနိုင်သည်ကို ကိန်းဖြင့် တိုင်းတာနိုင်ကြောင်း ပြခဲ့ခြင်း ဖြစ်သည်။ ယနေ့ filter method များ၏ အခြေခံသည် ထိုအယူအဆ ဖြစ်သည်။

**Robert Tibshirani (1996)** သည် "Regression Shrinkage and Selection via the Lasso" စာတမ်းတွင် L1 penalty ဖြင့် weight များကို သုညသို့ တွန်းပို့ကာ feature selection ကို model training အတွင်း တစ်ပါတည်း လုပ်နိုင်ကြောင်း ပြခဲ့သည်။ Embedded method ဟူသော အမျိုးအစား၏ အဓိက ကိုယ်စားလှယ် ဖြစ်လာသည်။

**Isabelle Guyon နှင့် André Elisseeff (2003)** ၏ "An Introduction to Variable and Feature Selection" (JMLR) သည် filter, wrapper, embedded ခွဲခြားမှုကို စနစ်တကျ ချပြသော အခြေခံ survey ဖြစ်သည်။ SOURCE.md ၏ Further Reading တွင်လည်း ထိုစာတမ်းကို ထည့်ထားသည်။ **Guyon, Weston, Barnhill နှင့် Vapnik (2002)** ၏ "Gene Selection for Cancer Classification using Support Vector Machines" သည် RFE ကို gene expression data ၏ feature ထောင်ချီထဲမှ အရေးကြီးသော gene ရွေးရန် သုံးခဲ့သော စာတမ်း ဖြစ်သည်။

Tree importance ၏ cardinality bias ကို **Strobl, Boulesteix, Zeileis နှင့် Hothorn (2007)** "Beware Default Random Forest Importances" (BMC Bioinformatics) တွင် သက်သေပြခဲ့သည် — unique value များသော feature သည် အမှန်တကယ် အရေးမကြီးသော်လည်း important ဟု ထင်ရသည်။ ထိုပြဿနကို ရှောင်ရန် permutation importance ကို sanity check အဖြစ် သုံးကြသည်။ **Meinshausen နှင့် Bühlmann (2010)** ၏ stability selection သည် subsampling နှင့် selection ကို ပေါင်း၍ ရလဒ် ခိုင်မာစေသည်။ ယနေ့ ဤနည်းများအားလုံးသည် scikit-learn ၏ `feature_selection` module ထဲတွင် ရှိနေပြီး production pipeline တိုင်း၏ အစိတ်အပိုင်း ဖြစ်သည်။

## အခြေခံသဘောတရား

### Feature selection အမျိုးအစား သုံးခု

နည်းလမ်းတိုင်းသည် အောက်ပါ သုံးမျိုးထဲမှ တစ်မျိုးတွင် ပါဝင်သည်။

**Figure 1 — Feature selection နည်းလမ်း သုံးမျိုး**

```mermaid
flowchart TD
    A[Feature Selection Methods] --> B[Filter Methods]
    A --> C[Wrapper Methods]
    A --> D[Embedded Methods]
    B --> B1[Variance Threshold]
    B --> B2[Mutual Information]
    B --> B3[Correlation Filtering]
    C --> C1[Recursive Feature Elimination]
    C --> C2[Forward Selection]
    D --> D1[L1 Lasso Regularization]
    D --> D2[Tree-based Importance]
    D --> D3[Permutation Importance စစ်ဆေးမှု]
```

**ပုံရှင်းလင်းချက် (Figure 1):** Filter method သည် model မပါဘဲ feature တစ်ခုချင်းစီကို statistical measure ဖြင့် score ပေးသည်။ မြန်သော်လည်း feature interaction ကို မမြင်။ Wrapper method သည် model ကို ထပ်ခါထပ်ခါ train လုပ်၍ subset ၏ performance ကို score အဖြစ် သုံးသည်။ ရလဒ် ကောင်းသော်လည်း ကုန်ကျစရိတ် မြင့်သည်။ Embedded method သည် training အတွင်း၌ပင် selection လုပ်သည် — L1 က weight ကို သုညချသည်၊ tree က အသုံးဝင်ဆုံး feature ပေါ်တွင် split သည်။ Permutation importance သည် model-agnostic စစ်ဆေးနည်းအဖြစ် မည်သည့် method နှင့်မဆို တွဲသုံးနိုင်သည်။

![Feature importance plate](../../images/ch11_feature_importance.svg)

*Figure — Feature အလိုက် importance score — signal feature များသည် noise feature များထက် မြင့်သည်။*

### Variance Threshold

အရိုးရှင်းဆုံး filter ဖြစ်သည်။ Feature တစ်ခုသည် sample အားလုံးနီးပါးတွင် တန်ဖိုး မပြောင်းလျှင် အချက်အလက် သယ်ဆောင်ခြင်း မရှိသလောက် ဖြစ်သည်။ Sample ၁၀၀၀ တွင် ၉၉၉ ခုက 0.0 ဖြစ်နေသော feature ကို မည်သည့် model မျှ class ခွဲရန် မသုံးနိုင်။

Variance ၏ ဖော်မြူလာ (population variance) —

```math
\text{variance}(x) = \text{mean}\bigl((x - \text{mean}(x))^2\bigr)
```

ဤတွင် `x` သည် feature column တစ်ခု၏ တန်ဖိုးများ ဖြစ်ပြီး `mean(x)` သည် ထို column ၏ ပျမ်းမျှ ဖြစ်သည်။ တန်ဖိုးတိုင်းသည် ပျမ်းမျှမှ မည်မျှ ကွာသည်ကို နှစ်ထပ်ကိန်းတင်၍ ပျမ်းမျှ ပြန်ယူခြင်း ဖြစ်သည်။ Threshold (ဥပမာ 0.01) သတ်မှတ်ပြီး ထိုအောက် variance ရှိသော feature တိုင်းကို ဖယ်ရမည်။ Target ကို လုံးဝ မကြည့်ဘဲ လုပ်နိုင်သဖြင့် အခြား method မတိုင်မီ preprocessing အဆင့်အဖြစ် သုံးရန် သင့်တော်သည်။ ကန့်သတ်ချက်မှာ variance မြင့်သော်လည်း pure noise ဖြစ်နိုင်ခြင်း ဖြစ်သည် — variance threshold သည် လိုအပ်ချက် ဖြစ်သော်လည်း လုံလောက်ချက် မဟုတ်။

### Mutual Information

Mutual information (MI) သည် feature `X` ၏ တန်ဖိုးကို သိရခြင်းက target `Y` အကြောင်း မသေချာမှုကို မည်မျှ လျော့စေသည်ကို တိုင်းသည်။

```math
I(X; Y) = \sum_x \sum_y p(x, y) \cdot \log \frac{p(x, y)}{p(x) \cdot p(y)}
```

ဤတွင် `p(x, y)` သည် `X = x` နှင့် `Y = y` တစ်ပြိုင်နက် ဖြစ်သော joint probability၊ `p(x)` နှင့် `p(y)` သည် marginal probability များ ဖြစ်သည်။ `X` နှင့် `Y` independent ဖြစ်လျှင် `p(x, y) = p(x) · p(y)` ဖြစ်၍ log term သုည ဖြစ်ကာ `I(X; Y) = 0` ဖြစ်သည်။ `X` က `Y` အကြောင်း ပိုပြောနိုင်လေ MI မြင့်လေ ဖြစ်သည်။

Correlation ထက်သာသော အချက်မှာ nonlinear ဆက်နွယ်မှုကို ဖမ်းယူနိုင်ခြင်း ဖြစ်သည်။ Quadratic သို့မဟုတ် periodic ဆက်နွယ်မှု ရှိသော feature သည် correlation သုည ဖြစ်နိုင်သော်လည်း MI မြင့်နိုင်သည်။ Continuous feature အတွက် bin ခွဲပြီး histogram ဖြင့် ခန့်မှန်းရသည်။ Bin အရေအတွက်သည် ရလဒ်ကို သက်ရောက်သည် — နည်းလွန်းလျှင် အချက်အလက် ဆုံးရှုံးပြီး များလွန်းလျှင် noise တိုးသည်။ ယေဘုယျ ရွေးချယ်မှုမှာ `√n` bins သို့မဟုတ် Sturges' rule (`1 + log2 n`) ဖြစ်သည်။

### Recursive Feature Elimination (RFE)

RFE သည် wrapper method ဖြစ်ပြီး model ကိုယ်တိုင်၏ importance ဖြင့် ထပ်ခါထပ်ခါ ဖယ်ထုတ်သည် —

1. Feature အားလုံးဖြင့် model train လုပ်သည်။
2. Importance အလိုက် rank လုပ်သည် (linear model တွင် coefficient၊ tree တွင် impurity reduction)။
3. အရေးအနည်းဆုံး feature ကို ဖယ်သည်။
4. လိုချင်သော feature အရေအတွက် ကျန်သည်အထိ ပြန်လုပ်သည်။

**Figure 2 — RFE ၏ train–rank–prune loop**

```mermaid
flowchart TD
    A[Start: All N Features] --> B[Train Model]
    B --> C[Rank Feature Importances]
    C --> D[Remove Least Important]
    D --> E{Target Count ပြည့်မှု စစ်ဆေး}
    E -->|No| B
    E -->|Yes| F[Return Selected Features]
```

**ပုံရှင်းလင်းချက် (Figure 2):** Loop တစ်ပတ်တိုင်းတွင် model အသစ် တစ်ခု train ရသည်။ Feature တစ်ခု ဖယ်လိုက်လျှင် ကျန် feature များ၏ importance ပြောင်းနိုင်သဖြင့် ပြန်လည် rank လုပ်ခြင်းသည် အရေးကြီးသည်။ ဤအချက်ကြောင့် RFE သည် feature interaction ကို ထည့်သွင်းစဉ်းစားနိုင်ပြီး filter ထက် စုံလင်သည်။ ကုန်ကျစရိတ်မှာ feature `N` ခုမှ target `k` ခုအထိ တစ်ခုချင်းဖယ်လျှင် training run `N − k` ကြိမ် လိုခြင်း ဖြစ်သည်။ Feature ၅၀၀ မှ ၁၀ ခုဆိုလျှင် run ၄၉၀ ကြိမ် ဖြစ်သည်။ တစ်ဆင့်လျှင် အောက်ဆုံး ၁၀% ဖယ်ခြင်းဖြင့် အရှိန်မြှင့်နိုင်သည်။

### L1 (Lasso) Regularization

L1 regularization သည် loss function ထဲသို့ weight များ၏ absolute value ပေါင်းလဒ်ကို ထည့်သည် —

```math
\text{loss} = \text{prediction\_error} + \alpha \cdot \sum \lvert w_i \rvert
```

ဤတွင် `prediction_error` သည် model ၏ မူရင်း Loss (ဆုံးရှုံးမှု)၊ `w_i` သည် feature `i` ၏ Weight (အလေးချိန်တန်ဖိုး)၊ `alpha` သည် penalty ၏ ပြင်းအား ဖြစ်သည်။ Alpha မြင့်လေ weight များစွာ သုည အတိအကျ ဖြစ်လေ ဖြစ်သည်။ သုည အတိအကျ ဖြစ်ရခြင်း၏ အကြောင်းရင်းမှာ အောက်ပါအတိုင်း ဖြစ်သည် — L1 penalty သည် weight space ထဲတွင် စိန်ပုံသဏ္ဌာန် (diamond) constraint region ဖန်တီးပြီး optimal solution သည် ထိုစိန်၏ ထောင့်စွန်းတွင် တည်တတ်သည်။ ထောင့်စွန်းတွင် weight တစ်ခု သို့မဟုတ် တစ်ခုထက်ပို၍ သုည ဖြစ်နေသည်။ L2 (ridge) ၏ စက်ဝိုင်းပုံ constraint တွင်မူ weight ကျုံ့သော်လည်း သုည ရောက်ခဲသည်။

Gradient descent တွင် L1 ကို proximal step အဖြစ် implement လုပ်သည် — gradient ဆင်းပြီးနောက် soft-thresholding လုပ်သည် —

```math
w_i \leftarrow \text{sign}(w_i) \cdot \max(\lvert w_i \rvert - \alpha \cdot lr,\ 0)
```

`lr` သည် learning rate ဖြစ်သည်။ ဤသည်မှာ embedded selection ဖြစ်သည် — training တစ်ကြိမ်တည်းဖြင့် မည်သည့် feature ကို လျစ်လျူရှုရမည်ကို model က သင်ယူသည်။ အားသာချက်မှာ training run တစ်ခုတည်း လိုခြင်း၊ correlated feature များထဲမှ တစ်ခုကို ရွေးပြီး ကျန်ကို သုညချခြင်း ဖြစ်သည်။ ကန့်သတ်ချက်မှာ linear model အတွက်သာ အဓိက အလုပ်လုပ်ခြင်း ဖြစ်သည်။

### Tree-Based Feature Importance

Decision tree နှင့် ensemble များသည် split တိုင်းတွင် impurity (classification အတွက် Gini သို့မဟုတ် entropy, regression အတွက် variance) လျော့စေသည်။ Impurity reduction ပိုကြီးစေသော feature သည် ပိုအရေးကြီးသည်။ Tree `T` ခုပါ random forest အတွက် —

```math
\text{importance}(\text{feature}_j) = \frac{1}{T} \sum_{\text{all trees}} \; \sum_{\text{all nodes splitting on } \text{feature}_j} (\text{n\_samples} \cdot \text{impurity\_decrease})
```

ဤတွင် `n_samples` သည် ထို node သို့ ရောက်သော sample အရေအတွက်၊ `impurity_decrease` သည် ထို split ကြောင့် လျော့သွားသော impurity ဖြစ်သည်။ Tree အားလုံး၊ feature `j` ပေါ်တွင် split သော node အားလုံး၏ weighted reduction ကို ပေါင်းပြီး tree အရေအတွက်ဖြင့် စားကာ normalize လုပ်သည်။ Nonlinear ဆက်နွယ်မှုနှင့် interaction ကို အလိုအလျောက် ကိုင်တွယ်နိုင်သည်။

သတိထားရမည့်အချက် — tree importance သည် unique value များသော (high cardinality) feature ဘက်သို့ bias ရှိသည်။ Random ID column သည် sample တိုင်းကို ပြီးပြည့်စုံစွာ ခွဲနိုင်သဖြင့် important ဟု ထင်ရမည်။ Permutation importance ဖြင့် sanity check လုပ်ရမည်။

### Permutation Importance

Model-agnostic နည်းလမ်း ဖြစ်သည် —

1. Model train ပြီး validation data ပေါ်တွင် baseline performance မှတ်သည်။
2. Feature တစ်ခုချင်းစီ၏ တန်ဖိုးများကို random shuffle လုပ်ပြီး performance drop တိုင်းသည်။
3. Drop ကြီးလေ ထို feature အရေးကြီးလေ ဖြစ်သည်။

Shuffle လုပ်သော်လည်း performance မထိခိုက်လျှင် model သည် ထို feature ကို မမှီခို။ Performance ပြိုကျပါက ထို feature သည် အရေးပါသည်။ Cardinality bias မရှိသော်လည်း feature တစ်ခုလျှင် evaluation တစ်ကြိမ် full လုပ်ရပြီး တည်ငြိမ်မှုအတွက် အကြိမ်ကြိမ် repeat ရသဖြင့် နှေးသည်။ Correlated feature နှစ်ခု ရှိလျှင် တစ်ခုကို shuffle လုပ်သော်လည်း အခြားတစ်ခုက အစားထိုး ပေးနိုင်သဖြင့် importance နှစ်ခုလုံး လျော့နည်း ပေါ်တတ်သည် — ဤအချက်ကို lab ၏ exercise 4 တွင် လက်တွေ့ တွေ့ရမည်။

### Correlation Filtering နှင့် Forward Selection

Correlation filter သည် feature အချင်းချင်း Pearson correlation ကို တွက်ပြီး |r| မြင့်သော pair မှ တစ်ခုကို ဖယ်သည်။ Redundancy (ထပ်နေသော အချက်အလက်) ကို လျော့စေသည်။ Pearson correlation ၏ ဖော်မြူလာ —

```math
r = \frac{\sum_i (x_i - \bar{x})(y_i - \bar{y})}{\sqrt{\sum_i (x_i - \bar{x})^2} \cdot \sqrt{\sum_i (y_i - \bar{y})^2}}
```

ဤတွင် `x_i`, `y_i` သည် feature နှစ်ခု၏ sample `i` တန်ဖိုးများ၊ `\bar{x}`, `\bar{y}` သည် ပျမ်းမျှများ ဖြစ်သည်။ Linear ဆက်နွယ်မှုကိုသာ တိုင်းနိုင်သည်။

Forward selection သည် RFE ၏ ပြောင်းပြန် ဖြစ်သည် — feature သုညမှ စပြီး အဆင့်တိုင်းတွင် cross-validation score ကို အများဆုံး တိုးစေသော feature ကို ထည့်သည်။ ထပ်ထည့်ခြင်းက အကျိုး မရှိတော့လျှင် ရပ်သည်။ Greedy ဖြစ်သဖြင့် အကောင်းဆုံး subset ကို အာမ မခံနိုင်သော်လည်း feature နည်းသော အခြေအနေတွင် လက်တွေ့ကျသည်။

## နည်းလမ်း နှိုင်းယှဉ်ချက်

| Method | Type | Speed | Nonlinear | Feature Interactions | အသုံးချမှု | အားသာချက် | အားနည်းချက် |
|---|---|---|---|---|---|---|---|
| Variance threshold | Filter | Very fast | No | No | Preprocessing အဆင့် | ကုန်ကျစရိတ် သုညနီးပါး | High-variance noise ကို မဖယ်နိုင် |
| Mutual information | Filter | Fast | Yes | No | Nonlinear signal ရှာခြင်း | Nonlinear dependency ဖမ်းနိုင် | Bin ရွေးချယ်မှု sensitive |
| Correlation filter | Filter | Fast | No | No | Redundancy ဖယ်ခြင်း | ရိုးရှင်း၊ မြန် | Linear သာ၊ interaction မမြင် |
| RFE | Wrapper | Slow | Depends on model | Yes | Feature အလယ်အလတ်၊ model သတ်မှတ်ပြီး | Interaction ထည့်စဉ်းစား | Training run များစွာ လို |
| L1 / Lasso | Embedded | Fast | No (linear) | No | Linear model pipeline | Run တစ်ခုတည်း၊ built-in | Nonlinear importance မဖမ်းနိုင် |
| Tree importance | Embedded | Medium | Yes | Yes | Tree ensemble များ | Nonlinear + interaction | Cardinality bias |
| Permutation importance | Model-agnostic | Slow | Yes | Yes | မည်သည့် model ၏ sanity check | Bias နည်း၊ model-agnostic | နှေး၊ correlated feature တွင် လျော့ပေါ် |

ရွေးချယ်မှု လမ်းညွှန် (source ၏ decision flowchart အနှစ်ချုပ်) — feature ၅၀ အောက်ဆိုလျှင် variance threshold + mutual information ဖြင့် စပါ။ ၅၀–၅၀၀ ဆိုလျှင် variance threshold ပြီး L1 သို့မဟုတ် tree importance သုံးပါ။ ၅၀၀ ကျော်ဆိုလျှင် variance threshold → mutual information filter → ကျန် feature များပေါ်တွင် RFE ဟူသော pipeline ဆောက်ပါ။ Linear model သုံးလျှင် L1 ဖြင့် အဆုံးသတ်ပါ။ Tree သုံးလျှင် tree importance ကို permutation importance ဖြင့် စစ်ပါ။ နောက်ဆုံးတွင် selected subset နှင့် full feature set ၏ performance ကို held-out data ပေါ်တွင် နှိုင်းယှဉ်ပြီးမှ ဆုံးဖြတ်ရမည်။

## AI နှင့် ဆက်စပ်မှု (AI Connection)

ယနေ့ production ML system များတွင် feature selection သည် feature store ၏ design နှင့် တိုက်ရိုက် ဆက်စပ်သည်။ Feature store ထဲတွင် feature ရာချီ ရှိသော်လည်း model တစ်ခုအတွက် အမှန်တကယ် လိုသည်မှာ အနည်းငယ်သာ ဖြစ်သဖြင့် selection လုပ်ထားသော subset သည် training cost၊ serving latency နှင့် storage cost အားလုံးကို လျော့စေသည်။ Model monitoring အပိုင်းတွင် permutation importance သည် drift diagnosis ကိရိယာ ဖြစ်လာသည် — အရေးကြီးဆုံး feature ၏ distribution ပြောင်းလျှင် performance drop ကို ဦးစွာ ထို feature တွင် ရှာရသည်။ LLM နှင့် agent system များတွင်လည်း အလားတူ အယူအဆ ရှိသည် — agent tool calling တွင် tool ရာချီထဲမှ task နှင့် သက်ဆိုင်သော tool အနည်းငယ်ကိုသာ context ထဲ ထည့်ခြင်း၊ RAG တွင် retrieval ရလဒ်များထဲမှ အမှန်တကယ် အထောက်အကူပြုသော passage များကိုသာ rerank ဖြင့် ရွေးခြင်းသည် feature selection ၏ အနှစ်သာရ — noise ဖယ်၊ signal ထား — ကို ဖြစ်သည်။ ဉာဏ်ရည်တု (Artificial Intelligence) system တစ်ခု၏ ယုံကြည်ရမှုသည် မည်သည့် input ကို အလေးထားသည်ကို ရှင်းပြနိုင်မှုနှင့် တိုက်ရိုက် ဆက်စပ်နေသည်။

## လက်တွေ့ဥပမာ

အောက်ပါ snippet သည် discrete feature နှင့် label ကြား mutual information ကို joint count မှ သုညမှ တွက်သည်။ Informative feature (label ၏ noisy copy) နှင့် noise feature (independent) ကို နှိုင်းယှဉ်သည်။

```python
import math
import random

rng = random.Random(42)
n = 400
# informative feature: x = label + occasional flip; noise feature: independent
y = [rng.randint(0, 1) for _ in range(n)]
x_info = [label if rng.random() < 0.85 else 1 - label for label in y]
x_noise = [rng.randint(0, 1) for _ in range(n)]

def mutual_information(x, y):
    n = len(x)
    joint, px, py = {}, {}, {}
    for a, b in zip(x, y):
        joint[(a, b)] = joint.get((a, b), 0) + 1
        px[a] = px.get(a, 0) + 1
        py[b] = py.get(b, 0) + 1
    mi = 0.0
    for (a, b), c in joint.items():
        p_xy = c / n
        mi += p_xy * math.log(p_xy / ((px[a] / n) * (py[b] / n)))
    return mi

print(f"MI(informative, y) = {mutual_information(x_info, y):.4f} nats")
print(f"MI(noise, y)       = {mutual_information(x_noise, y):.4f} nats")
```

တကယ် run ရလဒ် —

```text
MI(informative, y) = 0.2931 nats
MI(noise, y)       = 0.0002 nats
```

Informative feature ၏ MI သည် 0.29 nats ခန့် ရှိပြီး noise feature ၏ MI သည် သုညနီးပါး ဖြစ်သည်။ Sample အကန့်အသတ်ကြောင့် noise ၏ MI သည် သုည အတိအကျ မဟုတ်ဘဲ အနည်းငယ် positive ဖြစ်တတ်သည် — ဤသည်မှာ finite-sample estimation bias ဖြစ်ပြီး threshold သတ်မှတ်ရာတွင် ထည့်စဉ်းစားရမည်။ Lab ၏ exercise များသည် ဤအယူအဆများကို variance, correlation, forward selection, permutation importance တို့ဖြင့် ဆက်လက် ကျင့်သုံးသည်။

## သတိထားရမည့်အချက်များ

- **Selection leakage** — feature selection ကို train + test data အားလုံးပေါ်တွင် လုပ်ပြီးမှ split လျှင် test အချက်အလက်သည် selection ဆုံးဖြတ်ချက်ထဲ ဝင်သွားသည်။ Selection ကို training data (သို့) cross-validation loop အတွင်း၌သာ လုပ်ရမည်။ ဤအမှားသည် test score ကို အလွန်အမင်း optimistic ဖြစ်စေသည်။
- **Correlated feature masking** — copy နှစ်ခု ရှိလျှင် permutation importance သည် နှစ်ခုလုံးကို အရေးမကြီးဟု ပြတတ်သည်။ Redundancy ဖယ်ပြီးမှ importance တိုင်းခြင်း (lab exercise 4 ၏ နည်း) သည် ပိုမှန်ကန်သည်။
- **Cardinality bias** — tree importance တွင် ID ကဲ့သို့ unique value များသော column ကို အမြဲ သံသယ ဝင်ရမည်။ Permutation importance ဖြင့် ပြန်စစ်ပါ။
- **Variance မြင့်ရုံဖြင့် အသုံးဝင်သည် မဟုတ်** — noise feature သည် variance မြင့်နိုင်သည်။ Variance threshold သည် ပထမ အဆင့်သာ ဖြစ်သည်။
- **Bin selection** — MI ခန့်မှန်းရာတွင် bin နည်းလွန်းလျှင် signal ပျောက်ပြီး များလွန်းလျှင် noise တိုးသည်။ Bin အရေအတွက်ကို sensitivity check လုပ်သင့်သည်။
- **Greedy ၏ ကန့်သတ်ချက်** — forward selection နှင့် RFE သည် local optimum တွင် ပိတ်မိနိုင်သည်။ တစ်ခုချင်း အရေးမကြီးသော်လည်း နှစ်ခုပေါင်းမှ အရေးကြီးသော feature pair ကို လွတ်သွားနိုင်သည်။
- **Selection တည်ငြိမ်မှု** — data အနည်းငယ် ပြောင်းရုံဖြင့် ရွေးချယ်မှု ပြောင်းလျှင် ထို subset ကို မယုံကြည်သင့်။ Stability selection (subsample အကြိမ်ကြိမ် run ပြီး frequency ရေတွက်ခြင်း) ဖြင့် စစ်သင့်သည်။

## မိမိကိုယ်ကို စစ်ဆေးခြင်း

1. Filter, wrapper, embedded method တို့၏ အဓိက ကွာခြားချက်မှာ အဘယ်နည်း။
   **အဖြေ** — Filter သည် model မပါဘဲ statistical score ဖြင့် ရွေးသည်။ Wrapper သည် model train လုပ်၍ performance ဖြင့် subset ရွေးသည်။ Embedded သည် training အတွင်း၌ပင် selection ဖြစ်သည် (ဥပမာ L1)။
2. Feature တစ်ခု၏ correlation သုည ဖြစ်သော်လည်း MI မြင့်နိုင်သည့် အကြောင်းရင်းမှာ အဘယ်နည်း။
   **အဖြေ** — Correlation သည် linear ဆက်နွယ်မှုကိုသာ တိုင်းသည်။ Quadratic ကဲ့သို့ nonlinear ဆက်နွယ်မှုတွင် correlation သုည ဖြစ်နိုင်သော်လည်း MI သည် dependency အားလုံးကို ဖမ်းယူသည်။
3. L1 penalty က weight ကို သုည အတိအကျ ချနိုင်ပြီး L2 က မချနိုင်သည့် အကြောင်းရင်းမှာ အဘယ်နည်း။
   **အဖြေ** — L1 ၏ diamond constraint region တွင် optimal solution သည် ထောင့်စွန်း (weight သုည ဖြစ်သော နေရာ) တွင် တည်တတ်သည်။ L2 ၏ စက်ဝိုင်းပုံ region တွင် ထောင့် မရှိသဖြင့် weight ကျုံ့ရုံသာ ဖြစ်သည်။
4. Permutation importance တွင် correlated feature နှစ်ခု၏ importance နှစ်ခုလုံး နည်းပါး ပေါ်တတ်သည့် အကြောင်းရင်းမှာ အဘယ်နည်း။
   **အဖြေ** — တစ်ခုကို shuffle လုပ်သော်လည်း model သည် ကျန်တစ်ခုမှ အချက်အလက်ကို ဆက်ရနိုင်သဖြင့် performance မကျ။ Redundancy ဖယ်ပြီးမှ တိုင်းသင့်သည်။

## Technical review notes

- SOURCE.md ၏ ဖော်မြူလာများ (variance, mutual information, L1 loss, tree importance) ကို မူရင်းအတိုင်း ထိန်းသိမ်းထားသည်။ Pearson correlation နှင့် soft-thresholding update သည် source ၏ code semantics (`soft_threshold(w, alpha) = sign(w) * max(|w| - alpha, 0)`) မှ တိုက်ရိုက် ဖော်ထုတ်ထားခြင်း ဖြစ်သည်။
- သမိုင်းအချက်များ — Shannon 1948, Tibshirani 1996 (Lasso), Guyon & Elisseeff 2003 (JMLR survey), Guyon et al. 2002 (SVM-RFE), Strobl et al. 2007 (BMC Bioinformatics), Meinshausen & Bühlmann 2010 (stability selection, arXiv:0809.2932) — တို့သည် well-established ဖြစ်ပြီး source ၏ Further Reading နှင့် ကိုက်ညီသည်။ SOURCE.md တွင် Guyon et al. 2002 RFE စာတမ်းကို တိုက်ရိုက် မဖော်ပြထားသဖြင့် ၎င်းကို သီးခြား အတည်ပြုနိုင်သော အချက်အဖြစ်သာ ထည့်ထားသည်။
- Lab သည် MODULE_SPEC ၏ module 11 lab plan (mutual information, rfe_loop) နှင့် မတူဘဲ per-module brief ၏ lab plan (correlation_filter, forward_selection) အတိုင်း ရေးထားသည်။ နှစ်ခုလုံးသည် source ၏ Exercises အပိုင်းမှ တိုက်ရိုက် ဆင်းသက်သည်။ Mutual information ကို လက်တွေ့ဥပမာ snippet ဖြင့် ဖုံးအုပ်ထားပြီး RFE ကို theory အပိုင်းတွင် အပြည့် ရှင်းထားသည်။
- Lab exercise 3 တွင် greedy forward selection သည် `signal_a` အစား ၎င်း၏ near-copy `duplicate_a` ကို ရွေးသည် — ၎င်းသည် မှားယွင်းမှု မဟုတ်ဘဲ redundant feature များအကြား greedy ၏ သဘာဝ ဖြစ်သည်။ Assert ကို ထိုအချက်နှင့် ကိုက်ညီအောင် ရေးထားသည်။
- Exercise 4 တွင် duplicate ဖယ်ပြီးမှ permutation importance တိုင်းခြင်းသည် correlated masking pitfall ကို လက်တွေ့ ပြသရန် တမင် design လုပ်ထားခြင်း ဖြစ်သည်။
- လက်တွေ့ဥပမာ snippet ၏ output သည် `random.Random(42)` ဖြင့် တကယ် run ရလဒ် ဖြစ်သည်။ MI တန်ဖိုး 0.2931 သည် theoretical တန်ဖိုး (binary symmetric channel, flip rate 0.15 အတွက် ≈ 0.30 nats) နှင့် finite-sample ကွာခြားမှု အတွင်း ရှိသည်။
- မသေချာသေးသည့်အချက် — source ၏ "Prerequisites: Phase 2, Lessons 01-09, 08 (feature engineering)" ဖော်ပြချက်တွင် lesson နံပါတ် ညွှန်းဆိုမှု မရှင်းလင်းသဖြင့် ဤ course ၏ module နံပါတ်များဖြင့် အစားထိုး ညွှန်းထားသည်။