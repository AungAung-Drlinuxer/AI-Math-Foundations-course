# Module 02 — Vocabulary

ဤ module တွင် သုံးထားသည့် technical term များကို English အတိုင်းထားပြီး မြန်မာလို အတိုချုပ် ရှင်းပြထားသည်။

| Term | မြန်မာ ရှင်းလင်းချက် | တွေ့ရသည့်နေရာ |
|---|---|---|
| **Linear Regression** | Input နှင့် output ကြား linear ဆက်ဆံရေးကို မျဉ်းဖြောင့် (သို့မဟုတ် hyperplane) ဖြင့် fit လုပ်သော regression model | The Model၊ ဇာတ်လမ်းအစ |
| **Weight** | Model ၏ သင်ယူရမည့် parameter — feature တစ်ခုချင်း၏ လွှမ်းမိုးမှု ပမာဏ (slope) | The Model၊ Gradient Descent |
| **Bias** | Model ၏ intercept term — feature အားလုံး သုညဖြစ်ချိန် prediction တန်ဖိုး | The Model |
| **Mean Squared Error (MSE)** | Prediction error များ၏ squared ပျမ်းမျှ — regression ၏ အသုံးအများဆုံး cost function | The Cost Function၊ exercise_1 |
| **Loss (ဆုံးရှုံးမှု)** | Prediction နှင့် အမှန်တကယ်တန်ဖိုး ကွာဟချက်ကို တိုင်းတာသော function — training က ၎င်းကို လျှော့ချသည် | The Cost Function |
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
| **Overfitting** | Training data ၏ noise ကို မှတ်သားပြီး data အသစ်တွင် ကျရှုံးခြင်း — polynomial degree မြင့်လျှင် ဖြစ်လွယ်သည် | Polynomial Regression၊ Ridge Regression |
| **R-Squared ($R^2$)** | Model သည် mean predictor ထက် မည်မျှသာသည်ကို ပြသော scale-independent score — 1 အကောင်းဆုံး၊ 0 mean နှင့်တူ၊ အနုတ် mean ထက်ဆိုး | R-Squared Score |
| **Ridge Regression (L2 Regularization)** | Cost တွင် $\lambda \sum w_i^2$ penalty ထည့်ပြီး weight ကြီးများကို တားဆီးသော regularization နည်း | Regularization Preview |
| **Hyperparameter** | Training မတိုင်မီ လူက သတ်မှတ်ရသော တန်ဖိုး — learning rate၊ $\lambda$၊ polynomial degree ကဲ့သို့ | Gradient Descent၊ Regularization Preview |
| **Epoch** | Training data အားလုံးကို တစ်ကြိမ် ဖြတ်သန်း၍ parameter update လုပ်ခြင်း တစ်လုံး | exercise_2၊ exercise_3 |
| **Divergence** | Learning rate ကြီးလွန်း၍ loss တက်လာပြီး parameter များ ထိန်းချုပ်၍မရအောင် ကြီးထွားလာခြင်း | exercise_3၊ သတိထားရမည့်အချက်များ |
| **Gaussian Elimination** | Linear system ကို row operation များဖြင့် ဖြေရှင်းသော နည်းလမ်း — partial pivoting ဖြင့် stability တိုးသည် | exercise_4 |
| **Residual** | Actual target နှင့် prediction ကွာဟချက် — $y - \hat{y}$ | R-Squared Score |
| **Convex** | ခွက်ပုံ surface — local minimum တစ်ခုတည်းသာ ရှိပြီး global minimum ဖြစ်သောကြောင့် gradient descent အာမခံချက်ရှိသည် | The Cost Function |
