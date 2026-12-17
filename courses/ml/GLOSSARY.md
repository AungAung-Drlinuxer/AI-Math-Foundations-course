# Glossary — ML Fundamentals ဝေါဟာရပေါင်းချုပ်

ဤ course တစ်ခုလုံးတွင် သုံးထားသည့် technical term များကို module အလိုက် စုစည်းထားသည်။
Term များကို English အတိုင်းထားပြီး မြန်မာလို အတိုချုပ် ရှင်းပြထားသည်။ အသေးစိတ်ကို သက်ဆိုင်ရာ module ၏
`vocabulary.md` နှင့် `explanation.md` တွင် ဖတ်နိုင်သည်။ Web app တွင် `/glossary/` စာမျက်နှာ၌ ရှာဖွေနိုင်သည်။

## Module 01 — What Is Machine Learning (Machine Learning ၏ အခြေခံ — Learning Paradigms)

| Term | မြန်မာ ရှင်းလင်းချက် | တွေ့ရသည့်နေရာ |
|---|---|---|
| **Machine Learning** | Data ထဲမှ pattern များကို computer ကိုယ်တိုင် ရှာဖွေသင်ယူစေခြင်း — rule များကို လူက မရေးရပါ | ဇာတ်လမ်းအစ၊ အခြေခံသဘောတရား |
| **Supervised Learning** | Label ပါသော input-output pair များမှ mapping ကို သင်ယူခြင်း | The Three Types |
| **Unsupervised Learning** | Label မပါသော data မှ structure နှင့် အုပ်စုများကို ကိုယ်တိုင် ရှာဖွေခြင်း | The Three Types |
| **Reinforcement Learning** | Agent က environment ထဲတွင် action လုပ်ပြီး reward အများဆုံးရမည့် policy ကို သင်ယူခြင်း | The Three Types |
| **Self-supervised Learning** | Data ၏ structure ကိုယ်တိုင်မှ label အလိုအလျောက် ဖန်တီးပြီး သင်ယူခြင်း (BERT, GPT) | Beyond the Big Three |
| **Semi-supervised Learning** | Labeled data အနည်းငယ်နှင့် unlabeled data အများအပြားကို ပေါင်းသုံးခြင်း | Beyond the Big Three |
| **Classification** | Discrete category ခွဲခြားသည့် task — spam ဟုတ်မဟုတ်ကဲ့သို့ | Classification vs Regression |
| **Regression** | Continuous number ခန့်မှန်းသည့် task — အိမ်ဈေးနှုန်းကဲ့သို့ | Classification vs Regression |
| **Feature** | Model က prediction အတွက် သုံးသော data ၏ တိုင်းတာနိုင်သည့် ဂုဏ်သတ္တိ (input column) | The ML Workflow |
| **Label** | Training example တစ်ခု၏ သိရှိပြီးသော အဖြေ — error တွက်ရန် သုံးသည် | Learning From Data |
| **Model** | သင်ယူနိုင်သော parameter များပါသည့် သင်္ချာ function — input မှ output သို့ map လုပ်သည် | Learning From Data |
| **Loss (ဆုံးရှုံးမှု)** | Prediction နှင့် အမှန်တကယ်တန်ဖိုး ကွာဟချက်ကို တိုင်းတာသော function — training က ဤတန်ဖိုးကို လျှော့ချသည် | The ML Workflow |
| **Overfitting** | Training data ၏ noise အပါအဝင် မှတ်သားပြီး data အသစ်တွင် ကျရှုံးခြင်း | Overfitting vs Underfitting၊ exercise_4 |
| **Underfitting** | Model ရိုးရှင်းလွန်း၍ pattern အစစ်ကိုပင် မဖမ်းယူနိုင်ခြင်း | Overfitting vs Underfitting |
| **Generalization** | မမြင်ဖူးသော data အသစ်ပေါ်တွင် မှန်ကန်စွာ predict လုပ်နိုင်စွမ်း | Training, Validation, and Test Splits |
| **Cross-validation** | Data ကို fold များခွဲပြီး လှည့်၍ train/validate လုပ်ကာ ရလဒ် average ယူခြင်း | Training, Validation, and Test Splits |
| **Bias-Variance Tradeoff** | Total error = Bias² + Variance + Irreducible noise — complexity ချိန်ညှိရသည့် framework | The Bias-Variance Tradeoff |
| **No Free Lunch Theorem** | ပြဿနာတိုင်းအတွက် အကောင်းဆုံးဖြစ်သော algorithm တစ်ခုတည်း မရှိခြင်း | No Free Lunch Theorem |
| **Nearest Centroid** | Class တစ်ခုချင်း၏ mean vector ကို တွက်ပြီး အနီးဆုံး centroid ၏ class သို့ assign လုပ်သော classifier | Build It၊ exercise_1 |
| **Confusion Matrix** | TP, FP, FN, TN လေးကွက်ဖြင့် prediction အမှန်/အမှားကို ခွဲခြားပြသည့် ဇယား | exercise_3 |
| **Precision** | Positive ဟု ခန့်မှန်းခဲ့သမျှထဲမှ မှန်ကန်သည့် အချိုး — TP / (TP + FP) | exercise_3 |
| **Recall** | အမှန်တကယ် positive များထဲမှ ဖမ်းမိသည့် အချိုး — TP / (TP + FN) | exercise_3 |
| **Data Leakage** | Test data ၏ အချက်အလက် training အတွင်း ဝင်ရောက်သွားခြင်း — ရလဒ်ကို လိမ်လည်စေသည် | သတိထားရမည့်အချက်များ၊ exercise_2 |
| **Data Drift** | အချိန်ကြာလာသည်နှင့် incoming data ၏ distribution ပြောင်းလဲပြီး model ယိုယွင်းခြင်း | The ML Workflow၊ သတိထားရမည့်အချက်များ |
| **Baseline** | Model ကို နှိုင်းယှဉ်ရန် ရိုးရှင်းသော စံပြု ခန့်မှန်းနည်း (random guessing ကဲ့သို့) | Build It Step 3၊ exercise_1 |

## Module 02 — Linear Regression (Linear Regression — ပထမဆုံး Regression Model)

| Term | မြန်မာ ရှင်းလင်းချက် | တွေ့ရသည့်နေရာ |
|---|---|---|
| **Linear Regression** | Input နှင့် output ကြား linear ဆက်ဆံရေးကို မျဉ်းဖြောင့် (သို့မဟုတ် hyperplane) ဖြင့် fit လုပ်သော regression model | The Model၊ ဇာတ်လမ်းအစ |
| **Weight** | Model ၏ သင်ယူရမည့် parameter — feature တစ်ခုချင်း၏ လွှမ်းမိုးမှု ပမာဏ (slope) | The Model၊ Gradient Descent |
| **Bias** | Model ၏ intercept term — feature အားလုံး သုညဖြစ်ချိန် prediction တန်ဖိုး | The Model |
| **Mean Squared Error (MSE)** | Prediction error များ၏ squared ပျမ်းမျှ — regression ၏ အသုံးအများဆုံး cost function | The Cost Function၊ exercise_1 |
| **Loss (ဆုံးရှုံးမှု)** | Prediction နှင့် အမှန်တကယ်တန်ဖိုး ကွာဟချက်ကို တိုင်းတာသော function — training က ၎င်းကို လျှော့ချသည် | The Cost Function (01_what_is_ml တွင်လည်း ကြည့်) |
| **Cost Function** | Dataset တစ်ခုလုံးအတွက် loss ကို စုပေါင်းတိုင်းတာသော function — parameter surface ပေါ်တွင် ခွက်ပုံ ဖြစ်သည် | The Cost Function |
| **Gradient Descent** | Gradient ၏ ဆန့်ကျင်ဘက်သို့ parameter များကို အဆင့်ဆင့် update လုပ်ကာ cost အနည်းဆုံးကို ရှာသော optimization နည်း | Gradient Descent၊ exercise_2 |
| **Learning Rate** | Parameter update ၏ ခြေလှမ်းအရွယ်ကို ထိန်းချုပ်သော scalar — ကြီးလွန်းလျှင် diverge၊ သေးလွန်းလျှင် နှေးသည် | Gradient Descent၊ exercise_3 |
| **Gradient** | Parameter တစ်ခုချင်းအလိုက် cost ၏ partial derivative — ဦးတည်ရာနှင့် လှမ်းရမည့် ပမာဏကို ပြောပြသည် | Gradient Descent၊ exercise_1 |
| **Normal Equation** | `w = (X^T X)^{-1} X^T y` — iteration မလိုဘဲ optimal weight ကို တိုက်ရိုက်ပေးသော closed-form ဖြေရှင်းနည်း | The Normal Equation၊ exercise_4 |
| **Design Matrix** | Row တစ်ခုချင်းသည် sample၊ column တစ်ခုချင်းသည် feature ဖြစ်သော matrix — bias အတွက် ones column ထည့်သည် | The Normal Equation၊ exercise_4 |
| **Closed-Form Solution** | Iteration မလိုဘဲ ဖော်မြူလာဖြင့် တစ်ဆင့်တည်း တွက်ထုတ်နိုင်သော အဖြေ | The Normal Equation |
| **Multiple Linear Regression** | Feature များစွာဖြင့် hyperplane ကို fit လုပ်သော regression — weight တစ်ခုချင်းစီအတွက် gradient တွက်သည် | Multiple Linear Regression |
| **Feature Scaling / Standardization** | Feature များကို mean နုတ်ပြီး standard deviation ဖြင့် စားကာ scale ညီစေခြင်း — gradient descent convergence အတွက် အရေးကြီးသည် | Multiple Linear Regression၊ သတိထားရမည့်အချက်များ |
| **Polynomial Regression** | $x^2, x^3$ ကဲ့သို့ polynomial feature များ ထည့်ပြီး linear-in-weights model ဖြင့် curve ကို fit လုပ်ခြင်း | Polynomial Regression |
| **Overfitting** | Training data ၏ noise ကို မှတ်သားပြီး data အသစ်တွင် ကျရှုံးခြင်း — polynomial degree မြင့်လျှင် ဖြစ်လွယ်သည် | Polynomial Regression၊ Ridge Regression (01_what_is_ml တွင်လည်း ကြည့်) |
| **R-Squared ($R^2$)** | Model သည် mean predictor ထက် မည်မျှသာသည်ကို ပြသော scale-independent score — 1 အကောင်းဆုံး၊ 0 mean နှင့်တူ၊ အနုတ် mean ထက်ဆိုး | R-Squared Score |
| **Ridge Regression (L2 Regularization)** | Cost တွင် $\lambda \sum w_i^2$ penalty ထည့်ပြီး weight ကြီးများကို တားဆီးသော regularization နည်း | Regularization Preview |
| **Hyperparameter** | Training မတိုင်မီ လူက သတ်မှတ်ရသော တန်ဖိုး — learning rate၊ $\lambda$၊ polynomial degree ကဲ့သို့ | Gradient Descent၊ Regularization Preview |
| **Epoch** | Training data အားလုံးကို တစ်ကြိမ် ဖြတ်သန်း၍ parameter update လုပ်ခြင်း တစ်လုံး | exercise_2၊ exercise_3 |
| **Divergence** | Learning rate ကြီးလွန်း၍ loss တက်လာပြီး parameter များ ထိန်းချုပ်၍မရအောင် ကြီးထွားလာခြင်း | exercise_3၊ သတိထားရမည့်အချက်များ |
| **Gaussian Elimination** | Linear system ကို row operation များဖြင့် ဖြေရှင်းသော နည်းလမ်း — partial pivoting ဖြင့် stability တိုးသည် | exercise_4 |
| **Residual** | Actual target နှင့် prediction ကွာဟချက် — $y - \hat{y}$ | R-Squared Score |
| **Convex** | ခွက်ပုံ surface — local minimum တစ်ခုတည်းသာ ရှိပြီး global minimum ဖြစ်သောကြောင့် gradient descent အာမခံချက်ရှိသည် | The Cost Function |

## Module 03 — Logistic Regression (Logistic Regression — Classification ၏အခြေခံ)

