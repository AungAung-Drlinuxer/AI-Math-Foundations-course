# Module 16 — Anomaly Detection (Anomaly Detection — ပုံမှန်မဟုတ်သည်ကိုရှာခြင်း)

## ဇာတ်လမ်းအစ

Credit card တစ်ခုသည် နေ့လယ် ၂ နာရီတွင် New York ၌ အသုံးပြုခံရသည်။ ထို့နောက် ၂ နာရီ ၅ မိနစ်တွင် Tokyo ၌ အသုံးပြုခံရသည်။ စက်ရုံတစ်ခု၏ sensor သည် ပုံမှန် 80–120 degrees ရှိရမည့်နေရာတွင် ၁၅၀ degrees ဖတ်ပြသည်။ Server တစ်ခုသည် နေ့စဉ်ပျမ်းမျှ 200 requests per secondသာ ရှိသင့်သော်လည်း တစ်စက္ကန့်လျှင် request ၅၀၀၀၀ ပို့နေသည်။

ဤအရာများသည် anomaly များ ဖြစ်သည်။ ၎င်းတို့ကို ရှာဖွေခြင်းသည် အရေးကြီးသည် — fraud သည် ဘီလီယံနှင့်ချီ၍ ကုန်ကျသည်၊ စက်ပစ္စည်း ပျက်စီးမှုသည် downtime ကို ဖြစ်စေသည်၊ network intrusion သည် ဒေတာကို ခိုးယူသည်။

စိန်ခေါ်မှုမှာ anomaly ၏ labeled example မရှိသလောက် နည်းပါးခြင်း ဖြစ်သည်။ Fraud သည် transaction ၏ ၀.၁ ရာခိုင်နှုန်းသာ ဖြစ်သည်။ စက်ပစ္စည်း ပျက်စီးမှုသည် တစ်နှစ်လျှင် အနည်းငယ်သာ ဖြစ်သည်။ "Anomaly" class တွင် သင်ယူစရာ မရှိသလောက် ဖြစ်သဖြင့် standard classifier ကို train လုပ်၍ မရပါ။ Label အနည်းငယ် ရှိလျှင်ပင် ယနေ့ မြင်ဖူးသော anomaly အမျိုးအစားသည် မနက်ဖြန် တွေ့မည့် အမျိုးအစား မဟုတ်ပါ — မနက်ဖြန်၏ fraud scheme သည် ယနေ့နှင့် မတူပါ။

Anomaly detection သည် ပြဿနာကို ပြောင်းပြန်လှန်သည်။ ပုံမှန်မဟုတ်သည်ကို သင်ယူမည့်အစား ပုံမှန်ဆိုသည်မှာ အဘယ်နည်းကို သင်ယူသည်။ ပုံမှန်မှ သွေဖည်သမျှသည် သံသယဖြစ်ဖွယ် ဖြစ်သည်။ ဤနည်းသည် label မလိုပါ၊ anomaly အမျိုးအစားအသစ်နှင့် လိုက်လျောညီထွေ ဖြစ်ပြီး ဒေတာ အများအပြားကို ကိုင်တွယ်နိုင်သည်။

## သမိုင်းနောက်ခံ

Anomaly detection ၏ အခြေခံ သင်္ချာကိရိယာများသည် စာရင်းအင်းဗေဒ၏ ရာစုနှစ်များစွာ သက်တမ်းရှိသော နည်းများ ဖြစ်သည် — mean နှင့် standard deviation ပေါ်အခြေခံသော z-score၊ Tukey ၏ box plot (၁၉၇၇ ခုနှစ်၊ "Exploratory Data Analysis") မှ ဆင်းသက်လာသော IQR fence။ ခေတ်သစ် algorithm မှတ်တိုင် နှစ်ခုမှာ —

**Breunig, Kriegel, Ng နှင့် Sander (၂၀၀၀)** — "LOF: Identifying Density-Based Local Outliers" စာတမ်းကို ACM SIGMOD conference တွင် တင်ပြခဲ့သည်။ Point တစ်ခု၏ density ကို ၎င်း၏ အိမ်နီးချင်းများ၏ density နှင့် နှိုင်းယှဉ်သည့် Local Outlier Factor သည် "local" anomaly ကို ဖမ်းနိုင်သော ပထမဆုံး နည်းများထဲမှ တစ်ခု ဖြစ်သည်။

**Liu, Ting နှင့် Zhou (၂၀၀၈)** — "Isolation Forest" စာတမ်းကို IEEE ICDM conference တွင် တင်ပြခဲ့သည်။ Anomaly များသည် "နည်းပါးပြီး ကွဲပြားသည်" ဟူသော အချက်ကို အသုံးချ၍ random split ဖြင့် ၎င်းတို့ကို လျင်မြန်စွာ သီးခြားခွဲထုတ်နိုင်ကြောင်း ပြခဲ့သည်။ ယနေ့ Isolation Forest သည် industry တွင် အသုံးအများဆုံး detector များထဲမှ တစ်ခု ဖြစ်သည်။

