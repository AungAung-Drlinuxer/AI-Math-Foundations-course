# Module 10 — Quiz

**မေးခွန်း 1။** Standardization (z-score) ပြီးနောက် feature ၏ mean နှင့် standard deviation သည် အသီးသီး မည်သို့ ဖြစ်သနည်း။
- A. mean = 0, std = 1
- B. mean = 1, std = 0
- C. min = 0, max = 1
- D. mean နှင့် std မပြောင်းလဲပါ

**အဖြေ — A။** z = (x − μ)/σ ဖြစ်သဖြင့် mean နုတ်ထား၍ mean = 0၊ std ဖြင့် စားထား၍ std = 1 ဖြစ်သည်။ Min 0/max 1 ဆိုသည်မှာ min-max scaling ၏ ဂုဏ်သတ္တိ ဖြစ်သည်။

**မေးခွန်း 2။** Label encoding ကို linear regression တွင် သုံးလျှင် အဓိကပြဿနာ မည်သည့်အရာ ဖြစ်သနည်း။
- A. Column အရေအတွက် ပေါက်ကွဲခြင်း
- B. Category များကြား false ordering ပေါ်ပြီး model က အစဉ်ရှိသည်ဟု မှားယူခြင်း
- C. Missing value များ ပိုများလာခြင်း
- D. Target ၏ mean ပြောင်းလဲခြင်း

**အဖြေ — B။** red=0, blue=1, green=2 ဟု map လုပ်လျှင် linear model က green သည် red ထက် သုံးဆဟု အဓိပ္ပာယ်ကောက်နိုင်သည်။ Column ပေါက်ကွဲခြင်းမှာ one-hot ၏ ပြဿနာ ဖြစ်သည်။ Tree model သည် value တစ်ခုချင်း split လုပ်သဖြင့် ordering ပြဿနာ မရှိပါ။

**မေးခွန်း 3။** Naive target encoding တွင် row တစ်ခုတည်းသာ ရှိသော category ၏ encoding တန်ဖိုးသည် မည်သည့်အရာနှင့် တူနေသနည်း။
- A. Global mean
- B. Zero
- C. ထို row ၏ target တန်ဖိုး အတိအကျ
- D. Category အရေအတွက်

**အဖြေ — C။** Category mean သည် row တစ်ခုတည်း၏ target ဖြစ်သဖြင့် feature ထဲတွင် အဖြေကိုယ်တိုင် ပါဝင်နေသည် — data leakage ဖြစ်သည်။ Lab ၏ exercise_2 တွင် rare row သည် 100.0 ရပြီး leave-fold က 11.1111 ရသည်။

**မေးခွန်း 4။** TF-IDF တွင် document အားလုံး၌ ပါဝင်သော စကားလုံး၏ IDF တန်ဖိုးသည် မည်မျှ ဖြစ်သနည်း။
- A. 1
- B. log(total docs)
- C. 0 — အဘယ်ကြောင့်ဆိုသော် log(total docs / total docs) = log 1 = 0 ဖြစ်သောကြောင့်
- D. Total docs

**အဖြေ — C။** IDF = log(total docs / docs containing word) ဖြစ်သည်။ စကားလုံးသည် doc အားလုံးတွင် ပါလျှင် အချိုး 1 ဖြစ်ပြီး log 1 = 0 ဖြစ်သည်။ ခွဲခြားနိုင်စွမ်း မရှိသော စကားလုံးကို weight zero ပေးခြင်း ဖြစ်သည်။

**မေးခွန်း 5။** Lab ၏ exercise_4 တွင် observed mean 30.4 ရှိသော data ကို median 14.0 ဖြင့် missing ၃ ခု ဖြည့်ပြီးနောက် downstream mean သည် မည်မျှ ဖြစ်သနည်း။
- A. 30.4 — imputation က mean ကို အမြဲထိန်းသိမ်းသည်
- B. 24.25
- C. 19.0
- D. 14.0

**အဖြေ — B။** (152 + 3×14)/8 = 194/8 = 24.25 ဖြစ်သည်။ Mean ဖြင့် ဖြည့်မှသာ mean မပြောင်းဘဲ 30.4 ကျန်သည်။ 19.0 သည် constant 0 ဖြည့်ခြင်း၏ ရလဒ် ဖြစ်သည်။ Skewed data တွင် median fill သည် mean ကို ရွှေ့စေကြောင်း သက်သေ ဖြစ်သည်။

**မေးခွန်း 6။** Quantile binning သည် equal-width binning ထက်သာလွန်သည့် အခြေအနေ မှန်ကန်သည်မှာ အဘယ်နည်း။
- A. Data သည် perfectly uniform ဖြစ်သောအခါ
- B. Skewed data တွင် bin တိုင်း၌ point အရေအတွက် ညီမျှစေလိုသောအခါ
- C. Category အရေအတွက် အလွန်များသောအခါ
- D. Missing value မရှိသောအခါ

**အဖြေ — B။** Equal-width bin သည် skewed data တွင် bin အများစု ဗလာဖြစ်ပြီး bin တစ်ခုတည်း၌ point အားလုံး စုနိုင်သည်။ Quantile bin သည် rank အလိုက် ခွဲသဖြင့် bin တိုင်းတွင် point ညီမျှ ရသည် — lab တွင် bin ၄ ခု၌ 10 စီ ရကြောင်း စစ်ထားသည်။
