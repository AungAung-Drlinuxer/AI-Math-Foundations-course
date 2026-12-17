# Module 01 — What Is Machine Learning (Machine Learning ၏ အခြေခံ — Learning Paradigms)

> Source lesson — What Is Machine Learning (Learn, ~45 minutes)။ Lab — ၄ exercise။

## ရည်ရွယ်ချက်

ဤ module သည် Machine Learning (စက်သင်ယူမှု — data ထဲမှ pattern များကို computer ကိုယ်တိုင် ရှာဖွေသင်ယူစေခြင်း) ၏
အခြေခံ အယူအဆကို တည်ဆောက်ပေးရန် ဖြစ်သည်။ Rule များကို လူက ရေးသည့် ရိုးရာ programming နှင့် data မှ သင်ယူသည့်
Machine Learning ကွာခြားချက်ကို နားလည်ပြီး supervised, unsupervised, reinforcement learning ဟူသော paradigm သုံးခုကို
ခွဲခြားနိုင်ရမည်။ Classification နှင့် regression ကို ခွဲခြားခြင်း၊ train/validation/test split ၏ အရေးပါပုံ၊
Overfitting (training data ကို အလွတ်ကျက်သကဲ့သို့ မှတ်သားပြီး data အသစ်တွင် ကျရှုံးခြင်း) နှင့် underfitting၊
bias-variance tradeoff၊ No Free Lunch theorem တို့ကို သိရှိရမည်။ Nearest centroid classifier ကို သုညမှ ရေးပြီး
random baseline နှင့် နှိုင်းယှဉ်ကာ ML workflow အပြည့်ကို လက်တွေ့ ကျင့်သုံးရမည်။

## လိုအပ်ချက်

- Phase 1 (Math Foundations) — vector၊ mean၊ distance၊ အခြေခံ သင်္ချာ
- Python function၊ list၊ loop၊ `random.Random(seed)` အသုံးပြုနိုင်ခြင်း
- Module 00 ၏ vector သဘောတရား (ဤ course တွင် ရှိပါက)

## ပါဝင်သည့် အကြောင်းအရာ

| အပိုင်း | Source heading | အကျဉ်းချုပ် |
|---|---|---|
| 1 | Learning Objectives / The Problem | Spam filter ဥပမာဖြင့် rule-based နည်း၏ ကန့်သတ်ချက် |
| 2 | Learning From Data, Not Rules | ရိုးရာ programming နှင့် ML ၏ ဦးတည်ချက် ပြောင်းပြန်ဖြစ်ပုံ |
| 3 | The Three Types of Machine Learning | Supervised, unsupervised, reinforcement learning |
| 4 | Beyond the Big Three | Semi-supervised, self-supervised (BERT, SimCLR, GPT) |
| 5 | Classification vs Regression | Discrete category နှင့် continuous number ခွဲခြားခြင်း |
| 6 | The ML Workflow | Collect → Clean → Features → Split → Train → Evaluate → Deploy → Monitor |
| 7 | Training, Validation, and Test Splits | Test set ကို တစ်ကြိမ်သာ သုံးရသည့် အကြောင်းရင်း |
| 8 | Overfitting vs Underfitting | မှတ်သားခြင်းနှင့် သင်ယူခြင်း ကွာခြားချက် |
| 9 | The Bias-Variance Tradeoff | Total error = Bias² + Variance + Irreducible noise |
| 10 | No Free Lunch Theorem | ပြဿနာတိုင်းအတွက် အကောင်းဆုံး algorithm မရှိခြင်း |
| 11 | When NOT to Use Machine Learning | ML မသုံးသင့်သည့် အခြေအနေ ၆ ခု |
| 12 | Build It (Steps 1–4) | Nearest centroid classifier၊ baseline၊ ကန့်သတ်ချက်များ |
| 13 | Use It / Ship It / Key Terms / Exercises / Further Reading | sklearn အသုံး၊ problem-framer prompt၊ ဝေါဟာရ၊ လေ့ကျင့်ခန်း |

## Lab exercise များ

| # | Exercise | တစ်လိုင်း ရည်ရွယ်ချက် |
|---|---|---|
| 1 | `nearest_centroid_classifier` | Class centroid များကို သင်ယူပြီး Euclidean distance ဖြင့် ခွဲခြားကာ baseline ကို ကျော်ကြောင်း စစ်သည် |
| 2 | `train_test_split` | Seeded shuffle ဖြင့် 80/20 split လုပ်ပြီး size၊ overlap မရှိမှု၊ class balance စစ်သည် |
| 3 | `accuracy_and_confusion` | Confusion matrix ကို လက်ဖြင့်တည်ဆောက်ပြီး accuracy, precision, recall တွက်သည် |
| 4 | `overfitting_demo` | 1-NN ၏ train accuracy 1.0 နှင့် noisy test accuracy ကျဆင်းမှုကို ပြသည် |

## ဖိုင်စာရင်း

| ဖိုင် | အလုပ်တာဝန် |
|---|---|
| `README.md` | ဤဖိုင် |
| `explanation.md` | အဓိက သင်ခန်းစာ |
| `exercise.md` | Exercise ၄ ခု၏ လိုအပ်ချက် |
| `solution.md` | အဖြေ ၄ ခု (တကယ် run ရလဒ်နှင့်တကွ) |
| `lab.py` | Standard library သာသုံးသော offline lab |
| `vocabulary.md` | ဝေါဟာရဇယား |
| `quiz.md` | ရွေးချယ်ဖြေ မေးခွန်း ၆ ခု |
| `SOURCE.md` | မူရင်း English lesson (ပြင်ဆင်ခွင့်မရှိ) |

## Lab ကို run ခြင်း

Course root (`courses/ml`) မှ run ရမည် —

```bash
python3 modules/01_what_is_ml/lab.py
```

မျှော်မှန်းရလဒ် — `[OK]` လိုင်း ၄ ကြောင်း ပြီးလျှင် —

```text
[PASS] All 4/4 exercises passed successfully.
```

## Source

မူရင်း သင်ခန်းစာ — [What Is Machine Learning](https://aiengineeringfromscratch.com/learn/ml-fundamentals/what-is-machine-learning)။
ပြင်ဆင်ခွင့်မရှိသော မူရင်းစာသားကို [`SOURCE.md`](SOURCE.md) တွင် သိမ်းထားသည်။

## အရေးကြီး

ဤ course ၏ သမိုင်းအချက်များနှင့် သင်္ချာဖော်မြူလာများကို စစ်ဆေးထားသည်။ သို့သော် library version နှင့် API များသည် ပြောင်းလဲနိုင်သဖြင့် run မီ မိမိ version ၏ official documentation ကို စစ်ပါ။
