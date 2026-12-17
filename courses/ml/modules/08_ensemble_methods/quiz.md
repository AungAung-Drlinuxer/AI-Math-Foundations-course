# Module 08 — Quiz

မေးခွန်း ၆ ခု။ ရွေးချယ်စရာ ၄ ခုစီ။ အဖြေမှန်နှင့် ရှင်းလင်းချက်ကို အောက်တွင် ဖော်ပြထားသည်။

**မေးခွန်း 1။** Bagging သည် မည်သည့် error component ကို အဓိက လျော့ချသနည်း။

- A. Bias
- B. Variance
- C. Bayes error
- D. Label noise

**အဖြေ — B။** Bootstrap sample များပေါ်တွင် သင်ထားသော model များ၏ noise သည် တစ်ခုနှင့်တစ်ဦး မတူပါ။ Average လုပ်လိုက်သောအခါ noise ချေဖျက်ခံရပြီး variance ကျဆင်းသည်။ Bias ကို သိသိသာသာ မပြောင်းလဲစေပါ။

**မေးခွန်း 2။** အရွယ်အစား n ရှိသော bootstrap sample တစ်ခုတွင် unique အမှတ် မည်မျှခန့် ပါဝင်သနည်း။

- A. 36.8%
- B. 50.0%
- C. 63.2%
- D. 100%

**အဖြေ — C။** အမှတ်တစ်ခု မပါဝင်နိုင်ခြေသည် `(1 − 1/n)^n → 1/e ≈ 0.368` ဖြစ်သဖြင့် ပါဝင်နိုင်ခြေ 0.632 ဖြစ်သည်။ မပါဝင်သော 36.8% ကို out-of-bag sample ဟု ခေါ်သည်။

**မေးခွန်း 3။** AdaBoost တွင် weighted error `err_t = 0.2` ဖြစ်သော model ၏ alpha တန်ဖိုး ခန့်မှန်းခြေ မည်မျှနည်း။

- A. 0.20
- B. 0.69
- C. 1.39
- D. 2.77

**အဖြေ — B။** `alpha = 0.5·ln((1 − 0.2)/0.2) = 0.5·ln(4) ≈ 0.5 × 1.386 = 0.693` ဖြစ်သည်။ Error နည်းလေ alpha ကြီးလေ ဖြစ်ပြီး vote တွင် ပိုအလေးသာသည်။

**မေးခွန်း 4။** Squared loss အတွက် gradient boosting ၏ pseudo-residual သည် အဘယ်နည်း။

- A. `sign(y_i − F(x_i))`
- B. `y_i − F_{t−1}(x_i)`
- C. `y_i · F_{t−1}(x_i)`
- D. `exp(−y_i F(x_i))`

**အဖြေ — B။** Squared loss `L = (y − F)²` ၏ negative gradient သည် `y − F` ဖြစ်သည်။ ထို့ကြောင့် tree အသစ်တိုင်းသည် ယခင် ensemble ၏ ရိုးရိုး residual ကို fit လုပ်ခြင်း ဖြစ်သည်။

**မေးခွန်း 5။** Stacking တွင် meta-learner ၏ training feature များကို မည်သို့ ထုတ်ရမည်နည်း။

- A. Base model ကို training set တစ်ခုလုံးပေါ်တွင် သင်ပြီး ထို training set ပေါ်တွင်ပင် prediction ထုတ်ခြင်း
- B. Cross-validation ဖြင့် out-of-fold prediction ထုတ်ခြင်း
- C. Test set ပေါ်တွင် prediction ထုတ်ခြင်း
- D. Random label များဖြင့် prediction ထုတ်ခြင်း

**အဖြေ — B။** Base model သင်ထားသော data ပေါ်တွင် meta-feature ထုတ်လျှင် prediction များသည် အလွန်အမင်း optimistic ဖြစ်ပြီး leakage ဖြစ်ပေါ်သည်။ Out-of-fold prediction က base model မမြင်ဖူးသော data ပေါ်မှ ထုတ်ထားသဖြင့် meta-learner သည် အမှန်တကယ် generalization ကို သင်ယူနိုင်သည်။

**မေးခွန်း 6။** Model သုံးခု၏ P(class +1) probability များသည် 0.51၊ 0.51၊ 0.40 ဖြစ်သည်။ Hard voting နှင့် soft voting ရလဒ် မည်သို့နည်း။

- A. နှစ်ခုလုံး +1
- B. နှစ်ခုလုံး −1
- C. Hard +1၊ soft −1
- D. Hard −1၊ soft +1

**အဖြေ — C။** Hard voting တွင် +1 vote နှစ်ခုရသဖြင့် +1 ဖြစ်သည်။ Soft voting တွင် average probability သည် `(0.51 + 0.51 + 0.40)/3 = 0.4733 < 0.5` ဖြစ်သဖြင့် −1 ဖြစ်သည်။ Confidence အနိမ့် vote နှစ်ခုသည် confidence အမြင့် vote တစ်ခုကို အလေးမသာကြောင်း ပြသသည်။
