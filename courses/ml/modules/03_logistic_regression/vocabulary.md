# Module 03 — Vocabulary

| Term | မြန်မာ ရှင်းလင်းချက် | တွေ့ရသည့်နေရာ |
|---|---|---|
| **Logistic regression** | Linear model `wx + b` ကို sigmoid ဖြတ်သန်းပြီး class probability ထုတ်ပေးသော classification algorithm။ အမည်တွင် regression ပါသော်လည်း regression မဟုတ်ပေ။ | explanation — အခြေခံသဘောတရား |
| **Sigmoid function** | `σ(z) = 1/(1+e^-z)` — မည်သည့် real number ကိုမဆို (0, 1) အတွင်း ပြောင်းလဲပေးသော S ပုံသဏ္ဌာန် function။ | explanation — The Sigmoid Function |
| **Classification** | Input ကို သတ်မှတ်ထားသော class (ဥပမာ 0/1) ထဲမှ တစ်ခုအဖြစ် ခွဲခြားသတ်မှတ်ခြင်း။ | explanation — ဇာတ်လမ်းအစ |
| **Probability** | ဖြစ်နိုင်ချေကို 0 မှ 1 အတွင်း ကိန်းဖြင့် ဖော်ပြခြင်း။ Logistic regression ၏ output ကို `P(y=1|x)` အဖြစ် ဖတ်သည်။ | explanation — Linear Model + Sigmoid |
| **Binary cross-entropy** | Log loss ဟုလည်း ခေါ်သည်။ `−[y log p + (1−y) log(1−p)]` — ယုံကြည်စွာ မှားယွင်းသော prediction ကို ပြင်းထန်စွာ အပြစ်ပေးသော Loss function။ | explanation — Binary Cross-Entropy Loss |
| **Loss (ဆုံးရှုံးမှု)** | Model ၏ prediction နှင့် အမှန်တကယ် label ကွာခြားမှုကို တိုင်းတာသော ကိန်း။ သင်ယူမှုသည် Loss လျှော့ချခြင်း ဖြစ်သည်။ | explanation — အခြေခံသဘောတရား |
| **Convex function** | Local minimum တိုင်း global minimum ဖြစ်သော ပန်းကန်လုံးပုံ function။ BCE Loss သည် logistic regression အတွက် convex ဖြစ်သည်။ | explanation — Binary Cross-Entropy Loss |
| **Gradient descent** | Gradient ၏ ဆန့်ကျင်ဘက် ဦးတည်ချက်သို့ parameter ကို အဆင့်ဆင့် ရွှေ့၍ Loss လျှော့ချသော optimization နည်းလမ်း။ | explanation — Gradient Descent, Figure 2 |
| **Weight (အလေးချိန်တန်ဖိုး)** | Feature တစ်ခုချင်း၏ လွှမ်းမိုးမှုကို ကိုယ်စားပြုသော parameter `w`။ | explanation — Linear Model + Sigmoid |
| **Decision boundary** | `wx + b = 0` ဖြစ်သော မျဉ်း (သို့) surface။ တစ်ဖက်တစ်ချက်တွင် predicted class ကွဲပြားသည်။ | explanation — The Decision Boundary |
| **Threshold** | Probability ကို class ဆုံးဖြတ်ချက်အဖြစ် ပြောင်းသော cutoff တန်ဖိုး။ Default 0.5 ဖြစ်ပြီး ညှိယူနိုင်သည်။ | explanation — Threshold tuning, Exercise 4 |
| **Softmax** | Score vector ကို ပေါင်းလဒ် 1 ဖြစ်သော probability vector အဖြစ် ပြောင်းလဲပေးသော multi-class function။ | explanation — Multi-Class with Softmax |
| **One-hot encoding** | Class `k` ကို position `k` တွင်သာ 1 ရှိသော zero vector ဖြင့် ကိုယ်စားပြုခြင်း။ | explanation — Multi-Class with Softmax |
| **Categorical cross-entropy** | One-hot label အတွက် `−(1/n)ΣΣ y_k log p_k` — binary cross-entropy ၏ multi-class တိုးချဲ့ပုံစံ။ | explanation — Multi-Class with Softmax |
| **Confusion matrix** | TP, TN, FP, FN အရေအတွက်ကို ဇယားဖြင့် ပြသော အမှားခွဲခြမ်းစိတ်ဖြာမှု။ | explanation — Evaluation Metrics |
| **Precision** | `TP/(TP+FP)` — positive ဟု ခန့်မှန်းသည်များထဲမှ မှန်ကန်သော အချိုး။ | explanation — Evaluation Metrics |
| **Recall** | `TP/(TP+FN)` — အမှန်တကယ် positive များထဲမှ ဖမ်းမိသော အချိုး။ Sensitivity ဟုလည်း ခေါ်သည်။ | explanation — Evaluation Metrics |
| **F1 score** | Precision နှင့် recall ၏ harmonic mean `2PR/(P+R)`။ နှစ်ခုလုံးကို မျှတစွာ ချိန်ခွင်လျှာညှိသော metric။ | explanation — Evaluation Metrics |
| **Imbalanced Data** | Class အချိုးအစား မညီမျှသော data (ဥပမာ 95:5)။ Accuracy တစ်ခုတည်းဖြင့် တိုင်းတာ၍ မရပေ။ | explanation — Evaluation Metrics |
| **Overfitting** | Training data ကို လွန်ကဲစွာ ကိုက်ညီအောင် သင်ယူပြီး data အသစ်တွင် ညံ့ဖျင်းခြင်း။ | explanation — နည်းလမ်း နှိုင်းယှဉ်ချက် |
| **L2 regularization** | Weight များ၏ square ပေါင်းလဒ်ကို Loss တွင် penalty အဖြစ် ထည့်၍ ကြီးထွားမှု ထိန်းချုပ်ခြင်း။ | explanation — Binary Cross-Entropy Loss |
| **Machine Learning (စက်သင်ယူမှု)** | Data မှ pattern ကို အလိုအလျောက် သင်ယူသော နည်းပညာ။ | explanation — သမိုင်းနောက်ခံ |