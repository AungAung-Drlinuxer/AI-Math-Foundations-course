# Module 09 — Vocabulary

| Term | မြန်မာ ရှင်းလင်းချက် | တွေ့ရသည့်နေရာ |
|---|---|---|
| **Unsupervised Learning** | Label မပါသော data မှ structure ကို algorithm ကိုယ်တိုင် ရှာဖွေသည့် သင်ယူမှုပုံစံ | explanation — ဇာတ်လမ်းအစ |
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
