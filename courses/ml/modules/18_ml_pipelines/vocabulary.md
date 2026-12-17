# Module 18 — Vocabulary

| Term | မြန်မာ ရှင်းလင်းချက် | တွေ့ရသည့်နေရာ |
|---|---|---|
| **Pipeline** | Data transformation များ၏ ordered sequence နှင့် model ကို object တစ်ခုအဖြစ် ချိတ်ဆက်ထားခြင်း။ Fit တစ်ကြိမ်၊ transform အမြဲတူညီ။ | explanation — What a Pipeline Is; lab exercise_1 |
| **Data Leakage** | Test set သို့မဟုတ် အနာဂတ် data ၏ အချက်အလက် training ထဲ ရောက်ခြင်း — performance estimate ကို ဖောင်းပွစေသည်။ | explanation — Data Leakage; lab exercise_3 |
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
