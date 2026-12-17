# Module 21 — Monitoring Models in Production — Data Drift and Concept Drift

## ဇာတ်လမ်းအစ

Payment-risk model တစ်ခုသည် accuracy 95 percent ဖြင့် production တွင် စတင်အလုပ်လုပ်သည်။ နှစ်လအကြာတွင်
marketing campaign တစ်ခုက basket ပိုကြီးသော app user အသစ်များကို ခေါ်ဆောင်လာသည်။ လေးလအကြာတွင်
fraudster များက နည်းဗျူဟာပြောင်းလိုက်သဖြင့် ယခင်က ဘေးကင်းသည်ဟု ယူဆခဲ့သော payment များသည်
chargeback အဖြစ် ပြောင်းလဲလာသည်။

ဤဖြစ်စဉ်တစ်လျှောက်လုံး model service သည် request တိုင်းအတွက် HTTP 200 ပြန်ပေးနေသည်။ Latency သည်
ပုံမှန်ဖြစ်သည်။ Log ထဲတွင် error မရှိပါ။ ပြဿနာ၏ ပထမဆုံးလက္ခဏာမှာ chargeback အကြောင်း finance report
တစ်စောင်ဖြစ်ပြီး၊ ပျက်စီးမှုဖြစ်ပြီး ရက်သတ္တပတ်များစွာအကြာမှသာ ရောက်လာသည်။

Software monitoring က service ဖြေကြားခြင်း ရှိ/မရှိကို စစ်သည်။ Model monitoring က အဖြေများ မှန်ကန်နေဆဲ
ရှိ/မရှိနှင့် live data သည် model ကို သင်ပေးခဲ့သော data နှင့် တူညီနေဆဲ ရှိ/မရှိကို စစ်သည်။ ဤ module သည်
ဒုတိယတာဝန်အတွက် လိုအပ်သော statistics, window နှင့် alert policy ကို တည်ဆောက်သည်။ Synthetic stream
တစ်ခုပေါ်တွင် ပြောင်းလဲမှုနှစ်ခု ထည့်သွင်းထားပြီး မည်သည့် monitor က မည်သည့်ပြောင်းလဲမှုကို တုံ့ပြန်သည်ကို
လက်တွေ့ ကြည့်ရှုမည်။ Machine Learning (စက်သင်ယူမှု) model တစ်ခု deploy လုပ်ခြင်းသည် အလုပ်၏ အဆုံးမဟုတ်၊
ထိန်းသိမ်းစောင့်ရှောက်မှု၏ အစသာ ဖြစ်သည်။

## သမိုင်းနောက်ခံ

ဤ module တွင် သုံးသော statistical test များသည် ML မတိုင်မီ ဆယ်စုနှစ်များစွာကတည်းက ရှိခဲ့သည်။

- **Karl Pearson (1900)** — chi-square goodness-of-fit test ကို ဖော်ထုတ်ခဲ့သည်။ လေ့လာတွေ့ရှိသော
  frequency များသည် မျှော်မှန်းထားသော frequency များနှင့် ကိုက်ညီခြင်း ရှိ/မရှိကို စစ်သည့် နည်းဖြစ်သည်။
  ယနေ့ categorical feature ၏ category အချိုးအစား ပြောင်းလဲမှုကို စစ်ရာတွင် ထိုနည်းကိုပင် သုံးသည်။
- **Andrey Kolmogorov (1933) နှင့် Nikolai Smirnov (1939)** — empirical distribution function ၏
  အခြေခံသီအိုရီနှင့် two-sample နှိုင်းယှဉ်မှုကို ဖော်ထုတ်ခဲ့သည်။ Kolmogorov–Smirnov (KS) test ဟူသော
  အမည်သည် ထိုပုဂ္ဂိုလ်နှစ်ဦးကို ဂုဏ်ပြုထားခြင်း ဖြစ်သည်။