| Term | မြန်မာ ရှင်းလင်းချက် | တွေ့ရသည့်နေရာ |
|---|---|---|
| **Logistic regression** | Linear model `wx + b` ကို sigmoid ဖြတ်သန်းပြီး class probability ထုတ်ပေးသော classification algorithm။ အမည်တွင် regression ပါသော်လည်း regression မဟုတ်ပေ။ | explanation — အခြေခံသဘောတရား |
| **Sigmoid function** | `σ(z) = 1/(1+e^-z)` — မည်သည့် real number ကိုမဆို (0, 1) အတွင်း ပြောင်းလဲပေးသော S ပုံသဏ္ဌာန် function။ | explanation — The Sigmoid Function |
| **Classification** | Input ကို သတ်မှတ်ထားသော class (ဥပမာ 0/1) ထဲမှ တစ်ခုအဖြစ် ခွဲခြားသတ်မှတ်ခြင်း။ | explanation — ဇာတ်လမ်းအစ (01_what_is_ml တွင်လည်း ကြည့်) |
| **Probability** | ဖြစ်နိုင်ချေကို 0 မှ 1 အတွင်း ကိန်းဖြင့် ဖော်ပြခြင်း။ Logistic regression ၏ output ကို `P(y=1 | x)` အဖြစ် ဖတ်သည်။ | explanation — Linear Model + Sigmoid |
| **Binary cross-entropy** | Log loss ဟုလည်း ခေါ်သည်။ `−[y log p + (1−y) log(1−p)]` — ယုံကြည်စွာ မှားယွင်းသော prediction ကို ပြင်းထန်စွာ အပြစ်ပေးသော Loss function။ | explanation — Binary Cross-Entropy Loss |
| **Loss (ဆုံးရှုံးမှု)** | Model ၏ prediction နှင့် အမှန်တကယ် label ကွာခြားမှုကို တိုင်းတာသော ကိန်း။ သင်ယူမှုသည် Loss လျှော့ချခြင်း ဖြစ်သည်။ | explanation — အခြေခံသဘောတရား (01_what_is_ml တွင်လည်း ကြည့်) |
| **Convex function** | Local minimum တိုင်း global minimum ဖြစ်သော ပန်းကန်လုံးပုံ function။ BCE Loss သည် logistic regression အတွက် convex ဖြစ်သည်။ | explanation — Binary Cross-Entropy Loss |
| **Gradient descent** | Gradient ၏ ဆန့်ကျင်ဘက် ဦးတည်ချက်သို့ parameter ကို အဆင့်ဆင့် ရွှေ့၍ Loss လျှော့ချသော optimization နည်းလမ်း။ | explanation — Gradient Descent, Figure 2 |
| **Weight (အလေးချိန်တန်ဖိုး)** | Feature တစ်ခုချင်း၏ လွှမ်းမိုးမှုကို ကိုယ်စားပြုသော parameter `w`။ | explanation — Linear Model + Sigmoid |
| **Decision boundary** | `wx + b = 0` ဖြစ်သော မျဉ်း (သို့) surface။ တစ်ဖက်တစ်ချက်တွင် predicted class ကွဲပြားသည်။ | explanation — The Decision Boundary |
| **Threshold** | Probability ကို class ဆုံးဖြတ်ချက်အဖြစ် ပြောင်းသော cutoff တန်ဖိုး။ Default 0.5 ဖြစ်ပြီး ညှိယူနိုင်သည်။ | explanation — Threshold tuning, Exercise 4 |
| **Softmax** | Score vector ကို ပေါင်းလဒ် 1 ဖြစ်သော probability vector အဖြစ် ပြောင်းလဲပေးသော multi-class function။ | explanation — Multi-Class with Softmax |
| **One-hot encoding** | Class `k` ကို position `k` တွင်သာ 1 ရှိသော zero vector ဖြင့် ကိုယ်စားပြုခြင်း။ | explanation — Multi-Class with Softmax |
| **Categorical cross-entropy** | One-hot label အတွက် `−(1/n)ΣΣ y_k log p_k` — binary cross-entropy ၏ multi-class တိုးချဲ့ပုံစံ။ | explanation — Multi-Class with Softmax |
| **Confusion matrix** | TP, TN, FP, FN အရေအတွက်ကို ဇယားဖြင့် ပြသော အမှားခွဲခြမ်းစိတ်ဖြာမှု။ | explanation — Evaluation Metrics |
| **Precision** | `TP/(TP+FP)` — positive ဟု ခန့်မှန်းသည်များထဲမှ မှန်ကန်သော အချိုး။ | explanation — Evaluation Metrics (01_what_is_ml တွင်လည်း ကြည့်) |
| **Recall** | `TP/(TP+FN)` — အမှန်တကယ် positive များထဲမှ ဖမ်းမိသော အချိုး။ Sensitivity ဟုလည်း ခေါ်သည်။ | explanation — Evaluation Metrics (01_what_is_ml တွင်လည်း ကြည့်) |
| **F1 score** | Precision နှင့် recall ၏ harmonic mean `2PR/(P+R)`။ နှစ်ခုလုံးကို မျှတစွာ ချိန်ခွင်လျှာညှိသော metric။ | explanation — Evaluation Metrics |
| **Imbalanced Data** | Class အချိုးအစား မညီမျှသော data (ဥပမာ 95:5)။ Accuracy တစ်ခုတည်းဖြင့် တိုင်းတာ၍ မရပေ။ | explanation — Evaluation Metrics |
| **Overfitting** | Training data ကို လွန်ကဲစွာ ကိုက်ညီအောင် သင်ယူပြီး data အသစ်တွင် ညံ့ဖျင်းခြင်း။ | explanation — နည်းလမ်း နှိုင်းယှဉ်ချက် (01_what_is_ml တွင်လည်း ကြည့်) |
| **L2 regularization** | Weight များ၏ square ပေါင်းလဒ်ကို Loss တွင် penalty အဖြစ် ထည့်၍ ကြီးထွားမှု ထိန်းချုပ်ခြင်း။ | explanation — Binary Cross-Entropy Loss |
| **Machine Learning (စက်သင်ယူမှု)** | Data မှ pattern ကို အလိုအလျောက် သင်ယူသော နည်းပညာ။ | explanation — သမိုင်းနောက်ခံ |

## Module 04 — K-Nearest Neighbors and Distances (KNN နှင့် Distance Metrics)

| Term | မြန်မာ ရှင်းလင်းချက် | တွေ့ရသည့်နေရာ |
|---|---|---|
| **K-Nearest Neighbors (KNN)** | Parameter မသင်ဘဲ training set သိမ်းထားကာ query ၏ အနီးဆုံး point K ခုဖြင့် ခန့်မှန်းသော non-parametric algorithm။ | explanation — How KNN works |
| **Euclidean distance (L2)** | `√Σ(ai−bi)²` — မျဉ်းဖြောင့် အကွာအဝေး။ Default metric ဖြစ်ပြီး feature scale ကို အာရုံခံလွယ်သည်။ | explanation — Distance metrics |
| **Manhattan distance (L1)** | `Σ | ai−bi|` — absolute difference များ၏ ပေါင်းလဒ်။ Square မလုပ်သဖြင့် outlier ကို ပိုခံနိုင်ရည်ရှိသည်။ | explanation — Distance metrics |
| **Cosine distance** | `1 − (a·b)/(‖a‖‖b‖)` — vector နှစ်ခုကြား ထောင့်ကို တိုင်းတာပြီး magnitude ကို လျစ်လျူရှုသည်။ Text/embedding အတွက် သင့်တော်သည်။ | explanation — Distance metrics |
| **Minkowski distance** | Parameter p ဖြင့် L1 (p=1), L2 (p=2), Chebyshev (p→∞) ကို generalize လုပ်သော distance။ | explanation — Distance metrics |
| **Majority vote** | Neighbor K ခုထဲမှ အများဆုံးတွေ့ရသော class ကို prediction အဖြစ် ရွေးခြင်း။ | explanation — How KNN works, Exercise 2 |
| **Weighted KNN** | Neighbor တစ်ခုချင်းကို `1/(distance+ε)` ဖြင့် အလေးပေးခြင်း — နီးသော neighbor က ပိုလွှမ်းမိုးသည်။ | explanation — Weighted KNN |
| **Hyperparameter** | Model က မသင်ယူဘဲ လူက သတ်မှတ်ပေးရသော တန်ဖိုး — KNN တွင် K ဖြစ်သည်။ | explanation — Choosing K (02_linear_regression တွင်လည်း ကြည့်) |
| **Overfitting** | Training data ကို လွန်ကဲစွာ ကိုက်ညီအောင် သင်ယူပြီး data အသစ်တွင် ညံ့ဖျင်းခြင်း။ K=1 KNN ၏ ပြဿနာ ဖြစ်သည်။ | explanation — Choosing K (01_what_is_ml တွင်လည်း ကြည့်) |
| **Underfitting** | Model ရိုးရှင်းလွန်း၍ pattern ကို မဖမ်းယူနိုင်ခြင်း။ K=N တွင် majority class သာ ခန့်မှန်းခြင်း ဖြစ်သည်။ | explanation — Choosing K (01_what_is_ml တွင်လည်း ကြည့်) |
| **Curse of dimensionality** | Dimension မြင့်လာလျှင် အကွာအဝေးများ တူညီလာပြီး neighborhood က space အများစုကို လွှမ်းခြုံလာသဖြင့် KNN ထိရောက်မှု ပျောက်ဆုံးခြင်း။ | explanation — Curse of dimensionality |
| **KD-tree** | Feature axis ၏ median ဖြင့် space ကို recursively ပိုင်းခြားသော binary tree။ Dimension နိမ့်လျှင် O(log n) query ရသည်။ | explanation — KD-trees, Figure 2 |
| **Ball tree** | Nested hypersphere များဖြင့် data ပိုင်းခြားသော tree။ Dimension အလတ်စား (~50 အထိ) တွင် KD-tree ထက် ပိုကောင်းသည်။ | explanation — Ball trees |
| **Brute-force search** | Training point တိုင်းသို့ distance တွက်သော ရှာဖွေနည်း။ Query တစ်ခုလျှင် O(n·d) — exact ဖြစ်သော်လည်း data ကြီးလျှင် နှေးသည်။ | explanation — KD-trees |
| **Approximate nearest neighbor (ANN)** | HNSW, IVF, LSH ကဲ့သို့ အနီးဆုံးအစစ်အစား နီးစပ်သော point ကို အလွန်မြန်စွာ ရှာသော နည်းလမ်းများ။ | explanation — Ball trees, နှိုင်းယှဉ်ချက် |
| **Lazy learning** | Training အချိန်တွင် အလုပ်မလုပ်ဘဲ prediction အချိန်တွင် တွက်ချက်မှုအားလုံး လုပ်ခြင်း။ KNN သည် စံနမူနာ ဖြစ်သည်။ | explanation — Lazy vs eager learning |
| **Eager learning** | Training အချိန်တွင် တွက်ချက်မှုကြီးမားစွာ လုပ်ပြီး compact model တည်ဆောက်ခြင်း — SVM, neural network။ | explanation — Lazy vs eager learning |
| **Feature scaling** | Feature များကို နှိုင်းယှဉ်နိုင်သော range သို့ ပြောင်းလဲခြင်း။ Distance-based method များအတွက် မဖြစ်မနေ လိုအပ်သည်။ | explanation — Build It Step 4, Exercise 4 |
| **Standardization (z-score)** | Mean နုတ်ပြီး standard deviation ဖြင့် စားခြင်း — feature တိုင်း mean 0, std 1 ဖြစ်လာသည်။ | explanation — Feature scaling |
| **KNN regression** | Neighbor K ခု၏ target တန်ဖိုးများကို ပျမ်းမျှယူ၍ ခန့်မှန်းခြင်း။ Training range ကျော်၍ extrapolate မလုပ်နိုင်ပေ။ | explanation — KNN for regression |
| **Voronoi diagram** | Point တစ်ခုချင်းစီအတွက် ၎င်းနှင့် အနီးဆုံးဖြစ်သော နယ်မြေများ၏ ပိုင်းခြားပုံ။ K=1 KNN ၏ boundary သည် Voronoi boundary ဖြစ်သည်။ | SOURCE — Key Terms |
| **Machine Learning (စက်သင်ယူမှု)** | Data မှ pattern ကို အလိုအလျောက် သင်ယူသော နည်းပညာ။ | explanation — သမိုင်းနောက်ခံ (03_logistic_regression တွင်လည်း ကြည့်) |

## Module 05 — Naive Bayes (Naive Bayes — Probabilistic Classification)

| Term | မြန်မာ ရှင်းလင်းချက် | တွေ့ရသည့်နေရာ |
|---|---|---|
| **Naive Bayes** | Bayes' theorem ကို feature conditional independence ယူဆချက်ဖြင့် ပေါင်းစပ်ထားသော probabilistic classifier။ | explanation — အခြေခံသဘောတရား |
| **Bayes' theorem** | P(class\ | features) ကို likelihood × prior ÷ evidence ဖြင့် ပြောင်းပြန်တွက်သည့် ဖော်မြူလာ။ | explanation — Bayes' Theorem |
| **Prior** | Feature မတွေ့မီ class ၏ ဖြစ်နိုင်ခြေ P(class)။ Training data ၏ class frequency မှ ရသည်။ | explanation — Bayes' Theorem; lab exercise 1 |
| **Likelihood** | Class ကို သိထားလျှင် ဤ feature များ တွေ့ရနိုင်ခြေ P(features\ | class)။ | explanation — Bayes' Theorem |
| **Posterior** | Feature တွေ့ပြီးနောက် ပြန်လည်မွမ်းမံထားသော class ဖြစ်နိုင်ခြေ P(class\ | features)။ | explanation — Bayes' Theorem |
| **Evidence** | P(features) — class အားလုံးအတွက် တူညီသဖြင့် ranking တွင် လျစ်လျူရှုနိုင်သော term။ | explanation — Bayes' Theorem |
| **Conditional independence** | Class ကို သိလျှင် feature အချင်းချင်း အမှီအခိုကင်းသည်ဟူသော "naive" ယူဆချက်။ Joint probability ကို per-feature probability မြှောက်လဒ်အဖြစ် ခွဲခွင့်ပြုသည်။ | explanation — The Naive Independence Assumption |
| **Generative model** | P(X\ | Y) နှင့် P(Y) ကို သင်ယူပြီး Bayes' theorem ဖြင့် P(Y\|X) ရယူသော model (Naive Bayes)။ | explanation — နည်းလမ်း နှိုင်းယှဉ်ချက် |
| **Discriminative model** | Data ဖြစ်ပေါ်ပုံကို model မလုပ်ဘဲ P(Y\ | X) decision boundary ကို တိုက်ရိုက်သင်ယူသော model (logistic regression)။ | explanation — နည်းလမ်း နှိုင်းယှဉ်ချက် |
| **Multinomial Naive Bayes** | Feature ကို word count အဖြစ် model လုပ်သော variant။ Text classification ၏ ပင်မနည်းလမ်း။ | explanation — Three Variants; lab exercise 4 |
| **Gaussian Naive Bayes** | Continuous feature ကို class အလိုက် mean/variance ရှိ normal distribution အဖြစ် model လုပ်သော variant။ | explanation — Three Variants; lab exercise 2 |
| **Bernoulli Naive Bayes** | Feature ကို ပါ/မပါ binary အဖြစ် model လုပ်သော variant။ Word မပါခြင်းကိုပါ evidence အဖြစ် သုံးသည်။ | explanation — Three Variants; Use It |
| **Laplace smoothing** | Count တိုင်းကို alpha ပေါင်းထည့်ခြင်းဖြင့် zero probability ကို ကာကွယ်သော နည်းလမ်း။ Uniform Dirichlet prior နှင့် ညီမျှသည်။ | explanation — Laplace Smoothing; lab exercise 3 |
| **Log probability** | Probability အစား log P ဖြင့် အလုပ်လုပ်ခြင်း။ မြှောက်ခြင်းကို ပေါင်းခြင်းပြောင်းပြီး underflow ရှောင်သည်။ | explanation — Log-Space Computation; lab အားလုံး |
| **Underflow** | Probability အသေးများစွာ မြှောက်လျှင် floating point တွင် သုညဖြစ်သွားသော ပြဿနာ။ | explanation — Log-Space Computation |
| **Calibration** | Model ၏ ခန့်မှန်း probability သည် အမှန်တကယ် frequency နှင့် ကိုက်ညီမှု။ NB တွင် ညံ့ဖျင်းတတ်သဖြင့် CalibratedClassifierCV သုံးနိုင်သည်။ | explanation — Calibrating NB Probabilities |
| **TF-IDF** | Term Frequency – Inverse Document Frequency။ Common word ကို downweight၊ ခွဲခြားပေးနိုင်သော word ကို upweight လုပ်သော weighting။ | explanation — TF-IDF with Naive Bayes |
| **Bias-variance tradeoff** | Strong prior (high bias, low variance) က data နည်းချိန်တွင် တည်ငြိမ်မှုပေးသည့် သဘောတရား။ NB အောင်မြင်မှု၏ အဓိကရှင်းလင်းချက်။ | explanation — Why It Still Works |

