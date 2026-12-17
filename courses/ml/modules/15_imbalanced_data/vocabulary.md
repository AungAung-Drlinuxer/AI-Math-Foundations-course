# Module 15 — Vocabulary (Handling Imbalanced Data)

| Term | မြန်မာ ရှင်းလင်းချက် | တွေ့ရသည့်နေရာ |
|---|---|---|
| **Imbalanced Data** | Class အချိုးအစား မညီမျှသော ဒေတာ — class တစ်ခုက အခြား class ထက် အဆများစွာ ပိုများခြင်း။ | explanation — ဇာတ်လမ်းအစ၊ အခြေခံသဘောတရား |
| **Majority class** | Sample အရေအတွက် အများဆုံး class — များသောအားဖြင့် "normal" ဖြစ်သော class။ | explanation — အခြေခံသဘောတရား |
| **Minority class** | Sample နည်းပါးသော်လည်း များသောအားဖြင့် ပိုအရေးကြီးသော class (ဥပမာ fraud)။ | explanation — အခြေခံသဘောတရား |
| **Precision** | Positive ဟု flag လုပ်သမျှထဲမှ အမှန်တကယ် positive ဖြစ်သည့် အချိုး — TP / (TP + FP)။ | explanation — Better Metrics၊ quiz |
| **Recall** | အမှန်တကယ် positive အားလုံးထဲမှ ဖမ်းမိသည့် အချိုး — TP / (TP + FN)။ | explanation — Better Metrics၊ lab exercise 1 |
| **F1 Score** | Precision နှင့် recall ၏ harmonic mean — နှစ်ခု မညီမျှလျှင် ပြင်းထန်စွာ အပြစ်ပေးသည်။ | explanation — Better Metrics |
| **F-beta Score** | β ဖြင့် precision/recall အလေးထားမှုကို ချိန်ညှီနိုင်သော metric — β > 1 လျှင် recall ပိုအရေးကြီး။ | explanation — Better Metrics |
| **AUPRC** | Precision-recall curve အောက်ရှိ ဧရိယာ — imbalanced ဒေတာတွင် ROC-AUC ထက် ပိုအသုံးဝင်သည်။ | explanation — Better Metrics၊ AI Connection |
| **Matthews Correlation Coefficient (MCC)** | Class နှစ်ခုလုံးတွင် ကောင်းမှ မြင့်သော balanced metric — −၁ မှ +၁ အထိ။ | explanation — Better Metrics |
| **SMOTE** | Synthetic Minority Oversampling Technique — minority point များကြား interpolation ဖြင့် sample အသစ် ဖန်တီးသည့် နည်း။ | explanation — SMOTE၊ lab exercise 2 |
| **Random oversampling** | Minority sample များကို ပွားယူ၍ class balance ညှိသည့် နည်း — overfitting risk ရှိသည်။ | explanation — နည်းလမ်း နှိုင်းယှဉ်ချက် |
| **Random undersampling** | Majority sample များကို ဖယ်ထုတ်၍ balance ညှိသည့် နည်း — information loss ရှိသည်။ | explanation — နည်းလမ်း နှိုင်းယှဉ်ချက် |
| **Class weights** | Class အလိုက် loss ကို မြှောက်သော weight — minority အမှားကို ပိုကြီးသော Loss ဖြစ်စေသည်။ | explanation — Class Weights၊ lab exercise 1 |
| **Threshold tuning** | Probability cutoff ကို 0.5 မှ ရွှေ့၍ metric (သို့) cost အကောင်းဆုံး ဖြစ်အောင် ညှိခြင်း။ | explanation — Threshold Tuning၊ lab exercise 3 |
| **Cost-sensitive learning** | အမှားတစ်မျိုးချင်း၏ လက်တွေ့ ကုန်ကျစရိတ် (C_FN, C_FP) ကို objective တွင် ထည့်သွင်းခြင်း။ | explanation — Cost-Sensitive Learning၊ lab exercise 3 |
| **Stratified sampling** | Class တစ်ခုချင်းမှ အချိုးကျ ခွဲထုတ်၍ train/test တွင် class ratio ထိန်းသည့် split နည်း။ | explanation — သတိထားရမည့်အချက်များ၊ lab exercise 4 |
| **Overfitting** | Training ဒေတာကို လွန်ကဲစွာ မှတ်သားပြီး ဒေတာအသစ်တွင် ကျရှုံးခြင်း — duplicate oversampling က တိုးစေသည်။ | explanation — SMOTE |
| **Confusion matrix** | TP, TN, FP, FN လေးကွက်ဖြင့် ခန့်မှန်းမှုကို အမှန်တကယ် label နှင့် တိုက်ပြသော ဇယား။ | explanation — Accuracy ကျရှုံးရသည့် အကြောင်းရင်း |
| **Leakage** | Test ဒေတာ၏ အချက်အလက် training ထဲ စိမ့်ဝင်ခြင်း — split မတိုင်မီ resample လုပ်လျှင် ဖြစ်သည်။ | explanation — သတိထားရမည့်အချက်များ |
