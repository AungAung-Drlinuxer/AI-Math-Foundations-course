# Module 16 — Vocabulary (Anomaly Detection)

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
