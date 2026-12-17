# Module 04 — Vocabulary

| Term | မြန်မာ ရှင်းလင်းချက် | တွေ့ရသည့်နေရာ |
|---|---|---|
| **K-Nearest Neighbors (KNN)** | Parameter မသင်ဘဲ training set သိမ်းထားကာ query ၏ အနီးဆုံး point K ခုဖြင့် ခန့်မှန်းသော non-parametric algorithm။ | explanation — How KNN works |
| **Euclidean distance (L2)** | `√Σ(ai−bi)²` — မျဉ်းဖြောင့် အကွာအဝေး။ Default metric ဖြစ်ပြီး feature scale ကို အာရုံခံလွယ်သည်။ | explanation — Distance metrics |
| **Manhattan distance (L1)** | `Σ|ai−bi|` — absolute difference များ၏ ပေါင်းလဒ်။ Square မလုပ်သဖြင့် outlier ကို ပိုခံနိုင်ရည်ရှိသည်။ | explanation — Distance metrics |
| **Cosine distance** | `1 − (a·b)/(‖a‖‖b‖)` — vector နှစ်ခုကြား ထောင့်ကို တိုင်းတာပြီး magnitude ကို လျစ်လျူရှုသည်။ Text/embedding အတွက် သင့်တော်သည်။ | explanation — Distance metrics |
| **Minkowski distance** | Parameter p ဖြင့် L1 (p=1), L2 (p=2), Chebyshev (p→∞) ကို generalize လုပ်သော distance။ | explanation — Distance metrics |
| **Majority vote** | Neighbor K ခုထဲမှ အများဆုံးတွေ့ရသော class ကို prediction အဖြစ် ရွေးခြင်း။ | explanation — How KNN works, Exercise 2 |
| **Weighted KNN** | Neighbor တစ်ခုချင်းကို `1/(distance+ε)` ဖြင့် အလေးပေးခြင်း — နီးသော neighbor က ပိုလွှမ်းမိုးသည်။ | explanation — Weighted KNN |
| **Hyperparameter** | Model က မသင်ယူဘဲ လူက သတ်မှတ်ပေးရသော တန်ဖိုး — KNN တွင် K ဖြစ်သည်။ | explanation — Choosing K |
| **Overfitting** | Training data ကို လွန်ကဲစွာ ကိုက်ညီအောင် သင်ယူပြီး data အသစ်တွင် ညံ့ဖျင်းခြင်း။ K=1 KNN ၏ ပြဿနာ ဖြစ်သည်။ | explanation — Choosing K |
| **Underfitting** | Model ရိုးရှင်းလွန်း၍ pattern ကို မဖမ်းယူနိုင်ခြင်း။ K=N တွင် majority class သာ ခန့်မှန်းခြင်း ဖြစ်သည်။ | explanation — Choosing K |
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
| **Machine Learning (စက်သင်ယူမှု)** | Data မှ pattern ကို အလိုအလျောက် သင်ယူသော နည်းပညာ။ | explanation — သမိုင်းနောက်ခံ |