# Module 15 — Handling Imbalanced Data (Imbalanced Data — ရှားပါးသော Class ကိုကိုင်တွယ်ခြင်း)

## ဇာတ်လမ်းအစ

ဘဏ်တစ်ခု၏ fraud detection team သည် model အသစ်တစ်ခု တည်ဆောက်ခဲ့သည်။ Transaction တစ်သန်းတွင် fraud ဖြစ်သည်မှာ တစ်ထောင်ခန့်သာ ဖြစ်သည် — ၀.၁ ရာခိုင်နှုန်း။ Model ၏ accuracy သည် ၉၉.၉ ရာခိုင်နှုန်း ရောက်သဖြင့် team သည် အောင်ပွဲခံခဲ့သည်။ သို့သော် တစ်လအကြာတွင် fraud ကြောင့် ဆုံးရှုံးမှုသည် လျော့မသွားဘဲ တိုးလာသည်ကို တွေ့ရသည်။ စစ်ဆေးကြည့်သောအခါ model သည် transaction တိုင်းကို "not fraud" ဟု ခန့်မှန်းနေသည်ကို တွေ့ရသည်။

ဤအရာသည် bug မဟုတ်ပါ။ Fraud သည် ၀.၁ ရာခိုင်နှုန်းသာ ရှိသောကြောင့် အမြဲတမ်း majority class ကို ခန့်မှန်းခြင်းသည် overall error ကို အနည်းဆုံး ဖြစ်စေသည့် ကျိုးကြောင်းဆီလျော်သော ရွေးချယ်မှု ဖြစ်သည်။ Model သည် နည်းပညာအရ မှန်ကန်သော်လည်း လုံးဝ အသုံးမဝင်ပါ။ ဤပြဿနာသည် Imbalanced Data — class အချိုးအစား မညီမျှသော ဒေတာ — ဟု ခေါ်သည့် အခြေအနေ ဖြစ်သည်။

ဤပြဿနာသည် နေရာတိုင်းတွင် ရှိသည်။ ရောဂါရှာဖွေခြင်းတွင် positive rate ၁ ရာခိုင်နှုန်း၊ network intrusion တွင် attack ၀.၀၁ ရာခိုင်နှုန်း၊ စက်ရုံထုတ်ကုန်တွင် defect ၀.၅ ရာခိုင်နှုန်း၊ spam filtering တွင် spam ၂၀ ရာခိုင်နှုန်း၊ churn prediction တွင် churner ၅ ရာခိုင်နှုန်း။ အရေးပါဆုံး minority class သည် အရှားပါးဆုံး ဖြစ်လေ့ရှိသည်။ ဤ module တွင် ထိုရှားပါးသော်လည်း အရေးကြီးသော class ကို model အာရုံစိုက်လာအောင် လုပ်နည်းများကို လေ့လာမည်။

## သမိုင်းနောက်ခံ

Imbalanced learning သည် ၁၉၉၀ ခုနှစ်များ နှောင်းပိုင်းတွင် သီးခြား သုတေသနနယ်ပယ်တစ်ခု ဖြစ်လာသည်။ AAAI နှင့် ICML တို့၏ ၂၀၀၀ နှင့် ၂၀၀၃ ခုနှစ် workshop များသည် "Learning from Imbalanced Data Sets" ခေါင်းစဉ်ဖြင့် ဤပြဿနာကို စနစ်တကျ ဆွေးနွေးခဲ့သည်။

အဓိက မှတ်တိုင်မှာ **Nitesh Chawla, Kevin Bowyer, Lawrence Hall နှင့် W. Philip Kegelmeyer** တို့၏ ၂၀၀၂ ခုနှစ် စာတမ်း "SMOTE: Synthetic Minority Over-sampling Technique" (Journal of Artificial Intelligence Research, အတွဲ ၁၆) ဖြစ်သည်။ Minority sample များကို ပွားခြင်းထက် ၎င်းတို့ကြား interpolation ဖြင့် synthetic sample အသစ် ဖန်တီးသည့် ဤနည်းသည် ယနေ့တိုင် imbalanced learning တွင် အကိုးအကားအများဆုံး နည်းလမ်း ဖြစ်သည်။

၂၀၀၉ ခုနှစ်တွင် **Haibo He နှင့် Edwardo Garcia** တို့၏ "Learning from Imbalanced Data" survey (IEEE Transactions on Knowledge and Data Engineering) သည် sampling, cost-sensitive နှင့် algorithmic ချဉ်းကပ်မှုများကို စုစည်းဖော်ပြခဲ့သည်။ ၂၀၁၅ ခုနှစ်တွင် **Takaya Saito နှင့် Marc Rehmsmeier** တို့က PLOS ONE တွင် "The Precision-Recall Plot Is More Informative than the ROC Plot" စာတမ်းဖြင့် imbalanced ဒေတာတွင် ROC curve ထက် precision-recall curve ကို သုံးသင့်ကြောင်း လက်တွေ့သက်သေပြခဲ့သည်။ ဤသမိုင်းကြောင်းသည် ယနေ့ fraud detection, medical diagnosis နှင့် industrial monitoring system တိုင်း၏ အခြေခံ ဖြစ်သည်။

