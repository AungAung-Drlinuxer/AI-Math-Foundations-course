# Module 21 — Vocabulary

ဤ module တွင် သုံးထားသည့် technical term များကို English အတိုင်းထားပြီး မြန်မာလို အတိုချုပ် ရှင်းပြထားသည်။
ပထမအကြိမ် တွေ့သည့်နေရာကို ညာဘက်ကော်လံတွင် ဖော်ပြထားသည်။

| Term | မြန်မာ ရှင်းလင်းချက် | တွေ့ရသည့်နေရာ |
|---|---|---|
| **Data drift** | Input, prediction သို့မဟုတ် label ၏ distribution သည် reference window နှင့် နှိုင်းယှဉ်လျှင် ပြောင်းလဲခြင်း။ | Module 21 · ဇာတ်လမ်းအစ |
| **Covariate drift** | `P(x)` ပြောင်းလဲပြီး `P(y \| x)` မပြောင်းခြင်း။ User အမျိုးအစားအသစ် ဝင်လာခြင်းကဲ့သို့ ဖြစ်သည်။ | Module 21 · Drift သုံးမျိုး |
| **Prior drift (label shift)** | `P(y)` ပြောင်းလဲပြီး `P(x \| y)` မပြောင်းခြင်း။ Fraud rate နှစ်ဆတိုးလာသော်လည်း fraud ပုံစံ မပြောင်းခြင်း။ | Module 21 · Drift သုံးမျိုး |
| **Concept drift** | `P(y \| x)` ပြောင်းလဲခြင်း။ Input တူတူပင် ယခု အဖြေမှန် မတူတော့ခြင်း။ Outcome monitor ကသာ မြင်နိုင်သည်။ | Module 21 · Drift သုံးမျိုး |
| **Reference window** | Drift test တိုင်း နှိုင်းယှဉ်သည့် fixed sample။ များသောအားဖြင့် training data ဖြစ်ပြီး retrain မလုပ်မချင်း မပြောင်းပါ။ | Module 21 · Reference window နှင့် current window |
| **Current window (sliding/tumbling)** | မကြာသေးမီက event များ၏ sample။ Sliding သည် size ထက်ငယ်သော step ဖြင့်ရွေ့၍ overlap ဖြစ်သည်၊ tumbling သည် size အပြည့်ရွေ့သည်။ | Module 21 · Reference window နှင့် current window |
| **PSI (Population Stability Index)** | Bin တစ်ခုချင်း၏ `(current_share − reference_share) · ln(current_share / reference_share)` ပေါင်းလဒ်။ Symmetric ဖြစ်သည်။ | Module 21 · Population Stability Index |
| **KS statistic (D)** | Empirical CDF နှစ်ခုကြား အကြီးဆုံး ဒေါင်လိုက်ကွာဟချက်။ တူညီလျှင် 0, လုံးဝမထပ်လျှင် 1။ Bin မလိုပါ။ | Module 21 · Kolmogorov-Smirnov statistic |
| **Empirical CDF** | Sample တစ်ခုတွင် တန်ဖိုး `x` အောက် (တူညီသည်အပါအဝင်) ရှိသော value အချိုးအစားကို `x` အလိုက် ပြသည့် function။ | Module 21 · Kolmogorov-Smirnov statistic |
| **Chi-square test** | Observed count နှင့် expected count ၏ ကွာဟချက်ကို `(observed − expected)² / expected` ဖြင့် ပေါင်းစစ်သည့် test။ Category `k` ခုအတွက် dof = k − 1။ | Module 21 · Chi-square test |
| **Cramér's V** | Chi-square statistic ကို 0–1 အတွင်း scale လုပ်သော effect size။ Row နှစ်ခုဇယားတွင် `sqrt(chi2 / grand_total)`။ | Module 21 · Chi-square test |
| **Label delay** | Prediction နှင့် ၎င်း၏ true outcome ရောက်ရှိမှုကြား အချိန်ကွာခြားချက်။ Ad click စက္ကန့်ပိုင်း၊ loan default နှစ်ချီ။ | Module 21 · Delayed labels |
| **Bonferroni correction** | Test များစွာ run သည့်အခါ family alpha ကို test အရေအတွက်ဖြင့် စား၍ false alarm လျှော့ခြင်း။ | Module 21 · Alert thresholds |
| **Persistence rule (patience k)** | Drift window `k` ခု ဆက်တိုက်ဖြစ်မှသာ alert ထုတ်သည့် စည်းမျဉ်း။ Demo တွင် k = 2။ | Module 21 · Alert thresholds |
| **Alert fatigue** | False alarm များလွန်းသဖြင့် လူများက alert ကို ဖတ်ခြင်း ရပ်တန့်သွားခြင်း။ | Module 21 · Alert thresholds |
| **Effect size** | Statistical significance နှင့် သီးခြားဖြစ်သော ပြောင်းလဲမှု၏ လက်တွေ့ပမာဏ။ PSI, D, Cramér's V တို့ ဖြစ်သည်။ | Module 21 · Alert thresholds |
| **Retraining trigger** | Model ပြန်သင်ယူစေသည့် အချက်။ Schedule, drift, performance drop သုံးမျိုး ရှိသည်။ | Module 21 · Retraining triggers |
| **CBPE (Confidence-based Performance Estimation)** | NannyML ၏ label မရောက်မီ performance ခန့်မှန်းနည်း။ Calibrated probability လိုပြီး concept drift ကို မကိုင်တွယ်နိုင်ပါ။ | Module 21 · Use It |

ဝေါဟာရများကို `WRITING_RULES.md` ၏ သတ်မှတ်ချက်နှင့်အညီ သုံးထားသည်။