## Module 06 — Decision Trees and Random Forests (Decision Trees နှင့် Random Forests)

| Term | မြန်မာ ရှင်းလင်းချက် | တွေ့ရသည့်နေရာ |
|---|---|---|
| **Decision tree** | Feature space ကို if/else split အစဉ်ဖြင့် rectangular region များခွဲပြီး prediction လုပ်သော model။ Internal node သည် test၊ leaf သည် prediction ဖြစ်သည်။ | explanation — What a decision tree does |
| **Gini impurity** | Node ၏ class distribution အတိုင်း random sample ကို label ပေးလျှင် မှားနိုင်ခြေ။ 1 − Σp_k²။ Pure = 0, binary 50/50 = 0.5။ | explanation — Split criteria; lab exercise 1 |
| **Entropy** | Node အတွင်း မရေရာမှုကို bit ဖြင့် တိုင်းတာခြင်း။ −Σp_k log2(p_k)။ Pure = 0, binary 50/50 = 1.0။ | explanation — Split criteria; lab exercise 1 |
| **Information gain** | Split ပြုလုပ်ပြီးနောက် impurity လျော့ကျမှု။ Parent impurity − child impurity ၏ sample-weighted average။ | explanation — Split criteria; lab exercise 2 |
| **Greedy splitting** | Node တိုင်းတွင် လက်ရှိ အကောင်းဆုံး split ကိုသာ ရွေးသော နည်းလမ်း။ Global optimum အာမမခံသော်လည်း လက်တွေ့တွင် ကောင်းစွာ အလုပ်လုပ်သည်။ | explanation — How splitting works |
| **Pre-pruning** | Max depth, min samples, min gain ကန့်သတ်ချက်များဖြင့် tree ကို စောစီးစွာ ရပ်တန့်စေခြင်း။ | explanation — Stopping conditions; lab exercise 3 |
| **Post-pruning** | Tree အပြည့်ကြီးပြီးမှ validation အထောက်အကူမပြုသော subtree ကို ပြန်ဖြတ်ခြင်း (cost-complexity, reduced error)။ | explanation — Stopping conditions |
| **Variance reduction** | Regression tree ၏ split criterion။ Target variance အများဆုံး လျှော့ချပေးသော split ကို ရွေးသည်။ Leaf prediction သည် mean ဖြစ်သည်။ | explanation — Decision trees for regression |
| **Bagging** | Bootstrap aggregating — replacement ပါသော random sample ပေါ်တွင် model တစ်ခုချင်း train လုပ်ပြီး ပေါင်းစပ်ခြင်း။ Variance လျှော့ချသည်။ | explanation — Random forests |
| **Bootstrap sample** | Original data မှ replacement ပါ၍ ဆွဲထုတ်သော same-size sample။ Row တစ်ခု ထပ်ခါပါနိုင်သည်။ Original ၏ 63% ခန့် ပါဝင်လာသည်။ | explanation — Random forests |
| **Out-of-bag sample** | Bootstrap sample တစ်ခုတွင် မပါဝင်ခဲ့သော original sample များ။ Validation အဖြစ် အသုံးပြုနိုင်သည်။ | explanation — Random forests |
| **Random forest** | Bootstrap sample + split တိုင်းတွင် random feature subset သုံးသော tree များ၏ ensemble။ Majority vote/average ဖြင့် predict သည်။ | explanation — Random forests |
| **Feature randomization** | Split တိုင်းတွင် feature subset ကိုသာ စဉ်းစားခြင်း (classification default √n, regression n/3)။ Tree များကို decorrelate လုပ်သည်။ | explanation — Random forests |
| **Feature importance (MDI)** | Mean Decrease in Impurity — feature တစ်ခု၏ weighted impurity လျှော့ချမှု စုစုပေါင်း။ High-cardinality feature ဘက် biased ဖြစ်တတ်သည်။ | explanation — Feature importance |
| **Permutation importance** | Feature value များကို shuffle လုပ်ပြီး accuracy ကျဆင်းမှုမှ importance တိုင်းတာခြင်း။ MDI ထက် စိတ်ချရသော်လည်း ပိုနှေးသည်။ | explanation — Feature importance |
| **Overfitting** | Training data (noise အပါအဝင်) ကို အလွန်အကျွံ မှတ်သားပြီး data အသစ်တွင် မှားယွင်းခြင်း။ Unlimited-depth tree တွင် ထင်ရှားစွာ တွေ့ရသည်။ | explanation — Stopping conditions; lab exercise 4 (01_what_is_ml တွင်လည်း ကြည့်) |

## Module 07 — Support Vector Machines (Support Vector Machines — Maximum Margin)

| Term | မြန်မာ ရှင်းလင်းချက် | တွေ့ရသည့်နေရာ |
|---|---|---|
| **Support Vector Machine (SVM)** | Class နှစ်ခုကြား margin အကျယ်ဆုံး hyperplane ကို ရှာသည့် classifier။ | Module 07 · ဇာတ်လမ်းအစ |
| **Hyperplane** | `w^T x + b = 0` ဖြင့် ဖော်ပြသော ခွဲခြားမျဉ်း (2D တွင် မျဉ်း၊ dimension မြင့်လျှင် ပြင်ညီ)။ | Module 07 · အခြေခံသဘောတရား |
| **Margin** | Decision boundary မှ အနီးဆုံးအမှတ်များအထိ အကွာအဝေး၏ နှစ်ဆ။ Canonical scale တွင် `2/‖w‖`။ | Module 07 · အခြေခံသဘောတရား |
| **Maximum margin** | ခွဲခြားနိုင်သည့် hyperplane များထဲမှ margin အကျယ်ဆုံးကို ရွေးသည့် နိယာမ။ | Module 07 · ဇာတ်လမ်းအစ |
| **Support vectors** | `y_i(w^T x_i + b) = 1` ဖြစ်နေသော အမှတ်များ။ Boundary ကို ၎င်းတို့သာ ဆုံးဖြတ်သည်။ | Module 07 · အခြေခံသဘောတရား |
| **Geometric margin** | ` | w^T x + b| / ‖w‖` — အမှတ်မှ hyperplane အထိ scale-invariant အကွာအဝေး။ | Module 07 · Exercise 1 |
| **Functional margin** | `y_i(w^T x_i + b)` — sign ဖြင့် မှန်ကန်မှု၊ ပမာဏဖြင့် ယုံကြည်မှု ပြသော score။ | Module 07 · Exercise 2 |
| **Hinge loss** | `max(0, 1 − y f(x))`။ Margin အပြင်ဘက်တွင် သုည၊ အတွင်း၌ linear penalty။ | Module 07 · အခြေခံသဘောတရား |
| **Soft margin** | Slack variable ဖြင့် margin ချိုးဖောက်မှုကို ခွင့်ပြုသော SVM ပုံစံ။ Noise ရှိသော data အတွက်။ | Module 07 · အခြေခံသဘောတရား |
| **Slack variable (ξ_i)** | အမှတ် `i` က margin ကို မည်မျှချိုးဖောက်သည်ကို တိုင်းသော ကိန်း။ | Module 07 · အခြေခံသဘောတရား |
| **C parameter** | Margin width နှင့် error ကြား trade-off။ C ကြီးလျှင် regularization နည်း၍ margin ကျဉ်းသည်။ | Module 07 · Exercise 4 |
| **Subgradient descent** | ချိုးကွေးနေသော (non-differentiable) loss ကို gradient အစား subgradient ဖြင့် ဆင်းသက်သင်ယူခြင်း။ | Module 07 · Exercise 2 |
| **Primal formulation** | `w`, `b` ပေါ်တွင် တိုက်ရိုက် optimize လုပ်သော ပုံစံ။ Epoch တစ်ခုလျှင် `O(n·d)`။ | Module 07 · အခြေခံသဘောတရား |
| **Dual formulation** | Lagrange multiplier `α_i` များဖြင့် ပြန်ရေးသော ပုံစံ။ Dot product သာ ပါဝင်သဖြင့် kernel သုံးနိုင်သည်။ | Module 07 · အခြေခံသဘောတရား |
| **Kernel trick** | High-dimensional feature map ကို တကယ်မတွက်ဘဲ `K(x,z) = phi(x)·phi(z)` ဖြင့် dot product အစားထိုးခြင်း။ | Module 07 · Figure 2 |
| **Linear kernel** | `K(x,z) = x·z`။ Linearly separable data အတွက်။ | Module 07 · အခြေခံသဘောတရား |
| **Polynomial kernel** | `K(x,z) = (x·z + c)^d`။ Feature interaction များကို သင်ယူသည်။ | Module 07 · လက်တွေ့ဥပမာ |
| **RBF kernel** | `K(x,z) = exp(−γ‖x−z‖²)`။ Infinite dimension သို့ map လုပ်ပြီး smooth boundary သင်ယူသည်။ | Module 07 · အခြေခံသဘောတရား |
| **SVR (Support Vector Regression)** | ε-tube အတွင်း loss သုညပေးသော regression ပုံစံ။ Tube အပြင်ဘက်ကိုသာ ဒဏ်ပေးသည်။ | Module 07 · အခြေခံသဘောတရား |
| **Convex optimization** | Local minimum တိုင်း global minimum ဖြစ်သော ပြဿနာအမျိုးအစား။ SVM ၏ QP သည် convex ဖြစ်သည်။ | Module 07 · အခြေခံသဘောတရား |
| **Regularization** | `‖w‖²` penalty ဖြင့် model ရှုပ်ထွေးမှုကို ထိန်းချုပ်ခြင်း။ Overfitting လျော့စေသည်။ | Module 07 · အခြေခံသဘောတရား |
| **Feature scaling** | Feature magnitude များကို ညီမျှအောင် ပြောင်းခြင်း။ SVM တွင် မလုပ်မနေရ လိုအပ်သည်။ | Module 07 · သတိထားရမည့်အချက်များ (04_knn_and_distances တွင်လည်း ကြည့်) |

## Module 08 — Ensemble Methods (Ensemble Methods — Bagging, Boosting, Stacking)