**Chandola, Banerjee နှင့် Kumar (၂၀၀၉)** ၏ "Anomaly Detection: A Survey" (ACM Computing Surveys) သည် ဤနယ်ပယ်၏ စံကိုးကားစာတမ်း ဖြစ်သည်။ ယနေ့တွင် anomaly detection သည် fraud detection, industrial predictive maintenance, cybersecurity နှင့် ML model monitoring တို့၏ မရှိမဖြစ် အစိတ်အပိုင်း ဖြစ်သည်။

## အခြေခံသဘောတရား

### Anomaly အမျိုးအစားများ

Anomaly အားလုံး မတူညီပါ —

- **Point anomaly** — context မရွေး ထူးဆန်းသော data point တစ်ခု။ ဥပမာ — အပူချိန် ၅၀၀ degrees၊ ပုံမှန် $50 သုံးလေ့ရှိသော account မှ $50,000 transaction။
- **Contextual anomaly** — context ပေါ်မူတည်၍ ထူးဆန်းသော point။ အပူချိန် ၉၀ degreesသည် နွေရာသီတွင် ပုံမှန်၊ ဆောင်းရာသီတွင် anomaly ဖြစ်သည်။ တန်ဖိုးတူ၊ context ကွဲ။
- **Collective anomaly** — တစ်ခုချင်း ပုံမှန် ဖြစ်နိုင်သော်လည်း အစုအဖွဲ့အနေဖြင့် ထူးဆန်းသော sequence။ Login failure ငါးကြိမ်သည် ပုံမှန်၊ အဆက်မပြတ် ငါးဆယ်ကြိမ်သည် brute-force attack ဖြစ်သည်။

နည်းလမ်းအများစုသည် point anomaly ကို ဖမ်းသည်။ Contextual anomaly အတွက် time/location feature လိုသည်၊ collective anomaly အတွက် sequence-aware နည်း လိုသည်။

**Figure 1 — Anomaly အမျိုးအစား သုံးမျိုး**

```mermaid
flowchart TD
    A["Anomaly Types"] --> B["Point Anomaly"]
    A --> C["Contextual Anomaly"]
    A --> D["Collective Anomaly"]
    B --> B1["Single unusual value: temperature 500"]
    C --> C1["Unusual in context: 90 degrees in January"]
    D --> D1["Unusual sequence: 50 failed logins"]
```

**ပုံရှင်းလင်းချက် (Figure 1):** Point anomaly သည် တန်ဖိုးတစ်ခုတည်းကို ကြည့်ရုံဖြင့် ဖမ်းနိုင်သည်။ Contextual anomaly သည် တန်ဖိုးတူသော်လည်း အချိန်/နေရာ context ကြောင့် ထူးဆန်းခြင်း ဖြစ်၍ time feature ထည့်ရန် လိုသည်။ Collective anomaly သည် sequence တစ်ခုလုံး၏ ပုံစံကို ကြည့်မှ ဖမ်းနိုင်သည်။ မိမိပြဿနာသည် မည်သည့်အမျိုးအစား ဖြစ်သည်ကို အရင် ခွဲခြားရမည် — detector ရွေးချယ်မှုသည် ၎င်းပေါ်တွင် မူတည်သည်။

### Unsupervised Framing

Standard classification တွင် class နှစ်ခုလုံး၏ label ရှိသည်။ Anomaly detection တွင်မူ အခြေအနေ သုံးမျိုးထဲမှ တစ်ခု ဖြစ်လေ့ရှိသည် —

၁။ **Fully unsupervised** — label လုံးဝ မရှိ။ Detector ကို ဒေတာအားလုံးပေါ်တွင် fit လုပ်ပြီး anomaly များသည် "normal" model ကို မဖျက်ဆီးနိုင်လောက်အောင် ရှားပါးမည်ဟု မျှော်လင့်ရသည်။
၂။ **Semi-supervised** — normal ဒေတာ သီးသန့် clean set ရှိသည်။ ထို clean set ပေါ်တွင် fit လုပ်ပြီး ကျန်အားလုံးကို score ပေးသည်။ ဖြစ်နိုင်လျှင် အားအကောင်းဆုံး setup ဖြစ်သည်။
၃။ **Weakly supervised** — anomaly label အနည်းငယ် ရှိသည်။ ၎င်းတို့ကို training အတွက် မဟုတ်ဘဲ evaluation အတွက် သုံးသည် — unsupervised train ပြီး labeled subset ပေါ်တွင် precision/recall တိုင်းသည်။

အဓိက အမြင်မှာ — anomaly detection သည် class နှစ်ခုကြား decision boundary ကို မဟုတ်ဘဲ normal ဒေတာ၏ distribution ကို model လုပ်ခြင်း ဖြစ်သည်။ ဤအချက်က classification နှင့် အခြေခံအားဖြင့် ကွဲပြားသည်။

