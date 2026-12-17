# Module 05 — Naive Bayes (Naive Bayes — Probabilistic Classification)

> Source lesson — [naive-bayes](https://aiengineeringfromscratch.com/learn/ml-fundamentals/naive-bayes) (မူရင်း English lesson ကို `SOURCE.md` တွင် အပြည့်အစုံ ထားရှိသည်)။
> Type — Build။ Lab — exercise ၄ ခု။

## ရည်ရွယ်ချက်

ဤ module သည် Naive Bayes classifier ကို သုညမှ တည်ဆောက်တတ်စေရန် ဖြစ်သည်။ Bayes' theorem ကို အသုံးပြု၍ prior, likelihood, posterior တို့၏ ဆက်ဆံရေးကို နားလည်စေသည်။ Conditional independence ယူဆချက်သည် သင်္ချာအရ မှားယွင်းသော်လည်း classification တွင် ဘာကြောင့် အလုပ်လုပ်သည်ကို ရှင်းပြနိုင်ရမည်။ Multinomial, Gaussian, Bernoulli variant သုံးခုကို ခွဲခြားရွေးချယ်တတ်ရမည်။ Laplace smoothing နှင့် log-space computation ကို ကိုယ်တိုင် implement လုပ်ပြီး spam filter တစ်ခု တည်ဆောက်ရမည်။

ဤ course ၏ သမိုင်းအချက်များနှင့် သင်္ချာဖော်မြူလာများကို စစ်ဆေးထားသည်။ သို့သော် library version နှင့် API များသည် ပြောင်းလဲနိုင်သဖြင့် run မီ မိမိ version ၏ official documentation ကို စစ်ပါ။

## လိုအပ်ချက်

- Module 03 — Logistic Regression (classification အခြေခံ၊ probability)
- Bayes' theorem ၏ အခြေခံ (conditional probability)
- Python — list, dict, function၊ `math.log`၊ `math.exp` အသုံးပြုတတ်ခြင်း

## ပါဝင်သည့် အကြောင်းအရာ

| အပိုင်း | Source heading | အကျဉ်းချုပ် |
|---|---|---|
| 1 | Learning Objectives / The Problem | Text classification ပြဿနာ၊ feature ထောင်ချီသည့် အခြေအနေ |
| 2 | Bayes' Theorem (Quick Review) | prior, likelihood, evidence, posterior |
| 3 | The Naive Independence Assumption / Why It Still Works | Conditional independence၊ ranking vs calibration၊ bias-variance |
| 4 | The Math Step by Step | Spam ဥပမာ — 81/153 = 0.529 အစရှိသဖြင့် အဆင့်ဆင့်တွက်ခြင်း |
| 5 | Three Variants / When to Use Each Variant | Multinomial, Gaussian, Bernoulli နှင့် ရွေးချယ်နည်း |
| 6 | Laplace Smoothing / Log-Space Computation | Zero probability ကာကွယ်ခြင်း၊ underflow ရှောင်ခြင်း |
| 7 | Naive Bayes vs Logistic Regression / Classification Pipeline | Generative vs discriminative၊ pipeline အဆင့်များ |
| 8 | Build It — MultinomialNB, GaussianNB, Demos, Prediction Speed | fit/predict implementation၊ O(n·d·k) prediction |
| 9 | Use It — TF-IDF, BernoulliNB, Calibration, Common Gotchas | လက်တွေ့အသုံးချနည်းနှင့် သတိထားရန်များ |
| 10 | Ship It — When Naive Bayes Fails | XOR interaction, correlated features, data များလာခြင်း |
| 11 | Exercises / Key Terms / Further Reading | လေ့ကျင့်ခန်းများ၊ ဝေါဟာရ၊ ဆက်ဖတ်ရန် |

## Lab exercise များ

| # | Exercise | ရည်ရွယ်ချက် |
|---|---|---|
| 1 | `gaussian_pdf_and_prior` | Gaussian likelihood နှင့် class prior ကို လက်တွက်ဖြင့် စစ်ခြင်း |
| 2 | `naive_bayes_fit_predict` | 2-feature data ပေါ်တွင် Gaussian NB fit/predict ၏ posterior argmax စစ်ခြင်း |
| 3 | `laplace_smoothing` | Unseen token ကြောင့် zero probability ဖြစ်မှုကို smoothing ဖြင့် ကာကွယ်ခြင်း |
| 4 | `spam_filter_tiny` | Toy message ၆ ခုပေါ်တွင် word-count NB spam filter တည်ဆောက်ခြင်း |

## ဖိုင်စာရင်း

- `README.md` — ဤဖိုင်
- `explanation.md` — သဘောတရား အပြည့်အစုံ
- `exercise.md` — exercise ၄ ခု၏ လိုအပ်ချက်များ
- `solution.md` — အဖြေ code နှင့် တကယ် run ရလဒ်
- `lab.py` — stdlib-only implementation
- `vocabulary.md` — ဝေါဟာရဇယား
- `quiz.md` — ရွေးချယ်ဖြေ မေးခွန်း ၆ ခု
- `SOURCE.md` — မူရင်း English lesson (ပြင်ခွင့်မရှိ)

## Lab ကို run ခြင်း

Course root (`courses/ml`) မှ အောက်ပါ command ကို run ရမည် —

```bash
python3 modules/05_naive_bayes/lab.py
```

မျှော်မှန်းရလဒ် — exercise တစ်ခုစီ၏ `[OK]` လိုင်း ၄ ကြောင်းနှင့် နောက်ဆုံးတွင် —

```text
[PASS] All 4/4 exercises passed successfully.
```

## Source provenance

မူရင်း lesson — [aiengineeringfromscratch.com/learn/ml-fundamentals/naive-bayes](https://aiengineeringfromscratch.com/learn/ml-fundamentals/naive-bayes)။ မူရင်းစာသား အပြည့်အစုံကို [SOURCE.md](SOURCE.md) တွင် sha256 pin ဖြင့် ထိန်းသိမ်းထားသည်။