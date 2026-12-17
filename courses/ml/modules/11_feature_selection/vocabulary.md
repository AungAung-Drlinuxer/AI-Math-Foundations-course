# Module 11 — Vocabulary

| Term | မြန်မာ ရှင်းလင်းချက် | တွေ့ရသည့်နေရာ |
|---|---|---|
| **Feature selection** | Model အတွက် အမှန်တကယ် အချက်အလက် သယ်ဆောင်သော feature များကိုသာ ရွေးချယ်ခြင်း။ Noise နှင့် redundancy ဖယ်ရှားခြင်း ဖြစ်သည်။ | explanation.md — ဇာတ်လမ်းအစ |
| **Curse of dimensionality** | Feature အရေအတွက် တိုးလာလျှင် feature space ၏ ထုထည် exponential အလိုက် ကြီးလာပြီး data sparse ဖြစ်ကာ pattern ရှာရန် data ပိုလိုလာခြင်း။ | explanation.md — ဇာတ်လမ်းအစ |
| **Filter method** | Model မပါဘဲ feature တစ်ခုချင်းစီကို statistical measure ဖြင့် score ပေး၍ ရွေးသော နည်းလမ်း။ မြန်သော်လည်း interaction မမြင်။ | explanation.md — အခြေခံသဘောတရား |
| **Wrapper method** | Model ကို ထပ်ခါထပ်ခါ train လုပ်၍ subset ၏ performance ကို score အဖြစ် သုံးသော နည်းလမ်း (RFE, forward selection)။ | explanation.md — အခြေခံသဘောတရား |
| **Embedded method** | Model training အတွင်း၌ပင် feature selection ဖြစ်ပေါ်သော နည်းလမ်း (L1, tree importance)။ | explanation.md — အခြေခံသဘောတရား |
| **Variance threshold** | Column တစ်ခု၏ variance သည် သတ်မှတ် threshold အောက် ရောက်လျှင် ဖယ်ထုတ်ခြင်း။ Near-constant feature အတွက် ပထမ စစ်ထုတ်မှု။ | explanation.md — Variance Threshold; lab exercise 1 |
| **Mutual information** | Feature X ကို သိရခြင်းက target Y အကြောင်း မသေချာမှုကို မည်မျှ လျော့စေသည်ကို တိုင်းသော information measure။ Nonlinear ဆက်နွယ်မှုကို ဖမ်းနိုင်သည်။ | explanation.md — Mutual Information; လက်တွေ့ဥပမာ |
| **Joint probability** | X = x နှင့် Y = y တစ်ပြိုင်နက် ဖြစ်ပေါ်သော probability p(x, y)။ MI တွက်ချက်မှု၏ အခြေခံ။ | explanation.md — Mutual Information |
| **Recursive Feature Elimination (RFE)** | Train, rank, prune ကို ထပ်ခါထပ်ခါ လုပ်၍ အရေးအနည်းဆုံး feature များကို တစ်ဆင့်ချင်း ဖယ်သော wrapper method။ | explanation.md — RFE |
| **L1 (Lasso) regularization** | Loss (ဆုံးရှုံးမှု) ထဲသို့ weight များ၏ absolute value ပေါင်းလဒ်ကို ထည့်၍ weight များကို သုည အတိအကျ ချသော penalty။ | explanation.md — L1 (Lasso) Regularization |
| **Soft-thresholding** | Gradient step ပြီးနောက် `sign(w) · max(|w| − α·lr, 0)` ဖြင့် weight ကို သုညဘက် ဆွဲချသော L1 ၏ proximal update။ | explanation.md — L1 (Lasso) Regularization |
| **Tree-based feature importance** | Split တိုင်း၏ impurity reduction ကို sample အရေအတွက်ဖြင့် weight လုပ်၍ ပေါင်းစည်းထားသော importance score။ High cardinality bias ရှိသည်။ | explanation.md — Tree-Based Feature Importance |
| **Permutation importance** | Feature column ကို shuffle လုပ်ပြီး performance drop တိုင်းသော model-agnostic importance နည်း။ Drop ကြီးလေ အရေးကြီးလေ ဖြစ်သည်။ | explanation.md — Permutation Importance; lab exercise 4 |
| **Pearson correlation** | Feature နှစ်ခုကြား linear ဆက်နွယ်မှုကို −1 မှ +1 အတွင်း တိုင်းသော ကိန်း။ Redundancy ဖယ်ရာတွင် သုံးသည်။ | explanation.md — Correlation Filtering; lab exercise 2 |
| **Forward selection** | Feature သုညမှ စ၍ CV score ကို အများဆုံး တိုးစေသော feature ကို တစ်ဆင့်ချင်း ထည့်သော greedy wrapper method။ | explanation.md — Correlation Filtering နှင့် Forward Selection; lab exercise 3 |
| **Cross-validation** | Data ကို fold များခွဲ၍ လှည့်လည် validate လုပ်ပြီး score ပျမ်းမျှယူသော နည်း။ Subset ရွေးချယ်မှု၏ ခိုင်မာမှုကို တိုးစေသည်။ | lab.py — cv_accuracy; Module 12 တွင် အပြည့် |
| **Overfitting** | Training data ၏ noise ကိုပါ မှတ်သား၍ data အသစ်တွင် မမှန်ခြင်း။ Feature များလွန်းခြင်းက ဖြစ်လွယ်စေသည်။ | README.md — ရည်ရွယ်ချက် |
| **Stability selection** | Subsample အကြိမ်ကြိမ်ပေါ်တွင် selection run ပြီး မည်သည့် feature က မည်မျှ မကြာခဏ ရွေးခံရသည်ကို ရေတွက်သော ခိုင်မာမှု စစ်နည်း။ | explanation.md — သတိထားရမည့်အချက်များ |
| **Cardinality bias** | Unique value များသော feature (ဥပမာ ID column) သည် tree importance တွင် အမှန်တကယ်ထက် ပိုအရေးကြီးဟု ပေါ်တတ်သော bias။ | explanation.md — Tree-Based Feature Importance |
| **Selection leakage** | Feature selection ကို test data အပါအဝင် data အားလုံးပေါ်တွင် လုပ်မိခြင်းကြောင့် test score အလွန်အမင်း optimistic ဖြစ်ခြင်း။ | explanation.md — သတိထားရမည့်အချက်များ |