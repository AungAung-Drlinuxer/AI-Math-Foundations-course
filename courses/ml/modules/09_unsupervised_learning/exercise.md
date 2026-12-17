# Module 09 — Exercises

Lab ဖိုင် — `lab.py`။ Course root မှ `python3 modules/09_unsupervised_learning/lab.py` ဖြင့် run ရမည်။ Standard library သာ သုံးရမည်။ Randomness အားလုံးသည် `random.Random(42)` instance မှ လာရမည်။

## Exercise 1 — kmeans_from_scratch

**ရည်ရွယ်ချက်** — Lloyd's algorithm ကို သုညမှ implement လုပ်ပြီး convergence နှင့် assignment မှန်ကန်မှုကို သက်သေပြရန်။

**ပေးထားသည့် data** — Center (2,2), (8,3), (5,8) တစ်ဝိုက်တွင် spread 0.6 ဖြင့် generate လုပ်ထားသော 2D blob သုံးခု (တစ်ခုလျှင် point 40၊ စုစုပေါင်း 120)။ `random.Random(42)` ဖြင့် generate ရမည်။

**implement လုပ်ရမည့်အရာ**
1. Data ထဲမှ centroid K ခုကို seeded sample ဖြင့် ရွေးခြင်း
2. Point တိုင်းကို Euclidean distance အနီးဆုံး centroid သို့ assign လုပ်ခြင်း
3. Centroid တိုင်းကို cluster mean ဖြင့် ပြန်တွက်ခြင်း၊ centroid movement < 1e-6 တွင် ရပ်ခြင်း
4. Iteration တိုင်း၏ inertia နှင့် assignment ကို မှတ်တမ်းတင်ခြင်း

**အောင်မြင်မှုကို စစ်သည့် နည်းလမ်း** — Iteration အလိုက် inertia သည် မတိုးရ (non-increasing)။ နောက်ဆုံး iteration ၏ assignment သည် ယခင် iteration နှင့် တူညီရမည် (stability)။ True blob တစ်ခုချင်းသည် cluster တစ်ခုတည်းတွင်သာ ကျရောက်ပြီး cluster သုံးခု ကွဲပြားရမည်။ Lab က `[OK] exercise_1` print ရမည်။

## Exercise 2 — inertia_and_k_choice

**ရည်ရွယ်ချက်** — K တိုးလာလျှင် inertia ကျဆင်းပုံကို တွက်ပြပြီး elbow method ဖြင့် မှန်ကန်သော K ကို ရွေးရန်။

**ပေးထားသည့် data** — Exercise 1 နှင့် တူညီသော 3-blob data။

**implement လုပ်ရမည့်အရာ**
1. K = 1 မှ 6 အထိ K-Means ကို run ပြီး inertia စာရင်း တည်ဆောက်ခြင်း
2. Inertia drop များ (K နှင့် K+1 ကြား ကွာခြားချက်) တွက်ခြင်း
3. Drop-of-drops အများဆုံးနေရာကို elbow အဖြစ် သတ်မှတ်ခြင်း

**အောင်မြင်မှုကို စစ်သည့် နည်းလမ်း** — Inertia သည် K တိုင်းတွင် strictly ကျဆင်းရမည်။ Elbow သည် K=3 တွင် တွေ့ရမည် (blob သုံးခု ရှိသောကြောင့်)။ K=3 ၏ inertia သည် K=2 ထက် အဆများစွာ ငယ်ပြီး K=4 ၏ ကျဆင်းမှုမှာ အနည်းငယ်သာ ဖြစ်ရမည်။

## Exercise 3 — pca_power_iteration

**ရည်ရွယ်ချက်** — Covariance matrix ၏ top eigenvector ကို power iteration ဖြင့် ရှာဖွေပြီး PCA ၏ သင်္ချာအခြေခံကို လက်တွေ့ပြရန်။

**ပေးထားသည့် data** — t ~ N(0, 3) မှ ဆင်းသက်သော correlated 2D point 200 — x = t + noise(0.3), y = 2t + noise(0.3)။ မှန်ကန်သော principal direction သည် (1, 2)/√5 ဖြစ်သည်။

**implement လုပ်ရမည့်အရာ**
1. Data ကို center လုပ်ပြီး 2×2 covariance matrix တွက်ခြင်း
2. v ← Cv/‖Cv‖ ကို iteration 200 ကြိမ် လုပ်ခြင်း
3. Eigenvalue ကို Rayleigh quotient vᵀCv ဖြင့် တွက်ခြင်း

**အောင်မြင်မှုကို စစ်သည့် နည်းလမ်း** — ရရှိသော eigenvector နှင့် (1,2)/√5 ၏ absolute dot product > 0.99 ဖြစ်ရမည်။ Cv = λv ၏ residual norm < 1e-6 ဖြစ်ရမည်။

## Exercise 4 — variance_explained

**ရည်ရွယ်ချက်** — Correlated data ကို principal direction ပေါ်သို့ project လုပ်လျှင် variance အများစု ကျန်ကြောင်း တွက်ပြရန်။

**ပေးထားသည့် data** — Exercise 3 နှင့် တူညီသော correlated data နှင့် eigenvector။

**implement လုပ်ရမည့်အရာ**
1. Centered point တိုင်း၏ total variance (‖x‖² ပေါင်းလဒ်) တွက်ခြင်း
2. Point တိုင်းကို v ပေါ်သို့ project လုပ်ခြင်း (dot product)
3. Retained variance ratio = Σ(projection²) / total variance တွက်ခြင်း

**အောင်မြင်မှုကို စစ်သည့် နည်းလမ်း** — Retained ratio ≥ 0.90 ဖြစ်ရမည်။ ၎င်းသည် λ₁/(λ₁+λ₂) (eigenvalue / trace) နှင့် 1e-6 အတွင်း တူညီရမည် — projection variance သည် eigenvalue နှင့် ကိုက်ညီကြောင်း သက်သေ ဖြစ်သည်။
