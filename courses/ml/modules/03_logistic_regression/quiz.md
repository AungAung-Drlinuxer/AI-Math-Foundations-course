# Module 03 — Quiz

ရွေးချယ်ဖြေ မေးခွန်း ၆ ခု။ အဖြေမှန် တစ်ခုစီသာ ရှိသည်။

**မေးခွန်း 1။** Logistic regression ကို classification algorithm ဟု ခေါ်ရခြင်း၏ အကြောင်းရင်းမှန်သည် အဘယ်နည်း။

- A. ၎င်းသည် continuous တန်ဖိုးများကို ခန့်မှန်းသောကြောင့် ဖြစ်သည်။
- B. ၎င်းသည် sigmoid ဖြတ်ပြီးနောက် class probability ထုတ်ပေးပြီး threshold ဖြင့် class ဆုံးဖြတ်သောကြောင့် ဖြစ်သည်။
- C. ၎င်းသည် regression line ၏ slope ကို တွက်သောကြောင့် ဖြစ်သည်။
- D. ၎င်းသည် MSE Loss ကို အသုံးပြုသောကြောင့် ဖြစ်သည်။

**အဖြေ — B။** Logistic regression သည် `wx + b` ကို sigmoid ဖြတ်သန်းပြီး (0, 1) အတွင်း probability ထုတ်ကာ threshold ဖြင့် class ခွဲခြားသည်။ အမည်သည် logistic function မှ လာခြင်းဖြစ်ပြီး regression task ကို မလုပ်ဆောင်ပေ။ MSE သည်လည်း ၎င်း၏ Loss မဟုတ်ပေ။

**မေးခွန်း 2။** `z = 0` ဖြစ်သောအခါ sigmoid function ၏ output သည် မည်မျှနည်း။

- A. 0
- B. 1
- C. 0.5
- D. e

**အဖြေ — C။** `σ(0) = 1/(1+e^0) = 1/(1+1) = 0.5` ဖြစ်သည်။ ဤအချက်ကြောင့် decision boundary `wx + b = 0` ပေါ်တွင် probability သည် အတိအကျ 0.5 ဖြစ်သည်။

**မေးခွန်း 3။** Label `y = 1` ဖြစ်ပြီး model က `p = 0.5` ဟု ခန့်မှန်းသော sample တစ်ခု၏ binary cross-entropy Loss သည် မည်မျှနည်း။

- A. 0
- B. ln 2 ≈ 0.6931
- C. 1
- D. ln 0.5 ≈ −0.6931

**အဖြေ — B။** Loss သည် `−[y log p + (1−y) log(1−p)] = −log(0.5) = ln 2 ≈ 0.6931` ဖြစ်သည်။ Loss တွင် အနုတ်လက္ခဏာ ရှေ့က ပါသောကြောင့် ရလဒ်သည် positive ဖြစ်သည်။ Lab exercise_1 က ဤတန်ဖိုးကို assert ဖြင့် စစ်ဆေးထားသည်။

**မေးခွန်း 4။** Classification အတွက် sigmoid နှင့် MSE ကို တွဲဖက်အသုံးမပြုသင့်ရခြင်း၏ အဓိက အကြောင်းရင်းသည် အဘယ်နည်း။

- A. MSE တွက်ရန် အချိန်ပိုကြာသောကြောင့် ဖြစ်သည်။
- B. MSE သည် negative တန်ဖိုး ထုတ်နိုင်သောကြောင့် ဖြစ်သည်။
- C. Sigmoid နှင့် MSE ပေါင်းလျှင် non-convex cost surface ဖြစ်လာပြီး gradient descent သည် local minimum တွင် ပိတ်မိနိုင်သောကြောင့် ဖြစ်သည်။
- D. MSE သည် probability ကို နားမလည်သောကြောင့် ဖြစ်သည်။

**အဖြေ — C။** Sigmoid ၏ nonlinearity ကြောင့် MSE surface တွင် local minimum များစွာ ပေါ်လာသည်။ Binary cross-entropy သည် convex ဖြစ်သဖြင့် local minimum တိုင်း global minimum ဖြစ်ပြီး ဤပြဿနာ မရှိပေ။

**မေးခွန်း 5။** ကင်ဆာ စစ်ဆေးရေး model တစ်ခုတွင် မည်သည့် metric ကို ဦးစားပေးသင့်သနည်း။

- A. Precision — false positive လျှော့ချရန်
- B. Recall — အမှန်တကယ် ရောဂါရှိသူကို မလွတ်သွားစေရန်
- C. Accuracy — မှန်ကန်မှု စုစုပေါင်း မြှင့်ရန်
- D. Training loss — Loss အနည်းဆုံး ဖြစ်စေရန်

**အဖြေ — B။** ရောဂါရှိသူကို လွတ်သွားခြင်း (false negative) ၏ ကုန်ကျစရိတ်သည် အလွန်ကြီးမားသဖြင့် recall ကို ဦးစားပေးရမည်။ Precision ဦးစားပေးခြင်းသည် spam filter ကဲ့သို့ false positive ကုန်ကျစရိတ်ကြီးသော task အတွက် သင့်တော်သည်။ Imbalanced Data တွင် accuracy သည် လှည့်စားနိုင်သည်။

**မေးခွန်း 6။** Threshold ကို 0.5 မှ 0.7 သို့ မြှင့်လိုက်သောအခါ ပုံမှန်အားဖြင့် မည်သို့ ဖြစ်ပေါ်သနည်း။

- A. Precision တိုးပြီး recall ကျဆင်းသည်။
- B. Precision ကျဆင်းပြီး recall တိုးသည်။
- C. Precision နှင့် recall နှစ်ခုလုံး တိုးသည်။
- D. Precision နှင့် recall နှစ်ခုလုံး မပြောင်းလဲပေ။

**အဖြေ — A။** Threshold မြင့်လာလျှင် positive ဟု ဆုံးဖြတ်ရန် ပိုခက်လာသဖြင့် false positive လျော့၍ precision တိုးသည်။ သို့သော် true positive အချို့ လွတ်သွားသဖြင့် recall ကျဆင်းသည်။ Lab exercise_4 တွင် threshold 0.7 ၌ precision 1.0000၊ recall 0.4762 ဖြစ်သွားသည်ကို တကယ် တွေ့ရှိခဲ့သည်။