### Z-Score Method

အရိုးရှင်းဆုံး နည်း။ Feature တစ်ခုချင်း၏ mean နှင့် standard deviation ကို တွက်ပြီး mean မှ standard deviation k ခုထက် ဝေးသော point ကို flag လုပ်သည်။

```text
z_score = (x - mean) / std
anomaly if |z_score| > threshold
```

ဤတွင် x သည် စစ်ဆေးမည့် တန်ဖိုး၊ mean သည် ဒေတာ၏ ပျမ်းမျှ၊ std သည် standard deviation (ပျံ့နှံ့မှု အတိုင်းအတာ) ဖြစ်သည်။ Default threshold မှာ 3.0 ဖြစ်သည် — Gaussian distribution အတွက် normal ဒေတာ၏ ၉၉.၇ ရာခိုင်နှုန်းသည် 3 standard deviation အတွင်း ကျရောက်သောကြောင့် ဖြစ်သည်။

အားသာချက် — ရိုးရှင်း၊ မြန်၊ အဓိပ္ပာယ်ဖွင့်ရလွယ် ("ဤတန်ဖိုးသည် ပုံမှန်ထက် 4.5 standard deviation ဝေးသည်")။ အားနည်းချက် — normal distribution ယူဆချက် လိုသည်၊ training ဒေတာထဲရှိ outlier က mean ကို ရွှေ့ပြီး std ကို ဖောင်းပွစေကာ မိမိကိုယ်ကို ဖမ်းမိရန် ခက်စေသည် (masking)၊ multimodal distribution တွင် ကျရှုံးသည်။ Server response time, sensor reading ကဲ့သို့ bell-shaped ဖြစ်သော single-feature monitoring တွင် ကောင်းစွာ အလုပ်လုပ်သည်။

### IQR Method

Z-score ထက် robust ဖြစ်သည်။ Mean/std အစား interquartile range ကို သုံးသည်။

```text
Q1 = 25th percentile
Q3 = 75th percentile
IQR = Q3 - Q1
lower_bound = Q1 - factor * IQR
upper_bound = Q3 + factor * IQR
anomaly if x < lower_bound or x > upper_bound
```

ဤတွင် Q1 သည် ဒေတာ၏ ၂၅ ရာခိုင်နှုန်းအောက်ရှိ တန်ဖိုး၊ Q3 သည် ၇၅ ရာခိုင်နှုန်းအောက်ရှိ တန်ဖိုး၊ IQR သည် အလယ် ၅၀ ရာခိုင်နှုန်း၏ ပျံ့နှံ့မှု ဖြစ်သည်။ Default factor မှာ 1.5 ဖြစ်သည် — box plot ၏ whisker များနှင့် ကိုက်ညီသည်။ Factor ကို 3.0 သို့ တိုးလျှင် detector သည် ပို conservative ဖြစ်ပြီး flag နည်းလာသည်။ Percentile များသည် extreme value ၏ သြဇာ မခံရသဖြင့် outlier ရှိသော training ဒေတာတွင်လည်း ခိုင်ခံ့သည်၊ skewed distribution တွင်လည်း အလုပ်လုပ်သည်။ အားနည်းချက် — feature တစ်ခုချင်း သီးခြားသာ စစ်သဖြင့် feature များ ပေါင်းစပ်မှ ထူးဆန်းသော anomaly ကို မဖမ်းနိုင်ပါ။

### Isolation Forest

အဓိက အမြင် — anomaly များသည် နည်းပါးပြီး ကွဲပြားသည်။ ဒေတာကို ကျပန်း ပိုင်းခြားရာတွင် anomaly များသည် ပိုလွယ်ကူစွာ သီးခြားခွဲထုတ်ခံရသည် — random split အနည်းငယ်သာ လိုသည်။

**Figure 2 — Isolation Forest ၏ random split သဘောတရား**

```mermaid
flowchart TD
    A["All Data Points"] --> B["Random Feature + Random Split"]
    B --> C["Left Partition"]
    B --> D["Right Partition"]
    C --> E["Random Feature + Random Split"]
    E --> F["Normal Point: deep in tree"]
    E --> G["More splits needed"]
    D --> H["Anomaly: isolated quickly, short path"]
```

**ပုံရှင်းလင်းချက် (Figure 2):** Normal point များသည် dense region တွင် နေထိုင်သဖြင့် အိမ်နီးချင်းများနှင့် ခွဲရန် split များစွာ လိုသည် — tree ထဲတွင် နက်ရှိုင်းစွာ ရောက်သည်။ Anomaly များသည် sparse region တွင် ရှိသဖြင့် split တစ်ခု နှစ်ခုဖြင့် သီးခြား ဖြစ်သွားသည်။ Tree များစွာ၏ ပျမ်းမျှ path length တိုလေ anomaly ဖြစ်နိုင်ခြေ မြင့်လေ ဖြစ်သည်။ Distribution ယူဆချက် လုံးဝ မလိုပါ။