| Term | မြန်မာ ရှင်းလင်းချက် | တွေ့ရသည့်နေရာ |
|---|---|---|
| **Ensemble** | Model များစွာ၏ prediction ကို ပေါင်းစပ်၍ တစ်ခုချင်းထက် ပိုကောင်းသော ရလဒ် ထုတ်သည့် နည်းလမ်း။ | Module 08 · ဇာတ်လမ်းအစ |
| **Weak learner** | Random guess ထက် အနည်းငယ်သာ ပိုမှန်ကန်သော ရိုးရှင်း model (ဥပမာ decision stump)။ | Module 08 · သမိုင်းနောက်ခံ |
| **Strong learner** | Accuracy မြင့်သော model။ Weak learner များကို ပေါင်းစပ်၍ ဖန်တီးနိုင်ကြောင်း Schapire က သက်သေပြခဲ့သည်။ | Module 08 · သမိုင်းနောက်ခံ |
| **Diversity** | Ensemble member များ၏ အမှားပုံစံ မတူညီခြင်း။ ပေါင်းစပ်ခြင်း အကျိုးရှိရန် မဖြစ်မနေ လိုအပ်သည်။ | Module 08 · အခြေခံသဘောတရား |
| **Majority vote** | Classifier များ၏ label vote ထဲမှ အများဆုံးရသော class ကို ရွေးခြင်း။ | Module 08 · အခြေခံသဘောတရား (04_knn_and_distances တွင်လည်း ကြည့်) |
| **Bagging (Bootstrap Aggregating)** | Bootstrap sample များပေါ်တွင် model များစွာ သင်ပြီး average/vote လုပ်ခြင်း။ Variance လျော့သည်။ | Module 08 · Figure 1 |
| **Bootstrap sample** | မူရင်း data မှ အရွယ်အစားတူညီစွာ with replacement ဆွဲထုတ်ထားသော sample။ ~63.2% unique ပါဝင်သည်။ | Module 08 · Exercise 1 (06_decision_trees တွင်လည်း ကြည့်) |
| **Out-of-bag (OOB)** | Bootstrap sample တွင် မပါဝင်သော ~36.8% အမှတ်များ။ အပို holdout မလိုဘဲ validation အဖြစ် သုံးနိုင်သည်။ | Module 08 · အခြေခံသဘောတရား |
| **Random Forest** | Bagging ပေါ်တွင် split တိုင်း၌ feature subset random ရွေးခြင်း ထပ်ထည့်ထားသော tree ensemble။ | Module 08 · Exercise 3 |
| **Feature subsampling** | Split တိုင်းတွင် feature အားလုံးအစား `sqrt(n_features)` ခန့်သာ စဉ်းစားခြင်း။ Tree correlation လျော့စေသည်။ | Module 08 · Exercise 3 |
| **Boosting** | Model များကို အစဉ်လိုက်သင်ပြီး ယခင် model ၏ အမှားများကို နောက် model က ပြင်ခြင်း။ Bias လျော့သည်။ | Module 08 · Figure 2 |
| **Decision stump** | Depth-1 decision tree — split တစ်ခုသာ ပါသော weak learner။ AdaBoost ၏ ပုံမှန် base learner။ | Module 08 · Exercise 4 |
| **AdaBoost (Adaptive Boosting)** | Sample weight ကို အမှားပေါ်မူတည်၍ ပြောင်းလဲပေးသော ပထမဆုံး လက်တွေ့ကျ boosting algorithm (Freund & Schapire, 1995)။ | Module 08 · Exercise 4 |
| **Alpha (model weight)** | `alpha_t = 0.5·ln((1−err_t)/err_t)` — error နည်းသော model သည် vote weight ပိုရသည်။ | Module 08 · အခြေခံသဘောတရား |
| **Gradient Boosting** | Model အသစ်တိုင်းကို လက်ရှိ ensemble ၏ pseudo-residual (negative gradient) ပေါ်တွင် fit လုပ်ခြင်း။ | Module 08 · အခြေခံသဘောတရား |
| **Pseudo-residual** | Loss ၏ negative gradient `r_i`။ Squared loss အတွက် ရိုးရိုး residual `y_i − F(x_i)` ဖြစ်သည်။ | Module 08 · လက်တွေ့ဥပမာ |
| **Learning rate (shrinkage)** | Tree တစ်ခုချင်း၏ contribution ကို လျော့ချသော မြှောက်ဖော်ကိန်း။ ငယ်လျှင် tree ပိုများလိုသော်လည်း generalization ပိုကောင်းသည်။ | Module 08 · အခြေခံသဘောတရား |
| **XGBoost** | Regularization၊ second-order approximation၊ sparsity-aware split တို့ဖြင့် optimize လုပ်ထားသော gradient boosting library။ | Module 08 · အခြေခံသဘောတရား |
| **Stacking (Meta-Learning)** | Base model များ၏ prediction ကို meta-learner ၏ feature အဖြစ် သုံးခြင်း။ Out-of-fold prediction ဖြင့်သာ ထုတ်ရမည်။ | Module 08 · အခြေခံသဘောတရား |
| **Meta-learner** | Base model prediction များကို ပေါင်းစပ်ရန် သင်ယူသော ဒုတိယအဆင့် model။ | Module 08 · အခြေခံသဘောတရား |
| **Hard voting** | Class label များပေါ်တွင် majority vote လုပ်ခြင်း။ | Module 08 · လက်တွေ့ဥပမာ |
| **Soft voting** | Predicted probability များကို average လုပ်ပြီး အမြင့်ဆုံး class ရွေးခြင်း။ Confidence ကို ထည့်သွင်းစဉ်းစားသည်။ | Module 08 · လက်တွေ့ဥပမာ |
| **Variance reduction** | Independent noise များ၏ average variance သည် `σ²/N` ဖြစ်သဖြင့် N များလေ variance ငယ်လေ ဖြစ်ခြင်း။ | Module 08 · Exercise 2 (06_decision_trees တွင်လည်း ကြည့်) |
| **Leakage** | Test အချက်အလက် training ထဲ စိမ့်ဝင်ခြင်း။ Stacking တွင် in-fold meta-feature ထုတ်လျှင် ဖြစ်ပေါ်သည်။ | Module 08 · သတိထားရမည့်အချက်များ |
| **Tabular data** | Row နှင့် column ဇယားပုံစံ data။ Gradient boosting သည် ဤ data အမျိုးအစားတွင် လွှမ်းမိုးထားဆဲ ဖြစ်သည်။ | Module 08 · နည်းလမ်း နှိုင်းယှဉ်ချက် |

## Module 09 — Unsupervised Learning (Unsupervised Learning — Clustering နှင့် Dimensionality Reduction)

| Term | မြန်မာ ရှင်းလင်းချက် | တွေ့ရသည့်နေရာ |
|---|---|---|
| **Unsupervised Learning** | Label မပါသော data မှ structure ကို algorithm ကိုယ်တိုင် ရှာဖွေသည့် သင်ယူမှုပုံစံ | explanation — ဇာတ်လမ်းအစ (01_what_is_ml တွင်လည်း ကြည့်) |
| **Clustering** | ဆင်တူသော point များကို အုပ်စုခွဲခြင်း — အုပ်စုတွင်း ဆင်တူမှုသည် အုပ်စုချင်း ဆင်တူမှုထက် မြင့်ရမည် | explanation — အခြေခံသဘောတရား |
| **Centroid** | Cluster တစ်ခုအတွင်း point အားလုံး၏ mean — K-Means ၏ cluster ကိုယ်စားပြု | explanation — K-Means |
| **Lloyd's algorithm** | Assign နှင့် recompute နှစ်ဆင့်ကို assignment မပြောင်းတော့သည်အထိ ထပ်လုပ်သည့် K-Means နည်းလမ်း | explanation — Figure 2 |
| **Inertia** | Point တိုင်းမှ မိမိ centroid သို့ squared distance ပေါင်းလဒ် — နိမ့်လေ cluster ကျစ်လျစ်လေ | explanation — K-Means, lab exercise_2 |
| **Elbow method** | Inertia vs K မျဉ်းကွေးတွင် ကျဆင်းမှု ရုတ်တရက် နှေးသွားသည့်နေရာဖြင့် K ရွေးခြင်း | explanation — Choosing K |
| **Silhouette score** | (b − a)/max(a, b) — a သည် cluster တွင်း ပျမ်းမျှအကွာအဝေး၊ b သည် အနီးဆုံးအခြား cluster နှင့် အကွာအဝေး | explanation — Choosing K |
| **DBSCAN** | သိပ်သည်းသော ဒေသများကို cluster အဖြစ်ရှာသည့် density-based နည်းလမ်း — eps နှင့် min_samples လိုသည် | explanation — DBSCAN |
| **Core point** | eps အတွင်း point အနည်းဆုံး min_samples ရှိသော DBSCAN point | explanation — DBSCAN |
| **Noise point** | Core လည်းမဟုတ် border လည်းမဟုတ်သော point — label -1 ရပြီး anomaly အဖြစ် ယူဆနိုင်သည် | explanation — DBSCAN, anomaly |
| **Dendrogram** | Hierarchical clustering တွင် cluster များ ပေါင်းစပ်ခဲ့သည့် အစဉ်နှင့် အကွာအဝေးကို ပြသော သစ်ပုံ | explanation — Hierarchical Clustering |
| **Gaussian Mixture Model (GMM)** | Gaussian distribution K ခု၏ mixture ဟု ယူဆပြီး soft assignment ပေးသည့် model | explanation — GMM |
| **EM algorithm** | E-step တွင် membership probability တွက်ပြီး M-step တွင် parameter update လုပ်သည့် iterative နည်းလမ်း | explanation — GMM |
| **PCA** | Variance အများဆုံး ဦးတည်ရာများသို့ project လုပ်၍ dimension လျှော့ချသည့် နည်းလမ်း | explanation — lab exercise_3/4 |
| **Power iteration** | v ← Cv/‖Cv‖ ထပ်ခါလုပ်ခြင်းဖြင့် top eigenvector ကို ချဉ်းကပ်ရှာဖွေခြင်း | lab — exercise_3 |
| **Anomaly** | ပုံမှန် pattern နှင့် မကိုက်ညီသော point — centroid ဝေးမှု၊ noise label၊ low probability ဖြင့် ဖော်ထုတ်သည် | explanation — Anomaly Detection |

## Module 10 — Feature Engineering & Selection (Feature Engineering — Data ကို Model နားလည်အောင်ပြင်ခြင်း)

| Term | မြန်မာ ရှင်းလင်းချက် | တွေ့ရသည့်နေရာ |
|---|---|---|
| **Feature Engineering** | Raw data ကို pattern များ ထင်ရှားစေသော representation အဖြစ် ပြောင်းလဲခြင်း | explanation — ဇာတ်လမ်းအစ |
| **Feature Selection** | Noise သို့မဟုတ် redundancy ထည့်သော feature များကို ဖယ်ထုတ်ခြင်း | explanation — Feature Selection |
| **Standardization** | Mean နုတ်ပြီး standard deviation ဖြင့် စားခြင်း — mean=0, std=1 ဖြစ်စေသည် | explanation — Numerical Features |
| **Min-max scaling** | (x − min)/(max − min) ဖြင့် [0, 1] အတွင်း ပြောင်းခြင်း | explanation — Numerical Features, lab exercise_1 |
| **Log transform** | Right-skewed distribution ကို ဖိသိပ်ပြီး multiplicative ဆက်နွယ်မှုကို additive ဖြစ်စေခြင်း | explanation — Numerical Features |
| **Binning** | Continuous တန်ဖိုးကို category အုပ်စုခွဲခြင်း — equal-width သို့မဟုတ် quantile | explanation — Numerical Features, lab exercise_3 |
| **One-hot encoding** | Category တစ်ခုချင်းအတွက် binary column တစ်ခု ဖန်တီးခြင်း — row တိုင်းတွင် bit တစ်ခုသာ 1 | explanation — Categorical Features (03_logistic_regression တွင်လည်း ကြည့်) |
| **Label encoding** | Category ကို integer သို့ map လုပ်ခြင်း — false ordering ရှိသဖြင့် tree model အတွက်သာ သင့် | explanation — Categorical Features |
| **Target encoding** | Category ကို ထို category ၏ target mean ဖြင့် အစားထိုးခြင်း — smoothing နှင့် leakage ကာကွယ်မှု လိုသည် | explanation — Categorical Features, lab exercise_2 |
| **Data leakage** | Prediction ချိန်တွင် မရနိုင်သော သတင်းအချက်အလက်ကို training တွင် သုံးမိခြင်း — ရလဒ် မှားယွင်းစွာ ကောင်းနေစေသည် | explanation — သတိထားရမည့်အချက်များ |
| **TF-IDF** | Term Frequency × Inverse Document Frequency — corpus အတွင်း ထူးခြားသော စကားလုံးကို weight မြင့်ပေးသည် | explanation — Text Features (05_naive_bayes တွင်လည်း ကြည့်) |
| **Imputation** | Missing value ကို mean/median/mode/constant ကဲ့သို့ ခန့်မှန်းတန်ဖိုးဖြင့် ဖြည့်ခြင်း | explanation — Missing Values, lab exercise_4 |
| **Missing indicator** | "was_this_missing" binary column — missing ဖြစ်ခဲ့ခြင်း ကိုယ်တိုင်က signal ဖြစ်နိုင်သည် | explanation — Missing Values |
| **Feature interaction** | Feature နှစ်ခုနှင့်အထက် ပေါင်းစပ်မှုမှ signal ထုတ်ခြင်း — BMI = weight/height² ကဲ့သို့ | explanation — Feature Interaction |
| **Mutual information** | Feature သိလိုက်ရခြင်းက target ၏ uncertainty ကို မည်မျှ လျှော့ချသည်ကို တိုင်းသည့် filter metric | explanation — Feature Selection |
| **Variance threshold** | Variance သတ်မှတ်ချက်အောက် ငယ်သော (မပြောင်းလဲသော) feature ကို ဖယ်သည့် filter | explanation — Feature Selection |
| **Overfitting** | Training pattern ကို လွန်ကဲစွာ မှတ်သားပြီး data အသစ်တွင် generalize မဖြစ်ခြင်း | explanation — Feature Selection (01_what_is_ml တွင်လည်း ကြည့်) |

## Module 11 — Feature Selection (Feature Selection — အရေးကြီးသော Feature များရွေးခြင်း)