## အခြေခံသဘောတရား

### Accuracy ကျရှုံးရသည့် အကြောင်းရင်း

Sample ၁၀၀၀ ပါသော dataset ကို စဉ်းစားပါ — negative ၉၉၀၊ positive ၁၀။ အမြဲတမ်း negative ဟု ခန့်မှန်းသော model ၏ confusion matrix မှာ —

|  | Predicted Positive | Predicted Negative |
|---|---|---|
| Actually Positive | 0 (TP) | 10 (FN) |
| Actually Negative | 0 (FP) | 990 (TN) |

ဤတွင် TP (true positive) သည် positive ကို မှန်ကန်စွာ ဖမ်းမိခြင်း၊ FN (false negative) သည် positive ကို လွတ်သွားခြင်း၊ FP (false positive) သည် false alarm၊ TN (true negative) သည် negative ကို မှန်ကန်စွာ ပယ်ခြင်း ဖြစ်သည်။

```text
Accuracy = (0 + 990) / 1000 = 99.0%
```

Model သည် fraud တစ်ခုမျှ မဖမ်းမိပါ။ သို့သော် accuracy က ၉၉ ရာခိုင်နှုန်း ဟု ဆိုသည်။ Accuracy သည် မှန်ကန်သော ခန့်မှန်းမှုအားလုံးကို တန်းတူ ဆက်ဆံသောကြောင့် ဖြစ်သည်။ Fraud ဖမ်းမိခြင်းသည် model တည်ရှိရသည့် အကြောင်းရင်း တစ်ခုလုံး ဖြစ်သော်လည်း accuracy တွင် တစ်မှတ်သာ ရသည်။

### ပိုကောင်းသော Metrics

**Precision** (တိကျမှု) — flag လုပ်သမျှထဲတွင် အမှန်တကယ် positive ဖြစ်သည့် အချိုး။ False alarm နည်းလျှင် precision မြင့်သည်။

```text
Precision = TP / (TP + FP)
```

**Recall** (ပြန်လည်ဖမ်းမိမှု) — အမှန်တကယ် positive အားလုံးထဲမှ ဖမ်းမိသည့် အချိုး။ လွတ်သွားသော positive နည်းလျှင် recall မြင့်သည်။

```text
Recall = TP / (TP + FN)
```

**F1 Score** — precision နှင့် recall ၏ harmonic mean (နှုန်းထားနှစ်ခု၏ မျှတပေါင်းစပ်ကိန်း)။ နှစ်ခုကြား မညီမျှမှုကို arithmetic mean ထက် ပိုပြင်းထန်စွာ အပြစ်ပေးသည်။

```text
F1 = 2 * precision * recall / (precision + recall)
```

**F-beta Score** — β > 1 ဖြစ်လျှင် recall ကို ပိုအလေးထားသည်၊ β < 1 ဖြစ်လျှင် precision ကို ပိုအလေးထားသည်။ Fraud detection တွင် F2 သုံးလေ့ရှိသည် — fraud လွတ်သွားခြင်းသည် false alarm ထက် ပိုဆိုးသောကြောင့် ဖြစ်သည်။

```text
F-beta = (1 + beta^2) * precision * recall / (beta^2 * precision + recall)
```

**AUPRC** (Area Under Precision-Recall Curve) — ROC curve ၏ AUC ကဲ့သို့ ဖြစ်သော်လည်း imbalanced ဒေတာအတွက် ပိုအသုံးဝင်သည်။ Random classifier ၏ AUPRC သည် positive class rate နှင့် ညီသည် (ROC ၏ ၀.၅ မဟုတ်ပါ)။ ထို့ကြောင့် တိုးတက်မှုကို ပိုမြင်သာစေသည်။

**Matthews Correlation Coefficient (MCC)** — class နှစ်ခုလုံးတွင် ကောင်းမှသာ မြင့်သော score။ −၁ မှ +၁ အထိ ရှိသည်။

```text
MCC = (TP*TN - FP*FN) / sqrt((TP+FP)*(TP+FN)*(TN+FP)*(TN+FN))
```

အထက်ပါ "အမြဲ negative" model အတွက် precision = 0/0 (သတ်မှတ်မရ၊ များသောအားဖြင့် 0 ဟု ထားသည်)၊ recall = 0/10 = 0၊ F1 = 0၊ MCC = 0 ဖြစ်သည်။ ဤ metrics များက model သည် အသုံးမဝင်ကြောင်း မှန်ကန်စွာ ဖော်ထုတ်သည်။

### Imbalanced Data Pipeline

