# Module 12 — Vocabulary

| Term | မြန်မာ ရှင်းလင်းချက် | တွေ့ရသည့်နေရာ |
|---|---|---|
| **Model evaluation** | Model ၏ အရည်အသွေးကို မမြင်ရသေးသော data ပေါ်တွင် စနစ်တကျ တိုင်းတာခြင်း။ Metric ရွေးချယ်မှုနှင့် split နည်းလမ်း နှစ်ခုလုံး ပါဝင်သည်။ | explanation.md — ဇာတ်လမ်းအစ |
| **Train/validation/test split** | Data ကို သင်ယူရန်၊ hyperparameter ရွေးရန်၊ နောက်ဆုံးစစ်ရန် သုံးပိုင်းခွဲခြင်း။ Test set သည် single-use ဖြစ်သည်။ | explanation.md — အခြေခံသဘောတရား |
| **Cross-validation** | Data ကို fold k ခုခွဲ၍ လှည့်လည် validate လုပ်ပြီး score ပျမ်းမျှယူသော နည်း။ Estimate ကို ပိုတည်ငြိမ်စေသည်။ | explanation.md — K-Fold Cross-Validation; lab exercise 3 |
| **Stratified K-fold** | Fold တိုင်း၌ class အချိုးအစားကို မူရင်း data နှင့် တူညီအောင် ထိန်းသော K-fold ပုံစံ။ Imbalanced data တွင် မဖြစ်မနေ သုံးသင့်သည်။ | explanation.md — K-Fold Cross-Validation; lab exercise 3 |
| **Confusion matrix** | TP, FP, FN, TN လေးကွက်ဖြင့် prediction အမှား/အမှန်ကို ခွဲခြားပြသော table။ Classification metric အားလုံး၏ အခြေခံ။ | explanation.md — Classification Metrics; lab exercise 1 |
| **Accuracy** | ခန့်မှန်းချက် အားလုံးထဲမှ မှန်သော အချိုး (TP+TN)/total။ Class မညီမျှလျှင် လှည့်စားနိုင်သည်။ | explanation.md — Classification Metrics; lab exercise 1 |
| **Precision** | Positive ဟု ခန့်မှန်းသမျှထဲမှ အမှန်တကယ် positive ဖြစ်သော အချိုး TP/(TP+FP)။ False positive ကုန်ကျစရိတ် မြင့်သောအခါ သုံးသည်။ | explanation.md — Classification Metrics; lab exercise 1 |
| **Recall** | အမှန်တကယ် positive အားလုံးထဲမှ မိသော အချိုး TP/(TP+FN)။ False negative ကုန်ကျစရိတ် မြင့်သောအခါ သုံးသည်။ | explanation.md — Classification Metrics; lab exercise 1 |
| **F1 score** | Precision နှင့် recall ၏ harmonic mean 2PR/(P+R)။ တစ်ဖက်သတ် နိမ့်မှုကို ပြစ်ဒဏ်ပေးသည်။ | explanation.md — Classification Metrics; lab exercise 1 |
| **AUC-ROC** | ROC curve (TPR vs FPR) အောက်ခံ ဧရိယာ။ Positive ကို negative ထက် score ပိုပေးနိုင်မည့် probability ဟု အဓိပ္ပာယ်ဖွင့်နိုင်သည်။ 0.5 = random, 1.0 = perfect။ | explanation.md — AUC-ROC; lab exercise 2 |
| **Mann–Whitney U** | Rank ပေါင်းလဒ်အခြေခံ statistic။ AUC-ROC ၏ rank-based တွက်နည်းနှင့် သင်္ချာအရ တူညီသည်။ Tied pair ကို 0.5 credit ပေးသည်။ | explanation.md — AUC-ROC; lab exercise 2 |
| **PR-AUC (average precision)** | Precision–recall curve ၏ ဧရိယာ Σ(R_n − R_{n−1})·P_n။ Imbalanced data တွင် ROC ထက် ပိုရိုးသားသည်။ Random baseline သည် positive prevalence ဖြစ်သည်။ | explanation.md — နည်းလမ်းနှိုင်းယှဉ်ချက်; lab exercise 4 |
| **Imbalanced Data** | Class အချိုးအစား မညီမျှခြင်း (ဥပမာ fraud 1%)။ Accuracy နှင့် ROC-AUC ကို လှည့်စားနိုင်သဖြင့် PR-AUC/recall သုံးရမည်။ | explanation.md — ဇာတ်လမ်းအစ; lab exercise 4 |
| **MSE / RMSE** | Squared error ပျမ်းမျှနှင့် ၎င်း၏ square root။ Error ကြီးကို quadratic ပြစ်ဒဏ်ပေးသဖြင့် outlier အာရုံခံသည်။ RMSE သည် target နှင့် unit တူသည်။ | explanation.md — Regression Metrics |
| **MAE** | Absolute error ပျမ်းမျှ။ Error အားလုံးကို linear သဘောထားသဖြင့် outlier ပိုခံနိုင်သည်။ | explanation.md — Regression Metrics |
| **R-squared** | 1 − SS_res/SS_tot။ Model ရှင်းပြနိုင်သော variance အချိုး။ 0 ဆိုလျှင် ပျမ်းမျှခန့်မှန်းခြင်းနှင့် တူ၊ အနုတ်ဆိုလျှင် ၎င်းထက် ဆိုး။ | explanation.md — Regression Metrics |
| **Learning curve** | Training set size အလိုက် train/validation score ဆွဲထားသော curve။ High bias/high variance ရောဂါရှာဖွေရာတွင် သုံးသည်။ | explanation.md — Learning Curves |
| **High bias (underfitting)** | Train/validation score နှစ်ခုလုံး နိမ့်သော တန်ဖိုး၌ စုဆုံခြင်း။ Model capacity မလုံလောက် — data ထပ်ထည့်ခြင်းက မကူညီ။ | explanation.md — Learning Curves |
| **High variance (overfitting)** | Training score မြင့်ပြီး validation score နိမ့်ကာ gap ကြီးခြင်း။ Training data ၏ noise ကိုပါ မှတ်သားထားခြင်း။ | explanation.md — Learning Curves |
| **Data leakage** | Test set ၏ အချက်အလက် training ထဲသို့ စိမ့်ဝင်ခြင်း (split မီ scaler fit၊ target-derived feature၊ အနာဂတ် data)။ Score ကို အလွန်အမင်း optimistic ဖြစ်စေသည်။ | explanation.md — သတိထားရမည့်အချက်များ |
| **Test set contamination** | Test set ကို ထပ်ခါထပ်ခါ ကြည့်ပြီး model ပြင်ခြင်းကြောင့် test set ပေါ်တွင် overfit ဖြစ်လာခြင်း။ | explanation.md — Train, Validation, Test |
| **Validation curve** | Hyperparameter အလိုက် train/validation score ဆွဲထားသော curve။ Validation score အမြင့်ဆုံးနေရာသည် optimal hyperparameter ဖြစ်သည်။ | explanation.md — Validation Curves |