အလုပ်လုပ်ပုံ — (၁) random tree များစွာ တည်ဆောက်သည်၊ (၂) node တိုင်းတွင် feature တစ်ခုကို ကျပန်းရွေးပြီး ထို feature ၏ min/max ကြား split value ကို ကျပန်းရွေးသည်၊ (၃) point တိုင်း သီးခြားဖြစ်သည်အထိ ဆက်ခွဲသည်၊ (၄) anomaly များ၏ ပျမ်းမျှ path length သည် တိုသည်။

Anomaly score ကို random binary search tree ၏ မျှော်မှန်း path length ဖြင့် normalize လုပ်သည် —

```text
score(x) = 2^(-average_path_length(x) / c(n))
```

ဤတွင် average_path_length(x) သည် tree အားလုံးပေါ်မှ x ၏ ပျမ်းမျှ path length၊ c(n) သည် sample n ခုအတွက် မျှော်မှန်း path length ဖြစ်သည် —

```text
c(n) = 2 * (ln(n - 1) + 0.5772156649) - 2 * (n - 1) / n
```

0.5772156649 သည် Euler's constant ဖြစ်ပြီး H(i) ≈ ln(i) + 0.5772 ဟူသော harmonic number ခန့်မှန်းချက်မှ လာသည် (မူရင်း Isolation Forest စာတမ်းကဲ့သို့)။ Score 1 နီးလျှင် anomaly၊ 0.5 နီးလျှင် normal၊ 0 နီးလျှင် အလွန် normal (dense cluster အနက်ထဲ) ဖြစ်သည်။

Hyperparameter များ — `n_estimators` (tree အရေအတွက်၊ ၁၀၀ လုံလောက်လေ့ရှိ)၊ `max_samples` (tree တစ်ခုစီ၏ sample၊ မူရင်းစာတမ်း default ၂၅၆ — ဤ subsampling ကြောင့် မြန်ခြင်း ဖြစ်သည်)၊ `contamination` (မျှော်မှန်း anomaly အချိုး — threshold သတ်မှတ်ရန်သာ သုံးပြီး score ကို မပြောင်း)။ အားနည်းချက် — dense region ထဲရှိ anomaly (masking effect)၊ irrelevant feature များလျှင် random split ၏ ထိရောက်မှု ကျသည်။

### Local Outlier Factor (LOF)

LOF သည် point တစ်ခု၏ ပတ်ဝန်းကျင် density ကို ၎င်း၏ အိမ်နီးချင်းများ၏ density နှင့် နှိုင်းယှဉ်သည်။ Dense region များ ဝန်းရံထားသော sparse region ထဲရှိ point သည် anomaly ဖြစ်သည်။

အဆင့်များ — (၁) point တိုင်း၏ k-nearest neighbors ရှာသည်၊ (၂) local reachability density တွက်သည် —

```text
reach_dist_k(a, b) = max(k_distance(b), dist(a, b))
lrd(a) = 1 / (sum(reach_dist_k(a, b) for b in kNN(a)) / k)
```

ဤတွင် k_distance(b) သည် b ၏ k ခုမြောက် အိမ်နီးချင်းအထိ အကွာအဝေး၊ dist(a, b) သည် a နှင့် b ကြား Euclidean distance၊ lrd(a) သည် a ၏ local reachability density (ပတ်ဝန်းကျင် မည်မျှ သိပ်သည်းသနည်း) ဖြစ်သည်။ (၃) point ၏ density ကို အိမ်နီးချင်းများ၏ density နှင့် နှိုင်းယှဉ်သည် —

```text
LOF(a) = (sum(lrd(b) for b in kNN(a)) / k) / lrd(a)
```

LOF ≈ 1.0 ဆိုလျှင် အိမ်နီးချင်းများနှင့် density တူသည် (normal)၊ LOF > 1.0 ဆိုလျှင် density နည်းသည် (anomaly ဖြစ်နိုင်)၊ LOF ≥ 2.0 ဆိုလျှင် density သိသိသာသာ နည်းသည် (anomaly ဖြစ်ဖွယ်ရာ များ)။ "Local" ဟူသော အချက်သည် အရေးကြီးသည် — dense cluster ၁၀၀၀ နှင့် sparse cluster ၅၀ ရှိသော ဒေတာတွင် sparse cluster ၏ အစွန်း point သည် globally မထူးဆန်းသော်လည်း locally ထူးဆန်းနိုင်သည်။ LOF က ဤ nuance ကို ဖမ်းနိုင်သည်။ အားနည်းချက် — naive implementation တွင် O(n²) ကြောင့် ဒေတာကြီးလျှင် နှေးသည်၊ k ရွေးချယ်မှုကို sensitive ဖြစ်သည်၊ dimension မြင့်လျှင် distance ၏ အဓိပ္ပာယ် ပျက်သည်။

### Anomaly Detection Pipeline