Imbalance ratio ပေါ်မူတည်၍ နည်းဗျူဟာ ရွေးရသည် — mild (80/20) တွင် class weights၊ moderate (95/5) တွင် SMOTE နှင့် threshold tuning၊ severe (99/1) တွင် SMOTE + class weights + threshold tuning သုံးခုလုံး ပေါင်းစပ်ရသည်။ Train ပြီးလျှင် F1 / AUPRC / MCC ဖြင့် စစ်ဆေးရမည်။

**Figure 1 — Imbalanced data ဆုံးဖြတ်ချက် လမ်းကြောင်း**

```mermaid
flowchart TD
    A["Imbalanced Dataset"] --> B{"Imbalance Ratio"}
    B -->|"Mild 80/20"| C["Class Weights"]
    B -->|"Moderate 95/5"| D["SMOTE + Threshold Tuning"]
    B -->|"Severe 99/1"| E["SMOTE + Class Weights + Threshold"]
    C --> F["Train Model"]
    D --> F
    E --> F
    F --> G["Evaluate: F1 / AUPRC / MCC"]
    G --> H{"Good Enough"}
    H -->|"No"| I["Try Different Strategy"]
    H -->|"Yes"| J["Deploy with Monitoring"]
    I --> B
```

**ပုံရှင်းလင်းချက် (Figure 1):** ပထမဆုံး ဆုံးဖြတ်ရသည့်အချက်မှာ imbalance ratio ဖြစ်သည်။ Ratio ပြင်းထန်လေ နည်းဗျူဟာ ပိုပေါင်းစပ်ရလေ ဖြစ်သည်။ Evaluation ကို accuracy ဖြင့် မဟုတ်ဘဲ F1, AUPRC, MCC ဖြင့် ပြုလုပ်ရမည်။ ရလဒ် မလုံလောက်လျှင် နည်းဗျူဟာ ပြောင်း၍ ပြန်လည် စမ်းသပ်ရသည်။ Deploy ပြီးလျှင်လည်း monitoring ဆက်လုပ်ရမည် — class ratio သည် အချိန်နှင့်အမျှ ပြောင်းလဲနိုင်သောကြောင့် ဖြစ်သည်။

![Class imbalance နှင့် decision threshold](../../images/ch15_imbalance_threshold.svg)

*Figure — Imbalanced ဒေတာတွင် default threshold 0.5 သည် minority class ကို လွတ်စေပုံ၊ threshold နိမ့်ချလိုက်လျှင် ဖမ်းမိလာပုံ။*

### SMOTE — Synthetic Minority Oversampling Technique

Random oversampling သည် minority sample များကို ပွားယူသည်။ အလုပ်လုပ်သော်လည်း model သည် ထပ်တူ point များကို ထပ်ခါထပ်ခါ မြင်ရသဖြင့် Overfitting (training ဒေတာကို လွန်ကဲစွာ မှတ်သားပြီး ဒေတာအသစ်တွင် ကျရှုံးခြင်း) ဖြစ်နိုင်သည်။

SMOTE သည် ကူးယူခြင်း မဟုတ်ဘဲ ဖြစ်နိုင်ခြေရှိသော sample အသစ်များ ဖန်တီးသည် —

၁။ Minority sample x တစ်ခုချင်းအတွက် အခြား minority sample များထဲမှ k-nearest neighbors ကို ရှာသည်။
၂။ Neighbor တစ်ခုကို ကျပန်း ရွေးသည်။
၃။ x နှင့် ထို neighbor ကြား line segment ပေါ်တွင် sample အသစ် ဖန်တီးသည်။

ဖော်မြူလာ —

```text
new_sample = x + random(0, 1) * (neighbor - x)
```

ဤတွင် x သည် မူရင်း minority point၊ neighbor သည် ၎င်း၏ k-nearest minority neighbor၊ random(0, 1) သည် ၀ နှင့် ၁ ကြား ကျပန်းကိန်း t ဖြစ်သည်။ t = 0 ဖြစ်လျှင် x ကို ပြန်ရသည်၊ t = 1 ဖြစ်လျှင် neighbor ကို ရသည်၊ ကြားတန်ဖိုးများသည် segment ပေါ်ရှိ point အသစ်များ ဖြစ်သည်။ ဤနည်းသည် feature space ၏ minority region အတွင်း ဒေတာအသစ် ထည့်ပေးသည်။

**Figure 2 — SMOTE ၏ interpolation အဆင့်များ**

```mermaid
flowchart LR
    A["Minority point x = (1.0, 2.0)"] --> B["k=3 nearest minority neighbors"]
    B --> C["Pick neighbor (2.0, 1.5)"]
    C --> D["Random t = 0.4"]
    D --> E["new = x + t * (neighbor - x)"]
    E --> F["synthetic (1.4, 1.8)"]
    F --> G["Augmented training set"]
```

