# Module 12 — Quiz

**မေးခွန်း 1။** Fraud transaction 1% သာ ရှိသော data တွင် transaction အားလုံးကို "ပုံမှန်" ဟု ခန့်မှန်းသော model ၏ accuracy နှင့် recall မှာ အဘယ်နည်း။
- A. Accuracy = 0.99, recall = 0.99
- B. Accuracy = 0.99, recall = 0.00
- C. Accuracy = 0.01, recall = 0.99
- D. Accuracy = 0.50, recall = 0.50

**အဖြေ — B။** Data ၏ 99% သည် ပုံမှန် ဖြစ်သဖြင့် အားလုံးကို ပုံမှန်ဟု ခန့်မှန်းလျှင် accuracy 0.99 ရသည်။ သို့သော် fraud (positive) တစ်ခုမျှ မမိသဖြင့် recall = TP/(TP+FN) = 0 ဖြစ်သည်။ ဤအခြေအနေတွင် accuracy သည် လှည့်စားသော metric ဖြစ်သည်။

**မေးခွန်း 2။** TP=4, FP=1, FN=2, TN=3 ဖြစ်သော model ၏ F1 score မှာ အဘယ်နည်း။
- A. 0.7000
- B. 0.7273
- C. 0.8000
- D. 0.6667

**အဖြေ — B။** Precision = 4/5 = 0.8၊ recall = 4/6 ≈ 0.6667။ F1 = 2·0.8·(2/3)/(0.8+2/3) = 8/11 ≈ 0.7273။ Lab exercise 1 တွင် ဤတန်ဖိုးကို assert ဖြင့် တကယ်စစ်ထားသည်။

**မေးခွန်း 3။** AUC-ROC = 0.5 ဖြစ်သော model ၏ အဓိပ္ပာယ်မှာ အဘယ်နည်း။
- A. Model သည် sample အားလုံးကို မှန်ကန်စွာ ခန့်မှန်းသည်။
- B. Model သည် positive နှင့် negative ကို ခွဲခြားနိုင်စွမ်း မရှိဘဲ random guessing နှင့် တူညီသည်။
- C. Model သည် prediction အားလုံး ပြောင်းပြန် ဖြစ်နေသည်။
- D. Model ၏ threshold မှားယွင်းနေသည်။

**အဖြေ — B။** AUC သည် positive တစ်ခုနှင့် negative တစ်ခု random ရွေးလျှင် positive ကို score ပိုပေးနိုင်မည့် probability ဖြစ်သည်။ 0.5 ဆိုသည်မှာ ခေါင်းပန်းလှန်ခြင်းနှင့် တူညီသော ranking ဖြစ်သည်။ Prediction အားလုံး ပြောင်းပြန်ဖြစ်လျှင် AUC = 0.0 ဖြစ်မည်။

**မေးခွန်း 4။** Positive 1% ရှိသော data တွင် ROC-AUC = 0.79 ရသော်လည်း PR-AUC = 0.05 သာ ရသည်။ အဘယ်ကြောင့် ဤသို့ ကွာခြားသနည်း။
- A. PR-AUC တွက်ချက်မှုတွင် bug ရှိနေသည်။
- B. FPR ၏ denominator တွင် negative အများအပြား ပါဝင်သဖြင့် false positive များစွာသည် FPR ကို အနည်းငယ်သာ တိုးစေပြီး ROC က optimistic ဖြစ်နေသည်။
- C. ROC-AUC သည် threshold ပေါ် မူတည်သောကြောင့် ဖြစ်သည်။
- D. PR-AUC သည် balanced data အတွက်သာ မှန်ကန်သောကြောင့် ဖြစ်သည်။

**အဖြေ — B။** Negative ၉၉၀ ရှိသောအခါ false positive ရာချီ ထပ်တိုးသော်လည်း FPR သည် အနည်းငယ်သာ တက်သည်။ PR curve သည် positive ခန့်မှန်းချက်များ၏ precision ကို တိုက်ရိုက်ကြည့်သဖြင့် အားနည်းချက်ကို ဖော်ထုတ်သည်။ Lab exercise 4 ၏ တကယ် run ရလဒ် (ROC 0.7922, PR 0.0465) က ဤအချက်ကို သက်သေပြသည်။

**မေးခွန်း 5။** Learning curve တွင် training score နှင့် validation score နှစ်ခုလုံး နိမ့်သော တန်ဖိုးတစ်ခု၌ စုဆုံနေသည်။ အကောင်းဆုံး ကုစားနည်းမှာ အဘယ်နည်း။
- A. Training data ထပ်ထည့်သည်။
- B. Regularization တိုးသည်။
- C. Model ကို ပို complex လုပ်သည် (feature ထည့်၊ capacity တိုး)။
- D. Test set ကို ပိုကြီးအောင် ချဲ့သည်။

**အဖြေ — C။** Curve နှစ်ခုလုံး နိမ့်သောနေရာ၌ စုဆုံခြင်းသည် high bias (underfitting) ဖြစ်သည် — model သည် pattern ကို သင်ယူနိုင်စွမ်း မရှိသေး။ Data ထပ်ထည့်ခြင်းက မကူညီ။ Model capacity တိုးခြင်း သို့မဟုတ် feature ပိုထည့်ခြင်းက ကုစားနည်း ဖြစ်သည်။ Gap ကြီးသော high variance တွင်သာ data ထပ်ထည့်ခြင်းက ကူညီသည်။

**မေးခွန်း 6။** Data အားလုံးပေါ်တွင် standard scaler ကို fit လုပ်ပြီးမှ train/test split လုပ်ခြင်းသည် အဘယ်ကြောင့် မှားယွင်းသနည်း။
- A. Scaler သည် train set ပေါ်တွင်သာ fit လုပ်နိုင်သောကြောင့် ဖြစ်သည်။
- B. Test set ၏ mean/variance အချက်အလက်သည် training process ထဲသို့ စိမ့်ဝင်သွားပြီး data leakage ဖြစ်စေသောကြောင့် ဖြစ်သည်။
- C. Split ပြီးမှ scaling လုပ်လျှင် ရလဒ် တူညီသောကြောင့် ဖြစ်သည်။
- D. Scaler သည် classification တွင်သာ အလုပ်လုပ်သောကြောင့် ဖြစ်သည်။

**အဖြေ — B။** Scaler ၏ mean နှင့် variance တွက်ချက်မှုတွင် test sample များ ပါဝင်သွားလျှင် test set ၏ အချက်အလက်သည် preprocessing မှတဆင့် model ထဲသို့ ရောက်သွားသည်။ ဤသည်မှာ data leakage ဖြစ်ပြီး test score ကို optimistic ဖြစ်စေသည်။ Split first, then preprocess — scaler ကို train set ပေါ်တွင်သာ fit လုပ်ရမည်။