လက်တွေ့တွင် ဤ workflow အတိုင်း လုပ်ဆောင်သည် —

**Figure 3 — Anomaly detection pipeline**

```mermaid
flowchart LR
    A["Collect baseline normal data"] --> B["Feature engineering: rolling stats, ratios, time"]
    B --> C["Train detector on baseline"]
    C --> D["Score new observations"]
    D --> E["Choose threshold by business cost"]
    E --> F["Alert and investigate"]
    F --> G["Collect feedback labels"]
    G --> C
```

**ပုံရှင်းလင်းချက် (Figure 3):** Pipeline သည် baseline (anomaly မရှိသလောက် နည်းသော ကာလ) ဒေတာ စုဆောင်းခြင်းမှ စသည်။ Detector ကို baseline ပေါ်တွင် fit လုပ်ပြီး observation အသစ်တိုင်းကို score ပေးသည်။ Threshold ရွေးချယ်မှုသည် business ဆုံးဖြတ်ချက် ဖြစ်သည်။ Flag ခံရသည်များကို လူက စစ်ဆေးပြီး feedback ပြန်သွင်းခြင်းဖြင့် system ကို အဆက်မပြတ် တိုးတက်စေသည်။ ဒေတာ distribution ရွှေ့ခြင်း၊ anomaly အမျိုးအစားအသစ် ပေါ်ခြင်းကြောင့် pipeline သည် မည်သည့်အခါမျှ "ပြီးဆုံး" ခြင်း မရှိပါ။

![Anomaly score များနှင့် fence](../../images/ch16_anomaly_scores.svg)

*Figure — Anomaly score ဖြန့်ကျက်ပုံ — normal point များသည် score နိမ့်ပိုင်းတွင် စုဝေးပြီး anomaly များသည် score မြင့်ပိုင်းတွင် ကွဲထွက်နေပုံ။*

### Use It — Production တွင် သုံးခြင်း

scikit-learn တွင် `IsolationForest(n_estimators=100, contamination=0.05)` နှင့် `LocalOutlierFactor(n_neighbors=20, contamination=0.05, novelty=True)` တို့ဖြင့် ဤနည်းများကို တိုက်ရိုက် သုံးနိုင်သည်။ **Contamination parameter** သည် continuous score ကို binary prediction အဖြစ် ပြောင်းသည့် threshold ကိုသာ သတ်မှတ်သည် — score ကို မပြောင်းပါ။ Contamination 0.05 သည် top 5% ကို flag လုပ်ပြီး 0.10 သည် top 10% ကို flag လုပ်သည်။ အမှန်တကယ် anomaly rate ကို မသိလျှင် (များသောအားဖြင့် မသိပါ) "auto" ထားပြီး raw score ဖြင့် အလုပ်လုပ်ကာ false positive / false negative cost tradeoff ပေါ်မူတည်၍ မိမိ threshold ကို သတ်မှတ်သင့်သည်။

**One-Class SVM** သည် kernel trick ဖြင့် normal ဒေတာကို ဝန်းရံသော boundary ကို fit လုပ်သည့် နောက်ထပ် unsupervised detector ဖြစ်သည်။ `nu` parameter သည် anomaly အချိုးကို ခန့်မှန်းသည်။ Small/medium dataset တွင် ကောင်းသော်လည်း kernel matrix သည် quadratic ကြီးထွားသဖြင့် ဒေတာအလွန်ကြီးလျှင် မသင့်ပါ။ **Autoencoder** ချဉ်းကပ်မှုတွင် neural network က normal ဒေတာကို compress/reconstruct လုပ်တတ်အောင် သင်ပြီး anomaly ၏ reconstruction error မြင့်ခြင်းဖြင့် flag လုပ်သည် — မူရင်း သဘောတရားမှာ အတူတူပင်၊ normal ကို model လုပ်ပြီး သွေဖည်မှုကို flag လုပ်ခြင်း ဖြစ်သည်။

**Ensemble anomaly detection** — detector များစွာ (Z-score, IQR, Isolation Forest, LOF) run ပြီး score များကို [0, 1] သို့ normalize လုပ်ကာ ပျမ်းမျှယူသည်။ နည်းလမ်းတိုင်း၏ failure mode မတူသဖြင့် false positive လျော့သည် — လေးခုလုံးက flag လုပ်သော point သည် anomaly ဖြစ်ဖွယ်ရာ အလွန်များပြီး တစ်ခုတည်းက flag လုပ်သည်မှာ ထိုနည်း၏ quirk ဖြစ်နိုင်သည်။

## နည်းလမ်း နှိုင်းယှဉ်ချက်