**ပုံရှင်းလင်းချက် (Figure 2):** SMOTE သည် minority point များကြားတွင်သာ အလုပ်လုပ်သည် — majority class ကို လုံးဝ မထိပါ။ ကျပန်း t တန်ဖိုးကြောင့် point အသစ်သည် မူရင်း point များနှင့် မတူသော်လည်း ၎င်းတို့ကြား segment ပေါ်တွင် တည်ရှိသည်။ ဤသို့ဖြင့် training set ၏ minority အရေအတွက် တိုးလာပြီး class ratio မျှတလာသည်။ Lab exercise 2 တွင် ဤ interpolation ကို သုညမှ ရေးမည်။

### Class Weights

ဒေတာကို မပြောင်းဘဲ model က အမှားများကို ဆက်ဆံပုံကို ပြောင်းသည့် နည်း ဖြစ်သည်။ Minority class ကို မှားယွင်းခန့်မှန်းလျှင် ပိုမြင့်သော weight (အလေးချိန်တန်ဖိုး) ပေးသည်။ Negative ၉၅၀၊ positive ၅၀ ရှိသော binary ပြဿနာအတွက် —

```text
w_negative = n_samples / (2 * n_negative) = 1000 / (2 * 950) = 0.526
w_positive = n_samples / (2 * n_positive) = 1000 / (2 * 50)  = 10.0
```

ဤတွင် n_samples သည် sample စုစုပေါင်း၊ n_negative နှင့် n_positive သည် class တစ်ခုချင်း၏ အရေအတွက် ဖြစ်သည်။ Positive class သည် ၁၉ ဆ ပိုသော weight ရသည် — positive တစ်ခု မှားခြင်းသည် negative ၁၉ ခု မှားခြင်းနှင့် ညီမျှသော Loss (ဆုံးရှုံးမှု) ဖြစ်စေသည်။

Logistic regression တွင် ဤ weight သည် loss function ကို ပြောင်းလဲစေသည် —

```text
weighted_loss = -sum( w_i * [y_i * log(p_i) + (1 - y_i) * log(1 - p_i)] )
```

ဤတွင် y_i သည် sample i ၏ အမှန်တကယ် label (0 သို့မဟုတ် 1)၊ p_i သည် model ၏ positive ဖြစ်နိုင်ခြေ ခန့်မှန်းတန်ဖိုး၊ w_i သည် sample i ၏ class ပေါ်မူတည်သော weight ဖြစ်သည်။ Class weights သည် expectation အရ oversampling နှင့် သင်္ချာအရ ညီမျှသည် — သို့သော် ဒေတာအသစ် မဖန်တီးရသဖြင့် ပိုမြန်ပြီး duplicate ကြောင့် overfitting ဖြစ်နိုင်ခြေ မရှိပါ။

### Threshold Tuning

Classifier အများစုသည် probability ထုတ်ပေးသည်။ Default threshold မှာ ၀.၅ ဖြစ်သည် — P(positive) ≥ 0.5 ဖြစ်လျှင် positive ဟု ခန့်မှန်းသည်။ သို့သော် ၀.၅ သည် သတ်မှတ်ချက် သက်သက်သာ ဖြစ်သည်။ Class မျှတမှု မရှိလျှင် အကောင်းဆုံး threshold သည် များသောအားဖြင့် ပိုနိမ့်သည်။ လုပ်ငန်းစဉ်မှာ —

၁။ Model ကို train လုပ်သည်။
၂။ Validation set ပေါ်တွင် probability များ ရယူသည်။
၃။ Threshold ကို ၀.၀ မှ ၁.၀ အထိ sweep လုပ်သည်။
၄။ Threshold တိုင်းတွင် F1 (သို့မဟုတ် မိမိရွေးထားသော metric) တွက်သည်။
၅။ Metric အမြင့်ဆုံး ဖြစ်စေသော threshold ကို ရွေးသည်။

ဥပမာ — fraud transaction တစ်ခုအတွက် model က P(fraud) = 0.15 ထုတ်သည်။ Threshold ၀.၅ တွင် not fraud ဟု ခွဲသည်၊ threshold 0.10 တွင် မှန်ကန်စွာ ဖမ်းမိသည်။ Probability calibration ထက် ranking က ပိုအရေးကြီးသည် — fraud သည် non-fraud ထက် probability မြင့်နေသမျှ ၎င်းတို့ကို ခွဲခြားနိုင်သော threshold တစ်ခု ရှိနေမည် ဖြစ်သည်။ Threshold tuning ကို validation set ပေါ်တွင်သာ ပြုလုပ်ရမည် — test set ပေါ်တွင် tune လုပ်လျှင် leakage ဖြစ်သည်။

### Cost-Sensitive Learning

Class weights ၏ ယေဘုယျပုံစံ ဖြစ်သည်။ တူညီသော ကုန်ကျစရိတ် မဟုတ်ဘဲ အမှားတစ်မျိုးချင်းအတွက် သီးခြား ကုန်ကျစရိတ် သတ်မှတ်သည် —

