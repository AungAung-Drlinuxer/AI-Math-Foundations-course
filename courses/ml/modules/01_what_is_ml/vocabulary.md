# Module 01 — Vocabulary

ဤ module တွင် သုံးထားသည့် technical term များကို English အတိုင်းထားပြီး မြန်မာလို အတိုချုပ် ရှင်းပြထားသည်။

| Term | မြန်မာ ရှင်းလင်းချက် | တွေ့ရသည့်နေရာ |
|---|---|---|
| **Machine Learning** | Data ထဲမှ pattern များကို computer ကိုယ်တိုင် ရှာဖွေသင်ယူစေခြင်း — rule များကို လူက မရေးရပါ | ဇာတ်လမ်းအစ၊ အခြေခံသဘောတရား |
| **Supervised Learning** | Label ပါသော input-output pair များမှ mapping ကို သင်ယူခြင်း | The Three Types |
| **Unsupervised Learning** | Label မပါသော data မှ structure နှင့် အုပ်စုများကို ကိုယ်တိုင် ရှာဖွေခြင်း | The Three Types |
| **Reinforcement Learning** | Agent က environment ထဲတွင် action လုပ်ပြီး reward အများဆုံးရမည့် policy ကို သင်ယူခြင်း | The Three Types |
| **Self-supervised Learning** | Data ၏ structure ကိုယ်တိုင်မှ label အလိုအလျောက် ဖန်တီးပြီး သင်ယူခြင်း (BERT, GPT) | Beyond the Big Three |
| **Semi-supervised Learning** | Labeled data အနည်းငယ်နှင့် unlabeled data အများအပြားကို ပေါင်းသုံးခြင်း | Beyond the Big Three |
| **Classification** | Discrete category ခွဲခြားသည့် task — spam ဟုတ်မဟုတ်ကဲ့သို့ | Classification vs Regression |
| **Regression** | Continuous number ခန့်မှန်းသည့် task — အိမ်ဈေးနှုန်းကဲ့သို့ | Classification vs Regression |
| **Feature** | Model က prediction အတွက် သုံးသော data ၏ တိုင်းတာနိုင်သည့် ဂုဏ်သတ္တိ (input column) | The ML Workflow |
| **Label** | Training example တစ်ခု၏ သိရှိပြီးသော အဖြေ — error တွက်ရန် သုံးသည် | Learning From Data |
| **Model** | သင်ယူနိုင်သော parameter များပါသည့် သင်္ချာ function — input မှ output သို့ map လုပ်သည် | Learning From Data |
| **Loss (ဆုံးရှုံးမှု)** | Prediction နှင့် အမှန်တကယ်တန်ဖိုး ကွာဟချက်ကို တိုင်းတာသော function — training က ဤတန်ဖိုးကို လျှော့ချသည် | The ML Workflow |
| **Overfitting** | Training data ၏ noise အပါအဝင် မှတ်သားပြီး data အသစ်တွင် ကျရှုံးခြင်း | Overfitting vs Underfitting၊ exercise_4 |
| **Underfitting** | Model ရိုးရှင်းလွန်း၍ pattern အစစ်ကိုပင် မဖမ်းယူနိုင်ခြင်း | Overfitting vs Underfitting |
| **Generalization** | မမြင်ဖူးသော data အသစ်ပေါ်တွင် မှန်ကန်စွာ predict လုပ်နိုင်စွမ်း | Training, Validation, and Test Splits |
| **Cross-validation** | Data ကို fold များခွဲပြီး လှည့်၍ train/validate လုပ်ကာ ရလဒ် average ယူခြင်း | Training, Validation, and Test Splits |
| **Bias-Variance Tradeoff** | Total error = Bias² + Variance + Irreducible noise — complexity ချိန်ညှိရသည့် framework | The Bias-Variance Tradeoff |
| **No Free Lunch Theorem** | ပြဿနာတိုင်းအတွက် အကောင်းဆုံးဖြစ်သော algorithm တစ်ခုတည်း မရှိခြင်း | No Free Lunch Theorem |
| **Nearest Centroid** | Class တစ်ခုချင်း၏ mean vector ကို တွက်ပြီး အနီးဆုံး centroid ၏ class သို့ assign လုပ်သော classifier | Build It၊ exercise_1 |
| **Confusion Matrix** | TP, FP, FN, TN လေးကွက်ဖြင့် prediction အမှန်/အမှားကို ခွဲခြားပြသည့် ဇယား | exercise_3 |
| **Precision** | Positive ဟု ခန့်မှန်းခဲ့သမျှထဲမှ မှန်ကန်သည့် အချိုး — TP / (TP + FP) | exercise_3 |
| **Recall** | အမှန်တကယ် positive များထဲမှ ဖမ်းမိသည့် အချိုး — TP / (TP + FN) | exercise_3 |
| **Data Leakage** | Test data ၏ အချက်အလက် training အတွင်း ဝင်ရောက်သွားခြင်း — ရလဒ်ကို လိမ်လည်စေသည် | သတိထားရမည့်အချက်များ၊ exercise_2 |
| **Data Drift** | အချိန်ကြာလာသည်နှင့် incoming data ၏ distribution ပြောင်းလဲပြီး model ယိုယွင်းခြင်း | The ML Workflow၊ သတိထားရမည့်အချက်များ |
| **Baseline** | Model ကို နှိုင်းယှဉ်ရန် ရိုးရှင်းသော စံပြု ခန့်မှန်းနည်း (random guessing ကဲ့သို့) | Build It Step 3၊ exercise_1 |
