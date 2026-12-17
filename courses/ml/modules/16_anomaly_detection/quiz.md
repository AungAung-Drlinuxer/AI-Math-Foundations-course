# Module 16 — Quiz (Anomaly Detection)

ရွေးချယ်ဖြေ မေးခွန်း ၆ ခု။ အဖြေတစ်ခုစီ၏ အောက်တွင် ရှင်းလင်းချက် ပါသည်။

**မေးခွန်း 1။** ဆောင်းရာသီတွင် အပူချိန် ၉၀ degrees ဖတ်ရခြင်းသည် မည်သည့် anomaly အမျိုးအစား ဖြစ်သနည်း။

- A. Point anomaly
- B. Contextual anomaly
- C. Collective anomaly
- D. Anomaly မဟုတ်ပါ

**အဖြေ — B။** ၉၀ degreesသည် နွေရာသီတွင် ပုံမှန် ဖြစ်သော်လည်း ဆောင်းရာသီ context တွင် ထူးဆန်းသည်။ တန်ဖိုးတူ၊ context ကွဲခြင်းသည် contextual anomaly ၏ သတ်မှတ်ချက် ဖြစ်သည်။ Point anomaly သည် context မရွေး ထူးဆန်းရမည်၊ collective anomaly သည် sequence ၏ ပုံစံ ဖြစ်သည်။

**မေးခွန်း 2။** Mean = 10, std = 2 ရှိသော ဒေတာတွင် x = 17 ၏ z-score မှာ အဘယ်နည်း။ Threshold 3.0 ဖြင့် flag ဖြစ်သလော။

- A. z = 3.5, flag ဖြစ်သည်
- B. z = 7.0, flag ဖြစ်သည်
- C. z = 3.5, flag မဖြစ်ပါ
- D. z = 2.5, flag မဖြစ်ပါ

**အဖြေ — A။** z = (17 − 10) / 2 = 3.5 ဖြစ်သည်။ |3.5| > 3.0 ဖြစ်၍ flag ဖြစ်သည်။ 7.0 သည် std ဖြင့် မစားဘဲ mean နုတ်ရုံ တွက်မှားခြင်း ဖြစ်သည်။

**မေးခွန်း 3။** Isolation Forest တွင် anomaly တစ်ခု၏ score သည် normal point များထက် မြင့်ရသည့် အဓိက အကြောင်းရင်းမှာ အဘယ်နည်း။

- A. Anomaly သည် tree ပိုများစွာတွင် ပါဝင်သောကြောင့်
- B. Anomaly သည် random split အနည်းငယ်ဖြင့် သီးခြားဖြစ်၍ path length တိုသောကြောင့်
- C. Anomaly ၏ feature တန်ဖိုး အမြဲ ကြီးသောကြောင့်
- D. Anomaly သည် dense cluster ၏ အလယ်တွင် ရှိသောကြောင့်

**အဖြေ — B။** Anomaly များသည် sparse region တွင် ရှိ၍ ခွဲထုတ်ရန် split နည်းသည် — path length တိုသည်။ score = 2^(−avg_path/c(n)) တွင် path တိုလျှင် score 1 နီးလာသည်။ Feature တန်ဖိုး ကြီးငယ် မဟုတ်ဘဲ သီးခြားခွဲထုတ်ရ လွယ်ကူမှုက အဓိက ဖြစ်သည်။

**မေးခွန်း 4။** LOF score ≈ 1.0 ရှိသော point တစ်ခု၏ အဓိပ္ပာယ်မှာ အဘယ်နည်း။

- A. Point သည် anomaly ဖြစ်ဖွယ်ရာ အလွန်များသည်
- B. Point သည် ဒေတာ၏ mean နှင့် တိတိကျကျ တူသည်
- C. Point ၏ density သည် အိမ်နီးချင်းများနှင့် ဆင်တူ၍ normal ဖြစ်သည်
- D. Point တွင် neighbor မရှိပါ

**အဖြေ — C။** LOF သည် neighbor ၏ density ပျမ်းမျှကို မိမိ density ဖြင့် စားသော ratio ဖြစ်သည်။ ≈ 1.0 ဆိုလျှင် density တူသဖြင့် normal ဖြစ်သည်။ 2.0 ထက် မြင့်လျှင် local anomaly ဖြစ်ဖွယ်ရာ များသည်။ Mean နှင့် တူခြင်း၊ neighbor မရှိခြင်းတို့နှင့် မသက်ဆိုင်ပါ။

**မေးခွန်း 5။** Training ဒေတာထဲတွင် outlier များ ပါဝင်နေလျှင် Z-score detector တွင် မည်သည့် ပြဿနာ ဖြစ်နိုင်သနည်း။

- A. Outlier က std ကို ဖောင်းပွစေ၍ outlier ကိုယ်တိုင် flag မဖြစ်တော့ခြင်း (masking)
- B. Outlier က mean ကို သုည ဖြစ်စေခြင်း
- C. Detector သည် အမြဲ point အားလုံးကို flag လုပ်ခြင်း
- D. Z-score တွက်၍ မရတော့ခြင်း

**အဖြေ — A။** Outlier ကြီးများသည် std ကို ကြီးထွားစေသဖြင့် ၎င်းတို့၏ z-score သည် threshold အောက် ရောက်သွားနိုင်သည်။ လက်တွေ့ဥပမာတွင် 55.0 သည် z = 2.828 သာ ရှိ၍ flag မဖြစ်ခဲ့ပါ။ IQR ကဲ့သို့ percentile-based နည်း သို့မဟုတ် clean baseline က ဤပြဿနာကို ရှောင်နိုင်သည်။

**မေးခွန်း 6။** Anomaly rate ၀.၁ ရာခိုင်နှုန်းသာ ရှိသော ပြဿနာတွင် evaluation အတွက် မည်သည့် metric ကို ရှောင်သင့်သနည်း။

- A. Precision@k
- B. AUPRC
- C. Accuracy
- D. Fixed false positive rate တွင် recall

**အဖြေ — C။** အမြဲ "normal" ဟု ခန့်မှန်းရုံဖြင့် accuracy ၉၉.၉ ရာခိုင်နှုန်း ရသဖြင့် accuracy သည် model ၏ အသုံးဝင်မှုကို မပြပါ။ Precision@k, AUPRC နှင့် fixed FPR တွင် recall တို့သည် minority class ၏ ဖမ်းမိမှုကို တိုက်ရိုက် တိုင်းတာသဖြင့် သင့်တော်သည်။
