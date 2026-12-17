# Module 21 — Exercises

Exercise တိုင်းကို ကိုယ်တိုင်ရေးပြီး အောက်ပါ command ဖြင့် စစ်ပါ —

```bash
python3 modules/21_monitoring_and_drift/lab.py
```

Exercise တိုင်း အောင်မြင်လျှင် `[OK] exercise_N — ...` လိုင်း ထွက်မည်။ လေးခုလုံး အောင်မြင်လျှင်
နောက်ဆုံးလိုင်းတွင် `[PASS] All 4/4 exercises passed successfully.` ထွက်မည်။
ဖော်မြူလာများနှင့် variable အဓိပ္ပာယ်များကို `explanation.md` တွင် ပြန်ကြည့်နိုင်သည်။
Lab သည် standard library သာ သုံးပြီး `random.Random(42)` ဖြင့် deterministic ဖြစ်သည်။

## Exercise 1 — psi_drift_score

**ရည်ရွယ်ချက်** — Population Stability Index ကို reference decile bin မှ သုညမှ တွက်တတ်စေရန်။

**ပေးထားသော data** — `random.Random(42)` ဖြင့် ထုတ်သော reference sample 1000 ခု
(mean 100, sd 20)၊ clean current window 500 ခု (mean 100, sd 20)၊ mild shift window 500 ခု
(mean 106, sd 20)၊ shifted window 500 ခု (mean 118, sd 24)၊ far-shift window 500 ခု (mean 160, sd 20)။

**ရေးရမည့်အရာ**
1. `quantile_edges(reference, bins=10)` — sorted reference ၏ decile edge များ။
   `ordered[min(n - 1, (n * i) // bins)]` formula ကို သုံးပါ။
2. `bin_shares(values, edges)` — `bisect_right` ဖြင့် value တစ်ခုချင်း၏ bin ရှာပြီး share တွက်ပါ။
3. `psi_from_fractions(expected, actual, eps=1e-4)` — share တိုင်း clip ပြီး
   `(a - e) * ln(a / e)` ပေါင်းပါ။
4. `psi_band(value)` — 0.1 အောက် stable, 0.1–0.25 moderate, 0.25 အထက် significant။

**အောင်မြင်မှုကို စစ်သည့် နည်းလမ်း** — Hand-computed PSI `[0.5, 0.5]` vs `[0.8, 0.2]` သည်
`0.3*ln(1.6) + 0.3*ln(2.5) = 0.415888` နှင့် `1e-12` အတွင်း တူရမည်။ Clean window သည် stable band၊
mean 100→118 shift သည် significant band (> 0.25)၊ `[0.7, 0.3]` vs `[0.5, 0.5]` သည် moderate band
ဖြစ်ရမည်။ PSI သည် shift ပမာဏနှင့်အမျှ တိုးရမည်၊ reference/current လဲလှယ်လျှင် တန်ဖိုးမပြောင်းရ။
`[OK] exercise_1` ထွက်လျှင် အောင်မြင်သည်။

## Exercise 2 — ks_test_from_scratch

**ရည်ရွယ်ချက်** — Two-sample Kolmogorov–Smirnov statistic ကို empirical CDF မှ သုညမှ တွက်တတ်စေရန်။

**ပေးထားသော data** — Hand example `a = [1, 2, 3, 4, 5]`, `b = [2, 4, 5, 7, 8]`။ ထို့ပြင်
`random.Random(42)` ဖြင့် reference 500 ခု (mean 100, sd 20)၊ clean current 500 ခု၊ shifted
current 500 ခု (mean 118, sd 24)။

**ရေးရမည့်အရာ**
1. `ks_statistic(sample_a, sample_b)` — sample နှစ်ခု sort ပြီး အတူလျှောက်ပါ။ Distinct value
   တစ်ခုစီတွင် copy အားလုံးကို နှစ်ဖက်လုံး ကျော်ပြီးမှ `abs(i/n - j/m)` ၏ အကြီးဆုံးကို မှတ်ပါ။
2. `ks_pvalue(sample_a, sample_b, d)` — `lambda = sqrt(n*m/(n+m)) * D` ဖြင့်
   `2 * sum((-1)^(k-1) * exp(-2 k^2 lambda^2))` series ကို k = 1..100 အထိ ပေါင်းပါ။

**အောင်မြင်မှုကို စစ်သည့် နည်းလမ်း** — Hand example ၏ `D` သည် 0.4 (x = 4 တွင် 0.8 − 0.4) ဖြစ်ရမည်။
Sample တူညီလျှင် D = 0, disjoint ဖြစ်လျှင် D = 1 ဖြစ်ရမည်။ Clean pair သည် D < 0.1 နှင့်
p > 0.005 (Bonferroni-corrected alpha)၊ shifted pair သည် D > 0.25 နှင့် p < 0.005 ဖြစ်ရမည်။
`[OK] exercise_2` ထွက်လျှင် အောင်မြင်သည်။

