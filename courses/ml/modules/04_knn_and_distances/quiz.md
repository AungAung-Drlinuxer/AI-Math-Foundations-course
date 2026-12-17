# Module 04 — Quiz

ရွေးချယ်ဖြေ မေးခွန်း ၆ ခု။ အဖြေမှန် တစ်ခုစီသာ ရှိသည်။

**မေးခွန်း 1။** KNN ကို lazy learner ဟု ခေါ်ရခြင်း၏ အကြောင်းရင်းမှန်သည် အဘယ်နည်း။

- A. ၎င်းသည် အခြား algorithm များထက် ပိုနှေးသောကြောင့် ဖြစ်သည်။
- B. Training အချိန်တွင် data သိမ်းရုံသာ ပြုလုပ်ပြီး တွက်ချက်မှုအားလုံးကို prediction အချိန်မှ လုပ်ဆောင်သောကြောင့် ဖြစ်သည်။
- C. ၎င်းသည် parameter အနည်းငယ်သာ သင်ယူသောကြောင့် ဖြစ်သည်။
- D. ၎င်းသည် gradient descent ကို နှေးကွေးစွာ အသုံးပြုသောကြောင့် ဖြစ်သည်။

**အဖြေ — B။** KNN တွင် training phase ဟူ၍ မရှိပေ — data သိမ်းဆည်းခြင်းသာ ဖြစ်သည်။ Distance တွက်ခြင်း၊ sort လုပ်ခြင်း၊ vote ရေတွက်ခြင်း အားလုံးသည် query ရောက်လာမှ ဖြစ်ပေါ်သည်။ KNN တွင် gradient descent လုံးဝ မပါပေ။

**မေးခွန်း 2။** Point (3, 4) မှ origin (0, 0) သို့ Euclidean distance နှင့် Manhattan distance တို့သည် မည်မျှစီနည်း။

- A. Euclidean = 7, Manhattan = 5
- B. Euclidean = 5, Manhattan = 5
- C. Euclidean = 5, Manhattan = 7
- D. Euclidean = √7, Manhattan = 12

**အဖြေ — C။** Euclidean သည် `√(3²+4²) = √25 = 5` ဖြစ်ပြီး Manhattan သည် `|3|+|4| = 7` ဖြစ်သည်။ Lab exercise_1 က ဤတန်ဖိုးများကို assert ဖြင့် စစ်ဆေးထားသည်။ Manhattan သည် အမြဲတမ်း Euclidean ထက် မငယ်ပေ။

**မေးခွန်း 3။** K = 1 ဖြင့် KNN classifier ၏ training accuracy သည် အဘယ်ကြောင့် အမြဲတမ်း 1.0 ဖြစ်သနည်း။

- A. K=1 သည် အကောင်းဆုံး hyperparameter ဖြစ်သောကြောင့် ဖြစ်သည်။
- B. Training point တစ်ခုချင်း၏ အနီးဆုံး neighbor သည် distance 0 ရှိသော မိမိကိုယ်တိုင် ဖြစ်သဖြင့် မိမိ label ကိုသာ ပြန်ခန့်မှန်းသောကြောင့် ဖြစ်သည်။
- C. K=1 တွင် noise အားလုံး ပျောက်သွားသောကြောင့် ဖြစ်သည်။
- D. Majority vote သည် K=1 တွင် အမြဲမှန်ကန်သောကြောင့် ဖြစ်သည်။

**အဖြေ — B။** Query သည် training point ကိုယ်တိုင်ဖြစ်လျှင် မိမိကိုယ်တိုင်က distance 0 ဖြင့် အနီးဆုံး ဖြစ်နေသဖြင့် မိမိ label ကို ပြန်ရသည်။ ဤသည်မှာ memorization ဖြစ်ပြီး generalization မဟုတ်ပေ — noisy test data တွင် accuracy ကျဆင်းနိုင်သည်။

