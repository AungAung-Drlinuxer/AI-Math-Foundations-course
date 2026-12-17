# Module 06 — Vocabulary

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
| **Overfitting** | Training data (noise အပါအဝင်) ကို အလွန်အကျွံ မှတ်သားပြီး data အသစ်တွင် မှားယွင်းခြင်း။ Unlimited-depth tree တွင် ထင်ရှားစွာ တွေ့ရသည်။ | explanation — Stopping conditions; lab exercise 4 |