## Exercise 3 — performance_decay_sim

**ရည်ရွယ်ချက်** — Label delay ပါသော stream တွင် concept drift ကြောင့် accuracy ကျဆင်းမှုကို
မှန်ကန်သော window တွင် ဖမ်းမိကြောင်း ပြရန်။

**ပေးထားသော data** — Payment event 9000 ခုပါ stream (`make_stream`)။ Segment လေးခု —
0–2999 reference (mean 100, sd 20, boundary 120)၊ 3000–4999 covariate drift (mean 118, sd 24,
boundary 120)၊ 5000–6499 back to normal၊ 6500–8999 concept drift (boundary 105)။
Label = 1 ဖြစ်ရန် `amount > boundary`။ Label delay 500 events, window 500, step 250။

**ရေးရမည့်အရာ**
1. ပထမ event 2000 ပေါ်တွင် threshold model ကို grid search ဖြင့် fit လုပ်ပါ။
2. Stream ကို event တစ်ခုချင်း ဖြတ်သန်းပြီး prediction buffer နှင့် labeled buffer ထိန်းပါ။
   Labeled buffer သည် `i - 500` ရှိ event ၏ label ကိုသာ ထည့်ရမည်။
3. Window ပြည့်တိုင်း delayed-label accuracy တွက်ပြီး window end နှင့် တွဲမှတ်ပါ။

**အောင်မြင်မှုကို စစ်သည့် နည်းလမ်း** — Fitted threshold သည် 115–125 အတွင်း ရှိရမည်။
Event 3000 မတိုင်မီ accuracy အနိမ့်ဆုံး ≥ 0.88၊ covariate drift ကာလ (3500–5000) အနိမ့်ဆုံး ≥ 0.85
ဖြစ်ရမည် (covariate drift က accuracy မဖျက်ဆီးကြောင်း သက်သေ)။ Accuracy < 0.85 ဖြစ်သော ပထမ window သည်
end 7000–7500 အတွင်း ဖြစ်ရမည် — concept drift (6500) + label delay (500) ၏ အချိန်ကိုက် ဖြစ်သည်။
`[OK] exercise_3` ထွက်လျှင် အောင်မြင်သည်။

## Exercise 4 — retraining_trigger_policy

**ရည်ရွယ်ချက်** — Drift နှင့် performance decay နှစ်ခုလုံး breach ဖြစ်မှသာ retrain trigger fire ကြောင်း၊
persistence rule ဖြင့် false alarm လျော့ကြောင်း စစ်ရန်။

**ပေးထားသော data** — Exercise 3 ၏ stream ပင်။ Reference amount 2000 ခု၊ reference channel count
(35/15/50 mix)၊ segment အလိုက် channel mix (covariate segment တွင် 60/10/30)။ Threshold 120.0။

**ရေးရမည့်အရာ**
1. `DriftAlertPolicy` — SOURCE Step 5 ၏ level rule (`psi >= 0.25` သို့မဟုတ်
   `ks >= 0.2` နှင့် `ks_p < 0.005` ဆိုလျှင် drift)၊ `psi >= 0.1` ဆိုလျှင် warn၊ ကျန် ok။
   `update` တွင် streak ရေတွက်ပြီး streak = patience (2) ပြည့်သော window တွင် `ALERT` ပြန်ပါ။
2. Window တိုင်းအတွက် PSI, KS, chi-square (Cramér's V) တွက်ပါ။ `input_breach` သည်
   PSI > 0.25 သို့မဟုတ် V ≥ 0.1။ `outcome_breach` သည် accuracy < reference accuracy − 0.05။
3. `retrain_decision(input_breach, outcome_breach)` — နှစ်ခုလုံး True မှသာ `retrain`၊ ကျန် `watch`။

**အောင်မြင်မှုကို စစ်သည့် နည်းလမ်း** — Input-drift ALERT သည် covariate segment အတွင်း
(end 3250–4000) ပထမဆုံး fire ရမည်။ Clean period (5500–6500) နှင့် concept drift ကာလ (≥ 6750) တွင်
input alert မထွက်ရ။ Covariate segment တွင် input breach = True, outcome breach = False → watch။
Concept segment (≥ 7500) တွင် input breach = False, outcome breach = True → watch (label စုရန်)။
Truth table လေးခုလုံး မှန်ရမည်။ `[OK] exercise_4` ထွက်လျှင် အောင်မြင်သည်။
