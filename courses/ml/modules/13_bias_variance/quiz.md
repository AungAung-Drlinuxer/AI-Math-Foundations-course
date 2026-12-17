# Quiz — Module 13: Bias-Variance Tradeoff

**မေးခွန်း 1။** Training error နိမ့်ပြီး test error မြင့်ကာ ၎င်းတို့ကြား gap ကြီးနေလျှင် model ၏ ပြဿနာမှာ အဘယ်နည်း။
- A. High bias — underfitting
- B. High variance — overfitting
- C. Irreducible noise များလွန်းခြင်း
- D. Learning rate မြင့်လွန်းခြင်း

**အဖြေ — B။** Train နိမ့်ပြီး test မြင့်ခြင်းသည် model က training data ရှိ noise ကို အလွတ်ကျက်နေကြောင်း လက္ခဏာ ဖြစ်သည်။ ယင်းကို high variance (overfitting) ဟုခေါ်ပြီး data ပိုယူခြင်း၊ regularization တိုးခြင်း၊ model ရိုးရှင်းအောင် လုပ်ခြင်းဖြင့် ဖြေရှင်းရမည်။ High bias ဖြစ်လျှင် error နှစ်ခုလုံး မြင့်ပြီး gap သေးငယ်မည်။

**မေးခွန်း 2။** Squared loss အောက်ရှိ expected prediction error ၏ decomposition တွင် မည်သည့်အစိတ်အပိုင်းကို မည်သည့် model မျှ လျှော့ချ၍ မရနိုင်သနည်း။
- A. Bias²
- B. Variance
- C. Irreducible Noise ($\sigma^2$)
- D. Bias² နှင့် Variance နှစ်ခုလုံး

**အဖြေ — C။** Noise သည် data-generating process ကိုယ်တိုင်၏ ကျပန်းမှု ဖြစ်သဖြင့် မည်သည့် model မျှ $\sigma^2$ ထက် ပိုကောင်းအောင် မလုပ်နိုင်ပါ။ Bias နှင့် variance ကိုသာ model ရွေးချယ်မှု၊ regularization နှင့် data ပမာဏဖြင့် ထိန်းချုပ်နိုင်သည်။

**မေးခွန်း 3။** Ridge (L2) regularization ၏ lambda ကို တိုးလိုက်လျှင် မည်သို့ ဖြစ်သနည်း။
- A. Bias လျော့ပြီး variance တိုးသည်
- B. Bias တိုးပြီး variance လျော့သည်
- C. Bias နှင့် variance နှစ်ခုလုံး တိုးသည်
- D. Bias နှင့် variance နှစ်ခုလုံး မပြောင်းလဲပါ

**အဖြေ — B။** Regularization သည် variance လျှော့ရန် bias ကို တမင် တိုးပေးခြင်း ဖြစ်သည်။ Lambda တိုးလျှင် weight များ ကျုံ့သွားပြီး model က noise ကို မလိုက်မီနိုင်တော့သဖြင့် variance လျော့သည်။ သို့သော် ကန့်သတ်မှု ပြင်းလာသဖြင့် အမှန်တကယ် pattern ကိုပါ လက်လွတ်ဆုံးရှုံးနိုင်ပြီး bias တိုးလာသည်။ Lab exercise_3 တွင် norm ကျုံ့ပုံကို တကယ် တွက်ပြထားသည်။

**မေးခွန်း 4။** Learning curve နှစ်ခုလုံး (train နှင့် validation) သည် မြင့်သော error တန်ဖိုးတစ်ခုတွင် plateau ဖြစ်နေပြီး gap သေးငယ်နေလျှင် အကောင်းဆုံး နောက်တစ်ဆင့်မှာ အဘယ်နည်း။
- A. Training data ပိုစုခြင်း
- B. Epoch အရေအတွက် တိုးခြင်း
- C. Feature ပိုထည့်ခြင်း သို့မဟုတ် complexity ပိုမြင့်သော model သုံးခြင်း
- D. Regularization ပိုတိုးခြင်း

**အဖြေ — C။** ယင်းသည် high bias ၏ လက္ခဏာ ဖြစ်သည်။ Model ၏ capacity ကိုယ်တိုင်က pattern ကို မမိနိုင်ခြင်း ဖြစ်သဖြင့် data ပိုယူခြင်းသည် error မလျှော့နိုင်ပါ။ Feature ပိုထည့်ခြင်း၊ model complexity တိုးခြင်း သို့မဟုတ် regularization လျှော့ခြင်းသာ ဖြေရှင်းနိုင်သည်။ Regularization ပိုတိုးလျှင် bias ပိုဆိုးလာမည်။

**မေးခွန်း 5။** Variance $\sigma^2$ ရှိသော independent prediction $N$ ခုကို ပျမ်းမျှယူလျှင် ပျမ်းမျှ၏ variance သည် မည်မျှ ဖြစ်သနည်း။
- A. $\sigma^2 \cdot N$
- B. $\sigma^2 / N$
- C. $\sigma^2$ (မပြောင်းလဲပါ)
- D. $\sigma / N$

**အဖြေ — B။** Independent ဖြစ်လျှင် ပျမ်းမျှ၏ variance သည် $\sigma^2 / N$ ဖြစ်သည်။ ဤသည် bagging (bootstrap aggregating) ၏ သင်္ချာအခြေခံ ဖြစ်သည်။ လက်တွေ့တွင် model များသည် data ဆင်တူများကို မြင်ရသဖြင့် အပြည့်အဝ independent မဟုတ်ပါ။ ထို့ကြောင့် လျှော့ချမှုသည် $1/N$ ထက် နည်းသော်လည်း သိသာထင်ရှားဆဲ ဖြစ်သည်။

**မေးခွန်း 6။** Double descent ဖြစ်စဉ်အရ interpolation threshold ($p \sim n$) ကျော်လွန်ပြီး parameter အရေအတွက် အလွန်များလာလျှင် test error သည် အဘယ်ကြောင့် ထပ်မံ ကျဆင်းလာနိုင်သနည်း။
- A. Noise term ပျောက်သွားသောကြောင့်
- B. Training error သုည ဖြစ်သွားသောကြောင့်
- C. Perfect fit ဖြစ်နိုင်သော ဖြေရှင်းချက် များစွာထဲမှ learning algorithm က အရိုးရှင်းဆုံးကို ရွေးတတ်သော implicit regularization ကြောင့်
- D. Bias သုည ဖြစ်သွားသောကြောင့်

**အဖြေ — C။** Threshold ကျော်လွန်လျှင် data ကို perfect fit လုပ်နိုင်သော ဖြေရှင်းချက် များစွာ ရှိလာသည်။ Gradient descent ကဲ့သို့ algorithm များသည် ၎င်းတို့ထဲမှ အရိုးရှင်းဆုံးကို ရွေးတတ်သော implicit bias ရှိသဖြင့် overparameterized model များ generalize ကောင်းလာခြင်း ဖြစ်သည်။ Threshold အနီးတွင်မူ ဖြေရှင်းချက် တစ်ခုတည်းသာ ရှိသဖြင့် variance ထိပ်ဆုံး ရောက်ပြီး error spike ဖြစ်သည်။
