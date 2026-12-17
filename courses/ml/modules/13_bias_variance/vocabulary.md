# Vocabulary — Module 13: Bias-Variance Tradeoff

| Term | မြန်မာ ရှင်းလင်းချက် | တွေ့ရသည့်နေရာ |
|---|---|---|
| **Bias** | Model ၏ ပျမ်းမျှ prediction နှင့် အမှန်တကယ်တန်ဖိုးကြား စနစ်တကျ ကွာဟမှု။ Model too simple ဖြစ်လျှင် မြင့်တက်သည်။ | explanation — Bias: Systematic Error |
| **Variance** | Training set ပြောင်းလဲလျှင် prediction မည်မျှ ပြောင်းလဲသည်ကို တိုင်းတာသော အာရုံခံနိုင်မှု။ Model too complex ဖြစ်လျှင် မြင့်တက်သည်။ | explanation — Variance: Sensitivity to Training Data |
| **Irreducible Noise** | Data-generating process ကိုယ်တိုင်၏ ကျပန်းမှု ($\sigma^2$)။ မည်သည့် model မျှ မဖယ်ရှားနိုင်ပါ။ | explanation — The Decomposition |
| **Bias-Variance Decomposition** | Squared loss အောက်တွင် expected error ကို bias² + variance + noise ဟူ၍ တိတိကျကျ ခွဲခြားခြင်း။ | explanation — The Decomposition; lab exercise_1 |
| **Underfitting** | Model က training data ပေါ်တွင်ပင် pattern ကို မမိခြင်း။ High bias ၏ လက္ခဏာ ဖြစ်သည်။ | explanation — Bias; lab exercise_2 |
| **Overfitting** | Training data ရှိ noise ကိုပါ အလွတ်ကျက်၍ data အသစ်ပေါ်တွင် မအောင်မြင်ခြင်း။ High variance ၏ လက္ခဏာ ဖြစ်သည်။ | explanation — Variance; lab exercise_2 |
| **Model Complexity** | Model က မည်မျှ ကွေးညွတ်နိုင်သော pattern ကို fit လုပ်နိုင်သည်ဆိုသည့် capacity။ Degree, depth, layer အရေအတွက်ဖြင့် ထိန်းသည်။ | explanation — Model Complexity vs Error |
| **Regularization** | Variance လျှော့ရန် bias ကို တမင်တိုးပေးသော ကန့်သတ်မှု။ Lambda, dropout rate, epoch ဖြင့် ထိန်းသည်။ | explanation — Regularization as Bias-Variance Control |
| **Ridge (L2)** | Weight အားလုံးကို သုညဘက် ကျုံ့စေသော squared penalty။ Feature အားလုံး ဆက်ထားသည်။ | explanation — Regularization; lab exercise_3 |
| **Lasso (L1)** | Weight အချို့ကို သုည အတိအကျ ဖြစ်စေပြီး feature selection လုပ်ပေးသော absolute penalty။ | explanation — Regularization |
| **Dropout** | Training အတွင်း neuron များကို ကျပန်းပိတ်၍ redundant representation ဖြစ်စေသော regularizer။ | explanation — Regularization |
| **Early Stopping** | Validation performance မတိုးတော့လျှင် training ကို စောစော ရပ်တန့်ခြင်း။ | explanation — Regularization; Module 14 |
| **Double Descent** | Interpolation threshold ကျော်လွန်ပြီးနောက် test error ထပ်မံ ကျဆင်းသော ခေတ်သစ် ဖြစ်စဉ်။ | explanation — Double Descent |
| **Interpolation Threshold** | Model parameter အရေအတွက်က training data ကို perfect fit လုပ်နိုင်လောက်အောင် ရောက်သည့်နေရာ ($p \sim n$)။ Variance ထိပ်ဆုံးရောက်သည်။ | explanation — Double Descent |
| **Bagging** | Bootstrap sample များပေါ်တွင် model များစွာ train ပြီး prediction ပျမ်းမျှယူခြင်း။ Variance လျှော့သည်။ | explanation — Ensemble Methods |
| **Boosting** | Model များကို အစဉ်လိုက် တည်ဆောက်ပြီး ယခင် error များအပေါ် အာရုံစိုက်ခြင်း။ Bias လျှော့သည်။ | explanation — Ensemble Methods |
| **Learning Curve** | Training set size အလိုက် train/validation error ကို ပြသော curve။ Data ပိုလိုသလား ဖြေပေးသည်။ | explanation — Learning Curves; lab exercise_4 |
| **Validation Curve** | Complexity parameter အလိုက် train/validation error ကို ပြသော curve။ Model ပြောင်းသင့်သလား ဖြေပေးသည်။ | explanation — How to Generate Learning Curves |
| **Bootstrap Sample** | မူရင်း data မှ ပြန်ထည့်ခွင့်ဖြင့် (with replacement) ဆွဲယူထားသော sample။ | explanation — Build It Step 2 |
| **Sweet Spot** | Bias နှင့် variance ချိန်ခွင်လျှာညီ၍ total error အနိမ့်ဆုံး ဖြစ်သော complexity အမှတ်။ | explanation — Model Complexity vs Error |