| Term | မြန်မာ ရှင်းလင်းချက် | တွေ့ရသည့်နေရာ |
|---|---|---|
| **Feature selection** | Model အတွက် အမှန်တကယ် အချက်အလက် သယ်ဆောင်သော feature များကိုသာ ရွေးချယ်ခြင်း။ Noise နှင့် redundancy ဖယ်ရှားခြင်း ဖြစ်သည်။ | explanation.md — ဇာတ်လမ်းအစ |
| **Curse of dimensionality** | Feature အရေအတွက် တိုးလာလျှင် feature space ၏ ထုထည် exponential အလိုက် ကြီးလာပြီး data sparse ဖြစ်ကာ pattern ရှာရန် data ပိုလိုလာခြင်း။ | explanation.md — ဇာတ်လမ်းအစ (04_knn_and_distances တွင်လည်း ကြည့်) |
| **Filter method** | Model မပါဘဲ feature တစ်ခုချင်းစီကို statistical measure ဖြင့် score ပေး၍ ရွေးသော နည်းလမ်း။ မြန်သော်လည်း interaction မမြင်။ | explanation.md — အခြေခံသဘောတရား |
| **Wrapper method** | Model ကို ထပ်ခါထပ်ခါ train လုပ်၍ subset ၏ performance ကို score အဖြစ် သုံးသော နည်းလမ်း (RFE, forward selection)။ | explanation.md — အခြေခံသဘောတရား |
| **Embedded method** | Model training အတွင်း၌ပင် feature selection ဖြစ်ပေါ်သော နည်းလမ်း (L1, tree importance)။ | explanation.md — အခြေခံသဘောတရား |
| **Variance threshold** | Column တစ်ခု၏ variance သည် သတ်မှတ် threshold အောက် ရောက်လျှင် ဖယ်ထုတ်ခြင်း။ Near-constant feature အတွက် ပထမ စစ်ထုတ်မှု။ | explanation.md — Variance Threshold; lab exercise 1 (10_feature_engineering တွင်လည်း ကြည့်) |
| **Mutual information** | Feature X ကို သိရခြင်းက target Y အကြောင်း မသေချာမှုကို မည်မျှ လျော့စေသည်ကို တိုင်းသော information measure။ Nonlinear ဆက်နွယ်မှုကို ဖမ်းနိုင်သည်။ | explanation.md — Mutual Information; လက်တွေ့ဥပမာ (10_feature_engineering တွင်လည်း ကြည့်) |
| **Joint probability** | X = x နှင့် Y = y တစ်ပြိုင်နက် ဖြစ်ပေါ်သော probability p(x, y)။ MI တွက်ချက်မှု၏ အခြေခံ။ | explanation.md — Mutual Information |
| **Recursive Feature Elimination (RFE)** | Train, rank, prune ကို ထပ်ခါထပ်ခါ လုပ်၍ အရေးအနည်းဆုံး feature များကို တစ်ဆင့်ချင်း ဖယ်သော wrapper method။ | explanation.md — RFE |
| **L1 (Lasso) regularization** | Loss (ဆုံးရှုံးမှု) ထဲသို့ weight များ၏ absolute value ပေါင်းလဒ်ကို ထည့်၍ weight များကို သုည အတိအကျ ချသော penalty။ | explanation.md — L1 (Lasso) Regularization |
| **Soft-thresholding** | Gradient step ပြီးနောက် `sign(w) · max( | w| − α·lr, 0)` ဖြင့် weight ကို သုညဘက် ဆွဲချသော L1 ၏ proximal update။ | explanation.md — L1 (Lasso) Regularization |
| **Tree-based feature importance** | Split တိုင်း၏ impurity reduction ကို sample အရေအတွက်ဖြင့် weight လုပ်၍ ပေါင်းစည်းထားသော importance score။ High cardinality bias ရှိသည်။ | explanation.md — Tree-Based Feature Importance |
| **Permutation importance** | Feature column ကို shuffle လုပ်ပြီး performance drop တိုင်းသော model-agnostic importance နည်း။ Drop ကြီးလေ အရေးကြီးလေ ဖြစ်သည်။ | explanation.md — Permutation Importance; lab exercise 4 (06_decision_trees တွင်လည်း ကြည့်) |
| **Pearson correlation** | Feature နှစ်ခုကြား linear ဆက်နွယ်မှုကို −1 မှ +1 အတွင်း တိုင်းသော ကိန်း။ Redundancy ဖယ်ရာတွင် သုံးသည်။ | explanation.md — Correlation Filtering; lab exercise 2 |
| **Forward selection** | Feature သုညမှ စ၍ CV score ကို အများဆုံး တိုးစေသော feature ကို တစ်ဆင့်ချင်း ထည့်သော greedy wrapper method။ | explanation.md — Correlation Filtering နှင့် Forward Selection; lab exercise 3 |
| **Cross-validation** | Data ကို fold များခွဲ၍ လှည့်လည် validate လုပ်ပြီး score ပျမ်းမျှယူသော နည်း။ Subset ရွေးချယ်မှု၏ ခိုင်မာမှုကို တိုးစေသည်။ | lab.py — cv_accuracy; Module 12 တွင် အပြည့် (01_what_is_ml တွင်လည်း ကြည့်) |
| **Overfitting** | Training data ၏ noise ကိုပါ မှတ်သား၍ data အသစ်တွင် မမှန်ခြင်း။ Feature များလွန်းခြင်းက ဖြစ်လွယ်စေသည်။ | README.md — ရည်ရွယ်ချက် (01_what_is_ml တွင်လည်း ကြည့်) |
| **Stability selection** | Subsample အကြိမ်ကြိမ်ပေါ်တွင် selection run ပြီး မည်သည့် feature က မည်မျှ မကြာခဏ ရွေးခံရသည်ကို ရေတွက်သော ခိုင်မာမှု စစ်နည်း။ | explanation.md — သတိထားရမည့်အချက်များ |
| **Cardinality bias** | Unique value များသော feature (ဥပမာ ID column) သည် tree importance တွင် အမှန်တကယ်ထက် ပိုအရေးကြီးဟု ပေါ်တတ်သော bias။ | explanation.md — Tree-Based Feature Importance |
| **Selection leakage** | Feature selection ကို test data အပါအဝင် data အားလုံးပေါ်တွင် လုပ်မိခြင်းကြောင့် test score အလွန်အမင်း optimistic ဖြစ်ခြင်း။ | explanation.md — သတိထားရမည့်အချက်များ |

## Module 12 — Model Evaluation (Model Evaluation — Metrics များကိုမှန်ကန်စွာဖတ်ခြင်း)

| Term | မြန်မာ ရှင်းလင်းချက် | တွေ့ရသည့်နေရာ |
|---|---|---|
| **Model evaluation** | Model ၏ အရည်အသွေးကို မမြင်ရသေးသော data ပေါ်တွင် စနစ်တကျ တိုင်းတာခြင်း။ Metric ရွေးချယ်မှုနှင့် split နည်းလမ်း နှစ်ခုလုံး ပါဝင်သည်။ | explanation.md — ဇာတ်လမ်းအစ |
| **Train/validation/test split** | Data ကို သင်ယူရန်၊ hyperparameter ရွေးရန်၊ နောက်ဆုံးစစ်ရန် သုံးပိုင်းခွဲခြင်း။ Test set သည် single-use ဖြစ်သည်။ | explanation.md — အခြေခံသဘောတရား |
| **Cross-validation** | Data ကို fold k ခုခွဲ၍ လှည့်လည် validate လုပ်ပြီး score ပျမ်းမျှယူသော နည်း။ Estimate ကို ပိုတည်ငြိမ်စေသည်။ | explanation.md — K-Fold Cross-Validation; lab exercise 3 (01_what_is_ml တွင်လည်း ကြည့်) |
| **Stratified K-fold** | Fold တိုင်း၌ class အချိုးအစားကို မူရင်း data နှင့် တူညီအောင် ထိန်းသော K-fold ပုံစံ။ Imbalanced data တွင် မဖြစ်မနေ သုံးသင့်သည်။ | explanation.md — K-Fold Cross-Validation; lab exercise 3 |
| **Confusion matrix** | TP, FP, FN, TN လေးကွက်ဖြင့် prediction အမှား/အမှန်ကို ခွဲခြားပြသော table။ Classification metric အားလုံး၏ အခြေခံ။ | explanation.md — Classification Metrics; lab exercise 1 (03_logistic_regression တွင်လည်း ကြည့်) |
| **Accuracy** | ခန့်မှန်းချက် အားလုံးထဲမှ မှန်သော အချိုး (TP+TN)/total။ Class မညီမျှလျှင် လှည့်စားနိုင်သည်။ | explanation.md — Classification Metrics; lab exercise 1 |
| **Precision** | Positive ဟု ခန့်မှန်းသမျှထဲမှ အမှန်တကယ် positive ဖြစ်သော အချိုး TP/(TP+FP)။ False positive ကုန်ကျစရိတ် မြင့်သောအခါ သုံးသည်။ | explanation.md — Classification Metrics; lab exercise 1 (01_what_is_ml တွင်လည်း ကြည့်) |
| **Recall** | အမှန်တကယ် positive အားလုံးထဲမှ မိသော အချိုး TP/(TP+FN)။ False negative ကုန်ကျစရိတ် မြင့်သောအခါ သုံးသည်။ | explanation.md — Classification Metrics; lab exercise 1 (01_what_is_ml တွင်လည်း ကြည့်) |
| **F1 score** | Precision နှင့် recall ၏ harmonic mean 2PR/(P+R)။ တစ်ဖက်သတ် နိမ့်မှုကို ပြစ်ဒဏ်ပေးသည်။ | explanation.md — Classification Metrics; lab exercise 1 (03_logistic_regression တွင်လည်း ကြည့်) |
| **AUC-ROC** | ROC curve (TPR vs FPR) အောက်ခံ ဧရိယာ။ Positive ကို negative ထက် score ပိုပေးနိုင်မည့် probability ဟု အဓိပ္ပာယ်ဖွင့်နိုင်သည်။ 0.5 = random, 1.0 = perfect။ | explanation.md — AUC-ROC; lab exercise 2 |
| **Mann–Whitney U** | Rank ပေါင်းလဒ်အခြေခံ statistic။ AUC-ROC ၏ rank-based တွက်နည်းနှင့် သင်္ချာအရ တူညီသည်။ Tied pair ကို 0.5 credit ပေးသည်။ | explanation.md — AUC-ROC; lab exercise 2 |
| **PR-AUC (average precision)** | Precision–recall curve ၏ ဧရိယာ Σ(R_n − R_{n−1})·P_n။ Imbalanced data တွင် ROC ထက် ပိုရိုးသားသည်။ Random baseline သည် positive prevalence ဖြစ်သည်။ | explanation.md — နည်းလမ်းနှိုင်းယှဉ်ချက်; lab exercise 4 |
| **Imbalanced Data** | Class အချိုးအစား မညီမျှခြင်း (ဥပမာ fraud 1%)။ Accuracy နှင့် ROC-AUC ကို လှည့်စားနိုင်သဖြင့် PR-AUC/recall သုံးရမည်။ | explanation.md — ဇာတ်လမ်းအစ; lab exercise 4 (03_logistic_regression တွင်လည်း ကြည့်) |
| **MSE / RMSE** | Squared error ပျမ်းမျှနှင့် ၎င်း၏ square root။ Error ကြီးကို quadratic ပြစ်ဒဏ်ပေးသဖြင့် outlier အာရုံခံသည်။ RMSE သည် target နှင့် unit တူသည်။ | explanation.md — Regression Metrics |
| **MAE** | Absolute error ပျမ်းမျှ။ Error အားလုံးကို linear သဘောထားသဖြင့် outlier ပိုခံနိုင်သည်။ | explanation.md — Regression Metrics |
| **R-squared** | 1 − SS_res/SS_tot။ Model ရှင်းပြနိုင်သော variance အချိုး။ 0 ဆိုလျှင် ပျမ်းမျှခန့်မှန်းခြင်းနှင့် တူ၊ အနုတ်ဆိုလျှင် ၎င်းထက် ဆိုး။ | explanation.md — Regression Metrics |
| **Learning curve** | Training set size အလိုက် train/validation score ဆွဲထားသော curve။ High bias/high variance ရောဂါရှာဖွေရာတွင် သုံးသည်။ | explanation.md — Learning Curves |
| **High bias (underfitting)** | Train/validation score နှစ်ခုလုံး နိမ့်သော တန်ဖိုး၌ စုဆုံခြင်း။ Model capacity မလုံလောက် — data ထပ်ထည့်ခြင်းက မကူညီ။ | explanation.md — Learning Curves |
| **High variance (overfitting)** | Training score မြင့်ပြီး validation score နိမ့်ကာ gap ကြီးခြင်း။ Training data ၏ noise ကိုပါ မှတ်သားထားခြင်း။ | explanation.md — Learning Curves |
| **Data leakage** | Test set ၏ အချက်အလက် training ထဲသို့ စိမ့်ဝင်ခြင်း (split မီ scaler fit၊ target-derived feature၊ အနာဂတ် data)။ Score ကို အလွန်အမင်း optimistic ဖြစ်စေသည်။ | explanation.md — သတိထားရမည့်အချက်များ (10_feature_engineering တွင်လည်း ကြည့်) |
| **Test set contamination** | Test set ကို ထပ်ခါထပ်ခါ ကြည့်ပြီး model ပြင်ခြင်းကြောင့် test set ပေါ်တွင် overfit ဖြစ်လာခြင်း။ | explanation.md — Train, Validation, Test |
| **Validation curve** | Hyperparameter အလိုက် train/validation score ဆွဲထားသော curve။ Validation score အမြင့်ဆုံးနေရာသည် optimal hyperparameter ဖြစ်သည်။ | explanation.md — Validation Curves |

## Module 13 — Bias-Variance Tradeoff (Bias-Variance Tradeoff — Overfitting နှင့် Underfitting)

| Term | မြန်မာ ရှင်းလင်းချက် | တွေ့ရသည့်နေရာ |
|---|---|---|
| **Bias** | Model ၏ ပျမ်းမျှ prediction နှင့် အမှန်တကယ်တန်ဖိုးကြား စနစ်တကျ ကွာဟမှု။ Model too simple ဖြစ်လျှင် မြင့်တက်သည်။ | explanation — Bias: Systematic Error (02_linear_regression တွင်လည်း ကြည့်) |
| **Variance** | Training set ပြောင်းလဲလျှင် prediction မည်မျှ ပြောင်းလဲသည်ကို တိုင်းတာသော အာရုံခံနိုင်မှု။ Model too complex ဖြစ်လျှင် မြင့်တက်သည်။ | explanation — Variance: Sensitivity to Training Data |
| **Irreducible Noise** | Data-generating process ကိုယ်တိုင်၏ ကျပန်းမှု ($\sigma^2$)။ မည်သည့် model မျှ မဖယ်ရှားနိုင်ပါ။ | explanation — The Decomposition |
| **Bias-Variance Decomposition** | Squared loss အောက်တွင် expected error ကို bias² + variance + noise ဟူ၍ တိတိကျကျ ခွဲခြားခြင်း။ | explanation — The Decomposition; lab exercise_1 |
| **Underfitting** | Model က training data ပေါ်တွင်ပင် pattern ကို မမိခြင်း။ High bias ၏ လက္ခဏာ ဖြစ်သည်။ | explanation — Bias; lab exercise_2 (01_what_is_ml တွင်လည်း ကြည့်) |
| **Overfitting** | Training data ရှိ noise ကိုပါ အလွတ်ကျက်၍ data အသစ်ပေါ်တွင် မအောင်မြင်ခြင်း။ High variance ၏ လက္ခဏာ ဖြစ်သည်။ | explanation — Variance; lab exercise_2 (01_what_is_ml တွင်လည်း ကြည့်) |
| **Model Complexity** | Model က မည်မျှ ကွေးညွတ်နိုင်သော pattern ကို fit လုပ်နိုင်သည်ဆိုသည့် capacity။ Degree, depth, layer အရေအတွက်ဖြင့် ထိန်းသည်။ | explanation — Model Complexity vs Error |
| **Regularization** | Variance လျှော့ရန် bias ကို တမင်တိုးပေးသော ကန့်သတ်မှု။ Lambda, dropout rate, epoch ဖြင့် ထိန်းသည်။ | explanation — Regularization as Bias-Variance Control (07_support_vector_machines တွင်လည်း ကြည့်) |
| **Ridge (L2)** | Weight အားလုံးကို သုညဘက် ကျုံ့စေသော squared penalty။ Feature အားလုံး ဆက်ထားသည်။ | explanation — Regularization; lab exercise_3 |
| **Lasso (L1)** | Weight အချို့ကို သုည အတိအကျ ဖြစ်စေပြီး feature selection လုပ်ပေးသော absolute penalty။ | explanation — Regularization |
| **Dropout** | Training အတွင်း neuron များကို ကျပန်းပိတ်၍ redundant representation ဖြစ်စေသော regularizer။ | explanation — Regularization |
| **Early Stopping** | Validation performance မတိုးတော့လျှင် training ကို စောစော ရပ်တန့်ခြင်း။ | explanation — Regularization; Module 14 |
| **Double Descent** | Interpolation threshold ကျော်လွန်ပြီးနောက် test error ထပ်မံ ကျဆင်းသော ခေတ်သစ် ဖြစ်စဉ်။ | explanation — Double Descent |
| **Interpolation Threshold** | Model parameter အရေအတွက်က training data ကို perfect fit လုပ်နိုင်လောက်အောင် ရောက်သည့်နေရာ ($p \sim n$)။ Variance ထိပ်ဆုံးရောက်သည်။ | explanation — Double Descent |
| **Bagging** | Bootstrap sample များပေါ်တွင် model များစွာ train ပြီး prediction ပျမ်းမျှယူခြင်း။ Variance လျှော့သည်။ | explanation — Ensemble Methods (06_decision_trees တွင်လည်း ကြည့်) |
| **Boosting** | Model များကို အစဉ်လိုက် တည်ဆောက်ပြီး ယခင် error များအပေါ် အာရုံစိုက်ခြင်း။ Bias လျှော့သည်။ | explanation — Ensemble Methods (08_ensemble_methods တွင်လည်း ကြည့်) |
| **Learning Curve** | Training set size အလိုက် train/validation error ကို ပြသော curve။ Data ပိုလိုသလား ဖြေပေးသည်။ | explanation — Learning Curves; lab exercise_4 |
| **Validation Curve** | Complexity parameter အလိုက် train/validation error ကို ပြသော curve။ Model ပြောင်းသင့်သလား ဖြေပေးသည်။ | explanation — How to Generate Learning Curves |
| **Bootstrap Sample** | မူရင်း data မှ ပြန်ထည့်ခွင့်ဖြင့် (with replacement) ဆွဲယူထားသော sample။ | explanation — Build It Step 2 |
| **Sweet Spot** | Bias နှင့် variance ချိန်ခွင်လျှာညီ၍ total error အနိမ့်ဆုံး ဖြစ်သော complexity အမှတ်။ | explanation — Model Complexity vs Error |