| | Predict Positive | Predict Negative |
|---|---|---|
| Actually Positive | 0 (correct) | C_FN = 100 |
| Actually Negative | C_FP = 1 | 0 (correct) |

ဤတွင် C_FN သည် positive ကို လွတ်သွားခြင်း၏ ကုန်ကျစရိတ်၊ C_FP သည် false alarm ၏ ကုန်ကျစရိတ် ဖြစ်သည်။ Fraud တစ်ခု လွတ်သွားခြင်းသည် false alarm ထက် ၁၀၀ ဆ ပိုကုန်ကျသည်။ Model သည် အမှားအရေအတွက် မဟုတ်ဘဲ စုစုပေါင်း ကုန်ကျစရိတ်ကို optimize လုပ်သည်။ လက်တွေ့ ကုန်ကျစရိတ်ကို ခန့်မှန်းနိုင်လျှင် ဤနည်းသည် အခြေခံအကျဆုံး ချဉ်းကပ်မှု ဖြစ်သည် — ကင်ဆာရောဂါ လွတ်သွားခြင်းနှင့် biopsy အပိုတစ်ခု လုပ်ရခြင်း၏ ကုန်ကျစရိတ်သည် လုံးဝ မတူပါ။ Lab exercise 3 တွင် ဤ cost matrix ဖြင့် threshold sweep ကို လက်တွေ့ လုပ်မည်။

### Build It — အဆင့် ၇ ဆင့်၏ အနှစ်ချုပ်

Source lesson ၏ Build It အပိုင်းသည် ဤအဆင့်များဖြင့် pipeline တစ်ခုလုံး တည်ဆောက်သည် —

၁။ **Imbalanced dataset ဖန်တီးခြင်း** — majority ၉၅၀ ကို (0, 0) ဗဟိုပြု၍ scale 1.0 ဖြင့်၊ minority ၅၀ ကို (2.5, 2.5) ဗဟိုပြု၍ scale 0.8 ဖြင့် Gaussian ဖြန့်ကျက်မှ ထုတ်သည်။ Seed 42။
၂။ **SMOTE from scratch** — Euclidean distance၊ k-nearest neighbors ရှာခြင်း၊ interpolation။ k ကို minority အရေအတွက် − 1 ထက် မကျော်စေရ။
၃။ **Random oversampling / undersampling** — minority ကို majority အရေအတွက်အထိ ပွားခြင်း၊ သို့မဟုတ် majority ကို minority အရေအတွက်အထိ ဖြတ်ခြင်း။
၄။ **Class-weighted logistic regression** — weighted error ကို gradient တွက်ရာတွင် ထည့်သွင်း၍ gradient descent ဖြင့် train ခြင်း။
၅။ **Threshold tuning** — validation slice ပေါ်တွင် 0.05 မှ 0.95 အထိ 0.01 အဆင့်ဖြင့် sweep ပြီး F1 အမြင့်ဆုံး threshold ရွေးခြင်း။
၆။ **Evaluation functions** — confusion matrix မှ accuracy, precision, recall, F1, MCC တွက်ခြင်း။
၇။ **နှိုင်းယှဉ်ခြင်း** — baseline (ကုသမှု မရှိ)၊ oversampling၊ SMOTE၊ class weights၊ threshold tuning တို့ကို test set တစ်ခုတည်းပေါ်တွင် နှိုင်းယှဉ်ခြင်း။

ဤ lab ၏ `lab.py` သည် အဆိုပါ အယူအဆများကို standard library ဖြင့် ပြန်လည် implement လုပ်ထားသည်။ SMOTE သည် minority class ပေါ်မှ k-NN interpolation မျှသာ ဖြစ်သည်။ Class weights သည် loss ကို မြှောက်ပေးရုံ ဖြစ်သည်။ Threshold tuning သည် cutoff များပေါ်မှ for-loop တစ်ခု ဖြစ်သည်။ မည်သည့် magic မျှ မရှိပါ။

### Use It နှင့် Ship It

လက်တွေ့ production တွင် scikit-learn ၏ `LogisticRegression(class_weight="balanced")` နှင့် imbalanced-learn ၏ `SMOTE`, `RandomUnderSampler`, `Pipeline` တို့ဖြင့် ဤနည်းများကို စာကြောင်းအနည်းငယ်ဖြင့် သုံးနိုင်သည်။ SMOTE ကို train split ပေါ်တွင်သာ fit လုပ်ရမည် — `train_test_split(X, y, stratify=y)` ဖြင့် stratified split အရင် လုပ်ရမည်။ Ship It အပိုင်းက ထုတ်ပေးသည့် decision checklist ၏ အနှစ်သာရမှာ — imbalance ratio ကို တိုင်းတာပါ၊ ratio အလိုက် နည်းဗျူဟာ ရွေးပါ၊ F1/AUPRC/MCC ဖြင့် စစ်ပါ၊ recall နှင့် precision ၏ tradeoff ကို business cost ဖြင့် ဆုံးဖြတ်ပါ၊ monitoring ဖြင့် deploy လုပ်ပါ။

