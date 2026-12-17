# Module 01 — Quiz

မေးခွန်း ၆ ခု။ ရွေးချယ်စရာ ၄ ခုစီ။ အဖြေမှန်နှင့် ရှင်းလင်းချက်ကို အောက်တွင် ဖော်ပြထားသည်။

**မေးခွန်း 1။** Label ပါသော email ထောင်ပေါင်းများစွာမှ spam ခွဲခြားရန် သင်ယူခြင်းသည် မည်သည့် learning paradigm နည်း။

- A. Unsupervised learning
- B. Supervised learning
- C. Reinforcement learning
- D. Self-supervised learning

**အဖြေ — B။** Input (email) နှင့် output (spam/not spam label) pair များ ရှိသဖြင့် supervised learning ဖြစ်သည်။

**မေးခွန်း 2။** Model တစ်ခု၏ training accuracy သည် 99% ဖြစ်ပြီး test accuracy သည် 60% ဖြစ်လျှင် အဖြစ်နိုင်ဆုံး ပြဿနာမှာ အဘယ်နည်း။

- A. Underfitting
- B. Data drift
- C. Overfitting
- D. Learning rate နည်းလွန်းခြင်း

**အဖြေ — C။** Training တွင် အလွန်ကောင်းပြီး data အသစ်တွင် ကျဆင်းခြင်းသည် overfitting ၏ ဂန္ထဝင် လက္ခဏာ ဖြစ်သည် — model သည် noise ကို မှတ်သားထားခြင်း ဖြစ်သည်။

**မေးခွန်း 3။** Confusion matrix တွင် TP = 40, FP = 10, FN = 20, TN = 130 ဖြစ်လျှင် precision သည် မည်မျှနည်း။

- A. 0.667
- B. 0.80
- C. 0.85
- D. 0.93

**အဖြေ — B။** Precision = TP / (TP + FP) = 40 / 50 = 0.80 ဖြစ်သည်။ 0.667 သည် recall (40/60)၊ 0.85 သည် accuracy (170/200) ဖြစ်သည်။

**မေးခွန်း 4။** Test set ကို အဘယ်ကြောင့် တစ်ကြိမ်တည်းသာ ကြည့်သင့်သနည်း။

- A. Test data သည် သေးငယ်သောကြောင့်
- B. Test performance အပေါ်မူတည်၍ model ချိန်ညှိလျှင် test set ပေါ်တွင် သွယ်ဝိုက် train လုပ်နေခြင်း ဖြစ်သောကြောင့်
- C. Test set တွင် label မပါသောကြောင့်
- D. Test set ကို validation အဖြစ် ပြောင်းသုံးရန် လိုသောကြောင့်

**အဖြေ — B။** Test ရလဒ်ကို ကြည့်ပြီး ပြန်ချိန်ညှိတိုင်း test set သည် tuning ၏ အစိတ်အပိုင်း ဖြစ်လာပြီး ဘက်လိုက်မှုကင်းသော estimate ပျက်စီးသည်။

**မေးခွန်း 5။** 1-nearest-neighbor classifier ၏ training accuracy သည် အဘယ်ကြောင့် အမြဲ 1.0 ဖြစ်သနည်း။

- A. Model သည် အလွန်ကောင်းသောကြောင့်
- B. Training point တစ်ခု၏ အနီးဆုံး neighbor သည် ၎င်းကိုယ်တိုင် (distance 0) ဖြစ်သောကြောင့်
- C. 1-NN တွင် regularization ပါသောကြောင့်
- D. Training data တွင် noise မရှိသောကြောင့်

**အဖြေ — B။** Training point ကိုယ်တိုင် predict လုပ်လျှင် distance 0 ရှိသော ၎င်းကိုယ်တိုင်က အနီးဆုံး ဖြစ်သဖြင့် label အမြဲမှန်သည်။ ဤဂဏန်းသည် generalization ၏ သက်သေ မဟုတ်ပါ။

**မေးခွန်း 6။** အောက်ပါအခြေအနေများထဲမှ Machine Learning မသုံးသင့်ဆုံးမှာ အဘယ်နည်း။

- A. Spam email ခွဲခြားခြင်း
- B. အိမ်ဈေးနှုန်း ခန့်မှန်းခြင်း
- C. အခွန်ပမာဏ တွက်ချက်ခြင်း
- D. Customer အုပ်စုခွဲခြင်း

**အဖြေ — C။** အခွန်တွက်ချက်ခြင်းသည် rule များ ရိုးရှင်းပြီး တိကျစွာ သတ်မှတ်နိုင်သော deterministic ပြဿနာ ဖြစ်သည်။ ML သည် အကျိုးမရှိဘဲ ရှုပ်ထွေးမှုနှင့် မှားယွင်းနိုင်ခြေသာ ထပ်တိုးစေသည်။