## Module 14 — Hyperparameter Tuning (Hyperparameter Tuning — Grid, Random, Bayesian)

| Term | မြန်မာ ရှင်းလင်းချက် | တွေ့ရသည့်နေရာ |
|---|---|---|
| **Hyperparameter** | Training မစမီ ကိုယ်တိုင် သတ်မှတ်ရသော knob (learning rate, k, max depth)။ Model က data မှ သင်ယူသော parameter နှင့် မတူပါ။ | explanation — Parameters vs Hyperparameters (02_linear_regression တွင်လည်း ကြည့်) |
| **Parameter** | Training အတွင်း data မှ သင်ယူရရှိသော တန်ဖိုး (weight, bias, split threshold)။ | explanation — Parameters vs Hyperparameters |
| **Grid Search** | သတ်မှတ်ထားသော value များ၏ combination တိုင်းကို exhaustive evaluate လုပ်သော ရှာဖွေနည်း။ Dimension တိုးလျှင် cost exponential တိုးသည်။ | explanation — Grid Search; lab exercise_1 |
| **Random Search** | Hyperparameter distribution များမှ ကျပန်း sample ယူပြီး budget အတွင်း evaluate လုပ်သော နည်း။ အရေးကြီး dimension ကို ပိုသိပ်သည်းစွာ ဖုံးအုပ်သည်။ | explanation — Random Search; lab exercise_2 |
| **Bayesian Optimization** | ယခင် evaluation များပေါ်တွင် surrogate model fit လုပ်ပြီး acquisition function ဖြင့် နောက် point ရွေးသော sample-efficient ရှာဖွေနည်း။ | explanation — Bayesian Optimization, Figure 1 |
| **Surrogate Model** | ဈေးကြီးသော objective function ကို ဈေးသက်သာစွာ ခန့်မှန်းပေးသော model (များသောအားဖြင့် Gaussian process)။ Prediction နှင့် uncertainty နှစ်ခုလုံး ပေးသည်။ | explanation — Bayesian Optimization |
| **Acquisition Function** | Exploitation နှင့် exploration ချိန်ခွင်လျှာညှိပြီး နောက် evaluate လုပ်ရမည့် point ဆုံးဖြတ်သော function (EI, UCB, PI)။ | explanation — Bayesian Optimization |
| **Expected Improvement (EI)** | လက်ရှိ အကောင်းဆုံးထက် မည်မျှ တိုးတက်မည်ကို မျှော်လင့်နိုင်သည်ကို တိုင်းတာသော acquisition function။ | explanation — Bayesian Optimization; Build It Step 3 |
| **Early Stopping** | Validation metric တိုးတက်မှု ရပ်သွားလျှင် training ကို စောစော ရပ်တန့်ခြင်း။ n_estimators / epochs tune လုပ်မည့်အစား သုံးသင့်သည်။ | explanation — Early Stopping; lab exercise_3 (13_bias_variance တွင်လည်း ကြည့်) |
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

## Module 15 — Handling Imbalanced Data (Imbalanced Data — ရှားပါးသော Class ကိုကိုင်တွယ်ခြင်း)

| Term | မြန်မာ ရှင်းလင်းချက် | တွေ့ရသည့်နေရာ |
|---|---|---|
| **Imbalanced Data** | Class အချိုးအစား မညီမျှသော ဒေတာ — class တစ်ခုက အခြား class ထက် အဆများစွာ ပိုများခြင်း။ | explanation — ဇာတ်လမ်းအစ၊ အခြေခံသဘောတရား (03_logistic_regression တွင်လည်း ကြည့်) |
| **Majority class** | Sample အရေအတွက် အများဆုံး class — များသောအားဖြင့် "normal" ဖြစ်သော class။ | explanation — အခြေခံသဘောတရား |
| **Minority class** | Sample နည်းပါးသော်လည်း များသောအားဖြင့် ပိုအရေးကြီးသော class (ဥပမာ fraud)။ | explanation — အခြေခံသဘောတရား |
| **Precision** | Positive ဟု flag လုပ်သမျှထဲမှ အမှန်တကယ် positive ဖြစ်သည့် အချိုး — TP / (TP + FP)။ | explanation — Better Metrics၊ quiz (01_what_is_ml တွင်လည်း ကြည့်) |
| **Recall** | အမှန်တကယ် positive အားလုံးထဲမှ ဖမ်းမိသည့် အချိုး — TP / (TP + FN)။ | explanation — Better Metrics၊ lab exercise 1 (01_what_is_ml တွင်လည်း ကြည့်) |
| **F1 Score** | Precision နှင့် recall ၏ harmonic mean — နှစ်ခု မညီမျှလျှင် ပြင်းထန်စွာ အပြစ်ပေးသည်။ | explanation — Better Metrics |
| **F-beta Score** | β ဖြင့် precision/recall အလေးထားမှုကို ချိန်ညှီနိုင်သော metric — β > 1 လျှင် recall ပိုအရေးကြီး။ | explanation — Better Metrics |
| **AUPRC** | Precision-recall curve အောက်ရှိ ဧရိယာ — imbalanced ဒေတာတွင် ROC-AUC ထက် ပိုအသုံးဝင်သည်။ | explanation — Better Metrics၊ AI Connection |
| **Matthews Correlation Coefficient (MCC)** | Class နှစ်ခုလုံးတွင် ကောင်းမှ မြင့်သော balanced metric — −၁ မှ +၁ အထိ။ | explanation — Better Metrics |
| **SMOTE** | Synthetic Minority Oversampling Technique — minority point များကြား interpolation ဖြင့် sample အသစ် ဖန်တီးသည့် နည်း။ | explanation — SMOTE၊ lab exercise 2 |
| **Random oversampling** | Minority sample များကို ပွားယူ၍ class balance ညှိသည့် နည်း — overfitting risk ရှိသည်။ | explanation — နည်းလမ်း နှိုင်းယှဉ်ချက် |
| **Random undersampling** | Majority sample များကို ဖယ်ထုတ်၍ balance ညှိသည့် နည်း — information loss ရှိသည်။ | explanation — နည်းလမ်း နှိုင်းယှဉ်ချက် |
| **Class weights** | Class အလိုက် loss ကို မြှောက်သော weight — minority အမှားကို ပိုကြီးသော Loss ဖြစ်စေသည်။ | explanation — Class Weights၊ lab exercise 1 |
| **Threshold tuning** | Probability cutoff ကို 0.5 မှ ရွှေ့၍ metric (သို့) cost အကောင်းဆုံး ဖြစ်အောင် ညှိခြင်း။ | explanation — Threshold Tuning၊ lab exercise 3 |
| **Cost-sensitive learning** | အမှားတစ်မျိုးချင်း၏ လက်တွေ့ ကုန်ကျစရိတ် (C_FN, C_FP) ကို objective တွင် ထည့်သွင်းခြင်း။ | explanation — Cost-Sensitive Learning၊ lab exercise 3 |
| **Stratified sampling** | Class တစ်ခုချင်းမှ အချိုးကျ ခွဲထုတ်၍ train/test တွင် class ratio ထိန်းသည့် split နည်း။ | explanation — သတိထားရမည့်အချက်များ၊ lab exercise 4 |
| **Overfitting** | Training ဒေတာကို လွန်ကဲစွာ မှတ်သားပြီး ဒေတာအသစ်တွင် ကျရှုံးခြင်း — duplicate oversampling က တိုးစေသည်။ | explanation — SMOTE (01_what_is_ml တွင်လည်း ကြည့်) |
| **Confusion matrix** | TP, TN, FP, FN လေးကွက်ဖြင့် ခန့်မှန်းမှုကို အမှန်တကယ် label နှင့် တိုက်ပြသော ဇယား။ | explanation — Accuracy ကျရှုံးရသည့် အကြောင်းရင်း (03_logistic_regression တွင်လည်း ကြည့်) |
| **Leakage** | Test ဒေတာ၏ အချက်အလက် training ထဲ စိမ့်ဝင်ခြင်း — split မတိုင်မီ resample လုပ်လျှင် ဖြစ်သည်။ | explanation — သတိထားရမည့်အချက်များ (08_ensemble_methods တွင်လည်း ကြည့်) |

## Module 16 — Anomaly Detection (Anomaly Detection — ပုံမှန်မဟုတ်သည်ကိုရှာခြင်း)

| Term | မြန်မာ ရှင်းလင်းချက် | တွေ့ရသည့်နေရာ |
|---|---|---|
| **Anomaly Detection** | ပုံမှန်မဟုတ်သော ဒေတာကို ရှာဖွေခြင်း — normal distribution ကို model လုပ်ပြီး သွေဖည်မှုကို flag လုပ်သည်။ | explanation — ဇာတ်လမ်းအစ၊ README |
| **Point anomaly** | Context မရွေး ထူးဆန်းသော data point တစ်ခု (ဥပမာ အပူချိန် ၅၀၀ degrees)။ | explanation — Anomaly အမျိုးအစားများ၊ Figure 1 |
| **Contextual anomaly** | တန်ဖိုးတူသော်လည်း အချိန်/နေရာ context ကြောင့် ထူးဆန်းသော point (ဆောင်းရာသီတွင် ၉၀ degrees)။ | explanation — Anomaly အမျိုးအစားများ |
| **Collective anomaly** | တစ်ခုချင်း ပုံမှန်ဖြစ်နိုင်သော်လည်း အစုအဖွဲ့အနေဖြင့် ထူးဆန်းသော sequence (login failure ၅၀ ကြိမ်)။ | explanation — Anomaly အမျိုးအစားများ၊ AI Connection |
| **Z-score** | (x − mean) / std — point တစ်ခုသည် ပျမ်းမျှမှ standard deviation မည်မျှ ဝေးသည်ကို တိုင်းသည်။ | explanation — Z-Score Method၊ lab exercise 1 |
| **IQR (Interquartile Range)** | Q3 − Q1 — ဒေတာ၏ အလယ် ၅၀ ရာခိုင်နှုန်း ပျံ့နှံ့မှု။ Extreme value ၏ သြဇာ မခံရပါ။ | explanation — IQR Method၊ lab exercise 1 |
| **Masking effect** | Training ဒေတာထဲ outlier ပါလျှင် mean/std ပျက်ပြီး detector က ၎င်းတို့ကို မဖမ်းနိုင်တော့ခြင်း။ | explanation — လက်တွေ့ဥပမာ၊ သတိထားရမည့်အချက်များ |
| **Isolation Forest** | Random split ဖြင့် point များကို သီးခြားခွဲထုတ်ပြီး path length တိုသော point ကို anomaly ဟု score ပေးသည့် နည်း။ | explanation — Isolation Forest၊ Figure 2၊ lab exercise 2 |
| **Path length** | Isolation tree တစ်ခုတွင် root မှ point သီးခြားဖြစ်သည်အထိ ကျော်ဖြတ်ရသော split အရေအတွက်။ | explanation — Isolation Forest၊ lab exercise 2 |
| **Contamination** | မျှော်မှန်း anomaly အချိုး — continuous score ကို binary prediction အဖြစ် ပြောင်းသော threshold သတ်မှတ်ရန်သာ သုံးသည်။ | explanation — Use It |
| **Local Outlier Factor (LOF)** | Point ၏ local density ကို အိမ်နီးချင်းများ၏ density နှင့် နှိုင်းယှဉ်သော ratio — 1 နီးလျှင် normal၊ မြင့်လျှင် local anomaly။ | explanation — LOF၊ lab exercise 3 |
| **Local reachability density (lrd)** | k-nearest neighbors ၏ reachability distance ပျမ်းမျှ၏ ပြောင်းပြန် — ပတ်ဝန်းကျင် သိပ်သည်းမှု အတိုင်းအတာ။ | explanation — LOF၊ lab exercise 3 |
| **Reachability distance** | max(k_distance(b), dist(a, b)) — neighbor ၏ k-distance အောက် မဆင်းစေဘဲ density estimate ကို တည်ငြိမ်စေသည်။ | explanation — LOF၊ lab exercise 3 |
| **One-Class SVM** | Kernel trick ဖြင့် normal ဒေတာကို ဝန်းရံသော boundary ကို fit လုပ်သည့် unsupervised detector။ | explanation — Use It |
| **Autoencoder** | Normal ဒေတာကို compress/reconstruct လုပ်တတ်အောင် သင်ပြီး reconstruction error မြင့်လျှင် anomaly ဟု flag လုပ်သည့် network။ | explanation — Use It |
| **Rolling window** | အတိတ် point အရေအတွက် သတ်မှတ်ချက်ဖြင့် ရွှေ့လျားတွက်သော mean/std — time-series spike detection ၏ အခြေခံ။ | explanation — Pipeline၊ lab exercise 4 |
| **Precision@k** | Top k flag ထဲမှ အမှန်တကယ် anomaly ဖြစ်သည့် အချိုး — label နည်းသော evaluation အတွက် သင့်တော်သည်။ | explanation — သတိထားရမည့်အချက်များ |
| **Alert fatigue** | False alarm များလျှင် operator များ အာရုံစိုက်မှု ရပ်တန့်သွားခြင်း — threshold ကို ယုံကြည်မှုနှင့် ချိန်ညှီရသည်။ | explanation — သတိထားရမည့်အချက်များ |

