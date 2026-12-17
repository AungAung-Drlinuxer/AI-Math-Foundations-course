# Module 08 — Vocabulary

ဤ module တွင် သုံးထားသည့် technical term များကို English အတိုင်းထားပြီး မြန်မာလို အတိုချုပ် ရှင်းပြထားသည်။

| Term | မြန်မာ ရှင်းလင်းချက် | တွေ့ရသည့်နေရာ |
|---|---|---|
| **Ensemble** | Model များစွာ၏ prediction ကို ပေါင်းစပ်၍ တစ်ခုချင်းထက် ပိုကောင်းသော ရလဒ် ထုတ်သည့် နည်းလမ်း။ | Module 08 · ဇာတ်လမ်းအစ |
| **Weak learner** | Random guess ထက် အနည်းငယ်သာ ပိုမှန်ကန်သော ရိုးရှင်း model (ဥပမာ decision stump)။ | Module 08 · သမိုင်းနောက်ခံ |
| **Strong learner** | Accuracy မြင့်သော model။ Weak learner များကို ပေါင်းစပ်၍ ဖန်တီးနိုင်ကြောင်း Schapire က သက်သေပြခဲ့သည်။ | Module 08 · သမိုင်းနောက်ခံ |
| **Diversity** | Ensemble member များ၏ အမှားပုံစံ မတူညီခြင်း။ ပေါင်းစပ်ခြင်း အကျိုးရှိရန် မဖြစ်မနေ လိုအပ်သည်။ | Module 08 · အခြေခံသဘောတရား |
| **Majority vote** | Classifier များ၏ label vote ထဲမှ အများဆုံးရသော class ကို ရွေးခြင်း။ | Module 08 · အခြေခံသဘောတရား |
| **Bagging (Bootstrap Aggregating)** | Bootstrap sample များပေါ်တွင် model များစွာ သင်ပြီး average/vote လုပ်ခြင်း။ Variance လျော့သည်။ | Module 08 · Figure 1 |
| **Bootstrap sample** | မူရင်း data မှ အရွယ်အစားတူညီစွာ with replacement ဆွဲထုတ်ထားသော sample။ ~63.2% unique ပါဝင်သည်။ | Module 08 · Exercise 1 |
| **Out-of-bag (OOB)** | Bootstrap sample တွင် မပါဝင်သော ~36.8% အမှတ်များ။ အပို holdout မလိုဘဲ validation အဖြစ် သုံးနိုင်သည်။ | Module 08 · အခြေခံသဘောတရား |
| **Random Forest** | Bagging ပေါ်တွင် split တိုင်း၌ feature subset random ရွေးခြင်း ထပ်ထည့်ထားသော tree ensemble။ | Module 08 · Exercise 3 |
| **Feature subsampling** | Split တိုင်းတွင် feature အားလုံးအစား `sqrt(n_features)` ခန့်သာ စဉ်းစားခြင်း။ Tree correlation လျော့စေသည်။ | Module 08 · Exercise 3 |
| **Boosting** | Model များကို အစဉ်လိုက်သင်ပြီး ယခင် model ၏ အမှားများကို နောက် model က ပြင်ခြင်း။ Bias လျော့သည်။ | Module 08 · Figure 2 |
| **Decision stump** | Depth-1 decision tree — split တစ်ခုသာ ပါသော weak learner။ AdaBoost ၏ ပုံမှန် base learner။ | Module 08 · Exercise 4 |
| **AdaBoost (Adaptive Boosting)** | Sample weight ကို အမှားပေါ်မူတည်၍ ပြောင်းလဲပေးသော ပထမဆုံး လက်တွေ့ကျ boosting algorithm (Freund & Schapire, 1995)။ | Module 08 · Exercise 4 |
| **Alpha (model weight)** | `alpha_t = 0.5·ln((1−err_t)/err_t)` — error နည်းသော model သည် vote weight ပိုရသည်။ | Module 08 · အခြေခံသဘောတရား |
| **Gradient Boosting** | Model အသစ်တိုင်းကို လက်ရှိ ensemble ၏ pseudo-residual (negative gradient) ပေါ်တွင် fit လုပ်ခြင်း။ | Module 08 · အခြေခံသဘောတရား |
| **Pseudo-residual** | Loss ၏ negative gradient `r_i`။ Squared loss အတွက် ရိုးရိုး residual `y_i − F(x_i)` ဖြစ်သည်။ | Module 08 · လက်တွေ့ဥပမာ |
| **Learning rate (shrinkage)** | Tree တစ်ခုချင်း၏ contribution ကို လျော့ချသော မြှောက်ဖော်ကိန်း။ ငယ်လျှင် tree ပိုများလိုသော်လည်း generalization ပိုကောင်းသည်။ | Module 08 · အခြေခံသဘောတရား |
| **XGBoost** | Regularization၊ second-order approximation၊ sparsity-aware split တို့ဖြင့် optimize လုပ်ထားသော gradient boosting library။ | Module 08 · အခြေခံသဘောတရား |
| **Stacking (Meta-Learning)** | Base model များ၏ prediction ကို meta-learner ၏ feature အဖြစ် သုံးခြင်း။ Out-of-fold prediction ဖြင့်သာ ထုတ်ရမည်။ | Module 08 · အခြေခံသဘောတရား |
| **Meta-learner** | Base model prediction များကို ပေါင်းစပ်ရန် သင်ယူသော ဒုတိယအဆင့် model။ | Module 08 · အခြေခံသဘောတရား |
| **Hard voting** | Class label များပေါ်တွင် majority vote လုပ်ခြင်း။ | Module 08 · လက်တွေ့ဥပမာ |
| **Soft voting** | Predicted probability များကို average လုပ်ပြီး အမြင့်ဆုံး class ရွေးခြင်း။ Confidence ကို ထည့်သွင်းစဉ်းစားသည်။ | Module 08 · လက်တွေ့ဥပမာ |
| **Variance reduction** | Independent noise များ၏ average variance သည် `σ²/N` ဖြစ်သဖြင့် N များလေ variance ငယ်လေ ဖြစ်ခြင်း။ | Module 08 · Exercise 2 |
| **Leakage** | Test အချက်အလက် training ထဲ စိမ့်ဝင်ခြင်း။ Stacking တွင် in-fold meta-feature ထုတ်လျှင် ဖြစ်ပေါ်သည်။ | Module 08 · သတိထားရမည့်အချက်များ |
| **Tabular data** | Row နှင့် column ဇယားပုံစံ data။ Gradient boosting သည် ဤ data အမျိုးအစားတွင် လွှမ်းမိုးထားဆဲ ဖြစ်သည်။ | Module 08 · နည်းလမ်း နှိုင်းယှဉ်ချက် |