**မေးခွန်း 4။** Text embedding များ၏ similarity ရှာဖွေမှုတွင် cosine distance ကို L2 ထက် ပိုသုံးရခြင်း၏ အဓိက အကြောင်းရင်းသည် အဘယ်နည်း။

- A. Cosine တွက်ရန် ပိုမြန်သောကြောင့် ဖြစ်သည်။
- B. L2 သည် negative တန်ဖိုး ထုတ်နိုင်သောကြောင့် ဖြစ်သည်။
- C. Embedding ၏ magnitude သည် အဓိပ္ပာယ်မဲ့ noise ဖြစ်တတ်ပြီး direction က semantic အဓိပ္ပာယ်ကို သယ်ဆောင်သဖြင့် ထောင့်ကိုသာ တိုင်းတာသော cosine က ပိုသင့်တော်သောကြောင့် ဖြစ်သည်။
- D. Cosine သည် dimension မြင့်ခြင်း၏ ပြဿနာကို လုံးဝ ဖယ်ရှားပေးသောကြောင့် ဖြစ်သည်။

**အဖြေ — C။** Cosine distance သည် vector ၏ အရွယ်အစားကို လျစ်လျူရှုပြီး ဦးတည်ချက်တူညီမှုကိုသာ တိုင်းတာသည်။ Parallel vector `(1,2)` နှင့် `(2,4)` ၏ cosine distance သည် 0 ဖြစ်သည်ကို lab တွင် စစ်ဆေးထားသည်။ Cosine သည် curse of dimensionality ကို လုံးဝ မဖယ်ရှားနိုင်ပေ။

**မေးခွန်း 5။** Dimension d တိုးလာလျှင် random uniform point များ၏ max distance / min distance ratio သည် မည်သို့ ပြောင်းလဲသနည်း။

- A. အဆမတန် ကြီးထွားလာသည်။
- B. 1 သို့ ချဉ်းကပ်လာသဖြင့် "အနီးဆုံး" ဟူသော အယူအဆ အဓိပ္ပာယ် ပျောက်ဆုံးလာသည်။
- C. သုညသို့ ချဉ်းကပ်လာသည်။
- D. Dimension နှင့် လုံးဝ မသက်ဆိုင်ပေ။

**အဖြေ — B။** Curse of dimensionality ၏ ပထမပြဿနာ ဖြစ်သည် — d=100 တွင် ratio ~1.01၊ d=1000 တွင် ~1.001 ခန့်သာ ဖြစ်လာသည်။ အကွာအဝေးအားလုံး တူညီလုဖြစ်လာလျှင် nearest neighbor ရွေးချယ်မှုသည် အဓိပ္ပာယ် မရှိတော့ပေ။

**မေးခွန်း 6။** Income (range 20–82) နှင့် score (range 0.05–0.95) ပါသော data တွင် feature scaling မလုပ်ဘဲ KNN သုံးလျှင် မည်သို့ ဖြစ်နိုင်သနည်း။

- A. Score feature က အကွာအဝေးကို လွှမ်းမိုးသွားမည်။
- B. Feature နှစ်ခုလုံး တူညီစွာ ပါဝင်ဖြည့်ဆည်းပေးမည်။
- C. Income feature ကြီးမားသော scale ကြောင့် အကွာအဝေးကို လွှမ်းမိုးပြီး score ၏ အဓိပ္ပာယ်ရှိသော ကွာခြားမှု ပျောက်ကွယ်ကာ prediction မှားယွင်းနိုင်သည်။
- D. KNN သည် scaling ရှိ/မရှိ ရလဒ် အမြဲတူညီသည်။

**အဖြေ — C။** Lab exercise_4 တွင် query `(79, 0.92)` သည် score အရ class 1 ဖြစ်သင့်သော်လည်း unscaled KNN က income နီးသော class 0 point များကို ရွေးပြီး prediction 0 ဟု မှားခဲ့သည်။ Standardization ပြီးနောက် neighbor စာရင်းပြောင်းကာ မှန်ကန်သော class 1 ကို ရရှိခဲ့သည်။