## Module 17 — Time Series Fundamentals (Time Series — အချိန်အလိုက် Data ကို Model လုပ်ခြင်း)

| Term | မြန်မာ ရှင်းလင်းချက် | တွေ့ရသည့်နေရာ |
|---|---|---|
| **Time Series** | အချိန်အစဉ်လိုက် မှတ်တမ်းတင်ထားသော တန်ဖိုးများ၏ sequence။ အစဉ်သည် signal ၏ အစိတ်အပိုင်း ဖြစ်သည်။ | explanation — အခြေခံသဘောတရား |
| **i.i.d.** | Independent and identically distributed — sample တိုင်း လွတ်လပ်ပြီး distribution တူညီခြင်း။ Time series က ဤယူဆချက်ကို ချိုးဖောက်သည်။ | explanation — What Makes Time Series Different |
| **Trend** | Series ၏ ရေရှည် ဦးတည်ချက် — တက်ခြင်း၊ ကျခြင်း၊ ပြားခြင်း။ | explanation — Components; lab exercise_4 |
| **Seasonality** | ပုံသေ အချိန်အခြား (နေ့၊ အပတ်၊ နှစ်) တွင် ထပ်ခါထပ်ခါ ဖြစ်ပေါ်သော pattern။ | explanation — Components; lab exercise_1, exercise_4 |
| **Residual** | Trend နှင့် seasonality ဖယ်ပြီးနောက် ကျန်သည့် ကျပန်းအတက်အကျ။ | explanation — Components; lab exercise_4 (02_linear_regression တွင်လည်း ကြည့်) |
| **Stationarity** | Mean, variance, autocorrelation တို့ အချိန်နှင့်အမျှ မပြောင်းလဲခြင်း။ Forecasting နည်းလမ်း အများစု၏ ယူဆချက်။ | explanation — Stationarity |
| **Differencing** | `value[t] - value[t-1]` တွက်၍ trend ဖယ်ရှားကာ stationarity ရယူခြင်း။ | explanation — Stationarity |
| **Autocorrelation (ACF)** | Series တစ်ခုသည် ၎င်း၏ lagged copy နှင့် မည်မျှ correlate ဖြစ်ကြောင်း lag အလိုက် တိုင်းတာခြင်း။ | explanation — Autocorrelation |
| **PACF** | Partial autocorrelation — ကြားခံ lag များ၏ သွယ်ဝိုက်သက်ရောက်မှု ဖယ်ပြီး တိုက်ရိုက် correlation ကိုသာ တိုင်းခြင်း။ | explanation — Autocorrelation |
| **Lag Features** | `y[t-1], y[t-2], …` ကဲ့သို့ အတိတ်တန်ဖိုးများကို feature အဖြစ် သုံး၍ `y[t]` ကို ခန့်မှန်းခြင်း။ | explanation — Lag Features; လက်တွေ့ဥပမာ |
| **Walk-Forward Validation** | Training data သည် အမြဲ test data ထက် အချိန်အရ အရင်ဖြစ်သော evaluation နည်းလမ်း။ Future leakage ကို တားဆီးသည်။ | explanation — Walk-Forward Validation |
| **Expanding Window** | Fold တိုင်းတွင် training set ကြီးထွားလာသော walk-forward ပုံစံ — history အားလုံး သုံးသည်။ | explanation — Walk-Forward Validation |
| **Sliding Window** | ပုံသေအရွယ် training window ကို ရှေ့ရွှေ့သော walk-forward ပုံစံ — အဟောင်း data ကို မေ့သည်။ | explanation — Walk-Forward Validation |
| **ARIMA** | AutoRegressive Integrated Moving Average — အတိတ်တန်ဖိုး (AR)၊ differencing (I)၊ အတိတ် error (MA) ပေါင်းစပ် model။ | explanation — ARIMA Intuition |
| **Persistence (Naive Baseline)** | နောက်တန်ဖိုးသည် လက်ရှိတန်ဖိုးနှင့် တူသည်ဟု ခန့်မှန်းသော အရိုးရှင်းဆုံး baseline။ | explanation — သတိထားရမည့်အချက်များ; lab exercise_1 |
| **Seasonal Naive** | ယနေ့တန်ဖိုးသည် ပြီးခဲ့သည့် cycle ၏ တူညီနေ့နှင့် တူသည်ဟု ခန့်မှန်းသော baseline။ | lab exercise_1 |
| **Simple Exponential Smoothing (SES)** | `s_t = alpha*y_t + (1-alpha)*s_{t-1}` ဖြင့် အတိတ်ကို exponentially လျော့ကျသော Weight ဖြင့် ပေါင်းစပ်ခြင်း။ | lab exercise_2 |
| **MAE** | Mean Absolute Error — absolute error များ၏ ပျမ်းမျှ။ မူရင်း unit ဖြင့် နားလည်လွယ်သည်။ | explanation — Evaluation; lab exercise_1–3 (12_model_evaluation တွင်လည်း ကြည့်) |
| **RMSE** | Root Mean Squared Error — error ကြီးများကို ပိုပြစ်ဒဏ်ပေးသော metric။ | explanation — သတိထားရမည့်အချက်များ |
| **MAPE** | Mean Absolute Percentage Error — scale-independent ဖြစ်သော်လည်း true value သုညတွင် undefined ဖြစ်သည်။ | explanation — သတိထားရမည့်အချက်များ |
| **Data Leakage** | Test set သို့မဟုတ် အနာဂတ် data ၏ အချက်အလက် training ထဲ ရောက်သွားခြင်း — performance ကို လွန်ကဲစွာ ပြသည်။ | explanation — Walk-Forward; lab exercise_3 (01_what_is_ml တွင်လည်း ကြည့်) |
| **Regime Change** | Series ၏ အပြုအမူ ရုတ်တရက် ပြောင်းလဲခြင်း (ဥပမာ pandemic ကြောင့်)။ အဟောင်း data ဖြင့် train လုပ်ထားသော model ကို ထိခိုက်စေသည်။ | explanation — သတိထားရမည့်အချက်များ; lab exercise_3 |

## Module 18 — ML Pipelines (ML Pipelines — Reproducible Training လမ်းကြောင်း)

| Term | မြန်မာ ရှင်းလင်းချက် | တွေ့ရသည့်နေရာ |
|---|---|---|
| **Pipeline** | Data transformation များ၏ ordered sequence နှင့် model ကို object တစ်ခုအဖြစ် ချိတ်ဆက်ထားခြင်း။ Fit တစ်ကြိမ်၊ transform အမြဲတူညီ။ | explanation — What a Pipeline Is; lab exercise_1 |
| **Data Leakage** | Test set သို့မဟုတ် အနာဂတ် data ၏ အချက်အလက် training ထဲ ရောက်ခြင်း — performance estimate ကို ဖောင်းပွစေသည်။ | explanation — Data Leakage; lab exercise_3 (01_what_is_ml တွင်လည်း ကြည့်) |
| **fit / transform contract** | `fit` က training data မှ parameter သင်ယူခြင်း၊ `transform` က ထို parameter ဖြင့်သာ ပြောင်းလဲခြင်း။ Predict တွင် refit မလုပ်ရ။ | explanation — sklearn Pipeline; lab exercise_1 |
| **StandardScaler** | Column တိုင်းကို `(v - mean) / std` ဖြင့် standardize လုပ်သော transformer။ Mean/std ကို train မှသာ ယူရမည်။ | lab exercise_1, exercise_2 |
| **ColumnTransformer** | Column subset အလိုက် မတူညီသော preprocessing pipeline သုံးပြီး ရလဒ်များ ပေါင်းစပ်သော component။ | explanation — ColumnTransformer; lab exercise_2 |
| **One-Hot Encoding** | Categorical တန်ဖိုးတိုင်းအတွက် 0/1 column တစ်ခုစီ ဖန်တီးခြင်း။ Unknown category ကို zero vector ဖြင့် ကိုင်တွယ်နိုင်သည်။ | explanation — ColumnTransformer; lab exercise_2 |
| **handle_unknown="ignore"** | OneHotEncoder ၏ setting — မမြင်ဖူးသော category ပေါ်လျှင် crash မဖြစ်ဘဲ zero vector ထုတ်ခြင်း။ | explanation — ColumnTransformer; lab exercise_2 |
| **Target Encoding** | Categorical group တိုင်းကို ထို group ၏ target ပျမ်းမျှဖြင့် အစားထိုးခြင်း။ Fit-on-all လုပ်လျှင် leakage အလွန်ကြီးသည်။ | lab exercise_3 |
| **Cross-Validation** | Data ကို fold များခွဲ၍ fold တိုင်းတွင် train/test အလှည့်ကျ စမ်းသပ်ခြင်း။ Pipeline ကို fold တိုင်း သီးခြား fit လုပ်ရမည်။ | explanation — sklearn Pipeline; lab exercise_3 |
| **Experiment Tracking** | Run တိုင်း၏ parameters, metrics, artifacts, code version ကို မှတ်တမ်းတင်ခြင်း (MLflow, wandb)။ | explanation — Experiment Tracking |
| **MLflow** | Experiment tracking, model registry, deployment အတွက် open-source platform။ | explanation — Experiment Tracking |
| **Model Registry** | Model version များကို stage label (Staging, Production, Archived) ဖြင့် စီမံသော စနစ်။ Rollback လုပ်နိုင်သည်။ | explanation — Model Versioning |
| **DVC** | Data Version Control — data အစစ်ကို remote storage တွင်ထားပြီး hash ကို git ထဲ မှတ်တမ်းတင်သော စနစ်။ | explanation — Data Versioning with DVC |
| **Reproducibility** | Code, data, config တူလျှင် ရလဒ် အတိအကျ တူခြင်း။ Seed, dependency pin, data version, config လေးချက် လိုအပ်သည်။ | explanation — Reproducible Experiments; lab exercise_4 |
| **Random Seed** | Random number generator ၏ အစမှတ်တန်ဖိုး။ Seed တူလျှင် random sequence တူသည်။ | explanation — Reproducible Experiments; lab exercise_4 |
| **Training/Serving Skew** | Training နှင့် inference တွင် data processing ကွဲလွဲခြင်း — တိတ်ဆိတ်သော error များ ဖြစ်စေသည်။ Pipeline object တစ်ခုတည်း သုံးခြင်းဖြင့် တားဆီးသည်။ | explanation — သတိထားရမည့်အချက်များ |
| **Serialization** | Fitted pipeline တစ်ခုလုံးကို file/artifact အဖြစ် သိမ်းဆည်းခြင်း (ဥပမာ joblib.dump)။ Deploy လုပ်ရန် လိုအပ်သည်။ | explanation — What a Pipeline Is |
| **Data Validation** | Training/prediction မတိုင်မီ schema, distribution, missing value pattern စစ်ဆေးခြင်း။ | explanation — From Notebook to Production |
| **Run Fingerprint** | Seed, weights, predictions စသည်တို့ကို hash လုပ်ထားသော run ၏ ထူးခြားအမှတ်အသား။ Reproducibility စစ်ရန် သုံးသည်။ | lab exercise_4 |

## Module 19 — Feature Stores and Training-Serving Skew (Feature Stores နှင့် Training-Serving Skew)

