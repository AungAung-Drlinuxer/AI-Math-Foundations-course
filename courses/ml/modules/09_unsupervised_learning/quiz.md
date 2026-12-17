# Module 09 — Quiz

**မေးခွန်း 1။** Lloyd's algorithm ၏ iteration တစ်ခုအတွင်း အဆင့်အစဉ် မှန်ကန်သည်မှာ အဘယ်နည်း။
- A. Centroid ကို ကျပန်းပြန်ရွေးပြီး inertia တွက်သည်
- B. Point တိုင်းကို အနီးဆုံး centroid သို့ assign လုပ်ပြီး centroid ကို cluster mean ဖြင့် ပြန်တွက်သည်
- C. Cluster နှစ်ခုကို ပေါင်းပြီး dendrogram ဖြတ်သည်
- D. Responsibility တွက်ပြီး mixing weight update လုပ်သည်

**အဖြေ — B။** Lloyd's algorithm သည် assign နှင့် recompute နှစ်ဆင့် သံသရာ ဖြစ်သည်။ A သည် initialization သက်သက်၊ C သည် hierarchical clustering၊ D သည် GMM ၏ EM ဖြစ်သည်။

**မေးခွန်း 2။** K တိုးလာသောအခါ inertia ၏ အပြုအမည် မှန်ကန်သည်မှာ အဘယ်နည်း။
- A. အမြဲတိုးသည်
- B. ပထမတိုးပြီးမှ ကျသည်
- C. ကျဆင်းသည် — သို့သော် ၎င်းတစ်ခုတည်းဖြင့် အကောင်းဆုံး K ကို မဆုံးဖြတ်နိုင်ပါ
- D. K နှင့် လုံးဝ မသက်ဆိုင်ပါ

**အဖြေ — C။** Centroid ပိုများလျှင် squared distance ပေါင်းလဒ် ကျဆင်းမြဲ ဖြစ်သည်။ K = n တွင် inertia = 0 ဖြစ်နိုင်သဖြင့် inertia နိမ့်ရုံဖြင့် quality မပြောနိုင်ပါ — elbow သို့မဟုတ် silhouette နှင့် တွဲကြည့်ရမည်။

**မေးခွန်း 3။** Point တစ်ခု၏ silhouette coefficient သည် +1 အနီး ရှိနေခြင်းက မည်သည့်အဓိပ္ပာယ် ဆောင်သနည်း။
- A. Point သည် cluster မှားတွင် ရောက်နေသည်
- B. Point သည် မိမိ cluster နှင့် နီးကပ်စွာ ပါဝင်ပြီး အခြား cluster များနှင့် ဝေးကွာသည်
- C. Cluster အရေအတွက် K သည် များလွန်းသည်
- D. Point သည် noise point ဖြစ်သည်

**အဖြေ — B။** s = (b − a)/max(a, b) တွင် b ≫ a ဖြစ်လျှင် s → +1 ဖြစ်သည်။ a သည် cluster တွင်း ပျမ်းမျှအကွာအဝေး ငယ်ပြီး b သည် အခြား cluster နှင့် အကွာအဝေး ကြီးခြင်းကို ပြသည်။ -1 အနီးရောက်မှ cluster မှားဟု ဆိုနိုင်သည်။

**မေးခွန်း 4။** DBSCAN တွင် noise point ဖြစ်ရန် အခြေအနေ မှန်ကန်သည်မှာ အဘယ်နည်း။
- A. eps အတွင်း neighbor အရေအတွက် min_samples ထက် များသည်
- B. Core point တစ်ခု၏ eps အတွင်း ရှိသည်
- C. Eps အတွင်း neighbor min_samples မပြည့်သဖြင့် core မဟုတ်၊ မည်သည့် core point ၏ eps အတွင်းမှလည်း မရှိပါ
- D. Centroid နှင့် အကွာအဝေး အကြီးဆုံး ဖြစ်သည်

**အဖြေ — C။** Core ဖြစ်ရန် neighbor ≥ min_samples လိုသည်။ Border ဖြစ်ရန် core တစ်ခု၏ eps အတွင်း ရှိရမည်။ နှစ်ခုလုံး မပြည့်သော point သည် noise (label -1) ဖြစ်သည်။ D သည် K-Means ၏ anomaly ယူဆချက် ဖြစ်သည်။

**မေးခွန်း 5။** GMM သည် K-Means ထက်သာလွန်သည့် အဓိကအချက် မှန်ကန်သည်မှာ အဘယ်နည်း။
- A. K ကို ရွေးစရာ မလိုပါ
- B. Point တိုင်းအတွက် cluster membership probability ပေးနိုင်ပြီး elliptical cluster ကို model လုပ်နိုင်သည်
- C. Noise point များကို အလိုအလျောက် ဖယ်ထုတ်သည်
- D. Distance တွက်စရာ မလိုသဖြင့် အမြဲပိုမြန်သည်

**အဖြေ — B။** GMM ၏ soft assignment သည် cluster တိုင်းတွင် ပါဝင်နိုင်ခြေ ပေးပြီး covariance ကြောင့် ဘဲဥပုံ cluster ရနိုင်သည်။ K ကို GMM တွင်လည်း ရွေးရသည်။ Noise ဖယ်ထုတ်ခြင်းမှာ DBSCAN ၏ အားသာချက် ဖြစ်သည်။

**မေးခွန်း 6။** Lab ၏ exercise_4 တွင် correlated 2D data (y ≈ 2x + noise) ကို top eigenvector ပေါ်သို့ project လုပ်သောအခါ retained variance သည် မည်မျှနီးပါး ရှိခဲ့သနည်း။
- A. 50% ခန့် — dimension တစ်ဝက် ဖျက်လိုက်သောကြောင့်
- B. 75% ခန့်
- C. 90% အတိအကျ
- D. 99.79% — eigenvalue ratio λ₁/(λ₁+λ₂) နှင့် ကိုက်ညီသည်

**အဖြေ — D။** တကယ် run ရလဒ်တွင် retained = 99.79% (0.997903) ဖြစ်သည်။ Correlation မြင့်လျှင် variance အားလုံးနီးပါးသည် ဦးတည်ရာ တစ်ခုတည်းတွင် စုနေသဖြင့် dimension လျှော့ချမှု၏ ဆုံးရှုံးမှု အလွန်နည်းသည်။ 50% ဟူသော ယူဆချက်သည် variance ညီမျှစွာ ဖြန့်နေမှသာ မှန်နိုင်သည်။
