# Module 18 — Quiz

ရွေးချယ်ဖြေ မေးခွန်း ၆ ခု။ အဖြေမှန် တစ်ခုသာ ရှိသည်။

**မေးခွန်း 1။** Pipeline တစ်ခု၏ အဓိက အာမခံချက်မှာ အဘယ်နည်း။

- A. Model ၏ accuracy ကို အမြဲ တိုးမြှင့်ပေးခြင်း
- B. Transformer များကို training data ပေါ်တွင်သာ fit လုပ်ပြီး inference တွင် တူညီသော transform ကို သုံးခြင်း
- C. Training အချိန်ကို အမြဲ တိုစေခြင်း
- D. Feature အရေအတွက်ကို အလိုအလျောက် လျှော့ချပေးခြင်း

**အဖြေ — B။** Pipeline သည် fit-on-train contract ကို အာမခံပြီး training/serving skew နှင့် leakage ကို တားဆီးသည်။ Accuracy တိုးမြှင့်ခြင်းသည် pipeline ၏ တိုက်ရိုက် တာဝန် မဟုတ်။

**မေးခွန်း 2။** `pipe.predict(X_test)` ခေါ်သောအခါ scaler အဆင့်သည် မည်သည့် method ကို ခေါ်သနည်း။

- A. fit_transform — test data ပေါ်တွင် ပြန်သင်ယူရန်
- B. fit — parameter အသစ် တွက်ရန်
- C. transform — training တွင် သင်ယူထားသော parameter ဖြင့်သာ ပြောင်းလဲရန်
- D. predict — scaler ကိုယ်တိုင် ခန့်မှန်းရန်

**အဖြေ — C။** Predict အချိန်တွင် refit လုပ်လျှင် test data ၏ statistics training ထဲ ရောက်သွားပြီး leakage ဖြစ်သည်။ ထို့ကြောင့် transform သာ ခေါ်ရမည်။ Lab exercise_1 တွင် predict ခေါ်ပြီးနောက် fitted mean မပြောင်းကြောင်း စစ်ဆေးထားသည်။

**မေးခွန်း 3။** `OneHotEncoder(handle_unknown="ignore")` သည် production တွင် ဘာကြောင့် အရေးကြီးသနည်း။

- A. Encoding ကို ပိုမြန်စေသောကြောင့်
- B. Training တွင် မမြင်ဖူးသော category အသစ် ပေါ်လာလျှင် crash မဖြစ်ဘဲ zero vector ထုတ်ပေးသောကြောင့်
- C. Category အားလုံးကို တစ်ခုတည်းအဖြစ် ပေါင်းပေးသောကြောင့်
- D. Missing value များကို အလိုအလျောက် ဖြည့်ပေးသောကြောင့်

**အဖြေ — B။** Production တွင် မြို့အသစ်၊ plan အသစ် ကဲ့သို့သော category များ ပေါ်လာတတ်သည်။ Ignore setting မရှိလျှင် encoder သည် error တင်ပြီး serving ပျက်စီးမည်။ Lab exercise_2 တွင် "taunggyi" အတွက် zero vector ရကြောင်း ပြထားသည်။

**မေးခွန်း 4။** Lab exercise_3 တွင် leaky CV RMSE = 2.584313 နှင့် clean CV RMSE = 3.302101 ရရှိသည်။ ဤကွာခြားချက်က ဘာကို ပြသနည်း။

- A. Clean pipeline သည် model ပိုညံ့အောင် လုပ်ကြောင်း
- B. Leaky preprocessing က test အချက်အလက်ကို feature ထဲ ထည့်မိသဖြင့် performance ကို လွန်ကဲစွာ ကောင်းဟန် ပြကြောင်း
- C. Random seed မှားယွင်းကြောင်း
- D. RMSE metric သည် ဤပြဿနာအတွက် မသင့်တော်ကြောင်း

**အဖြေ — B။** Target encoding ကို data အားလုံးပေါ် fit လုပ်လျှင် test row ၏ y ကိုယ်တိုင် feature value ထဲ ပါဝင်နေသည်။ ထို့ကြောင့် leaky score သည် ပိုကောင်းဟန် ထင်ရသော်လည်း production တွင် ထိုအားသာချက် မရှိ။ Clean score 3.302101 သာ အမှန်တကယ် မျှော်မှန်းရမည့် error ဖြစ်သည်။

**မေးခွန်း 5။** Reproducible experiment တစ်ခုအတွက် မဖြစ်မနေ လိုအပ်သော အချက် လေးချက်မှာ အဘယ်နည်း။

- A. GPU အမြန်ဆုံး၊ dataset အကြီးဆုံး၊ model အရှုပ်ဆုံး၊ epoch အများဆုံး
- B. Fixed random seeds, pinned dependencies, versioned data, config files
- C. Notebook, dashboard, alert, backup
- D. Train set, test set, validation set, holdout set

**အဖြေ — B။** Seed က randomness ကို ထိန်းချုပ်သည်။ Dependency pin က library behavior ကို တည်ငြိမ်စေသည်။ Data version က input ကို pin လုပ်သည်။ Config က hyperparameter များကို hardcode မဟုတ်ဘဲ မှတ်တမ်းတင်နိုင်စေသည်။ လေးချက်စလုံး ပြည့်မှသာ run တစ်ခုကို အတိအကျ ပြန်လည် reproduce လုပ်နိုင်သည်။

**မေးခွန်း 6။** DVC (Data Version Control) သည် git ၏ မည်သည့် ကန့်သတ်ချက်ကို ဖြေရှင်းသနည်း။

- A. Git သည် code ကို version မလုပ်နိုင်ခြင်း
- B. Git သည် file ကြီးများကို မကိုင်တွယ်နိုင်ခြင်း — DVC က data ကို remote storage တွင်ထားပြီး hash ကိုသာ git ထဲ မှတ်သည်
- C. Git သည် branch မခွဲနိုင်ခြင်း
- D. Git သည် commit message မရေးနိုင်ခြင်း

**အဖြေ — B။** DVC သည် data အစစ်ကို S3/GCS/Azure ကဲ့သို့သော remote storage တွင် သိမ်းပြီး `.dvc` file ငယ် (hash ပါ) ကို git ထဲ ထားသည်။ Git commit တိုင်းသည် code နှင့် data နှစ်ခုစလုံးကို pin လုပ်ထားသဖြင့် `dvc checkout` ဖြင့် ထို commit ၏ data အတိအကျကို ပြန်ယူနိုင်သည်။
