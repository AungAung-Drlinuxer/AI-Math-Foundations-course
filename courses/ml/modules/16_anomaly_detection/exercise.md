# Module 16 — Exercises (Anomaly Detection)

Lab ဖိုင် — [`lab.py`](lab.py)။ Course root (`courses/ml`) မှ `python3 modules/16_anomaly_detection/lab.py` ဖြင့် run ရမည်။ Exercise တိုင်းသည် standard library သာ သုံးပြီး `random.Random(42)` ဖြင့် deterministic ဖြစ်ရမည်။ အဖြေများကို [`solution.md`](solution.md) တွင် ကြည့်နိုင်သည်။

## Exercise 1 — zscore_and_iqr_outliers

**ရည်ရွယ်ချက်** — Z-score နှင့် IQR statistical detector နှစ်မျိုးကို သုညမှ implement လုပ်ပြီး injected outlier နှစ်ခုကို နှစ်မျိုးလုံးက တိကျစွာ ဖမ်းကြောင်း သက်သေပြရန်။

**ပေးထားသော ဒေတာ** — `random.Random(42)` ဖြင့် normal point ၃၀ ခုကို `10.0 + uniform(-1.0, 1.0)` မှ ထုတ်ပြီး outlier ၂ ခု — 200.0 နှင့် -150.0 — ကို နောက်ဆုံးတွင် ထည့်သည် (index 30, 31)။

**လုပ်ဆောင်ရမည့်အချက်များ**

၁။ `statistics.mean` နှင့် `statistics.pstdev` ဖြင့် mean/std တွက်ပြီး point တိုင်း၏ z-score ကို `abs(z) > 3.0` ဖြင့် စစ်ပါ။
၂။ `statistics.quantiles(data, n=4, method="inclusive")` ဖြင့် Q1/Q3 ရယူပြီး `IQR = Q3 - Q1`၊ fence နှစ်ခုကို `Q1 - 1.5*IQR`၊ `Q3 + 1.5*IQR` ဖြင့် တွက်ပါ။
၃။ Fence ပြင်ပရှိ point များကို flag လုပ်ပါ။
၄။ နည်းလမ်းနှစ်ခုလုံး၏ flag set သည် `{30, 31}` နှင့် တိတိကျကျ ညီကြောင်း assert ဖြင့် စစ်ပါ။

**အောင်မြင်မှုကို စစ်သည့် နည်းလမ်း** — Z-score flags = {30, 31}၊ IQR flags = {30, 31} — false alarm မရှိ၊ လွတ်သွားမှု မရှိ။ Pass လျှင် `[OK] exercise_1` print ဖြစ်သည်။

## Exercise 2 — isolation_forest_tiny

**ရည်ရွယ်ချက်** — Isolation Forest ၏ random tree တည်ဆောက်ပုံ၊ path length တွက်ပုံနှင့် score normalization ကို သုညမှ implement လုပ်ရန်။

**ပေးထားသော ဒေတာ** — Normal point ၂၀ ခုကို `gauss(0.0, 1.0)` နှစ်ကြိမ် (x, y) ဖြင့် ထုတ်သည်။ Anomaly ၂ ခု — (10.0, 10.0) နှင့် (-12.0, 8.0) — ကို index 20, 21 တွင် ထည့်သည်။

**လုပ်ဆောင်ရမည့်အချက်များ**

၁။ `c_factor(n) = 2*(ln(n-1) + 0.5772156649) - 2*(n-1)/n` (n=1 လျှင် 0၊ n=2 လျှင် 1) ရေးပါ။
၂။ Random tree တည်ဆောက်ပါ — node တိုင်းတွင် feature ကို `randrange(2)` ဖြင့် ရွေးပြီး min/max ကြား threshold ကို `uniform` ဖြင့် ရွေးကာ ခွဲပါ။ Depth limit `ceil(log2(n))` သို့မဟုတ် point ၁ ခုသာ ကျန်လျှင် leaf ဖြစ်ပါ။ Leaf တွင် size ကို မှတ်ပါ။
၃။ Point တစ်ခု၏ path length ကို tree တစ်ခုချင်းတွင် တွက်ပါ — leaf ရောက်လျှင် `depth + c_factor(size)` (unbuilt subtree ၏ မျှော်မှန်း path)။
၄။ Tree ၅၀ ခု၏ ပျမ်းမျှ path length ဖြင့် `score = 2^(-avg_path / c(n))` တွက်ပါ။
၅။ Anomaly score အနည်းဆုံးသည် normal score အများဆုံးထက် ကြီးကြောင်းနှင့် anomaly score အားလုံး 0.6 ထက် ကြီးကြောင်း assert ဖြင့် စစ်ပါ။