| Method | ယူဆချက် | အမြန်နှုန်း | High dimension | Local anomaly ဖမ်းနိုင်မှု | သုံးသင့်သည့် အခြေအနေ |
|---|---|---|---|---|---|
| Z-score | Normal distribution | အလွန်မြန် | Feature အလိုက် ရ | မဖမ်းနိုင် | Bell-shaped single-feature monitoring |
| IQR | မလို (feature အလိုက်) | အလွန်မြန် | Feature အလိုက် ရ | မဖမ်းနိုင် | Skewed ဒေတာ၊ outlier ပါသော training set |
| Isolation Forest | မလို | မြန် | ရ | တစ်စိတ်တစ်ပိုင်း | General-purpose multivariate detection |
| LOF | Distance အဓိပ္ပာယ်ရှိရမည် | နှေး (O(n²)) | ညံ့ | ဖမ်းနိုင် | Density မတူသော cluster များ၊ local anomaly |

Supervised နှင့် unsupervised ၏ tradeoff ကိုလည်း နှိုင်းယှဉ်ရမည် — supervised classification သည် မြင်ဖူးသော anomaly အမျိုးအစားကို precision မြင့်စွာ ဖမ်းနိုင်သော်လည်း အမျိုးအစားအသစ်ကို လုံးဝ လွတ်စေပြီး retrain လိုသည်။ Unsupervised သည် label မလိုဘဲ သွေဖည်မှုအားလုံး (အမျိုးအစားအသစ် အပါအဝင်) ဖမ်းနိုင်သော်လည်း false positive များသည်။ လက်တွေ့ အကောင်းဆုံး system များသည် နှစ်ခု ပေါင်းစပ်သည် — unsupervised ဖြင့် broad coverage၊ supervised ဖြင့် known high-priority type၊ ambiguous case ကို လူက စစ်ဆေးသည်။

## AI နှင့် ဆက်စပ်မှု (AI Connection)

ယနေ့ ML system များတွင် anomaly detection သည် monitoring ၏ ကျောရိုး ဖြစ်သည်။ Model monitoring တွင် input feature ၏ distribution ပြောင်းလဲမှု (drift) ကို statistical detector ဖြင့် ဖမ်းပြီး prediction score ၏ distribution ရွှေ့မှုကို rolling window ဖြင့် စောင့်ကြည့်သည်။ Feature store များတွင် pipeline bug ကြောင့် ဖြစ်ပေါ်လာသော feature value အမှားများကို anomaly detector က train မတိုင်မီ ဖမ်းထုတ်ပေးသည်။ LLM system များတွင် prompt injection ကြိုးပမ်းမှု၊ ပုံမှန်မဟုတ်သော token pattern၊ agent tool calling ၏ ထူးဆန်းသော call sequence (collective anomaly) တို့ကို ဤ module ၏ နည်းများဖြင့် စောင့်ကြည့်နိုင်သည်။ Embeddings space တွင် LOF ကဲ့သို့သော density-based နည်းဖြင့် out-of-distribution query များကို ဖမ်းပြီး RAG system ၏ မသိသော နယ်ပယ် မေးခွန်းများကို သတိပေးနိုင်သည်။ Fraud detection တွင်မူ Isolation Forest နှင့် supervised model ၏ ensemble သည် industry standard ဖြစ်သည်။

## လက်တွေ့ဥပမာ

အောက်ပါ snippet သည် Z-score detector ကို standard library ဖြင့် run ပြီး outlier ၏ masking effect ကို ပြသည် — outlier ကိုယ်တိုင် std ကို ဖောင်းပွစေသဖြင့် z-score သည် 3 အောက် ရောက်နေသည်။ IQR ကမူ ဖမ်းမိသည်။

```python
import math, statistics

def c_factor(n):
    if n <= 1:
        return 0.0
    if n == 2:
        return 1.0
    return 2.0 * (math.log(n - 1) + 0.5772156649) - 2.0 * (n - 1.0) / n

data = [9.8, 10.2, 10.0, 9.9, 10.1, 10.3, 9.7, 10.0, 55.0]
mean = statistics.mean(data)
std = statistics.pstdev(data)
for x in data:
    z = (x - mean) / std
    flag = "ANOMALY" if abs(z) > 3.0 else "normal"
    print(f"x={x:5.1f}  z={z:6.3f}  {flag}")
print(f"c(256)={c_factor(256):.4f}")
print(f"score if avg_path=2.0, n=256: {2.0 ** (-2.0 / c_factor(256)):.4f}")

q1, _, q3 = statistics.quantiles(data, n=4, method="inclusive")
iqr = q3 - q1
lower, upper = q1 - 1.5 * iqr, q3 + 1.5 * iqr
flags = [x for x in data if x < lower or x > upper]
print(f"IQR bounds=[{lower:.3f}, {upper:.3f}] flags={flags}")
```

တကယ် run ရလဒ် —

```text
x=  9.8  z=-0.368  normal
x= 10.2  z=-0.339  normal
x= 10.0  z=-0.354  normal
x=  9.9  z=-0.361  normal
x= 10.1  z=-0.346  normal
x= 10.3  z=-0.332  normal
x=  9.7  z=-0.375  normal
x= 10.0  z=-0.354  normal
x= 55.0  z= 2.828  normal
c(256)=10.2448
score if avg_path=2.0, n=256: 0.8734
IQR bounds=[9.450, 10.650] flags=[55.0]
```