## နည်းလမ်း နှိုင်းယှဉ်ချက်

| Strategy | ဒေတာ ပြောင်းလဲပုံ | အားသာချက် | အားနည်းချက် / Risk | သုံးသင့်သည့် အခြေအနေ |
|---|---|---|---|---|
| Random oversampling | Minority ကို ပွားယူသည် | ရိုးရှင်းသည်၊ information မဆုံးရှုံး | ထပ်တူ point များကြောင့် overfitting၊ training time တိုး | ဒေတာ နည်းသော အခြေအနေ၊ moderate imbalance |
| Random undersampling | Majority ကို ဖယ်ထုတ်သည် | Training မြန်သည်၊ ရိုးရှင်းသည် | အသုံးဝင်နိုင်သော majority ဒေတာ ဆုံးရှုံး၊ variance မြင့် | ဒေတာ များပြားပြီး training မြန်လိုသော အခြေအနေ |
| SMOTE | Synthetic minority အသစ် ထည့်သည် | Point အသစ်များ ရသည်၊ oversampling ထက် overfitting နည်း | Decision boundary အနီး noisy sample ဖြစ်နိုင်၊ majority distribution ကို ထည့်မတွက် | Moderate imbalance၊ k-NN အတွက် minority လုံလောက်စွာ ရှိသော အခြေအနေ |
| Class weights | ဒေတာ မပြောင်း၊ loss ကို ပြောင်းသည် | မြန်သည်၊ duplicate မရှိ၊ သင်္ချာအရ oversampling နှင့် ညီမျှ | Weight လွန်ကဲလျှင် minority noise ကိုပါ အလေးပေးမိ | မည်သည့် ratio တွင်မဆို ပထမဆုံး စမ်းသင့်သော နည်း |
| Threshold tuning | Model မပြောင်း၊ cutoff ပြောင်းသည် | Train ပြီးမှ ပြင်နိုင်၊ cost နှင့် တိုက်ရိုက် ချိတ်ဆက်နိုင် | Validation set လိုသည်၊ ranking မကောင်းလျှင် အသုံးမဝင် | Probability output ရှိသော model တိုင်း |

## AI နှင့် ဆက်စပ်မှု (AI Connection)

ယနေ့ Machine Learning (စက်သင်ယူမှု) system များတွင် imbalance ကိုင်တွယ်မှုသည် နေရာတိုင်း၌ ရှိသည်။ Fraud detection နှင့် content moderation တွင် class weights နှင့် threshold tuning သည် standard practice ဖြစ်သည်။ Feature store များတွင် rare-event feature များ (ဥပမာ failed login count) သည် imbalance ပြဿနာ၏ signal အဓိက ရင်းမြစ် ဖြစ်သည်။ Model monitoring dashboard များသည် accuracy အစား precision, recall, AUPRC ကို track လုပ်ရမည် — မဟုတ်လျှင် ဤ module ၏ ဇာတ်လမ်းအစကဲ့သို့ "၉၉.၉ ရာခိုင်နှုန်း accuracy ရှိသော်လည်း အသုံးမဝင်သော model" ကို မည်သူမျှ သတိမထားမိပါ။ LLM evaluation တွင်လည်း safety-relevant failure (harmful output, hallucination) သည် ရှားပါးသော positive class ဖြစ်သဖြင့် LLM judge များကို recall-အလေးထားသော metric ဖြင့် စစ်ဆေးရသည်။ Embeddings/RAG system များတွင် retrieval failure သည်လည်း rare class ဖြစ်၍ AUPRC ကဲ့သို့သော metric ဖြင့်သာ တိုးတက်မှုကို မြင်နိုင်သည်။

## လက်တွေ့ဥပမာ

အောက်ပါ snippet သည် "အမြဲ negative" model ၏ metrics များကို တွက်ပြီး class weights ကို ဖော်မြူလာအတိုင်း တွက်ပြသည်။ Standard library သာ သုံးထားသည်။

```python
import math

tp, tn, fp, fn = 0, 990, 0, 10
accuracy = (tp + tn) / (tp + tn + fp + fn)
precision = tp / (tp + fp) if (tp + fp) > 0 else 0.0
recall = tp / (tp + fn) if (tp + fn) > 0 else 0.0
f1 = 2 * precision * recall / (precision + recall) if (precision + recall) > 0 else 0.0
denom = math.sqrt(float((tp + fp) * (tp + fn) * (tn + fp) * (tn + fn)))
mcc = (tp * tn - fp * fn) / denom if denom > 0 else 0.0
print(f"accuracy={accuracy:.3f} precision={precision:.3f} recall={recall:.3f} f1={f1:.3f} mcc={mcc:.3f}")

n_samples, n_negative, n_positive = 1000, 950, 50
w_neg = n_samples / (2 * n_negative)
w_pos = n_samples / (2 * n_positive)
print(f"w_negative={w_neg:.3f} w_positive={w_pos:.3f} ratio={w_pos / w_neg:.1f}x")
```

