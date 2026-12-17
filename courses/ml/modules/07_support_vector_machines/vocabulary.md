# Module 07 — Vocabulary

ဤ module တွင် သုံးထားသည့် technical term များကို English အတိုင်းထားပြီး မြန်မာလို အတိုချုပ် ရှင်းပြထားသည်။

| Term | မြန်မာ ရှင်းလင်းချက် | တွေ့ရသည့်နေရာ |
|---|---|---|
| **Support Vector Machine (SVM)** | Class နှစ်ခုကြား margin အကျယ်ဆုံး hyperplane ကို ရှာသည့် classifier။ | Module 07 · ဇာတ်လမ်းအစ |
| **Hyperplane** | `w^T x + b = 0` ဖြင့် ဖော်ပြသော ခွဲခြားမျဉ်း (2D တွင် မျဉ်း၊ dimension မြင့်လျှင် ပြင်ညီ)။ | Module 07 · အခြေခံသဘောတရား |
| **Margin** | Decision boundary မှ အနီးဆုံးအမှတ်များအထိ အကွာအဝေး၏ နှစ်ဆ။ Canonical scale တွင် `2/‖w‖`။ | Module 07 · အခြေခံသဘောတရား |
| **Maximum margin** | ခွဲခြားနိုင်သည့် hyperplane များထဲမှ margin အကျယ်ဆုံးကို ရွေးသည့် နိယာမ။ | Module 07 · ဇာတ်လမ်းအစ |
| **Support vectors** | `y_i(w^T x_i + b) = 1` ဖြစ်နေသော အမှတ်များ။ Boundary ကို ၎င်းတို့သာ ဆုံးဖြတ်သည်။ | Module 07 · အခြေခံသဘောတရား |
| **Geometric margin** | `|w^T x + b| / ‖w‖` — အမှတ်မှ hyperplane အထိ scale-invariant အကွာအဝေး။ | Module 07 · Exercise 1 |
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
| **Feature scaling** | Feature magnitude များကို ညီမျှအောင် ပြောင်းခြင်း။ SVM တွင် မလုပ်မနေရ လိုအပ်သည်။ | Module 07 · သတိထားရမည့်အချက်များ |