**အောင်မြင်မှုကို စစ်သည့် နည်းလမ်း** — Anomaly ၂ ခုသည် normal ၂၀ ခုလုံးထက် score မြင့်ရမည် (path တိုကြောင်း သက်သေ)။ Pass လျှင် `[OK] exercise_2` print ဖြစ်သည်။

## Exercise 3 — lof_from_scratch

**ရည်ရွယ်ချက်** — Local Outlier Factor ၏ reachability distance, local reachability density နှင့် density ratio ကို သုညမှ တွက်တတ်ရန်။

**ပေးထားသော ဒေတာ** — Point ၇ ခု — origin ဝန်းကျင် dense cluster ၆ ခု `[(0,0), (0.2,0), (0,0.2), (0.2,0.2), (-0.2,0), (0,-0.2)]` နှင့် ဝေးသော point (2.0, 0.0) (index 6)။ k = 3။

**လုပ်ဆောင်ရမည့်အချက်များ**

၁။ Euclidean distance matrix တွက်ပြီး point တိုင်း၏ k=3 nearest neighbors နှင့် k-distance (k ခုမြောက် neighbor အကွာအဝေး) ရှာပါ။
၂။ `reach_dist(a, b) = max(k_distance(b), dist(a, b))` ဖြင့် reachability distance တွက်ပါ။
၃။ `lrd(a) = 1 / (sum(reach_dist(a, b)) / k)` ဖြင့် local reachability density တွက်ပါ။
၄။ `LOF(a) = (sum(lrd(b)) / k) / lrd(a)` ဖြင့် neighbor density ratio တွက်ပါ။
၅။ Outlier ၏ LOF သည် 2.0 ထက် ကြီးကြောင်း၊ core point အားလုံးထက် ကြီးကြောင်းနှင့် core point များ၏ LOF သည် 0.5–1.5 ကြားရှိကြောင်း assert ဖြင့် စစ်ပါ။

**အောင်မြင်မှုကို စစ်သည့် နည်းလမ်း** — Outlier LOF ≈ 6.85 (အိမ်နီးချင်းများထက် density ၇ ဆခန့် နည်းသည်)၊ core point များ ≈ 1.0။ Pass လျှင် `[OK] exercise_3` print ဖြစ်သည်။

## Exercise 4 — rolling_window_detection

**ရည်ရွယ်ချက်** — Time-series တွင် rolling mean/std window ဖြင့် spike ကို false alarm မရှိဘဲ ဖမ်းတတ်ရန်။

**ပေးထားသော ဒေတာ** — `random.Random(42)` ဖြင့် point ၆၀ ပါ series ကို `100.0 + uniform(-1.0, 1.0)` မှ ထုတ်ပြီး t=40 တွင် 160.0 spike ထည့်သည်။ Window = 10။

**လုပ်ဆောင်ရမည့်အချက်များ**

၁။ t = window မှ နောက်ဆုံးအထိ loop လုပ်ပါ။
၂။ Window ကို `series[t-window:t]` ဖြင့် ယူပါ — လက်ရှိ point မပါဝင်စေရ (self-masking ကာကွယ်ရန်)။
၃။ Window ၏ mean နှင့် std တွက်ပါ။ Std ကို `max(pstdev, 0.5)` ဖြင့် floor ချပါ — window ငယ်တွင် std အလွန်ငယ်၍ over-flag ဖြစ်ခြင်းကို ကာကွယ်ရန်။
၄။ `abs(series[t] - mean) > 4.0 * sigma` ဖြစ်လျှင် flag လုပ်ပါ။
၅။ Flag list သည် `[40]` တစ်ခုတည်း ဖြစ်ကြောင်း — spike ဖမ်းမိပြီး false alarm သုည — assert ဖြင့် စစ်ပါ။

**အောင်မြင်မှုကို စစ်သည့် နည်းလမ်း** — Flagged indices = [40] အတိအကျ။ Pass လျှင် `[OK] exercise_4` print ဖြစ်ပြီး နောက်ဆုံးတွင် `[PASS] All 4/4 exercises passed successfully.` print ဖြစ်ရမည်။