တကယ် run ရလဒ် —

```text
accuracy=0.990 precision=0.000 recall=0.000 f1=0.000 mcc=0.000
w_negative=0.526 w_positive=10.000 ratio=19.0x
```

Accuracy ၀.၉၉ ဖြစ်သော်လည်း precision, recall, F1, MCC အားလုံး သုည ဖြစ်သည် — metrics များက model ၏ အသုံးမဝင်မှုကို မှန်ကန်စွာ ဖော်ထုတ်သည်။ ဒုတိယ snippet သည် SMOTE ၏ interpolation တစ်ကြိမ်ကို ပြသည် —

```python
import random

rng = random.Random(42)
minority = [(1.0, 2.0), (1.5, 2.5), (2.0, 1.5), (2.5, 2.0), (1.2, 1.8)]

def dist(a, b):
    return ((a[0] - b[0]) ** 2 + (a[1] - b[1]) ** 2) ** 0.5

i = 0
neighbors = sorted((j for j in range(len(minority)) if j != i),
                   key=lambda j: dist(minority[i], minority[j]))[:3]
j = neighbors[rng.randrange(3)]
t = rng.random()
x, nb = minority[i], minority[j]
new = (x[0] + t * (nb[0] - x[0]), x[1] + t * (nb[1] - x[1]))
print(f"x={x}, neighbor={nb}, t={t:.4f}")
print(f"synthetic=({new[0]:.4f}, {new[1]:.4f})")
print(f"on-segment check: {abs(dist(x, new) + dist(new, nb) - dist(x, nb)) < 1e-9}")
```

တကယ် run ရလဒ် —

```text
x=(1.0, 2.0), neighbor=(2.0, 1.5), t=0.1113
synthetic=(1.1113, 1.9443)
on-segment check: True
```

Synthetic point သည် x နှင့် neighbor ကြား segment ပေါ်တွင် တည်ရှိကြောင်း distance ပေါင်းလဒ်ဖြင့် စစ်ဆေးထားသည်။ Lab ၏ exercise 4 ခုလုံးကို `python3 modules/15_imbalanced_data/lab.py` ဖြင့် run နိုင်သည်။

## သတိထားရမည့်အချက်များ

- **Accuracy ကို metric အဖြစ် မသုံးရ။** Imbalanced ပြဿနာတွင် accuracy သည် majority class ၏ အချိုးကိုသာ ထင်ဟပ်သည်။ F1, AUPRC, MCC ကို သုံးရမည်။
- **Resampling leakage။** SMOTE နှင့် oversampling ကို train split ပေါ်တွင်သာ လုပ်ရမည်။ Split မလုပ်မီ resample လုပ်လျှင် synthetic point များသည် test set ထဲသို့ စိမ့်ဝင်ပြီး score မှားယွင်းစွာ မြင့်တက်သည်။
- **Threshold ကို test set ပေါ်တွင် မ tune ရ။** Validation slice သီးသန့် ခွဲ၍ tune ရမည်။ Source lesson ၏ Step 7 က ဤအချက်ကို ရှင်းလင်းစွာ သတိပေးထားသည်။
- **SMOTE ၏ boundary noise။** Minority point တစ်ခုသည် majority region နှင့် နီးလျှင် interpolation သည် decision boundary ကို ဖြတ်သော noisy sample ဖန်တီးနိုင်သည်။ Borderline-SMOTE ကဲ့သို့သော variant များက ဤပြဿနာကို လျှော့ချသည်။
- **Class ratio drift။** Production တွင် fraud rate သည် အချိန်နှင့်အမျှ ပြောင်းသည်။ Fixed threshold သည် ဟောင်းနွမ်းလာနိုင်သဖြင့် score distribution ကို monitor လုပ်ရမည်။
- **Undersampling ၏ information loss။** Majority ဒေတာ အများအပြား ဖယ်ထုတ်လျှင် variance မြင့်တက်ပြီး model မတည်မငြိမ် ဖြစ်နိုင်သည်။ ဒေတာ နည်းလျှင် undersampling ကို ရှောင်ရမည်။

## မိမိကိုယ်ကို စစ်ဆေးခြင်း

၁။ Sample ၁၀၀၀ တွင် positive ၁၀ ခုသာ ရှိပြီး အမြဲ negative ဟု ခန့်မှန်းသော model ၏ accuracy, recall, F1 ကို ဖော်ပြပါ။
**အဖြေ** — accuracy = 990/1000 = 0.99၊ recall = 0/10 = 0၊ F1 = 0။ Accuracy မြင့်သော်လည်း model သည် positive တစ်ခုမျှ မဖမ်းမိပါ။

