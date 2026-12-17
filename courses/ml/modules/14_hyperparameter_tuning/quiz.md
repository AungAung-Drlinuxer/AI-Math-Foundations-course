# Quiz — Module 14: Hyperparameter Tuning

**မေးခွန်း 1။** Hyperparameter တစ်ခုချင်းစီအတွက် value ၅ ခုစီ သတ်မှတ်ထားသော hyperparameter ၆ ခု၏ grid search တွင် combination အရေအတွက် မည်မျှ ရှိသနည်း။
- A. 30
- B. 125
- C. 15,625
- D. 7,776

**အဖြေ — C။** $5^6 = 15{,}625$ combination ဖြစ်သည်။ တစ်ခုလျှင် ၁၀ စက္ကန့် ကြာလျှင် ၄၃ နာရီခန့် ကုန်မည်။ ဤ exponential cost ကြောင့် hyperparameter များလာလျှင် grid search သည် မဖြစ်နိုင်တော့ဘဲ random သို့မဟုတ် Bayesian search သို့ ပြောင်းရမည်။

**မေးခွန်း 2။** Budget တူညီလျှင် random search သည် grid search ထက် အဘယ်ကြောင့် ပိုကောင်းတတ်သနည်း။
- A. Random search သည် combination အားလုံးကို exhaustive စမ်းသောကြောင့်
- B. Hyperparameter အများစုသည် low effective dimensionality ရှိပြီး random search က အရေးကြီး dimension ကို ပိုသိပ်သည်းစွာ ဖုံးအုပ်သောကြောင့်
- C. Random search သည် surrogate model သုံးသောကြောင့်
- D. Grid search သည် reproducible မဖြစ်သောကြောင့်

**အဖြေ — B။** Bergstra & Bengio (2012) အရ hyperparameter ၆ ခုထဲမှ ၁–၂ ခုသာ အမှန်တကယ် အရေးပါသည်။ Grid သည် မအရေးကြီးသော dimension တွင် evaluation ဖြုန်းပြီး အရေးကြီး dimension ၏ unique value နည်းနည်းသာ ရသည်။ Random search သည် budget တူလျှင် အရေးကြီး dimension ကို ပိုသိပ်သည်းစွာ စမ်းသပ်နိုင်သည်။ Lab exercise_2 တွင် grid ၏ k value ၄ ခုအစား random search က ၆ မျိုး တွေ့ထိသည်။

**မေးခွန်း 3။** Bayesian optimization တွင် acquisition function ၏ တာဝန်မှာ အဘယ်နည်း။
- A. ဈေးကြီးသော objective function ကို ခန့်မှန်းပေးခြင်း
- B. Exploitation နှင့် exploration ချိန်ခွင်လျှာညှိပြီး နောက် evaluate လုပ်ရမည့် point ရွေးချယ်ပေးခြင်း
- C. Validation loss တိုးတက်မှု မရှိလျှင် training ရပ်ပေးခြင်း
- D. Data ကို fold များ ခွဲပေးခြင်း

**အဖြေ — B။** Objective ကို ခန့်မှန်းပေးသည်မှာ surrogate model (များသောအားဖြင့် Gaussian process) ဖြစ်သည်။ Acquisition function (EI, UCB, PI) သည် surrogate ၏ prediction နှင့် uncertainty ကို သုံးပြီး ကောင်းကြောင်း သိထားသောနေရာ အနီး ရှာခြင်း (exploitation) နှင့် မစူးစမ်းရသေးသောနေရာ ရှာခြင်း (exploration) ကို ချိန်ညှိကာ နောက် point ဆုံးဖြတ်ပေးသည်။

**မေးခွန်း 4။** Patience = 3 ရှိသော early stopping တွင် validation loss သည် epoch 3 တွင် နောက်ဆုံး တိုးတက်ပြီး epoch 4, 5, 6 တွင် တိုးတက်မှု မရှိလျှင် မည်သည့် epoch တွင် ရပ်သနည်း။
- A. Epoch 3
- B. Epoch 4
- C. Epoch 6
- D. Epoch 10

**အဖြေ — C။** Best epoch (3) နောက်ပိုင်း တိုးတက်မှု မရှိသော epoch ၃ ခု (4, 5, 6) စောင့်ပြီး patience ပြည့်သည့် epoch 6 တွင် ရပ်သည်။ Best checkpoint မှာ epoch 3 ဖြစ်သည်။ ဤသည် lab exercise_3 ၏ hand trace အတိုင်း ဖြစ်ပြီး ကျန် epoch ၄ ခု၏ compute ကို သက်သာစေသည်။

**မေးခွန်း 5။** Nested cross-validation တွင် outer loop ၏ တာဝန်မှာ အဘယ်နည်း။
- A. Hyperparameter အကောင်းဆုံးကို ရွေးချယ်ခြင်း
- B. Inner loop မမြင်ဖူးသော test fold ပေါ်တွင် evaluate လုပ်ပြီး unbiased performance estimate ထုတ်ခြင်း
- C. Learning rate ကို ညှိပေးခြင်း
- D. Preprocessing pipeline fit လုပ်ခြင်း

**အဖြေ — B။** Inner loop သည် train+val data အတွင်း hyperparameter ရွေးချယ်ရေး တာဝန်ယူသည်။ Outer loop ၏ test fold သည် selection ထဲ ဘယ်တော့မှ မပါဝင်သဖြင့် optimistic bias ကင်းသော estimate ရသည်။ Lab exercise_4 တွင် test ပေါ်တွင် tune လုပ်သော မှားယွင်း protocol က 0.8167 ဟု report လုပ်သော်လည်း nested CV ၏ ရိုးသားသော estimate မှာ 0.7667 ဖြစ်ပြီး bias 0.0500 ကွာခြားသည်။

**မေးခွန်း 6။** Learning rate ကို ရှာဖွေရာတွင် log-uniform distribution သုံးသင့်သည့် အကြောင်းရင်းမှာ အဘယ်နည်း။
- A. Learning rate သည် integer ဖြစ်သောကြောင့်
- B. 0.001 မှ 0.01 သို့ ပြောင်းလဲမှုသည် 0.1 မှ 1.0 သို့ ပြောင်းလဲမှုနှင့် တူညီစွာ အရေးကြီးပြီး linear scale က အကြီးဘက်ခြမ်းတွင် budget ဖြုန်းသောကြောင့်
- C. Log scale က training ကို မြန်စေသောကြောင့်
- D. Grid search သည် log scale ကို မထောက်ပံ့သောကြောင့်

**အဖြေ — B။** Learning rate ၏ သက်ရောက်မှုသည် multiplicative ဖြစ်သည် — 0.001 နှင့် 0.01 ကြား ကွာခြားချက်သည် 0.1 နှင့် 1.0 ကြား ကွာခြားချက်နှင့် တူညီစွာ အရေးကြီးသည်။ Linear scale ဖြင့် ရှာလျှင် budget အများစုသည် တန်ဖိုးကြီးသော ဘက်ခြမ်းတွင် ကုန်ပြီး သေးငယ်သော အရေးကြီး region ကို လွတ်သွားသည်။ ထို့ကြောင့် learning rate နှင့် regularization ကို log scale ဖြင့်၊ batch size ကဲ့သို့ linear parameter ကို linear scale ဖြင့် ရှာရမည်။