55.0 သည် ရှင်းလင်းသော outlier ဖြစ်သော်လည်း z = 2.828 သာ ရှိ၍ threshold 3.0 ကို မကျော်ပါ — outlier က std ကို ၄၃.၉ အထိ ဖောင်းပွစေသောကြောင့် ဖြစ်သည်။ IQR ၏ percentile-based fence ကမူ [9.450, 10.650] ဖြစ်၍ 55.0 ကို မှန်ကန်စွာ ဖမ်းသည်။ c(256) = 10.2448 သည် Isolation Forest ၏ normalization factor ဖြစ်ပြီး path length 2.0 သာ လိုသော point ၏ score 0.8734 သည် anomaly ဘက်သို့ ညွှန်ပြသည်။ Lab ၏ exercise ၄ ခုလုံးကို `python3 modules/16_anomaly_detection/lab.py` ဖြင့် run နိုင်သည်။

## သတိထားရမည့်အချက်များ

- **Evaluation ၏ ခက်ခဲမှု။** Anomaly ၀.၁ ရာခိုင်နှုန်းသာ ရှိလျှင် အမြဲ "normal" ဟု ခန့်မှန်းရုံဖြင့် accuracy ၉၉.၉ ရာခိုင်နှုန်း ရသည် — accuracy သည် အသုံးမဝင်ပါ။ AUROC သည်လည်း imbalance ပြင်းထန်လျှင် လှပနေနိုင်သည်။ Precision@k (top k flag ထဲမှ အမှန်တကယ် anomaly အချိုး)၊ AUPRC နှင့် fixed false positive rate တွင် recall ကို သုံးရမည်။
- **Masking effect။** Training ဒေတာထဲ outlier များပါလျှင် mean/std ပျက်ပြီး detector က ၎င်းတို့ကို မဖမ်းနိုင်တော့ပါ (လက်တွေ့ဥပမာတွင် မြင်ခဲ့သည်)။ Clean baseline ပေါ်တွင် fit လုပ်ခြင်း သို့မဟုတ် IQR ကဲ့သို့ robust နည်း သုံးခြင်းဖြင့် ရှောင်ရမည်။
- **Threshold drift။** ဒေတာ distribution ရွှေ့လျှင် fixed threshold ဟောင်းနွမ်းလာသည်။ Anomaly score ၏ distribution ကို monitor လုပ်ပြီး အခါအားလျော်စွာ ပြင်ရမည်။
- **Alert fatigue။** False alarm များလျှင် operator များ အာရုံစိုက်မှု ရပ်တန့်သွားသည်။ Threshold မြင့်မြင့်မှ စပြီး ယုံကြည်မှု တည်ဆောက်မှ နိမ့်ချသင့်သည်။
- **Feature computation parity။** Rolling statistics ၃၀ ရက်ဖြင့် train လုပ်ထားလျှင် observation အသစ်၏ feature တွက်ရန်လည်း ရက် ၃၀ history လိုသည် — buffer ထားရမည်။ Training နှင့် serving ၏ feature တွက်ပုံ မတူလျှင် score မှားသည်။
- **Explainability။** Flag လုပ်လျှင် အကြောင်းရင်း ပြောနိုင်ရမည် — "feature X သည် ပုံမှန်ထက် 4.2 standard deviation မြင့်သည်"၊ "ဤ point သည် ပျမ်းမျှ 3.1 split ဖြင့် သီးခြားဖြစ်သည် (normal များ 8.5 split လိုသည်)"။
- **Cost-based threshold။** Fraud တွင် missed fraud ကုန်ကျစရိတ် မြင့်၍ threshold နိမ့်ချသင့်သည်၊ equipment maintenance တွင် false alarm တစ်ခုလျှင် shutdown $50,000 ကုန်သဖြင့် cost ratio ဖြင့် ချိန်ရမည်။ ဤအရာသည် technical ဆုံးဖြတ်ချက် မဟုတ်ဘဲ business ဆုံးဖြတ်ချက် ဖြစ်သည်။

## မိမိကိုယ်ကို စစ်ဆေးခြင်း

၁။ Anomaly အမျိုးအစား သုံးမျိုးကို အမည်နှင့် ဥပမာ တစ်ခုစီ ဖော်ပြပါ။
**အဖြေ** — Point anomaly (အပူချိန် ၅၀၀ degrees)၊ contextual anomaly (ဆောင်းရာသီတွင် ၉၀ degrees)၊ collective anomaly (အဆက်မပြတ် login failure ၅၀ ကြိမ်)။