| Term | မြန်မာ ရှင်းလင်းချက် | တွေ့ရသည့်နေရာ |
|---|---|---|
| **Feature store** | Definition တစ်စုတည်းမှ feature များကို တွက်ချက်ပြီး training နှင့် serving နှစ်ခုလုံးသို့ ပေးဝေသည့် system။ | Module 19 · အခြေခံသဘောတရား |
| **Offline store** | Event timestamp ပါသော feature history အပြည့်။ Training job နှင့် backfill များက ဖတ်သည်။ | Module 19 · Feature တစ်ခု၊ reader နှစ်ဦး |
| **Online store** | Entity တစ်ခုလျှင် နောက်ဆုံးတန်ဖိုး တစ်ခုသာ ထားသည့် key-value store။ Serving path က millisecond အတွင်း ဖတ်သည်။ | Module 19 · Feature တစ်ခု၊ reader နှစ်ဦး |
| **Entity** | Feature က ဖော်ပြသည့် key။ ဥပမာ user တစ်ဦး၏ `user_id` သို့မဟုတ် card တစ်ခု၏ `card_id`။ | Module 19 · Entity, timestamp နှင့် TTL |
| **Event timestamp** | Feature တန်ဖိုး မှန်ကန်လာသည့် အချိန်။ Point-in-time join ၏ အဓိက စစ်ဆေးချက်။ | Module 19 · Entity, timestamp နှင့် TTL |
| **Created timestamp** | System က row ကို ရေးသည့် အချိန်။ Backfill leak ကို ကာကွယ်ရန် ထပ်စစ်ရသည်။ | Module 19 · Backfill |
| **TTL (time to live)** | Feature တန်ဖိုးတစ်ခု၏ အများဆုံး သက်တမ်း။ ကျော်လွန်လျှင် missing ဟု သတ်မှတ်ပြီး default သုံးသည်။ | Module 19 · Entity, timestamp နှင့် TTL |
| **Feature view** | Entity, source နှင့် TTL တူညီသော feature အစု။ Feast တွင် `FeatureView` အဖြစ် တွေ့ရသည်။ | Module 19 · Entity, timestamp နှင့် TTL |
| **Point-in-time join (as-of join)** | Label တစ်ခုစီကို label time အထိ နောက်ဆုံး feature row နှင့်သာ တွဲပေးသည့် join။ Future value မပါစေရန် အာမခံသည်။ | Module 19 · Point-in-time correct join |
| **Naive join** | Entity key သက်သက်ဖြင့် နောက်ဆုံး row ကို တွဲသည့် မှားယွင်းသော join။ Time travel leak ဖြစ်စေသည်။ | Module 19 · Point-in-time correct join |
| **Materialization** | Offline store မှ နောက်ဆုံး feature တန်ဖိုးများကို online store သို့ ကူးထည့်သည့် job။ | Module 19 · Feature တစ်ခု၊ reader နှစ်ဦး |
| **Backfill** | Feature အသစ်၏ history ကို အတိတ်နေ့စွဲများတွင် ပြန်တွက်ခြင်း။ Run တိုင်းသည် မိမိနေ့စွဲအထိ event ကိုသာ ဖတ်ရမည်။ | Module 19 · Backfill |
| **Training-serving skew** | Training အချိန်နှင့် serving အချိန်အကြား feature သို့မဟုတ် behavior ကွဲလွဲမှု။ Offline ကောင်းပြီး live ဆိုးသည့် အဓိက အကြောင်းရင်း။ | Module 19 · Skew ၏ အကြောင်းရင်းများ |
| **Time travel** | Training က label time နောက်ပိုင်း တန်ဖိုးကို ဖတ်မိခြင်း။ Leakage ၏ ပုံစံတစ်မျိုး။ | Module 19 · Skew ၏ အကြောင်းရင်းများ |
| **Feature registry** | Feature definition များ၏ catalog။ Version, owner, default, TTL တို့ကို တစ်နေရာတည်းတွင် ထိန်းသိမ်းသည်။ | Module 19 · Feature registry |
| **Version pinning (`name@version`)** | Model တစ်ခုက မိမိ လေ့လာခဲ့သည့် definition version ကို တိကျစွာ ချိတ်ထားခြင်း။ `spend_30d@1` ကဲ့သို့ ရေးသည်။ | Module 19 · Feature registry |
| **Idempotency** | Input တူညီသော run နှစ်ခု၏ output တစ်ထပ်တည်း တူညီခြင်း။ Backfill retry များ ဘေးကင်းစေသည်။ | Module 19 · Exercise 2 |
| **Mismatch rate** | Tolerance ထက် ကွာခြားသော value အရေအတွက်ကို စုစုပေါင်း request ဖြင့် စားခြင်း။ Skew check ၏ အဓိက ကိန်း။ | Module 19 · Skew ကို ရှာဖွေခြင်း |
| **Staleness** | ဖတ်သည့် တန်ဖိုး၏ သက်တမ်း။ Training နှင့် serving ၏ staleness ကိုက်ညီရမည်။ | Module 19 · Skew ၏ အကြောင်းရင်းများ |

## Module 20 — ML System Design — From Problem to Deployed Model (ML System Design — Problem မှ Deployed Model အထိ)

| Term | မြန်မာ ရှင်းလင်းချက် | တွေ့ရသည့်နေရာ |
|---|---|---|
| **ML system design** | Model မသင်မီ prediction, decision, metric, serving, rollout, failure တို့ကို ကြိုတင်ဆုံးဖြတ်သည့် အလေ့အထ။ | Module 20 · ဇာတ်လမ်းအစ |
| **Offline metric** | Launch မတိုင်မီ held-out past data ပေါ်တွင် တိုင်းသည့် metric။ ဥပမာ F1, AUC။ | Module 20 · Metric သုံးလွှာ |
| **Online metric** | Live traffic ပေါ်တွင် system အလုပ်လုပ်ပုံကို တိုင်းသည့် metric။ ဥပမာ acceptance rate။ | Module 20 · Metric သုံးလွှာ |
| **Business metric** | Experiment ဖြင့်သာ သက်သေပြနိုင်သော နောက်ဆုံး ပန်းတိုင်။ ဥပမာ churn rate ကျဆင်းမှု။ | Module 20 · Metric သုံးလွှာ |
| **Guardrail metric** | မဆိုးရမည့် ကန့်သတ်ချက်။ ကျိုးလျှင် rollout ရပ်တန့်စေသည်။ ဥပမာ p99 latency, cost။ | Module 20 · Metric သုံးလွှာ |
| **Baseline** | Model ကို နှိုင်းယှဉ်ရမည့် အခြေခံ အဖြေ — trivial, heuristic, current system သုံးမျိုး။ | Module 20 · Baseline များ (01_what_is_ml တွင်လည်း ကြည့်) |
| **Lift** | Model score နှင့် အားအကြီးဆုံး baseline score ၏ ကွာခြားချက်။ Minimum lift ကို ရလဒ်မကြည့်မီ သတ်မှတ်ရမည်။ | Module 20 · Baseline များ |
| **p99 latency** | Request ၁၀၀ တွင် ၉၉ ခု အောက်ရောက်မည့် အချိန်။ Latency budget ၏ စံတိုင်းတာမှု။ | Module 20 · Latency, throughput နှင့် cost budget |
| **QPS (queries per second)** | တစ်စက္ကန့်အတွင်း ဖြေဆိုရသည့် request အရေအတွက်။ Peak QPS ဖြင့် system size လုပ်ရမည်။ | Module 20 · Latency, throughput နှင့် cost budget |
| **Little's law** | `L = λ × W` — တစ်ပြိုင်နက် လုပ်ဆောင်ဆဲ request = throughput × latency (seconds)။ | Module 20 · Latency, throughput နှင့် cost budget |
| **Batch inference** | Schedule ချထားသော job က entity တိုင်းကို score လုပ်ပြီး store ထဲ ရေးသည့် နည်း။ Request အချိန်တွင် ဖတ်ရုံသာ။ | Module 20 · Batch inference နှင့် online inference |
| **Online inference** | Request အချိန်တွင် feature များကို model service သို့ ပို့ပြီး score စောင့်သည့် နည်း။ | Module 20 · Batch inference နှင့် online inference |
| **Staleness** | သိမ်းထားသော score ၏ သက်တမ်း။ Freshness limit တိုလျှင် batch run များလာပြီး ဈေးတက်သည်။ | Module 20 · Batch inference နှင့် online inference (19_feature_stores တွင်လည်း ကြည့်) |
| **Cost crossover** | Batch နှင့် online ၏ နေ့စဉ်ကုန်ကျစရိတ် တူညီသွားသည့် runs/day အမှတ်။ Lab တွင် 12 runs/day။ | Module 20 · Exercise 2 |
| **Shadow deployment** | Model အသစ်က traffic မိတ္တူကို ရပြီး prediction log သာ မှတ်သည့် အဆင့်။ User ထိခိုက်မှု မရှိပါ။ | Module 20 · Deployment pattern များ |
| **Canary deployment** | Model အသစ်က traffic 1–5% အတွက် အမှန်တကယ် decision ချသည့် အဆင့်။ Guardrail ကျိုးလျှင် rollback။ | Module 20 · Deployment pattern များ |
| **A/B test** | User များကို random ခွဲပြီး model တစ်ခုစီ ပြကာ business metric ကို statistical test ဖြင့် တိုင်းခြင်း။ | Module 20 · Deployment pattern များ |
| **Rollback** | Model version အဟောင်းသို့ configuration ဖြင့် မိနစ်ပိုင်းအတွင်း ပြန်ပြောင်းခြင်း။ | Module 20 · Deployment pattern များ |
| **Feedback loop** | Model ၏ decision က မိမိ နောက် version သင်မည့် data ကို ပြောင်းလဲစေခြင်း။ Random holdout ဖြင့် ဖြေရှင်းသည်။ | Module 20 · Feedback loop များ |
| **Circuit breaker** | ဆက်တိုက် failure ရောက်လျှင် service ခေါ်ဆိုမှုကို ခဏ ရပ်တန့်ပြီး cooldown ပြီးမှ စမ်းသပ်သည့် pattern။ | Module 20 · Exercise 4 |
| **Fallback** | Model service ပျက်လျှင် သုံးသည့် safe default။ များသောအားဖြင့် heuristic baseline ဖြစ်သည်။ | Module 20 · Failure mode နှင့် safe default |
| **Design document** | ဆုံးဖြတ်ချက်အားလုံးကို training မစမီ တစ်နေရာတည်းတွင် မှတ်တမ်းတင်သည့် စာရွက်။ Checklist ဖြင့် scoring လုပ်သည်။ | Module 20 · Design document |

## Module 21 — Monitoring Models in Production — Data Drift and Concept Drift (Model Monitoring — Data Drift နှင့် Concept Drift)

| Term | မြန်မာ ရှင်းလင်းချက် | တွေ့ရသည့်နေရာ |
|---|---|---|
| **Data drift** | Input, prediction သို့မဟုတ် label ၏ distribution သည် reference window နှင့် နှိုင်းယှဉ်လျှင် ပြောင်းလဲခြင်း။ | Module 21 · ဇာတ်လမ်းအစ |
| **Covariate drift** | `P(x)` ပြောင်းလဲပြီး `P(y \ | x)` မပြောင်းခြင်း။ User အမျိုးအစားအသစ် ဝင်လာခြင်းကဲ့သို့ ဖြစ်သည်။ | Module 21 · Drift သုံးမျိုး |
| **Prior drift (label shift)** | `P(y)` ပြောင်းလဲပြီး `P(x \ | y)` မပြောင်းခြင်း။ Fraud rate နှစ်ဆတိုးလာသော်လည်း fraud ပုံစံ မပြောင်းခြင်း။ | Module 21 · Drift သုံးမျိုး |
| **Concept drift** | `P(y \ | x)` ပြောင်းလဲခြင်း။ Input တူတူပင် ယခု အဖြေမှန် မတူတော့ခြင်း။ Outcome monitor ကသာ မြင်နိုင်သည်။ | Module 21 · Drift သုံးမျိုး |
| **Reference window** | Drift test တိုင်း နှိုင်းယှဉ်သည့် fixed sample။ များသောအားဖြင့် training data ဖြစ်ပြီး retrain မလုပ်မချင်း မပြောင်းပါ။ | Module 21 · Reference window နှင့် current window |
| **Current window (sliding/tumbling)** | မကြာသေးမီက event များ၏ sample။ Sliding သည် size ထက်ငယ်သော step ဖြင့်ရွေ့၍ overlap ဖြစ်သည်၊ tumbling သည် size အပြည့်ရွေ့သည်။ | Module 21 · Reference window နှင့် current window |
| **PSI (Population Stability Index)** | Bin တစ်ခုချင်း၏ `(current_share − reference_share) · ln(current_share / reference_share)` ပေါင်းလဒ်။ Symmetric ဖြစ်သည်။ | Module 21 · Population Stability Index |
| **KS statistic (D)** | Empirical CDF နှစ်ခုကြား အကြီးဆုံး ဒေါင်လိုက်ကွာဟချက်။ တူညီလျှင် 0, လုံးဝမထပ်လျှင် 1။ Bin မလိုပါ။ | Module 21 · Kolmogorov-Smirnov statistic |
| **Empirical CDF** | Sample တစ်ခုတွင် တန်ဖိုး `x` အောက် (တူညီသည်အပါအဝင်) ရှိသော value အချိုးအစားကို `x` အလိုက် ပြသည့် function။ | Module 21 · Kolmogorov-Smirnov statistic |
| **Chi-square test** | Observed count နှင့် expected count ၏ ကွာဟချက်ကို `(observed − expected)² / expected` ဖြင့် ပေါင်းစစ်သည့် test။ Category `k` ခုအတွက် dof = k − 1။ | Module 21 · Chi-square test |
| **Cramér's V** | Chi-square statistic ကို 0–1 အတွင်း scale လုပ်သော effect size။ Row နှစ်ခုဇယားတွင် `sqrt(chi2 / grand_total)`။ | Module 21 · Chi-square test |
| **Label delay** | Prediction နှင့် ၎င်း၏ true outcome ရောက်ရှိမှုကြား အချိန်ကွာခြားချက်။ Ad click စက္ကန့်ပိုင်း၊ loan default နှစ်ချီ။ | Module 21 · Delayed labels |
| **Bonferroni correction** | Test များစွာ run သည့်အခါ family alpha ကို test အရေအတွက်ဖြင့် စား၍ false alarm လျှော့ခြင်း။ | Module 21 · Alert thresholds |
| **Persistence rule (patience k)** | Drift window `k` ခု ဆက်တိုက်ဖြစ်မှသာ alert ထုတ်သည့် စည်းမျဉ်း။ Demo တွင် k = 2။ | Module 21 · Alert thresholds |
| **Alert fatigue** | False alarm များလွန်းသဖြင့် လူများက alert ကို ဖတ်ခြင်း ရပ်တန့်သွားခြင်း။ | Module 21 · Alert thresholds (16_anomaly_detection တွင်လည်း ကြည့်) |
| **Effect size** | Statistical significance နှင့် သီးခြားဖြစ်သော ပြောင်းလဲမှု၏ လက်တွေ့ပမာဏ။ PSI, D, Cramér's V တို့ ဖြစ်သည်။ | Module 21 · Alert thresholds |
| **Retraining trigger** | Model ပြန်သင်ယူစေသည့် အချက်။ Schedule, drift, performance drop သုံးမျိုး ရှိသည်။ | Module 21 · Retraining triggers |
| **CBPE (Confidence-based Performance Estimation)** | NannyML ၏ label မရောက်မီ performance ခန့်မှန်းနည်း။ Calibrated probability လိုပြီး concept drift ကို မကိုင်တွယ်နိုင်ပါ။ | Module 21 · Use It |
