# Module 02 — Quiz

မေးခွန်း ၆ ခု။ ရွေးချယ်စရာ ၄ ခုစီ။ အဖြေမှန်နှင့် ရှင်းလင်းချက်ကို အောက်တွင် ဖော်ပြထားသည်။

**မေးခွန်း 1။** Linear regression တွင် MSE cost function အဖြစ် Mean Squared Error ကို ရွေးချယ်ရသည့် အဓိက အကြောင်းရင်း နှစ်ခုမှာ အဘယ်နည်း။

- A. တွက်ရမြန်ခြင်းနှင့် memory သက်သာခြင်း
- B. Error ကြီးကို ပိုပြင်းထန်စွာ penalty ပေးခြင်းနှင့် နေရာတိုင်းတွင် smooth, differentiable ဖြစ်ခြင်း
- C. Label မလိုခြင်းနှင့် noise ကို ဖယ်ရှားပေးခြင်း
- D. Accuracy ကို တိုက်ရိုက် တိုင်းတာနိုင်ခြင်းနှင့် outlier ကို လျစ်လျူရှုနိုင်ခြင်း

**အဖြေ — B။** Squared လုပ်ခြင်းက error 10 ကို error 1 ထက် ၁၀၀ ဆ ပိုဆိုးစေပြီး function ကို နေရာတိုင်း differentiable ဖြစ်စေသဖြင့် gradient-based optimization လွယ်ကူသည်။

**မေးခွန်း 2။** Learning rate ကြီးလွန်းလျှင် gradient descent တွင် မည်သို့ဖြစ်သနည်း။

- A. Convergence ပိုမြန်လာသည်
- B. Model သည် underfit ဖြစ်သွားသည်
- C. Minimum ကို ကျော်လွန်ပြီး loss တက်ကာ diverge ဖြစ်သည်
- D. Gradient သည် အလိုအလျောက် သုည ဖြစ်သွားသည်

**အဖြေ — C။** Step size ကြီးလွန်းလျှင် minimum ၏ တစ်ဖက်ကမ်းသို့ ကျော်သွားပြီး error ပိုကြီးလာကာ update ပိုကြီးလာသဖြင့် runaway ဖြစ်သည်။ Lab ၏ exercise_3 တွင် lr 0.5 သည် step ၃ ဆင့်အတွင်း diverge ဖြစ်သည်။

**မေးခွန်း 3။** Normal equation ကို gradient descent ထက် ပိုသုံးသင့်သည့် အခြေအနေမှာ အဘယ်နည်း။

- A. Feature အရေအတွက် နည်းသော သေးငယ်သည့် dataset
- B. Sample သန်းပေါင်းများစွာနှင့် feature ထောင်ပေါင်းများစွာ ရှိသော dataset
- C. ဆက်ဆံရေးသည် အလွန် nonlinear ဖြစ်သော dataset
- D. Label မပါသော dataset

**အဖြေ — A။** Normal equation သည် iteration မလိုဘဲ exact solution တစ်ဆင့်တည်း ပေးသည်။ Matrix inversion သည် feature အရေအတွက်အလိုက် $O(n^3)$ ဖြစ်သဖြင့် feature နည်းမှသာ သက်သာသည်။

**မေးခွန်း 4။** $R^2 = 0$ ဖြစ်ခြင်း၏ အဓိပ္ပာယ်မှာ အဘယ်နည်း။

- A. Model သည် prediction အပြည့်အဝ မှန်ကန်သည်
- B. Model သည် target ၏ mean ကို အမြဲ ခန့်မှန်းခြင်းထက် မသာပါ
- C. Model သည် mean ခန့်မှန်းခြင်းထက် ဆိုးသည်
- D. MSE သည် သုည ဖြစ်သည်

**အဖြေ — B။** $R^2 = 1 - SS_{res}/SS_{tot}$ ဖြစ်ရာ သုညဖြစ်လျှင် model ၏ squared error သည် mean predictor ၏ squared error နှင့် တူနေသည်။ အနုတ်ဖြစ်မှ mean ထက် ဆိုးသည်။

**မေးခွန်း 5။** Ridge regression တွင် $\lambda \sum w_i^2$ penalty term ထည့်ရသည့် ရည်ရွယ်ချက်မှာ အဘယ်နည်း။

- A. Training ကို မြန်စေရန်
- B. Weight ကြီးများကို တားဆီးပြီး overfitting လျှော့ချရန်
- C. Feature အရေအတွက် တိုးစေရန်
- D. Learning rate ကို အလိုအလျောက် ချိန်ညှိရန်

**အဖြေ — B။** Penalty သည် weight ကြီးတိုင်း cost တိုးစေသဖြင့် model သည် weight သေးငယ်သော ဖြေရှင်းနည်းကို ဦးစားပေးလာပြီး variance လျော့ကာ generalization တိုးတက်သည်။

**မေးခွန်း 6။** Feature တစ်ခုက 0 မှ 1 အတွင်း၊ အခြားတစ်ခုက 0 မှ 1,000,000 အတွင်း ရှိနေလျှင် gradient descent အတွက် မည်သို့ ပြင်ဆင်သင့်သနည်း။

- A. Learning rate ကို 100 ဆ တိုးရမည်
- B. Feature များကို standardize လုပ်ရမည် (mean နုတ်၊ standard deviation ဖြင့် စား)
- C. Normal equation သို့ ပြောင်းရမည် — scaling မလိုပါ
- D. Bias term ကို ဖယ်ရမည်

**အဖြေ — B။** Scale ကွာလွန်းလျှင် cost surface ရှည်လျားကျဉ်းမြောင်းသွားပြီး gradient descent ဒုက္ခရောက်သည်။ Standardization က surface ကို လုံးဝန်းစေပြီး convergence မြန်စေသည်။ Scaler ကို train data ပေါ်တွင်သာ fit လုပ်ရမည် — မဟုတ်လျှင် leakage ဖြစ်သည်။
