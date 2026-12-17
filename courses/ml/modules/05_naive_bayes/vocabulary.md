# Module 05 — Vocabulary

| Term | မြန်မာ ရှင်းလင်းချက် | တွေ့ရသည့်နေရာ |
|---|---|---|
| **Naive Bayes** | Bayes' theorem ကို feature conditional independence ယူဆချက်ဖြင့် ပေါင်းစပ်ထားသော probabilistic classifier။ | explanation — အခြေခံသဘောတရား |
| **Bayes' theorem** | P(class\|features) ကို likelihood × prior ÷ evidence ဖြင့် ပြောင်းပြန်တွက်သည့် ဖော်မြူလာ။ | explanation — Bayes' Theorem |
| **Prior** | Feature မတွေ့မီ class ၏ ဖြစ်နိုင်ခြေ P(class)။ Training data ၏ class frequency မှ ရသည်။ | explanation — Bayes' Theorem; lab exercise 1 |
| **Likelihood** | Class ကို သိထားလျှင် ဤ feature များ တွေ့ရနိုင်ခြေ P(features\|class)။ | explanation — Bayes' Theorem |
| **Posterior** | Feature တွေ့ပြီးနောက် ပြန်လည်မွမ်းမံထားသော class ဖြစ်နိုင်ခြေ P(class\|features)။ | explanation — Bayes' Theorem |
| **Evidence** | P(features) — class အားလုံးအတွက် တူညီသဖြင့် ranking တွင် လျစ်လျူရှုနိုင်သော term။ | explanation — Bayes' Theorem |
| **Conditional independence** | Class ကို သိလျှင် feature အချင်းချင်း အမှီအခိုကင်းသည်ဟူသော "naive" ယူဆချက်။ Joint probability ကို per-feature probability မြှောက်လဒ်အဖြစ် ခွဲခွင့်ပြုသည်။ | explanation — The Naive Independence Assumption |
| **Generative model** | P(X\|Y) နှင့် P(Y) ကို သင်ယူပြီး Bayes' theorem ဖြင့် P(Y\|X) ရယူသော model (Naive Bayes)။ | explanation — နည်းလမ်း နှိုင်းယှဉ်ချက် |
| **Discriminative model** | Data ဖြစ်ပေါ်ပုံကို model မလုပ်ဘဲ P(Y\|X) decision boundary ကို တိုက်ရိုက်သင်ယူသော model (logistic regression)။ | explanation — နည်းလမ်း နှိုင်းယှဉ်ချက် |
| **Multinomial Naive Bayes** | Feature ကို word count အဖြစ် model လုပ်သော variant။ Text classification ၏ ပင်မနည်းလမ်း။ | explanation — Three Variants; lab exercise 4 |
| **Gaussian Naive Bayes** | Continuous feature ကို class အလိုက် mean/variance ရှိ normal distribution အဖြစ် model လုပ်သော variant။ | explanation — Three Variants; lab exercise 2 |
| **Bernoulli Naive Bayes** | Feature ကို ပါ/မပါ binary အဖြစ် model လုပ်သော variant။ Word မပါခြင်းကိုပါ evidence အဖြစ် သုံးသည်။ | explanation — Three Variants; Use It |
| **Laplace smoothing** | Count တိုင်းကို alpha ပေါင်းထည့်ခြင်းဖြင့် zero probability ကို ကာကွယ်သော နည်းလမ်း။ Uniform Dirichlet prior နှင့် ညီမျှသည်။ | explanation — Laplace Smoothing; lab exercise 3 |
| **Log probability** | Probability အစား log P ဖြင့် အလုပ်လုပ်ခြင်း။ မြှောက်ခြင်းကို ပေါင်းခြင်းပြောင်းပြီး underflow ရှောင်သည်။ | explanation — Log-Space Computation; lab အားလုံး |
| **Underflow** | Probability အသေးများစွာ မြှောက်လျှင် floating point တွင် သုညဖြစ်သွားသော ပြဿနာ။ | explanation — Log-Space Computation |
| **Calibration** | Model ၏ ခန့်မှန်း probability သည် အမှန်တကယ် frequency နှင့် ကိုက်ညီမှု။ NB တွင် ညံ့ဖျင်းတတ်သဖြင့် CalibratedClassifierCV သုံးနိုင်သည်။ | explanation — Calibrating NB Probabilities |
| **TF-IDF** | Term Frequency – Inverse Document Frequency။ Common word ကို downweight၊ ခွဲခြားပေးနိုင်သော word ကို upweight လုပ်သော weighting။ | explanation — TF-IDF with Naive Bayes |
| **Bias-variance tradeoff** | Strong prior (high bias, low variance) က data နည်းချိန်တွင် တည်ငြိမ်မှုပေးသည့် သဘောတရား။ NB အောင်မြင်မှု၏ အဓိကရှင်းလင်းချက်။ | explanation — Why It Still Works |