၂။ Z-score detector ၏ default threshold 3.0 သည် Gaussian ဒေတာ၏ မည်မျှ ရာခိုင်နှုန်းကို normal အဖြစ် လွှတ်ထားသနည်း။
**အဖြေ** — ၉၉.၇ ရာခိုင်နှုန်း။ Gaussian distribution တွင် mean ± 3 std အတွင်း ၉၉.၇% ကျရောက်သောကြောင့် ဖြစ်သည်။

၃။ Isolation Forest တွင် anomaly ၏ score သည် normal ထက် မြင့်ရသည့် အကြောင်းရင်းကို ရှင်းပြပါ။
**အဖြေ** — Anomaly သည် sparse region တွင် ရှိ၍ random split အနည်းငယ်ဖြင့် သီးခြားဖြစ်သည် — path length တိုသည်။ score = 2^(−path/c(n)) တွင် path တိုလျှင် exponent ၏ absolute value ငယ်၍ score 1 နီးလာသည်။

၄။ LOF = 1.0 နှင့် LOF = 3.0 ရှိသော point နှစ်ခု၏ အဓိပ္ပာယ်ကို နှိုင်းယှဉ်ပါ။
**အဖြေ** — LOF ≈ 1.0 သည် အိမ်နီးချင်းများနှင့် density တူသဖြင့် normal ဖြစ်သည်။ LOF = 3.0 သည် အိမ်နီးချင်းများထက် density သုံးဆခန့် နည်းသဖြင့် local anomaly ဖြစ်ဖွယ်ရာ များသည်။

## Technical review notes

- **စစ်ဆေးခဲ့သည့်အချက်များ** — လက်တွေ့ဥပမာ snippet ၏ output အားလုံးသည် တကယ် run ရလဒ် ဖြစ်သည်။ c(256) = 10.2448 ကို ဖော်မြူလာဖြင့် ပြန်တွက်၍ စစ်ခဲ့သည်။ Lab ၏ Isolation Forest သည် source ၏ `_c_factor` approximation (Euler constant 0.5772156649) အတိုင်း ဖြစ်ပြီး path length ၏ leaf adjustment `depth + c(size)` ကိုလည်း ထိန်းထားသည်။ LOF ၏ reachability distance, lrd, LOF ဖော်မြူလာများကို Breunig et al. (2000) ၏ သတ်မှတ်ချက်အတိုင်း ရေးထားသည်။
- **Lab ၏ ဒေတာ ရွေးချယ်မှု** — Exercise 1 နှင့် 4 တွင် normal noise ကို bounded uniform ဖြင့် ထုတ်ထားသည်။ Gaussian noise ၏ tail သည် IQR fence နှင့် 3-sigma rule တွင် false flag ဖြစ်စေနိုင်သဖြင့် hand-check တိကျစေရန် ဖြစ်သည်။ Exercise 4 တွင် std floor 0.5 နှင့် threshold 4.0 သုံးထားသည် — window ငယ်တွင် std အလွန်ငယ်၍ over-flag ဖြစ်ခြင်းကို ကာကွယ်ရန် ဖြစ်သည်။ ဤရွေးချယ်မှုများသည် algorithm ၏ semantics ကို မပြောင်းပါ။
- **Brief နှင့် MODULE_SPEC ကွဲလွဲချက်** — Brief ၏ lab plan အရ exercise 4 သည် rolling window detection ဖြစ်သည် (MODULE_SPEC ၏ contamination_choice မဟုတ်ပါ)။ Contamination ၏ သဘောတရားကို explanation ၏ Use It အပိုင်းတွင် ဖုံးအုပ်ထားသည်။
- **သမိုင်းအချက်များ** — LOF (SIGMOD 2000)၊ Isolation Forest (ICDM 2008)၊ Chandola survey (2009)၊ Tukey box plot (1977) တို့သည် အတည်ပြုနိုင်သော အချက်များ ဖြစ်သည်။ SOURCE တွင် Liu et al. နှင့် Breunig et al. စာတမ်း link များ ပါရှိသည်။
- **မသေချာသေးသည့်အချက်** — Gaussian 99.7% စည်းမျဉ်းသည် ဒေတာ normal ဖြစ်မှသာ တိကျသည်။ Skewed ဒေတာတွင် 3-sigma ၏ အမှန်တကယ် coverage သည် ကွဲပြားနိုင်သည်။ sklearn ၏ contamination="auto" behavior သည် version အလိုက် အသေးစိတ် ကွဲနိုင်သဖြင့် official documentation စစ်ရမည်။

## Further Reading

- Liu, Ting, Zhou — Isolation Forest (ICDM, 2008)
- Breunig, Kriegel, Ng, Sander — LOF: Identifying Density-Based Local Outliers (SIGMOD, 2000)
- Chandola, Banerjee, Kumar — Anomaly Detection: A Survey (ACM Computing Surveys, 2009)
- Goldstein & Uchida — A Comparative Evaluation of Unsupervised Anomaly Detection Algorithms (PLOS ONE, 2016)
- scikit-learn Outlier Detection docs — https://scikit-learn.org/stable/modules/outlier_detection.html
