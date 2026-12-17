# Vocabulary — Module 14: Hyperparameter Tuning

| Term | မြန်မာ ရှင်းလင်းချက် | တွေ့ရသည့်နေရာ |
|---|---|---|
| **Hyperparameter** | Training မစမီ ကိုယ်တိုင် သတ်မှတ်ရသော knob (learning rate, k, max depth)။ Model က data မှ သင်ယူသော parameter နှင့် မတူပါ။ | explanation — Parameters vs Hyperparameters |
| **Parameter** | Training အတွင်း data မှ သင်ယူရရှိသော တန်ဖိုး (weight, bias, split threshold)။ | explanation — Parameters vs Hyperparameters |
| **Grid Search** | သတ်မှတ်ထားသော value များ၏ combination တိုင်းကို exhaustive evaluate လုပ်သော ရှာဖွေနည်း။ Dimension တိုးလျှင် cost exponential တိုးသည်။ | explanation — Grid Search; lab exercise_1 |
| **Random Search** | Hyperparameter distribution များမှ ကျပန်း sample ယူပြီး budget အတွင်း evaluate လုပ်သော နည်း။ အရေးကြီး dimension ကို ပိုသိပ်သည်းစွာ ဖုံးအုပ်သည်။ | explanation — Random Search; lab exercise_2 |
| **Bayesian Optimization** | ယခင် evaluation များပေါ်တွင် surrogate model fit လုပ်ပြီး acquisition function ဖြင့် နောက် point ရွေးသော sample-efficient ရှာဖွေနည်း။ | explanation — Bayesian Optimization, Figure 1 |
| **Surrogate Model** | ဈေးကြီးသော objective function ကို ဈေးသက်သာစွာ ခန့်မှန်းပေးသော model (များသောအားဖြင့် Gaussian process)။ Prediction နှင့် uncertainty နှစ်ခုလုံး ပေးသည်။ | explanation — Bayesian Optimization |
| **Acquisition Function** | Exploitation နှင့် exploration ချိန်ခွင်လျှာညှိပြီး နောက် evaluate လုပ်ရမည့် point ဆုံးဖြတ်သော function (EI, UCB, PI)။ | explanation — Bayesian Optimization |
| **Expected Improvement (EI)** | လက်ရှိ အကောင်းဆုံးထက် မည်မျှ တိုးတက်မည်ကို မျှော်လင့်နိုင်သည်ကို တိုင်းတာသော acquisition function။ | explanation — Bayesian Optimization; Build It Step 3 |
| **Early Stopping** | Validation metric တိုးတက်မှု ရပ်သွားလျှင် training ကို စောစော ရပ်တန့်ခြင်း။ n_estimators / epochs tune လုပ်မည့်အစား သုံးသင့်သည်။ | explanation — Early Stopping; lab exercise_3 |
| **Patience** | Early stopping တွင် တိုးတက်မှု မရှိဘဲ ဆက်စောင့်ပေးသော epoch အရေအတွက်။ Patience ပြည့်လျှင် ရပ်သည်။ | lab exercise_3 |
| **Hyperband** | Configuration များစွာကို budget အနည်းငယ်စီ ခွဲပေးပြီး အကောင်းဆုံးများကိုသာ budget တဖြည်းဖြည်း တိုးပေးသော bandit-based နည်း။ | explanation — Early Stopping |
| **Median Pruning** | Trial ၏ intermediate result သည် တူညီ step ရှိ completed trial များ၏ median ထက် ဆိုးလျှင် ရပ်စေသော pruning strategy။ | explanation — Use It, Optuna with Pruning |
| **Learning Rate Scheduler** | Training အတွင်း learning rate ကို ညှိပေးသော အစီအစဉ် (step decay, cosine annealing, warmup, one-cycle, reduce on plateau)။ | explanation — Learning Rate Schedulers |
| **Cosine Annealing** | Learning rate ကို $\text{lr} \cdot 0.5 \cdot (1 + \cos(\pi t / T))$ formula ဖြင့် ချောမွေ့စွာ လျှော့ချသော scheduler။ | explanation — Learning Rate Schedulers |
| **Low Effective Dimensionality** | Hyperparameter များစွာထဲမှ အနည်းငယ်သာ performance ကို အမှန်တကယ် လွှမ်းမိုးခြင်း။ Random search သာသည့် အကြောင်းရင်း ဖြစ်သည်။ | explanation — Random Search |
| **Nested Cross-Validation** | Outer loop က evaluate လုပ်ပြီး inner loop က hyperparameter ရွေးသော loop နှစ်ထပ် CV။ Selection bias မပါသော unbiased estimate ပေးသည်။ | explanation — Cross-Validation Integration; lab exercise_4 |
| **Optimistic Bias** | Test data ကို selection တွင် သုံးမိခြင်းကြောင့် estimate သည် အမှန်တကယ် generalization ထက် ပိုကောင်းပုံ ပေါ်လာခြင်း။ | lab exercise_4 |
| **Validation Set Overfitting** | Trial ထောင်ချီ run လုပ်ခြင်းဖြင့် အကောင်းဆုံး score သည် validation fold ၏ noise ကို overfit ဖြစ်သွားခြင်း။ | explanation — Common Mistakes |
| **Preprocessing Leakage** | Scaler/encoder ကို CV မတိုင်မီ data အပြည့်ပေါ်တွင် fit လုပ်မိခြင်းဖြင့် validation သတင်းအချက်အလက် training ထဲ စိမ့်ဝင်ခြင်း။ Pipeline ဖြင့် ကာကွယ်ရမည်။ | explanation — Common Mistakes |
| **Log-Uniform Distribution** | Learning rate ကဲ့သို့ scale-sensitive parameter ကို log scale ပေါ်တွင် ညီမျှစွာ sample ယူသော distribution။ | explanation — Practical Tips |
| **Tuning Budget** | Hyperparameter search အတွက် ခွဲဝေထားသော evaluation အရေအတွက် သို့မဟုတ် compute အချိန်။ | explanation — Practical Strategy, Figure 2 |
