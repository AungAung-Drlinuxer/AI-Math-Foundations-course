# Module 15 — Quiz (Handling Imbalanced Data)

ရွေးချယ်ဖြေ မေးခွန်း ၆ ခု။ အဖြေတစ်ခုစီ၏ အောက်တွင် ရှင်းလင်းချက် ပါသည်။

**မေးခွန်း 1။** Sample ၁၀၀၀ တွင် positive ၁၀ ခုသာ ရှိသည်။ အမြဲတမ်း negative ဟု ခန့်မှန်းသော model ၏ accuracy နှင့် recall မှာ အဘယ်နည်း။

- A. accuracy = 0.99, recall = 0.99
- B. accuracy = 0.99, recall = 0
- C. accuracy = 0.01, recall = 0
- D. accuracy = 0.50, recall = 0.50

**အဖြေ — B။** Negative ၉၉၀ လုံး မှန်ကန်သဖြင့် accuracy = 990/1000 = 0.99 ဖြစ်သည်။ Positive ၁၀ ခုလုံး လွတ်သွားသဖြင့် recall = TP/(TP+FN) = 0/10 = 0 ဖြစ်သည်။ ဤအချက်က imbalanced ဒေတာတွင် accuracy သည် အသုံးမဝင်ကြောင်း ပြသည်။

**မေးခွန်း 2။** Negative ၉၅၀၊ positive ၅၀ ရှိသော dataset အတွက် balanced class weight formula `n / (2 * n_class)` အရ positive class ၏ weight မှာ အဘယ်နည်း။

- A. 0.526
- B. 5.0
- C. 10.0
- D. 19.0

**အဖြေ — C။** w_positive = 1000 / (2 × 50) = 10.0 ဖြစ်သည်။ 0.526 သည် negative ၏ weight ဖြစ်ပြီး 19.0 သည် weight နှစ်ခု၏ အချိုး (10.0 / 0.526) ဖြစ်သည်။

**မေးခွန်း 3။** SMOTE ၏ `new_sample = x + t * (neighbor - x)` တွင် t = 0.5 ဖြစ်လျှင် synthetic point သည် မည်သည့်နေရာတွင် ရှိသနည်း။

- A. x နှင့် neighbor ကြား segment ၏ အလယ်မှတ်
- B. Neighbor ၏ တစ်ဖက်ခြမ်းရှိ ပြင်ပ point
- C. Majority class ၏ centroid
- D. x ၏ တိကျသော ကူးယူချက်

**အဖြေ — A။** t = 0.5 သည် x နှင့် neighbor ကြား အကွာအဝေး၏ တစ်ဝက်နေရာ — segment ၏ midpoint ဖြစ်သည်။ t ∈ [0, 1] ဖြစ်၍ point အသစ်သည် အမြဲ segment ပေါ်တွင်သာ ရှိသည်။ t = 0 မှသာ x ၏ ကူးယူချက် ဖြစ်မည်။

**မေးခွန်း 4။** Threshold ကို 0.5 မှ 0.1 သို့ နိမ့်ချလိုက်လျှင် များသောအားဖြင့် မည်သို့ ဖြစ်သနည်း။

- A. Recall တိုးပြီး precision ကျလေ့ရှိသည်
- B. Recall ကျပြီး precision တိုးလေ့ရှိသည်
- C. Precision နှင့် recall နှစ်ခုလုံး တိုးသည်
- D. Precision နှင့် recall နှစ်ခုလုံး မပြောင်းလဲ

**အဖြေ — A။** Threshold နိမ့်လျှင် positive ဟု flag လုပ်သည့် အရေအတွက် တိုးလာသည် — positive ပိုဖမ်းမိ၍ recall တိုးသည်၊ သို့သော် false alarm လည်း တိုးလာ၍ precision ကျလေ့ရှိသည်။ ဤအရာသည် precision-recall tradeoff ဖြစ်သည်။

**မေးခွန်း 5။** Cost matrix တွင် C_FN = 100, C_FP = 1 ဖြစ်သည်။ Positive တစ်ခုကို လွတ်သွားပြီး false alarm နှစ်ခု ဖြစ်သော ခန့်မှန်းမှု၏ စုစုပေါင်း ကုန်ကျစရိတ်မှာ အဘယ်နည်း။

- A. 3
- B. 100
- C. 102
- D. 200

**အဖြေ — C။** Cost = FN × C_FN + FP × C_FP = 1 × 100 + 2 × 1 = 102 ဖြစ်သည်။ Cost-sensitive learning သည် အမှားအရေအတွက် (ဤတွင် ၃ ခု) မဟုတ်ဘဲ ကုန်ကျစရိတ်ကို minimize လုပ်သည်။

**မေးခွန်း 6။** Imbalanced ဒေတာအတွက် stratified split ကို random split ထက် သုံးသင့်သည့် အဓိက အကြောင်းရင်းမှာ အဘယ်နည်း။

- A. Training ကို ပိုမြန်စေသောကြောင့်
- B. Train နှင့် test နှစ်ဖက်လုံးတွင် class ratio ကို ထိန်းသိမ်းပေးသောကြောင့်
- C. Overfitting ကို လုံးဝ ဖယ်ရှားပေးသောကြောင့်
- D. Feature scaling မလိုအပ်တော့သောကြောင့်

**အဖြေ — B။** Stratified split သည် class တစ်ခုချင်းမှ အချိုးကျ ခွဲထုတ်သဖြင့် test တွင် minority class လုံးဝ ပျောက်သွားခြင်းမျိုး မဖြစ်စေပါ။ Evaluation တည်ငြိမ်ပြီး class ratio ကိုယ်စားပြုမှု မှန်ကန်စေသည်။ Overfitting နှင့် feature scaling တို့ကို တိုက်ရိုက် မဖြေရှင်းပါ။
