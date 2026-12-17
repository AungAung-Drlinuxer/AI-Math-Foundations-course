# Module 10 — Vocabulary

| Term | မြန်မာ ရှင်းလင်းချက် | တွေ့ရသည့်နေရာ |
|---|---|---|
| **Feature Engineering** | Raw data ကို pattern များ ထင်ရှားစေသော representation အဖြစ် ပြောင်းလဲခြင်း | explanation — ဇာတ်လမ်းအစ |
| **Feature Selection** | Noise သို့မဟုတ် redundancy ထည့်သော feature များကို ဖယ်ထုတ်ခြင်း | explanation — Feature Selection |
| **Standardization** | Mean နုတ်ပြီး standard deviation ဖြင့် စားခြင်း — mean=0, std=1 ဖြစ်စေသည် | explanation — Numerical Features |
| **Min-max scaling** | (x − min)/(max − min) ဖြင့် [0, 1] အတွင်း ပြောင်းခြင်း | explanation — Numerical Features, lab exercise_1 |
| **Log transform** | Right-skewed distribution ကို ဖိသိပ်ပြီး multiplicative ဆက်နွယ်မှုကို additive ဖြစ်စေခြင်း | explanation — Numerical Features |
| **Binning** | Continuous တန်ဖိုးကို category အုပ်စုခွဲခြင်း — equal-width သို့မဟုတ် quantile | explanation — Numerical Features, lab exercise_3 |
| **One-hot encoding** | Category တစ်ခုချင်းအတွက် binary column တစ်ခု ဖန်တီးခြင်း — row တိုင်းတွင် bit တစ်ခုသာ 1 | explanation — Categorical Features |
| **Label encoding** | Category ကို integer သို့ map လုပ်ခြင်း — false ordering ရှိသဖြင့် tree model အတွက်သာ သင့် | explanation — Categorical Features |
| **Target encoding** | Category ကို ထို category ၏ target mean ဖြင့် အစားထိုးခြင်း — smoothing နှင့် leakage ကာကွယ်မှု လိုသည် | explanation — Categorical Features, lab exercise_2 |
| **Data leakage** | Prediction ချိန်တွင် မရနိုင်သော သတင်းအချက်အလက်ကို training တွင် သုံးမိခြင်း — ရလဒ် မှားယွင်းစွာ ကောင်းနေစေသည် | explanation — သတိထားရမည့်အချက်များ |
| **TF-IDF** | Term Frequency × Inverse Document Frequency — corpus အတွင်း ထူးခြားသော စကားလုံးကို weight မြင့်ပေးသည် | explanation — Text Features |
| **Imputation** | Missing value ကို mean/median/mode/constant ကဲ့သို့ ခန့်မှန်းတန်ဖိုးဖြင့် ဖြည့်ခြင်း | explanation — Missing Values, lab exercise_4 |
| **Missing indicator** | "was_this_missing" binary column — missing ဖြစ်ခဲ့ခြင်း ကိုယ်တိုင်က signal ဖြစ်နိုင်သည် | explanation — Missing Values |
| **Feature interaction** | Feature နှစ်ခုနှင့်အထက် ပေါင်းစပ်မှုမှ signal ထုတ်ခြင်း — BMI = weight/height² ကဲ့သို့ | explanation — Feature Interaction |
| **Mutual information** | Feature သိလိုက်ရခြင်းက target ၏ uncertainty ကို မည်မျှ လျှော့ချသည်ကို တိုင်းသည့် filter metric | explanation — Feature Selection |
| **Variance threshold** | Variance သတ်မှတ်ချက်အောက် ငယ်သော (မပြောင်းလဲသော) feature ကို ဖယ်သည့် filter | explanation — Feature Selection |
| **Overfitting** | Training pattern ကို လွန်ကဲစွာ မှတ်သားပြီး data အသစ်တွင် generalize မဖြစ်ခြင်း | explanation — Feature Selection |