- **Harald Cramér (1946)** — "Mathematical Methods of Statistics" တွင် chi-square statistic ကို
  0 မှ 1 အတွင်း scale လုပ်သော effect size (ယနေ့ Cramér's V ဟု ခေါ်သည်) ကို ဖော်ပြခဲ့သည်။
- **Credit scoring လုပ်ငန်း** — Population Stability Index (PSI) သည် အမေရိကန် credit scoring
  လုပ်ငန်းမှ ပေါ်ထွက်လာသော လက်တွေ့ကိန်းညွှန်းဖြစ်သည်။ Score distribution သည် အချိန်နှင့်အမျှ
  တည်ငြိမ်ခြင်း ရှိ/မရှိကို bin အလိုက် တိုင်းတာသည်။ Yurdakul (2018, Western Michigan University)
  ၏ dissertation က PSI ၏ sample size နှင့် bin count အပေါ် မူတည်ပုံကို စနစ်တကျ လေ့လာထားသည်။
- **Gama et al. (2014)** — "A Survey on Concept Drift Adaptation" (ACM Computing Surveys) က
  `P(y | x)` ပြောင်းလဲခြင်းကို real concept drift၊ `P(y | x)` မပြောင်းဘဲ `P(x)` ပြောင်းလဲခြင်းကို
  virtual drift ဟု ခွဲခြားသတ်မှတ်ခဲ့သည်။ Drift ဖြစ်ပေါ်ပုံကို sudden, incremental, gradual နှင့်
  recurring concept ဟူ၍လည်း အမျိုးအစား ခွဲထားသည်။
- **Rabanser, Günnemann နှင့် Lipton (2019)** — "Failing Loudly: An Empirical Study of Methods for
  Detecting Dataset Shift" (NeurIPS 2019) က two-sample test များဖြင့် dataset shift detection ကို
  စနစ်တကျ နှိုင်းယှဉ်လေ့လာခဲ့သည်။ Lu et al. (2020) ၏ "Learning under Concept Drift: A Review" က
  detection, understanding, adaptation နည်းများကို စုစည်းဖော်ပြထားသည်။

ယနေ့ ML/AI တွင် ဤအယူအဆများသည် Evidently, NannyML, TensorFlow Data Validation ကဲ့သို့သော
monitoring library များ၏ အောက်ခံအလုပ်များ ဖြစ်နေသည်။ Library များက storage, scheduling, dashboard
ထည့်ပေးသည်။ သို့သော် တွက်ချက်မှု၏ အနှစ်သာရမှာ ဤ module တွင် သုညမှ ရေးမည့် code ပင် ဖြစ်သည်။

## အခြေခံသဘောတရား

### စောင့်ကြည့်ရမည့် signal လေးလွှာ (What to monitor)

Monitor လေးလွှာကို စောင့်ကြည့်ရမည်။ ပထမသုံးလွှာက စောစီးစွာ သတိပေးသည်။ စတုတ္ထလွှာတစ်ခုတည်းကသာ
မှန်ကန်မှုကို တိုင်းတာနိုင်ပြီး၊ နောက်ကျမှ ရောက်လာသည်။

| Layer | Signals | ရရှိသည့်အချိန် | ဖြေသည့်မေးခွန်း |
|---|---|---|---|
| System health | p50/p99 latency, error rate, throughput, memory | ချက်ချင်း | service က ဖြေကြားသလော |
| Inputs | feature တစ်ခုချင်း၏ distribution, missing-value rate, schema, category အသစ် | ချက်ချင်း | live data သည် training data နှင့် တူသလော |
| Predictions | score distribution, positive rate, default answer အချိုး | ချက်ချင်း | model သည် ယခင်အတိုင်း ပြုမူသလော |
| Outcomes | accuracy, precision, calibration, business metric | label delay ပြီးမှ | model သည် မှန်ကန်နေဆဲလော |

Input monitoring သည် ဤ module ၏ အဓိကအကြောင်းအရာ ဖြစ်သည်။ အကြောင်းမှာ label မရောက်မီကပင်
အလုပ်လုပ်နိုင်သောကြောင့် ဖြစ်သည်။ သို့သော် ကန့်သတ်ချက်တစ်ခု ရှိသည် — ပြောင်းလဲမှုအချို့က input များကို
လုံးဝ မထိခိုက်စေပါ။

**Figure 1 — Monitoring လေးလွှာနှင့် အချိန်ကိုက် ရရှိမှု**

```mermaid
flowchart TD
  A["Production stream"] --> B["System health<br/>latency, errors"]
  A --> C["Inputs<br/>feature distributions"]
  A --> D["Predictions<br/>score distribution"]
  A --> E["Outcomes<br/>labels join after delay"]
  B --> F["Early warning — ချက်ချင်း"]
  C --> F
  D --> F
  E --> G["Correctness — label delay ပြီးမှ"]
```

**ပုံရှင်းလင်းချက် (Figure 1):** ပထမသုံးလွှာသည် request ဝင်လာသည်နှင့် တစ်ပြိုင်နက် တိုင်းတာနိုင်သဖြင့်
စောစီးစွာ သတိပေးနိုင်သည်။ Outcome လွှာသည် label ရောက်မှသာ တွက်နိုင်သဖြင့် နောက်ကျသည်။
Concept drift ကဲ့သို့ input မပြောင်းသော ဖြစ်စဉ်များကို outcome လွှာတစ်ခုတည်းကသာ ဖမ်းမိနိုင်သည်။
ထို့ကြောင့် လွှာလေးခုလုံးကို တစ်ပြိုင်နက် စောင့်ကြည့်ရမည် ဖြစ်သည်။

### Drift သုံးမျိုး (Three kinds of drift)

Input `x` နှင့် label `y` တို့၏ joint distribution ကို ပုံစံနှစ်မျိုးဖြင့် ရေးနိုင်သည် —

```math
P(x, y) = P(x) \cdot P(y \mid x) = P(y) \cdot P(x \mid y)
```

Drift တစ်မျိုးစီသည် မတူညီသော အစိတ်အပိုင်းတစ်ခုကို ပြောင်းလဲစေသည် —

| Drift | ပြောင်းလဲသည် | မပြောင်းလဲသည် | Payment ဥပမာ | မြင်နိုင်သည့် monitor |
|---|---|---|---|---|
| Covariate drift | `P(x)` | `P(y \| x)` | basket ကြီးသော app user ပိုများလာခြင်း | Input monitor |
| Prior drift | `P(y)` | `P(x \| y)` | fraud rate နှစ်ဆတိုးလာခြင်း၊ fraud ပုံစံမပြောင်း | Prediction နှင့် outcome monitor |
| Concept drift | `P(y \| x)` | မပြောင်းနိုင် | basket တူတူပင် ယခု fraud risk မတူတော့ခြင်း | Outcome monitor သာ |

Gama et al. က `P(y | x)` ပြောင်းလဲခြင်းကို real concept drift ဟု ခေါ်သည်။ `P(y | x)` ကို မထိခိုက်စေဘဲ
`P(x)` ပြောင်းလဲခြင်းကို virtual drift ဟု ခေါ်သည်။ Covariate drift သည် အမြဲတမ်း ဆိုးကျိုးမပေးပါ။
Model က `P(y | x)` ကို ကောင်းစွာ သင်ယူထားလျှင် input တစ်ခုချင်းအတွက် မှန်ကန်နေဆဲ ဖြစ်သည်။ သို့သော်
traffic သည် training data နည်းပါးသော နယ်ပယ်များ သို့မဟုတ် decision boundary အနီးသို့ ရွေ့သွားလျှင်
accuracy ကျဆင်းနိုင်သည်။

### Label နောက်ကျမှ ရောက်ခြင်း (Delayed labels)

Outcome သည် prediction ပြီးမှ ရောက်လာသည်။ Delay သည် problem အလိုက် ကွာခြားသည် —

| Problem | Label ရောက်သည့်အချိန် |
|---|---|
| Ad click | စက္ကန့်ပိုင်း |
| Churn (နောက် 30 ရက်အတွင်း) | 30 ရက် |
| Card fraud | chargeback ရောက်သည့်အခါ — ရက်သတ္တပတ်များစွာ |
| Loan default | လများ သို့မဟုတ် နှစ်များ |

Delay ကာလအတွင်း input နှင့် prediction ရှိသော်လည်း outcome မရှိပါ။ ထိုကာလတွင် input နှင့် prediction ကို
စောင့်ကြည့်ပြီး၊ label ရောက်လာသည့်အခါ join လုပ်ကာ outcome metric ကို label ရှိသော အပိုင်းပေါ်တွင်သာ
တွက်ရမည်။ ဤ module ၏ demo သည် label delay 500 events သုံးသဖြင့် outcome monitor သည် အမြဲတမ်း
အတိတ် 500 events ကို ကြည့်နေသည်။

### Reference window နှင့် current window

Drift test တိုင်းသည် sample နှစ်ခုကို နှိုင်းယှဉ်သည် —

- **Reference window** — training data သို့မဟုတ် လူကိုယ်တိုင် စစ်ဆေးထားသော production ကာလတစ်ခု။
  Retrain မလုပ်မချင်း fixed အဖြစ် ထားသည်။
- **Current window** — မကြာသေးမီက event များ။ နောက်ဆုံး `N` events သို့မဟုတ် နောက်ဆုံး `T` နာရီ။

Sliding window သည် window size ထက်ငယ်သော step ဖြင့် ရွေ့သဖြင့် ဆက်တိုက် window များ overlap ဖြစ်သည်။
Tumbling window သည် size အပြည့် ရွေ့သည်။ Window size သည် trade-off တစ်ခု ဖြစ်သည် — window ငယ်လျှင်
မြန်ဆန်စွာ တုံ့ပြန်နိုင်သော်လည်း noise ကို drift ဟု မှတ်တတ်သည်။ Window ကြီးလျှင် တည်ငြိမ်သော်လည်း
ပြောင်းလဲမှုကို နောက်ကျမှ သတင်းပို့သည်။ Seasonality က ရိုးရှင်းသော window ကို ဖျက်ဆီးနိုင်သည် —
Monday traffic သည် Saturday traffic နှင့် မတူပါ။ Reference ကို cycle အပြည့် ဖုံးအုပ်စေခြင်း သို့မဟုတ်
window တစ်ခုချင်းကို ယခင် cycle ၏ တူညီသောကာလနှင့် နှိုင်းယှဉ်ခြင်းဖြင့် ဖြေရှင်းရမည်။

![PSI drift plate](../../images/ch21_drift_psi.svg)

*Figure — reference distribution နှင့် current distribution ၏ bin share ကွာဟချက်မှ PSI ထွက်ပေါ်လာပုံ။*

### Population Stability Index (PSI)

PSI သည် credit scoring မှ လာသည်။ Reference value များကို bin ခွဲသည် — များသောအားဖြင့် reference
decile များ၌ bin ဆယ်ခု ခွဲသဖြင့် bin တစ်ခုစီတွင် reference ၏ 10 percent ပါဝင်သည်။ Current value များ၏
bin တစ်ခုချင်း share ကို ရေတွက်ပြီး bin တစ်ခုလျှင် term တစ်ခု ပေါင်းထည့်သည် —

```math
\text{PSI} = \sum_{\text{bins}} (\text{current\_share} - \text{reference\_share}) \cdot \ln\left(\frac{\text{current\_share}}{\text{reference\_share}}\right)
```

ဤ formula တွင် `current_share` သည် current window ၏ bin တစ်ခုချင်း အချိုးအစား၊ `reference_share` သည်
reference window ၏ bin တစ်ခုချင်း အချိုးအစား ဖြစ်သည်။ Share သုညဖြစ်သော bin ရှိလျှင် log သည် infinite
ဖြစ်သွားသဖြင့် share တိုင်းကို 0.0001 ကဲ့သို့သော တန်ဖိုးငယ်တစ်ခုဖြင့် clip လုပ်ရမည်။ PSI သည် symmetric
ဖြစ်သည် — current မှ reference သို့ KL divergence နှင့် reference မှ current သို့ KL divergence နှစ်ခုပေါင်း
နှင့် ညီမျှသည်။

လက်တွေ့သမားများသည် PSI ကို band သတ်မှတ်ချက်ဖြင့် ဖတ်သည် — 0.1 အောက် stable၊ 0.1 မှ 0.25 moderate
shift၊ 0.25 အထက် significant shift။ ဤ band များသည် convention သာဖြစ်ပြီး statistical test မဟုတ်ပါ။
PSI သည် bin အရေအတွက် များလျှင် ကြီးထွားပြီး sample size ကြီးလျှင် ကျုံ့သည်။ Demo တွင် drift မရှိသော
500-event window များသည် PSI 0.01 မှ 0.04 အတွင်း ရမှတ်ရသည်။

### Kolmogorov-Smirnov statistic

Two-sample KS statistic `D` သည် empirical cumulative distribution function (ECDF) နှစ်ခုကြား
အကြီးဆုံး ဒေါင်လိုက်ကွာဟချက် ဖြစ်သည် —

```math
D = \max_x \left\lvert F_{\text{reference}}(x) - F_{\text{current}}(x) \right\rvert
```

`F_reference(x)` သည် reference sample တွင် `x` အောက် (တူညီသည်အပါအဝင်) ရှိသော value အချိုးအစား၊
`F_current(x)` သည် current sample ၏ ထိုအချိုးအစား ဖြစ်သည်။ Sample နှစ်ခု တူညီလျှင် `D` = 0၊
လုံးဝမထပ်လျှင် `D` = 1 ဖြစ်သည်။ Bin ခွဲရန် မလိုပါ။ P-value ကို effective sample size
`n * m / (n + m)` ဖြင့် Kolmogorov distribution မှ ရသည် —

```math
p \approx 2 \sum_{k=1}^{\infty} (-1)^{k-1} \exp(-2 k^2 \lambda^2), \qquad \lambda = \sqrt{\frac{n \cdot m}{n + m}} \cdot D
```

`n` နှင့် `m` သည် sample နှစ်ခု၏ အရွယ်အစားများ ဖြစ်သည်။ Sample ကြီးလျှင် မည်သူမျှ ဂရုမစိုက်သော
ကွာဟချက်အတွက်ပင် p-value သည် သုညသို့ ချဉ်းကပ်သွားသည်။ Window တစ်ခုလျှင် event တစ်သန်းရှိလျှင်
0.02 standard deviation ရွေ့ခြင်းပင် "significant" ဖြစ်လာသည်။ ထို့ကြောင့် `D` ကိုယ်တိုင်ကို effect size
အဖြစ် သုံးပြီး `D` နှင့် p-value နှစ်ခုလုံး threshold ဖြတ်မှသာ alert ထုတ်ရမည်။

### Categorical feature အတွက် chi-square test

Payment channel ကဲ့သို့သော categorical feature အတွက် row နှစ်ခု (reference, current) နှင့် category
တစ်ခုလျှင် column တစ်ခုပါသော ဇယား တည်ဆောက်သည်။ Cell တစ်ခုချင်း၏ expected count ကို row နှင့်
column total မှ တွက်သည် —

```math
\begin{aligned}
\text{expected}[r][c] &= \text{row\_total}[r] \cdot \text{column\_total}[c] / \text{grand\_total} \\
\text{chi2} &= \sum_{\text{cells}} (\text{observed} - \text{expected})^2 / \text{expected}
\end{aligned}
```

`observed` သည် တကယ်တွေ့ရသော count၊ `expected` သည် distribution မပြောင်းဟု ယူဆလျှင် မျှော်မှန်းရသော
count ဖြစ်သည်။ Category `k` ခုအတွက် degrees of freedom သည် `k - 1` ဖြစ်သည်။ Current window တွင်သာ
ပေါ်လာသော category အသစ်သည် term ကြီးတစ်ခု ထည့်ပေးသဖြင့် test သည် value အသစ်များကို တုံ့ပြန်သည်။
Cramér's V သည် effect size ဖြစ်ပြီး row နှစ်ခုပါသော ဇယားအတွက် `chi2 / grand_total` ၏ square root နှင့်
ညီမျှသည်။

### Alert threshold နှင့် false alarm

ပြောင်းလဲမှုမရှိသည့်တိုင် test တစ်ခုစီတွင် false-alarm rate `alpha` ရှိသည်။ Monitoring သည် test များစွာကို
အကြိမ်ကြိမ် run သည်။ Feature 50 ခုကို နာရီတိုင်း `alpha = 0.05` ဖြင့် စစ်လျှင် ဘာမှမပြောင်းသည့်တိုင်
တစ်ရက်လျှင် false alarm 60 ခန့် မျှော်မှန်းရသည် (50 × 24 × 0.05 = 60)။ ထိုအဆင့်မရောက်မီကပင်
လူများသည် alert ကို ဖတ်ခြင်း ရပ်တန့်သွားကြသည်။ Alert fatigue ဖြစ်သည်။

Alert rate ကို အသုံးဝင်အောင် ထိန်းသော စည်းမျဉ်းလေးခု —

1. **Multiple test correction** — Bonferroni correction က `alpha` ကို test အရေအတွက်ဖြင့် စားသည်။
   Demo သည် test နှစ်ခုအတွက် family `alpha` 0.01 သုံးသဖြင့် test တစ်ခုစီသည် 0.005 သုံးသည်။
2. **Effect size လိုအပ်ခြင်း** — PSI, `D` သို့မဟုတ် Cramér's V ကလည်း threshold ဖြတ်မှသာ alert ထုတ်သည်။
3. **Persistence လိုအပ်ခြင်း** — drift window `k` ခု ဆက်တိုက်ဖြစ်မှသာ alert ထုတ်သည်။ Demo သည် `k = 2` သုံးသည်။
4. **Warning နှင့် alert ခွဲခြားခြင်း** — warning သည် dashboard သို့ သွားသည်။ Alert သည် လူတစ်ဦးထံ သွားသည်။

Demo တွင် စည်းမျဉ်း 2 အလုပ်လုပ်ပုံကို မြင်ရသည် — clean window တစ်ခု၏ chi-square p-value သည် 0.0009
ဖြစ်ပြီး per-test `alpha` အောက် ရောက်နေသည်။ သို့သော် Cramér's V သည် 0.1 အောက်ဖြစ်သဖြင့် policy က
alert မဟုတ်ဘဲ warning သာ မှတ်တမ်းတင်သည်။

### Retraining trigger

Retraining အတွက် trigger သုံးမျိုး ရှိသည် —

- **Schedule** — အပတ်စဉ် သို့မဟုတ် လစဉ် retrain လုပ်ခြင်း။ ရိုးရှင်းသော်လည်း ဘာမှမပြောင်းချိန်တွင်
  retrain လုပ်ပြီး ပြောင်းလဲချိန်တွင် စောင့်နေတတ်သည်။
- **Drift** — အရေးကြီးသော feature များ၏ input drift သည် threshold အထက် ဆက်တိုက်ရှိနေလျှင် retrain လုပ်ခြင်း။
- **Performance** — outcome metric သည် reference value နုတ် tolerance အောက် ကျဆင်းလျှင် retrain လုပ်ခြင်း။

Drift အမျိုးအစားက retraining လုပ်နိုင်သည့်အရာကို ဆုံးဖြတ်သည် —

| Drift | အသုံးဝင်သော action |
|---|---|
| Covariate drift, accuracy တည်ငြိမ် | များသောအားဖြင့် မလိုပါ။ Outcome metric ကို ဆက်စောင့်ကြည့်ပါ။ |
| Data နည်းသော နယ်ပယ်သို့ covariate drift | ထိုနယ်ပယ်များပါဝင်သော recent data ဖြင့် retrain လုပ်ပါ။ |
| Prior drift | Score ကို recalibrate လုပ်ပါ သို့မဟုတ် decision threshold ရွှေ့ပါ။ |
| Concept drift | Label အသစ် အရင်စုပါ။ Label အဟောင်းဖြင့် retrain လျှင် concept အဟောင်းကိုပင် ပြန်သင်ပေးမည်။ |

Retrain ပြီးလျှင် model အသစ်ကို မကြာသေးမီက labeled data ပေါ်တွင် test လုပ်ရမည်။ System design lesson
([Module 20](../20_ml_system_design/explanation.md)) မှ shadow နှင့် canary အဆင့်များဖြင့် roll out လုပ်ပြီး
reference window ကို training data အသစ်သို့ reset လုပ်ရမည်။

### Build It — သုညမှ တည်ဆောက်ပုံ အဆင့်ဆင့်

မူရင်း lesson ၏ `code/main.py` သည် standard library သာ သုံးသည်။ အဆင့်ခြောက်ဆင့်မှာ —

1. **Quantile bin နှင့် PSI** — bin edge များသည် reference decile များ ဖြစ်သည်။ `bisect_right` က
   value တစ်ခုချင်း၏ bin ကို ရှာသည်။ Share တိုင်းကို `eps = 1e-4` ဖြင့် clip ပြီး
   `(a - e) * ln(a / e)` ကို bin အလိုက် ပေါင်းသည်။
2. **KS statistic နှင့် p-value** — sorted sample နှစ်ခုကို အတူလျှောက်သည်။ Distinct value တစ်ခုစီတွင်
   sample နှစ်ခုလုံးမှ ထို value ၏ copy အားလုံးကို ကျော်ပြီးမှ cumulative share နှစ်ခုကို နှိုင်းယှဉ်သည်။
   ဤနည်းက tie များကို မှန်ကန်စွာ ကိုင်တွယ်သည်။ P-value အတွက် Kolmogorov distribution ၏ series
   `2 * sum((-1)^(k-1) * exp(-2 k^2 lambda^2))` ကို `lambda = sqrt(n * m / (n + m)) * D` ဖြင့် တွက်သည်။
3. **Chi-square test** — two-row ဇယား တည်ဆောက်ပြီး statistic, p-value နှင့် Cramér's V ပြန်ပေးသည်။
   P-value အတွက် regularized upper incomplete gamma function ကို argument ငယ်လျှင် series၊
   ကြီးလျှင် continued fraction ဖြင့် တွက်သည်။
4. **Window နှင့် drift monitor** — `SlidingWindow` က နောက်ဆုံး `size` events ကို `deque` ထဲ ထားသည်။
   `DriftMonitor` က reference bin နှင့် count များကို တစ်ကြိမ်သာ တွက်ပြီး `check` method က numeric
   feature တစ်ခုချင်းအတွက် PSI, `D`, KS p-value နှင့် categorical feature အတွက် chi-square ရလဒ် ပြန်ပေးသည်။
5. **Alert policy** — metric set တစ်ခုချင်းကို level (ok/warn/drift) ပြောင်းပြီး signal တစ်ခုချင်း၏
   ဆက်တိုက် drift window အရေအတွက်ကို ရေတွက်သည်။ Streak ပြည့်သော window တွင် `ALERT`၊ alert ပြီးနောက်
   ပထမ clean window တွင် `resolved` ပြန်ပေးသည်။
6. **Drift ထည့်ထားသော stream** — payment event 9000 ခု၊ feature သုံးခု (`amount`, `channel`, fraud `label`)။
   Segment လေးခု —

| Events | Amount | Channel mix (app, store, web) | Label boundary | ပြောင်းလဲမှု |
|---|---|---|---|---|
| 0–2999 | mean 100, sd 20 | 35, 15, 50 percent | 120 | Reference period |
| 3000–4999 | mean 118, sd 24 | 60, 10, 30 percent | 120 | Covariate drift |
| 5000–6499 | mean 100, sd 20 | 35, 15, 50 percent | 120 | Back to normal |
| 6500–8999 | mean 100, sd 20 | 35, 15, 50 percent | 105 | Concept drift |

Model သည် `amount` ပေါ်ရှိ threshold တစ်ခုဖြစ်ပြီး ပထမ event 2000 ဖြင့် fit လုပ်သည်။ Window သည်
event 500 ဆံ့ပြီး 250 စီ ရွေ့သည်။ Label သည် event 500 နောက်ကျမှ ရောက်သည်။ ရလဒ်ကို အပိုင်းသုံးပိုင်း
ဖတ်ရမည် — covariate drift (event 3000 တွင်စ၊ `amount` alert 3500 တွင်လိုက်၊ label rule မပြောင်းသဖြင့်
accuracy တည်ငြိမ်)၊ recovery (event 5000 တွင် input ပုံမှန်ပြန်ဖြစ်၊ alert နှစ်ခု 5500 တွင် resolve)၊
concept drift (event 6500 တွင်စ၊ input မပြောင်းသဖြင့် input monitor တိတ်ဆိတ်၊ accuracy 0.946 မှ
0.76–0.79 သို့ကျ၊ accuracy alert 7500 တွင်လာ — ပြောင်းလဲမှုနောက် 1000 events အကြာ၊ ထိုအထဲမှ 500 မှာ
label delay ဖြစ်သည်)။

**Figure 2 — Drift monitor ၏ လုပ်ငန်းစဉ်နှင့် alert policy**

```mermaid
flowchart LR
  S["Stream<br/>9000 events"] --> W["Sliding window<br/>size 500, step 250"]
  R["Reference window<br/>fixed until retrain"] --> T
  W --> T["PSI / KS / chi-square"]
  T --> P["Policy<br/>Bonferroni alpha, effect size"]
  P --> K["Persistence k = 2"]
  K --> A["ALERT -> လူထံ"]
  P --> V["warn -> dashboard"]
  A --> D["Retrain decision<br/>drift + performance decay"]
```

**ပုံရှင်းလင်းချက် (Figure 2):** Current window တစ်ခုချင်းကို fixed reference နှင့် နှိုင်းယှဉ်ပြီး
PSI, KS, chi-square ရမှတ်များ ထုတ်သည်။ Policy က corrected alpha နှင့် effect size နှစ်ခုလုံးကို
တောင်းဆိုသဖြင့် false alarm နည်းသည်။ ဆက်တိုက် window နှစ်ခု drift ဖြစ်မှသာ alert ထွက်သည်။
Alert ရပြီးလျှင် drift အမျိုးအစားနှင့် outcome metric ကို ကြည့်ကာ retrain, recalibrate, label စုခြင်း
သို့မဟုတ် ဆက်စောင့်ခြင်းကို ဆုံးဖြတ်သည်။

### Use It — library များနှင့် နှိုင်းယှဉ်မှု

`scipy.stats` တွင် test နှစ်ခုလုံး ပါဝင်သည် (`ks_2samp`, `chi2_contingency`)။ Statistic များသည်
from-scratch code နှင့် ကိုက်ညီသည်။ သို့သော် method ကွာခြားချက်များ ရှိသည် — မူရင်း lesson က
scipy 1.18.1 နှင့် random sample 200 တွဲ စစ်ဆေးရာ KS statistic, chi-square statistic နှင့် chi-square
p-value တို့သည် floating-point precision အထိ တူညီသည်။ KS p-value မှာမူ scipy တန်ဖိုး၏ 18 percent
အထိ ကွာခြားနိုင်ပြီး အကြီးဆုံးကွာဟချက်များမှာ p-value အလွန်ငယ်သော နေရာများတွင် ဖြစ်သည်။ အကြောင်းရင်းမှာ
from-scratch code က limiting Kolmogorov distribution သုံးပြီး `ks_2samp` က sample နှစ်ခုလုံး
10,000 အောက်တွင် exact method သုံးသောကြောင့် ဖြစ်သည်။ Category နှစ်ခုရှိလျှင် `chi2_contingency` သည်
Yates' continuity correction ကို default အနေဖြင့် သုံးသဖြင့် statistic ကွာသည်။

Monitoring library များ —

- **Evidently** — column အလိုက် drift test ရွေးသည်။ Reference 1000 rows အောက်တွင် numeric column
  အတွက် KS test, categorical column အတွက် chi-square test သုံးသည်။ Data ပိုကြီးလျှင် Wasserstein
  distance နှင့် Jensen-Shannon divergence (threshold 0.1) သုံးသည်။ PSI သည် ရွေးချယ်နိုင်သော
  method များထဲမှ တစ်ခု ဖြစ်သည်။
- **NannyML** — label မရောက်မီ model performance ကို ခန့်မှန်းပေးသည်။ Confidence-based Performance
  Estimation (CBPE) သည် model ၏ predicted probability များကို သုံးပြီး ထို probability များ well
  calibrated ဖြစ်ရမည်။ NannyML documentation အရ CBPE သည် covariate shift ကို ကိုင်တွယ်နိုင်သော်လည်း
  concept drift ကို မကိုင်တွယ်နိုင်ပါ။ Demo stream က အကြောင်းရင်းကို ပြသည် — concept drift ကို
  label ကသာ ဖော်ထုတ်နိုင်ခဲ့သည်။
- **TensorFlow Data Validation** — ဆက်တိုက် data span များကို နှိုင်းယှဉ်သည်။ Categorical feature
  အတွက် L-infinity distance, numeric feature အတွက် approximate Jensen-Shannon divergence သုံးသည်။
  Training data နှင့် serving data ကိုလည်း နှိုင်းယှဉ်ပေးသည် ([Module 19 — Feature Stores](../19_feature_stores/explanation.md))။

LLM application များအတွက်မူ infrastructure phase ၏ LLM observability lesson က tracing နှင့် evaluation
tool များကို ဖုံးအုပ်သည်။ ဤ lesson ၏ အယူအဆများသည် ထို system များ၏ input/output အတွက်လည်း
အကျုံးဝင်နေဆဲ ဖြစ်သည်။

### Ship It — alert triage skill

မူရင်း lesson သည် `outputs/skill-drift-monitoring.md` skill ကို ထုတ်ပေးသည်။ ထို skill က model အသစ်အတွက်
monitor များကို စီစဉ်ပေးပြီး drift alert တစ်ခုကို triage လုပ်ပေးသည် — မည်သည့်လွှာက fire သည်၊ သက်သေနှင့်
ကိုက်ညီသော drift အမျိုးအစားမှာ အဘယ်နည်း၊ မှန်ကန်သော action မှာ စောင့်ခြင်း၊ recalibrate လုပ်ခြင်း၊
label စုခြင်း သို့မဟုတ် retrain လုပ်ခြင်း ဖြစ်သည်။ ဤ module ၏ lab exercise 4 သည် ထို triage ၏
ဆုံးဖြတ်ချက်အပိုင်းကို code ဖြင့် လေ့ကျင့်ပေးသည်။

## နည်းလမ်း နှိုင်းယှဉ်ချက်

Drift တိုင်းတာသည့် နည်းလမ်းများကို အသုံးချမှု၊ အားသာချက်၊ အားနည်းချက်ဖြင့် နှိုင်းယှဉ်ထားသည် —

| နည်းလမ်း | အသုံးချမှု | အားသာချက် | အားနည်းချက် |
|---|---|---|---|
| PSI | Numeric feature, credit scoring ရိုးရာ | Bin share ဖြင့် ရှင်းလင်းမြင်သာ၊ symmetric, band convention ရှိ | Bin ရွေးချယ်မှုအပေါ် မူတည်၊ band များသည် test မဟုတ်၊ bin များလျှင် တန်ဖိုးကြီးထွား |
| KS statistic | Numeric feature, bin မခွဲလိုသည့်အခါ | Bin မလို၊ tie ကိုင်တွယ်နိုင်၊ `D` ကိုယ်တိုင် effect size ဖြစ် | Sample ကြီးလျှင် p-value သုညသို့ပြေး၊ tail ပြောင်းလဲမှုကို အာရုံခံမှုနည်း |
| Chi-square + Cramér's V | Categorical feature | Category အသစ်ကို ဖမ်းမိ၊ dof ရှင်းလင်း | Expected count ငယ်လျှင် မတည်ငြိမ်၊ category နှစ်ခုတွင် Yates correction လို |
| Jensen-Shannon divergence | Numeric/categorical, library default | Bounded (0–1), symmetric, share သုညကို ကိုင်တွယ်နိုင် | Bin သို့မဟုတ် density ခန့်မှန်းမှု လိုအပ် |
| Wasserstein distance | Numeric, data ကြီးသည့်အခါ | Distribution ၏ ပုံသဏ္ဌာန်ရွေ့လျားမှုကို တိုင်း၊ bin မလို | Scale အပေါ်မူတည်သဖြင့် feature အလိုက် threshold သတ်မှတ်ရခက် |

Retraining trigger သုံးမျိုးကိုလည်း နှိုင်းယှဉ်နိုင်သည် — schedule သည် ရိုးရှင်းသော်လည်း အချိန်ကိုက်မှု
မရှိ၊ drift trigger သည် စောစီးစွာ သတိပေးနိုင်သော်လည်း covariate drift တစ်ခုတည်းဖြင့် retrain လုပ်မိလျှင်
အလကားကုန်ကျနိုင်သည်၊ performance trigger သည် မှန်ကန်မှုကို တိုက်ရိုက်တိုင်းသော်လည်း label delay ကြောင့်
နောက်ကျသည်။ လက်တွေ့တွင် သုံးမျိုးပေါင်းစပ်သုံးလေ့ ရှိသည်။

## AI နှင့် ဆက်စပ်မှု (AI Connection)

ယနေ့ ML system များတွင် ဤ module ၏ အယူအဆများသည် နေရာတိုင်း ရှိနေသည်။ Feature store
([Module 19](../19_feature_stores/explanation.md)) သည် training-serving skew ကို တားဆီးပေးသော်လည်း
ကမ္ဘာကြီးကိုယ်တိုင် ပြောင်းလဲမှုကို မတားဆီးနိုင်ပါ — ထို့ကြောင့် feature store ၏ online value များပေါ်တွင်
input drift monitor တပ်ဆင်ခြင်းသည် standard practice ဖြစ်လာသည်။ Model monitoring platform များ
(Evidently, NannyML, Arize ကဲ့သို့) သည် ဤ module တွင် ရေးခဲ့သော PSI/KS/chi-square တွက်ချက်မှုများကိုပင်
dashboard အဖြစ် ထုပ်ပိုးပေးခြင်း ဖြစ်သည်။ ဉာဏ်ရည်တု (Artificial Intelligence) ၏ LLM application များတွင်လည်း
ထိုအယူအဆများ တိုက်ရိုက်အကျုံးဝင်သည် — prompt ၏ length distribution, retrieval အတွက် embedding ၏
distribution, tool calling ၏ success rate တို့သည် input/prediction signal များ ဖြစ်ကြပြီး LLM evaluation
မှ ရသော outcome score များသည် label delay ပါသော outcome လွှာ ဖြစ်သည်။ Embedding drift (RAG ၏
retrieval quality ကျဆင်းခြင်း) သည် covariate drift ၏ ခေတ်သစ်ပုံစံတစ်ခု ဖြစ်သည်။ Agent system များတွင်
tool call failure rate ကို system health လွှာအဖြစ်၊ task success rate ကို outcome လွှာအဖြစ်
စောင့်ကြည့်ခြင်းသည် ဤ module ၏ လွှာလေးခုပုံစံအတိုင်းပင် ဖြစ်သည်။

## လက်တွေ့ဥပမာ

အောက်ပါ snippet သည် PSI, KS statistic နှင့် chi-square test သုံးခုလုံးကို standard library ဖြင့်
သုညမှ တွက်ပြသည်။ Chi-square ဇယားသည် မူရင်း lesson ၏ Use It အပိုင်းမှ
`[[1000, 700, 300], [140, 290, 70]]` ဖြစ်သည်။

```python
import math

def psi_from_fractions(expected, actual, eps=1e-4):
    total = 0.0
    for e, a in zip(expected, actual):
        e, a = max(e, eps), max(a, eps)
        total += (a - e) * math.log(a / e)
    return total

def ks_statistic(sample_a, sample_b):
    a, b = sorted(sample_a), sorted(sample_b)
    n, m = len(a), len(b)
    i = j = 0
    d = 0.0
    while i < n and j < m:
        x = min(a[i], b[j])
        while i < n and a[i] <= x:
            i += 1
        while j < m and b[j] <= x:
            j += 1
        d = max(d, abs(i / n - j / m))
    return d

def chi_square_test(reference_counts, current_counts):
    categories = sorted(set(reference_counts) | set(current_counts))
    rows = [[reference_counts.get(c, 0) for c in categories],
            [current_counts.get(c, 0) for c in categories]]
    row_totals = [sum(r) for r in rows]
    grand = sum(row_totals)
    statistic = 0.0
    for col in range(len(categories)):
        col_total = rows[0][col] + rows[1][col]
        for r in range(2):
            expected = row_totals[r] * col_total / grand
            statistic += (rows[r][col] - expected) ** 2 / expected
    return statistic, len(categories) - 1, math.sqrt(statistic / grand)

psi = psi_from_fractions([0.5, 0.5], [0.8, 0.2])
print(f"PSI([0.5,0.5] vs [0.8,0.2]) = {psi:.6f}")
d = ks_statistic([1, 2, 3, 4, 5], [2, 4, 5, 7, 8])
print(f"KS D([1,2,3,4,5], [2,4,5,7,8]) = {d:.3f}")
chi2, dof, v = chi_square_test({"app": 1000, "store": 700, "web": 300},
                               {"app": 140, "store": 290, "web": 70})
print(f"chi2 = {chi2:.4f}, dof = {dof}, Cramer's V = {v:.4f}")
```

တကယ် run ရလဒ် —

```text
PSI([0.5,0.5] vs [0.8,0.2]) = 0.415888
KS D([1,2,3,4,5], [2,4,5,7,8]) = 0.400
chi2 = 96.1608, dof = 2, Cramer's V = 0.1961
```

PSI 0.4159 သည် 0.25 အထက်ဖြစ်သဖြင့် significant shift ဖြစ်သည်။ KS `D` = 0.4 သည် x = 4 တွင်
ECDF ကွာဟချက် 0.8 − 0.4 = 0.4 မှ လာသည်။ Cramér's V 0.1961 သည် 0.1 အထက်ဖြစ်သဖြင့် channel mix
ပြောင်းလဲမှုသည် effect size စစ်ချက်ကိုလည်း ဖြတ်ကျော်သည်။ Lab ၏ stream simulation ကို
`python3 modules/21_monitoring_and_drift/lab.py` ဖြင့် run လျှင် covariate drift alert သည် window 3500၊
concept drift ၏ accuracy ကျဆင်းမှုသည် window 7500 တွင် ပေါ်လာသည်ကို တွေ့ရမည်။

## သတိထားရမည့်အချက်များ

- **Concept drift ကို input monitor က မမြင်ပါ။** Input နှင့် prediction distribution မပြောင်းလျှင်
  PSI/KS/chi-square အားလုံး တိတ်ဆိတ်နေမည်။ Outcome metric ကို မစောင့်ကြည့်လျှင် ပျက်စီးမှုကို
  finance report မှတစ်ဆင့်သာ သိရမည်။
- **Label အဟောင်းဖြင့် retrain မလုပ်ရ။** Concept drift ဖြစ်နေချိန်တွင် label အဟောင်းဖြင့် retrain လျှင်
  concept အဟောင်းကိုပင် ပြန်သင်ပေးမည်။ Label အသစ် အရင်စုရမည်။
- **P-value တစ်ခုတည်းကို မယုံရ။** Sample ကြီးလျှင် အရေးမပါသော ကွာဟချက်ပင် significant ဖြစ်လာသည်။
  Effect size (`D`, PSI, Cramér's V) နှင့် တွဲဖက်စစ်ရမည်။
- **Multiple testing ကို မမေ့ရ။** Feature 50 ခု × နာရီ 24 × alpha 0.05 = တစ်ရက် false alarm 60 ခန့်။
  Bonferroni correction, persistence rule နှင့် warning/alert ခွဲခြားခြင်း မပါလျှင် alert fatigue ဖြစ်မည်။
- **Seasonality ကို ထည့်တွက်ရမည်။** Reference window သည် cycle အပြည့် မဖုံးအုပ်လျှင် ပုံမှန်
  အတက်အကျကို drift ဟု မှားယွင်းသတင်းပို့မည်။
- **Window size သည် trade-off ဖြစ်သည်။** Window ငယ်လျှင် noise ကို drift ဟုထင်၊ ကြီးလျှင်
  ပြောင်းလဲမှုကို နောက်ကျမှသိရ။ Demo ၏ 500/250 သည် အစမှတ်သာဖြစ်ပြီး workload အလိုက် ချိန်ညှိရမည်။
- **PSI band များသည် convention သာ ဖြစ်သည်။** 0.1/0.25 သည် statistical test မဟုတ်ပါ။ Bin count
  နှင့် sample size ပြောင်းလျှင် တန်ဖိုးလည်း ပြောင်းသည်။
- **Retrain ပြီးလျှင် reference reset မမေ့ရ။** Reference window အဟောင်းထားလျှင် model အသစ်သည်
  အမြဲတမ်း drift ဖြစ်နေသည်ဟု ထင်ရမည်။ Shadow/canary ဖြင့် စစ်ပြီးမှ reference အသစ် သတ်မှတ်ရမည်။
- **CBPE ၏ ကန့်သတ်ချက်** — NannyML ၏ label-free performance estimation သည် calibration မှန်ကန်မှုကို
  ယူဆထားပြီး concept drift ကို မဖမ်းနိုင်ပါ။

## မိမိကိုယ်ကို စစ်ဆေးခြင်း

1. **မေးခွန်း — Covariate drift ဖြစ်သော်လည်း accuracy မကျဆင်းနိုင်သည့် အကြောင်းရင်းမှာ အဘယ်နည်း။**
   အဖြေ — Model က `P(y | x)` ကို ကောင်းစွာ သင်ယူထားလျှင် `P(x)` ပြောင်းလဲသော်လည်း input တစ်ခုချင်းအတွက်
   အဖြေ မှန်ကန်နေဆဲ ဖြစ်သည်။ Traffic သည် training data နည်းသော နယ်ပယ်သို့ ရွေ့မှသာ accuracy ကျနိုင်သည်။
2. **မေးခွန်း — PSI တွက်ရာတွင် share များကို 0.0001 ဖြင့် clip လုပ်ရသည့် အကြောင်းရင်းမှာ အဘယ်နည်း။**
   အဖြေ — Bin တစ်ခု၏ share သုညဖြစ်လျှင် log ratio သည် infinite ဖြစ်သွားသောကြောင့် ဖြစ်သည်။
   Clipping က တွက်ချက်မှုကို finite အဖြစ် ထိန်းပေးသည်။
3. **မေးခွန်း — KS test ၏ p-value သုညသို့ ချဉ်းကပ်သွားသော်လည်း alert မထုတ်သင့်သည့် အခြေအနေမှာ အဘယ်နည်း။**
   အဖြေ — Sample အလွန်ကြီးသည့်အခါ လက်တွေ့အရေးမပါသော ကွာဟချက် (ဥပမာ 0.02 sd) ပင် significant ဖြစ်လာသည်။
   `D` effect size သည် threshold မဖြတ်လျှင် alert မထုတ်သင့်ပါ။
4. **မေးခွန်း — Concept drift alert ရပြီးနောက် ပထမဆုံး လုပ်သင့်သည့် action မှာ အဘယ်နည်း။**
   အဖြေ — Label အသစ် စုဆောင်းခြင်း ဖြစ်သည်။ Label အဟောင်းဖြင့် retrain လျှင် concept အဟောင်းကို
   ပြန်သင်ပေးမည် ဖြစ်သောကြောင့် ဖြစ်သည်။

## Technical review notes

- **စစ်ဆေးခဲ့သည့်အချက်များ** — PSI, KS, chi-square formula များနှင့် band တန်ဖိုးများ (0.1/0.25),
  stream segment ဇယား (9000 events, boundary 120/105, channel mix 35/15/50 နှင့် 60/10/30),
  window 500/step 250/label delay 500, Bonferroni alpha 0.005, persistence k = 2 တို့ကို SOURCE.md နှင့်
  တိုက်ဆိုင်စစ်ဆေးထားသည်။ လက်တွေ့ဥပမာ snippet ၏ output သည် ကိုယ်တိုင် run ရလဒ် အစစ် ဖြစ်သည်။
  Lab ၏ PSI/KS တန်ဖိုးများကိုလည်း လက်တွက်ဖြင့် စစ်ဆေးထားသည် (PSI = 0.3·ln(1.6) + 0.3·ln(2.5) = 0.415888,
  KS hand D = 0.4)။
- **သမိုင်းအချက်များ** — Pearson 1900 (chi-square), Kolmogorov 1933 / Smirnov 1939 (KS),
  Cramér 1946 (effect size) တို့သည် သမိုင်းအရ ခိုင်မာသော အချက်များ ဖြစ်သည်။ Gama et al. 2014,
  Rabanser et al. 2019, Lu et al. 2020, Yurdakul 2018 တို့သည် SOURCE.md ၏ Further Reading စာရင်းမှ
  ဖြစ်သည်။ PSI ၏ credit scoring ဇစ်မြစ်သည် SOURCE.md တွင် ဖော်ပြထားသည့်အတိုင်း ဖြစ်သည်။
- **Lab ၏ adaptation** — မူရင်း demo ၏ reference accuracy သည် 0.93 ခန့် ဖြစ်သော်လည်း ဤ lab တွင်
  label ကို `amount > boundary` ဟု noise မပါဘဲ သတ်မှတ်ထားသဖြင့် reference accuracy သည် 1.0 နီးပါး
  ဖြစ်သည်။ Drift ၏ အချိန်ကိုက်ဖော်ပြချက် (input alert ~3500, accuracy drop ~7500) မှာ မူရင်းနှင့်
  ကိုက်ညီသည်။ Exercise 4 ၏ combined retrain rule သည် မူရင်း lesson ၏ retraining ဇယားကို
  လေ့ကျင့်ခန်းအဖြစ် ပုံဖော်ထားခြင်း ဖြစ်ပြီး input breach တစ်ခုတည်း သို့မဟုတ် outcome breach
  တစ်ခုတည်းဖြင့် retrain မလုပ်ရန် သင်ပေးသည်။
- **မသေချာသေးသည့်နေရာ** — KS p-value ၏ asymptotic series သည် p-value အလွန်ငယ်သော နေရာများတွင်
  scipy ၏ exact method နှင့် 18 percent အထိ ကွာနိုင်ကြောင်း SOURCE.md တွင် ဖော်ပြထားသည်။ ဤ lab သည်
  asymptotic method ကိုသာ သုံးသဖြင့် ထိုကန့်သတ်ချက် အကျုံးဝင်သည်။ Chi-square p-value အတွက်
  incomplete gamma function ကို lab တွင် ထည့်မထားဘဲ Cramér's V effect size ဖြင့် ဆုံးဖြတ်သည်။
  PSI band များသည် convention ဖြစ်ကြောင်း ထပ်မံသတိပေးထားသည်။