၂။ Negative ၉၅၀၊ positive ၅၀ အတွက် balanced class weight နှစ်ခုကို တွက်ပါ။
**အဖြေ** — w_negative = 1000/(2×950) = 0.526၊ w_positive = 1000/(2×50) = 10.0။ Positive သည် ၁၉ ဆ ပိုသော weight ရသည်။

၃။ SMOTE ၏ new_sample ဖော်မြူလာတွင် t = 0 နှင့် t = 1 ဖြစ်လျှင် မည်သည့် point ရသနည်း။
**အဖြေ** — t = 0 ဖြစ်လျှင် မူရင်း x၊ t = 1 ဖြစ်လျှင် neighbor ကို ရသည်။ ကြားတန်ဖိုးများသည် segment ပေါ်ရှိ point အသစ်များ ဖြစ်သည်။

၄။ Threshold ကို ၀.၅ မှ ၀.၁ သို့ နိမ့်ချလျှင် precision နှင့် recall မည်သို့ ပြောင်းလဲသနည်း။
**အဖြေ** — Positive ဟု flag လုပ်သည့် အရေအတွက် တိုးလာသဖြင့် recall တိုးသည် (positive ပိုဖမ်းမိ)၊ သို့သော် false alarm လည်း တိုးလာသဖြင့် precision ကျလေ့ရှိသည်။ ဤအရာသည် precision-recall tradeoff ဖြစ်သည်။

## Technical review notes

- **စစ်ဆေးခဲ့သည့်အချက်များ** — Confusion matrix ဥပမာ (990/10) ၏ accuracy 99.0% ကို လက်ဖြင့် ပြန်တွက်၍ မှန်ကန်ကြောင်း စစ်ခဲ့သည်။ Class weight ဥပမာ 1000/(2×950)=0.526 နှင့် 1000/(2×50)=10.0၊ ratio 19x ကို snippet ဖြင့် run ၍ အတည်ပြုခဲ့သည်။ လက်တွေ့ဥပမာ snippet နှစ်ခုလုံး၏ output သည် တကယ် run ရလဒ် ဖြစ်သည်။ Lab ၏ exercise ၄ ခုလုံး assert ဖြင့် စစ်ဆေးပြီး exit code 0 ဖြင့် ပြီးဆုံးသည်။
- **SMOTE စာတမ်း ကိုးကားချက်** — Source ၏ Further Reading တွင် SMOTE (Chawla et al., 2002) ကို arXiv:1106.1813 ဟု link ချိတ်ထားသည်။ မူရင်း စာတမ်းသည် JAIR အတွဲ ၁၆ (၂၀၀၂) တွင် ပုံနှိပ်ထုတ်ဝေခဲ့ခြင်း ဖြစ်ပြီး arXiv link သည် နောက်မှ တင်ထားသော preprint ဖြစ်သည်။ ဤ explanation တွင် JAIR ကိုးကားချက်ကို သုံးထားသည်။
- **Precision 0/0** — Source က undefined precision ကို 0 ဟု သတ်မှတ်လေ့ရှိကြောင်း ဖော်ပြထားသည်။ ဤ convention ကို လိုက်နာထားပြီး snippet တွင်လည်း 0.0 ထားသည်။ Library အချို့ (ဥပမာ sklearn ၏ default) သည် ဤအခြေအနေတွင် warning ထုတ်နိုင်သည်။
- **Lab ၏ ကွဲလွဲချက်** — Brief ၏ lab plan အရ exercise 4 သည် stratified sampling ဖြစ်သည် (MODULE_SPEC ၏ threshold_tuning မဟုတ်ပါ)။ Threshold sweep ကို exercise 3 ၏ cost matrix optimization တွင် ထည့်သွင်းထားသည်။ Toy dataset များသည် source ၏ 950/50 Gaussian data မဟုတ်ဘဲ lab အတွက် သေးငယ်သော stdlib dataset များ ဖြစ်သည် — algorithm ၏ semantics မှာ source အတိုင်း ဖြစ်သည်။
- **မသေချာသေးသည့်အချက်** — ၂၀၀၀/၂၀၀၃ workshop များ၏ တိကျသော နေ့စွဲများကို SOURCE တွင် မဖော်ပြထားသဖြင့် နှစ်အဆင့်ဖြင့်သာ ဖော်ပြထားသည်။ F2 ကို fraud detection တွင် သုံးလေ့ရှိသည်ဟူသော အချက်သည် source ၏ ဖော်ပြချက် ဖြစ်ပြီး industry အလိုက် ကွဲပြားနိုင်သည်။

## Further Reading

- Chawla, Bowyer, Hall, Kegelmeyer — SMOTE: Synthetic Minority Over-sampling Technique (JAIR, 2002)
- He & Garcia — Learning from Imbalanced Data (IEEE TKDE, 2009)
- Saito & Rehmsmeier — The Precision-Recall Plot Is More Informative than the ROC Plot (PLOS ONE, 2015)
- imbalanced-learn documentation — https://imbalanced-learn.org/stable/
