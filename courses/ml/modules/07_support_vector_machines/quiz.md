# Module 07 — Quiz

မေးခွန်း ၆ ခု။ ရွေးချယ်စရာ ၄ ခုစီ။ အဖြေမှန်နှင့် ရှင်းလင်းချက်ကို အောက်တွင် ဖော်ပြထားသည်။

**မေးခွန်း 1။** Canonical scale တွင် margin width ကို မည်သည့်ဖော်မြူလာဖြင့် တွက်သနည်း။

- A. `‖w‖ / 2`
- B. `2 / ‖w‖`
- C. `1 / ‖w‖²`
- D. `‖w‖² / 2`

**အဖြေ — B။** Margin boundary နှစ်ခု (`w^T x + b = ±1`) ကြား အကွာအဝေးသည် `2/‖w‖` ဖြစ်သည်။ ထို့ကြောင့် `(1/2)‖w‖²` ကို minimize လုပ်ခြင်းက margin ကို maximize လုပ်ခြင်း ဖြစ်သည်။

**မေးခွန်း 2။** `y = +1`၊ `f(x) = 0.4` ဖြစ်သော အမှတ်တစ်ခု၏ hinge loss သည် မည်မျှနည်း။

- A. 0.0
- B. 0.4
- C. 0.6
- D. 1.4

**အဖြေ — C။** `max(0, 1 − y f(x)) = max(0, 1 − 0.4) = 0.6` ဖြစ်သည်။ အမှတ်သည် မှန်ကန်သည့်ဘက်တွင် ရှိသော်လည်း margin အတွင်း ရောက်နေသဖြင့် penalty ရှိသည်။

**မေးခွန်း 3။** Support vector မဟုတ်သော training အမှတ်တစ်ခုကို dataset မှ ဖယ်ထုတ်လိုက်လျှင် မည်သို့ဖြစ်မည်နည်း။

- A. Decision boundary ချက်ချင်း ပြောင်းသွားမည်
- B. Decision boundary မပြောင်းလဲပါ
- C. Margin width နှစ်ဆ ဖြစ်သွားမည်
- D. Model တစ်ခုလုံး ပြန်သင်မှသာ အလုပ်လုပ်မည်

**အဖြေ — B။** Boundary ကို margin ပေါ်ရှိ support vector များသာ ဆုံးဖြတ်သည်။ အခြားအမှတ်များသည် `y f(x) > 1` ဖြစ်နေသဖြင့် hinge loss contribution သုည ဖြစ်ပြီး ဖယ်လိုက်လျှင် အဖြေ မပြောင်းပါ။

**မေးခွန်း 4။** C parameter ကို အလွန်ကြီးအောင် တိုးလိုက်လျှင် မည်သည့်အကျိုးဆက် ဖြစ်နိုင်သနည်း။

- A. Margin ကျယ်ပြီး misclassification များလာမည်
- B. Margin ကျဉ်းပြီး training error နည်းကာ overfitting ဖြစ်နိုင်မည်
- C. Support vector အရေအတွက် အမြဲ တိုးလာမည်
- D. Regularization ပိုပြင်းလာမည်

**အဖြေ — B။** C ကြီးခြင်းသည် ချိုးဖောက်မှုဒဏ် ကြီးခြင်း ဖြစ်သဖြင့် margin ကျဉ်းပြီး training error နည်းသည်။ C သည် regularization strength ၏ ပြောင်းပြန် ဖြစ်သောကြောင့် regularization လျော့သွားကာ outlier များကို လိုက်ဖမ်းရင်း overfitting ဖြစ်နိုင်သည်။

**မေးခွန်း 5။** Kernel trick ၏ အဓိကအားသာချက်မှာ အဘယ်နည်း။

- A. Training data အရေအတွက်ကို လျော့ချပေးခြင်း
- B. High-dimensional feature map ကို တကယ်မတွက်ဘဲ dot product အစားထိုး တွက်နိုင်ခြင်း
- C. Label မလိုဘဲ သင်ယူနိုင်ခြင်း
- D. Loss function ကို convex ဖြစ်အောင် ပြောင်းပေးခြင်း

**အဖြေ — B။** Dual problem တွင် data သည် `x_i · x_j` အဖြစ်သာ ပါဝင်သည်။ `K(x,z) = phi(x)·phi(z)` ဖြင့် အစားထိုးလိုက်လျှင် `O(D^d)` dimension ရှိသော space ကို `O(D)` အချိန်ဖြင့် သွယ်ဝိုက် အသုံးချနိုင်သည်။

**မေးခွန်း 6။** Sample ၁၀ သိန်းရှိသော text dataset (TF-IDF sparse feature) အတွက် မည်သည့်ရွေးချယ်မှုက အသင့်တော်ဆုံးနည်း။

- A. RBF kernel SVC — dual solver ဖြင့်
- B. LinearSVC — primal formulation ဖြင့်
- C. Polynomial kernel degree 10 ဖြင့်
- D. Kernel မရွေးဘဲ feature scaling ကို ကျော်သွားခြင်း

**အဖြေ — B။** Kernel SVC ၏ dual training သည် `O(n²)`–`O(n³)` ဖြစ်သဖြင့် sample ၁၀ သိန်းတွင် လက်တွေ့မဖြစ်နိုင်ပါ။ LinearSVC သည် epoch တစ်ခုလျှင် `O(n·d)` ဖြစ်ပြီး TF-IDF ကဲ့သို့ sparse high-dimensional text data အတွက် သင့်တော်သည်။ Feature scaling ကိုမူ မည်သည့် SVM အတွက်မဆို မကျော်ရပါ။
