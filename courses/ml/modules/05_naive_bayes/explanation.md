# Module 05 — Naive Bayes — Probabilistic Classification

## ဇာတ်လမ်းအစ

Email တစ်စောင် ဝင်လာသည်။ ခေါင်းစဉ်တွင် "free money win cash" ဟု ရေးထားသည်။ ဤ email သည် spam ဖြစ်နိုင်ခြေကို ခန့်မှန်းရန် လိုအပ်လာသည် — လူတစ်ဦးသည် ဤဆုံးဖြတ်ချက်ကို စက္ကန့်ပိုင်းအတွင်း ချနိုင်သည်။ သို့သော် နေ့စဉ် email သန်းချီ ဝင်ရောက်သည့် mail server တစ်ခုအတွက်မူ ဤဆုံးဖြတ်ချက်ကို အလိုအလျောက် ချရမည် ဖြစ်သည်။

အခက်အခဲမှာ feature အရေအတွက် ဖြစ်သည်။ စာသားတစ်ပုဒ်ကို word တစ်လုံးလျှင် feature တစ်ခုအဖြစ် ယူလျှင် vocabulary အရွယ်အစားသည် 10,000 ကျော်နိုင်သည်။ ထိုအခြေအနေတွင် logistic regression သည် weight ထောင်ချီကို ခန့်မှန်းရန် training sample လုံလောက်စွာ မရှိသည့်ပြဿနာနှင့် ရင်ဆိုင်ရသည်။ Decision tree သည် word တစ်လုံးချင်း ခွဲထုတ်ရင်း Overfitting (training data ကို အလွန်အကျွံ မှတ်သားပြီး data အသစ်တွင် မှားယွင်းခြင်း) ဖြစ်လွယ်သည်။ KNN အတွက်မူ dimension 10,000 တွင် point တိုင်းသည် အခြား point တိုင်းနှင့် အကွာအဝေးတူညီလုနီးပါး ဖြစ်သွားသဖြင့် အဓိပ္ပာယ် မရှိတော့ပေ။

Naive Bayes သည် ဤပြဿနာကို ဖြေရှင်းနိုင်သည်။ ၎င်းသည် သင်္ချာအရ မှားယွင်းသော ယူဆချက်တစ်ခု — class ကို သိလျှင် feature အားလုံးသည် အချင်းချင်း independent ဖြစ်သည်ဟူသော ယူဆချက် — ကို လက်ခံထားသည်။ သို့သော် text classification တွင်၊ အထူးသဖြင့် training data နည်းသည့်အခါ၊ ပိုမို "တော်သည်" ဟု ထင်ရသော model များထက် ပိုကောင်းအောင် လုပ်ဆောင်နိုင်သည်။ Training သည် data ကို တစ်ကြိမ်ဖြတ်၍ ရေတွက်ရုံ ဖြစ်သည်။ Feature သန်းချီအထိ scale လုပ်နိုင်သည်။ Probability ခန့်မှန်းချက်လည်း ထုတ်ပေးသည် (ယူဆချက်ကြောင့် calibration မကောင်းတတ်သော်လည်း ဖြစ်သည်)။

မှားယွင်းသော ယူဆချက်တစ်ခုက ကောင်းမွန်သော prediction ကို ဖြစ်စေနိုင်ခြင်းသည် Machine Learning (စက်သင်ယူမှု) ၏ အခြေခံသင်ခန်းစာတစ်ခုကို သင်ပေးသည် — အကောင်းဆုံး model ဆိုသည်မှာ အမှန်ကန်ဆုံး model မဟုတ်ဘဲ မိမိ data အတွက် bias-variance tradeoff အကောင်းဆုံးဖြစ်သော model ဖြစ်သည်။

## သမိုင်းနောက်ခံ

ဤနည်းလမ်း၏ အမည်တွင် ပါသော Bayes သည် Thomas Bayes (1701–1761)၊ အင်္ဂလိပ် သင်္ချာပညာရှင်နှင့် ဘာသာရေးဆရာ ဖြစ်သည်။ ၎င်း၏ အဓိကစာတမ်း "An Essay towards solving a Problem in the Doctrine of Chances" ကို ၎င်းကွယ်လွန်ပြီးနောက် 1763 တွင် သူငယ်ချင်း Richard Price က Royal Society သို့ တင်သွင်းခဲ့သည်။ ထိုစာတမ်းသည် ယနေ့ Bayes' theorem ဟု ခေါ်သော conditional probability ပြောင်းပြန်လှန်နည်း၏ အခြေခံ ဖြစ်သည်။ Pierre-Simon Laplace သည် 1774 တွင် ဤအယူအဆကို သီးခြားလွတ်လပ်စွာ ဖွံ့ဖြိုးအောင် လုပ်ခဲ့ပြီး ယနေ့ခေတ် ပုံစံဖြင့် တင်ပြခဲ့သည်။ "Naive" ဟူသော အမည်မှာမူ feature independence ယူဆချက်၏ ရိုးစင်းလွန်းမှုကို ရည်ညွှန်းသည်။

Spam filtering တွင် Naive Bayes ၏ အောင်မြင်မှုသည် 1990 နှောင်းပိုင်းမှ စတင်သည်။ 1998 တွင် Sahami, Dumais, Heckerman နှင့် Horvitz တို့၏ "A Bayesian Approach to Filtering Junk E-Mail" စာတမ်းသည် ဤနည်းလမ်းကို လက်တွေ့ပြသခဲ့သည်။ ထို့နောက် 2002 တွင် Paul Graham ၏ "A Plan for Spam" စာတမ်းက Bayesian spam filtering ကို လူသိများစေခဲ့ပြီး ယနေ့အထိ spam filter များ၏ အခြေခံ ဖြစ်နေဆဲ ဖြစ်သည်။ Multinomial နှင့် Bernoulli event model နှိုင်းယှဉ်ချက်ကို McCallum နှင့် Nigam (1998) က စနစ်တကျ လေ့လာခဲ့သည်။ Ng နှင့် Jordan (2001) က generative classifier (Naive Bayes) သည် data နည်းချိန်တွင် discriminative classifier (logistic regression) ထက် ပိုမြန်စွာ converge ဖြစ်ကြောင်း သက်သေပြခဲ့သည်။ ဤစာတမ်းများအားလုံးကို SOURCE.md ၏ Further Reading တွင် ဖော်ပြထားသည်။

## အခြေခံသဘောတရား

### Bayes' Theorem — အခြေခံပြန်လည်သုံးသပ်ချက်

Bayes' theorem သည် conditional probability ကို ပြောင်းပြန်လှန်ပေးသည် —

```math
P(\text{class} \mid \text{features}) = \frac{P(\text{features} \mid \text{class}) \cdot P(\text{class})}{P(\text{features})}
```

Variable တစ်ခုချင်း၏ အဓိပ္ပာယ် —

- `P(class | features)` — **posterior**။ Word များကို တွေ့ပြီးနောက် ဤ document သည် ဤ class ဖြစ်နိုင်ခြေ။ ကျွန်ုပ်တို့ လိုချင်သော တန်ဖိုး ဖြစ်သည်။
- `P(features | class)` — **likelihood**။ ဤ class ၏ document များတွင် ဤ word များ တွေ့ရနိုင်ခြေ။
- `P(class)` — **prior**။ Feature မတွေ့မီ class ၏ ဖြစ်နိုင်ခြေ (ဥပမာ — spam သည် email အားလုံး၏ မည်မျှရာခိုင်နှုန်း ရှိသည်ဟူသော အချိုး)။
- `P(features)` — **evidence**။ Class အားလုံးအတွက် တူညီသဖြင့် နှိုင်းယှဉ်ရာတွင် လျစ်လျူရှုနိုင်သည်။

Posterior အမြင့်ဆုံး class သည် အနိုင်ရသည်။

### The Naive Independence Assumption

`P(features | class)` ကို တိကျစွာ တွက်ရန် feature အားလုံး၏ joint probability ကို ခန့်မှန်းရမည်။ Vocabulary တွင် word 10,000 ရှိလျှင် ဖြစ်နိုင်ခြေရှိသော combination $2^{10{,}000}$ ခုအပေါ် distribution ခန့်မှန်းရမည် ဖြစ်သည်။ ၎င်းသည် မဖြစ်နိုင်ပေ။

Naive ယူဆချက်က ဤပြဿနာကို ဖြေလျှော့ပေးသည် — class ကို သိလျှင် feature တိုင်းသည် conditional independent ဖြစ်သည်ဟု ယူဆသည် —

```math
P(w_1, w_2, \ldots, w_n \mid \text{class}) = P(w_1 \mid \text{class}) \cdot P(w_2 \mid \text{class}) \cdots P(w_n \mid \text{class})
```

မဖြစ်နိုင်သော joint distribution တစ်ခုအစား ရိုးရှင်းသော per-feature distribution $n$ ခုကိုသာ ခန့်မှန်းရသည်။ တစ်ခုချင်းစီအတွက် count တစ်ခုသာ လိုသည်။

ဤယူဆချက်သည် ထင်ရှားစွာ မှားယွင်းသည်။ "machine" နှင့် "learning" ဟူသော word နှစ်လုံးသည် မည်သည့် document တွင်မဆို independent မဟုတ်ပေ။ သို့သော် classifier သည် မှန်ကန်သော probability ခန့်မှန်းချက် မလိုအပ်ပေ — မှန်ကန်သော **ranking** (မည်သည့် class ၏ probability အမြင့်ဆုံးဖြစ်သည်) ကိုသာ လိုအပ်သည်။ Independence ယူဆချက်သည် systematic error များ ထည့်သွင်းသော်လည်း ထို error များသည် class အားလုံးကို ဆင်တူစွာ သက်ရောက်သဖြင့် ranking မှန်ကန်နေဆဲ ဖြစ်သည်။

### Why It Still Works — မှားယွင်းသော ယူဆချက်ဖြင့် အလုပ်လုပ်နိုင်ပုံ

အကြောင်းရင်း သုံးခု ရှိသည် —

1. **Ranking over calibration** — Classification အတွက် ထိပ်ဆုံး class မှန်ရုံသာ လိုသည်။ $P(\text{spam}) = 0.99999$ ဟု ခန့်မှန်းသော်လည်း အမှန်တကယ် probability သည် 0.7 ဖြစ်နေပါကပင် classifier သည် spam ကို မှန်ကန်စွာ ရွေးချယ်နေဆဲ ဖြစ်သည်။
2. **High bias, low variance** — Independence ယူဆချက်သည် strong prior တစ်ခု ဖြစ်သည်။ Model ကို တင်းကျပ်စွာ ကန့်သတ်ထားသဖြင့် Overfitting ကို တားဆီးသည်။ Training data နည်းချိန်တွင် အနည်းငယ်မှားသော်လည်း တည်ငြိမ်သော model သည် သီအိုရီအရ မှန်သော်လည်း မတည်ငြိမ်သော model ထက် သာသည်။ ဤအချက်သည် bias-variance tradeoff ၏ လက်တွေ့ပြသမှု ဖြစ်သည်။
3. **Feature redundancy cancels out** — Correlated feature များသည် ထပ်နေသော evidence ပေးသည်။ Classifier သည် ထို evidence ကို နှစ်ကြိမ်ရေတွက်သော်လည်း မှန်ကန်သော class အတွက်လည်း နှစ်ကြိမ်ရေတွက်သည်။ "machine" နှင့် "learning" အမြဲတွဲပါလျှင် နှစ်လုံးလုံး "tech" class အတွက် evidence ဖြစ်ပြီး NB က မှန်သော class ဘက်တွင် နှစ်ဆရေတွက်ပေးသည်။

စတုတ္ထ လက်တွေ့အကြောင်းရင်းတစ်ခုမှာ အလွန်မြန်ခြင်း ဖြစ်သည်။ Training သည် frequency ရေတွက်သည့် single pass ဖြစ်ပြီး prediction သည် matrix multiplication ဖြစ်သည်။ Document တစ်သန်းကို စက္ကန့်ပိုင်းအတွင်း train လုပ်နိုင်သည်။ ထိုမြန်နှုန်းကြောင့် feature set အမျိုးမျိုးနှင့် experiment ပိုမိုပြုလုပ်နိုင်သည်။

### The Math Step by Step — အဆင့်ဆင့်တွက်ချက်ခြင်း

Class နှစ်ခု — spam နှင့် not-spam။ Vocabulary တွင် word သုံးလုံး — "free", "money", "meeting"။ Training data —

- Spam email များတွင် "free" 80 ကြိမ်၊ "money" 60 ကြိမ်၊ "meeting" 10 ကြိမ် (စုစုပေါင်း word 150)
- Not-spam email များတွင် "free" 5 ကြိမ်၊ "money" 10 ကြိမ်၊ "meeting" 100 ကြိမ် (စုစုပေါင်း word 115)
- Email အားလုံး၏ 40% သည် spam၊ 60% သည် not-spam

Laplace smoothing ($\alpha=1$) ဖြင့် —

```math
\begin{aligned}
P(\text{free} \mid \text{spam}) &= (80 + 1) / (150 + 3) = 81/153 = 0.529 \\
P(\text{money} \mid \text{spam}) &= (60 + 1) / (150 + 3) = 61/153 = 0.399 \\
P(\text{meeting} \mid \text{spam}) &= (10 + 1) / (150 + 3) = 11/153 = 0.072 \\[6pt]
P(\text{free} \mid \text{not-spam}) &= (5 + 1) / (115 + 3) = 6/118 = 0.051 \\
P(\text{money} \mid \text{not-spam}) &= (10 + 1) / (115 + 3) = 11/118 = 0.093 \\
P(\text{meeting} \mid \text{not-spam}) &= (100 + 1) / (115 + 3) = 101/118 = 0.856
\end{aligned}
```

Email အသစ်တွင် "free" 2 ကြိမ်၊ "money" 1 ကြိမ်၊ "meeting" 0 ကြိမ် ပါသည်။ Log space ဖြင့် တွက်လျှင် —

```math
\begin{aligned}
\log P(\text{spam} \mid \text{email}) &= \log(0.4) + 2 \log(0.529) + 1 \log(0.399) + 0 \log(0.072) \\
&= -0.916 + 2(-0.637) + (-0.919) + 0 \\
&= -3.109 \\[6pt]
\log P(\text{not-spam} \mid \text{email}) &= \log(0.6) + 2 \log(0.051) + 1 \log(0.093) + 0 \log(0.856) \\
&= -0.511 + 2(-2.976) + (-2.375) + 0 \\
&= -8.838
\end{aligned}
```

Spam သည် ကွာခြားချက်ကြီးစွာဖြင့် အနိုင်ရသည်။ "free" နှစ်ကြိမ်ပါခြင်းသည် spam အတွက် အားကောင်းသော evidence ဖြစ်သည်။ "meeting" မပါခြင်းသည် log sum နှစ်ခုလုံးအတွက် သုညသာ ထည့်ဝင်သည် ($0 \cdot \log P$) — Multinomial NB တွင် မပါသော word သည် အကျိုးသက်ရောက်မှု မရှိပေ။ Word မပါခြင်းကို တိုက်ရိုက် model လုပ်သည်မှာ Bernoulli NB ဖြစ်သည်။

### Three Variants — ပုံစံသုံးမျိုး

Naive Bayes တွင် variant သုံးခု ရှိသည်။ တစ်ခုချင်းသည် `P(feature | class)` ကို မတူညီစွာ model လုပ်သည်။

**Multinomial Naive Bayes** — feature ကို count အဖြစ် model လုပ်သည်။ Word frequency သို့မဟုတ် TF-IDF value ဖြစ်သော text data အတွက် အကောင်းဆုံး ဖြစ်သည် —

```math
P(\text{word}_i \mid \text{class}) = \frac{\text{count of } \text{word}_i \text{ in class} + \alpha}{\text{total words in class} + \alpha \cdot \text{vocab\_size}}
```

`alpha` သည် Laplace smoothing ဖြစ်သည်။ ဤ variant သည် text classification ၏ ပင်မလုပ်ငန်းစက် ဖြစ်သည်။

**Gaussian Naive Bayes** — feature ကို normal distribution အဖြစ် model လုပ်သည်။ Continuous feature အတွက် အကောင်းဆုံး ဖြစ်သည် —

```math
P(x_i \mid \text{class}) = \frac{1}{\sqrt{2 \pi \cdot \text{var}}} \cdot \exp\left(-\frac{(x_i - \text{mean})^2}{2 \cdot \text{var}}\right)
```

`mean` သည် ထို class ၏ ထို feature ပျမ်းမျှတန်ဖိုး၊ `var` သည် variance ဖြစ်သည်။ Class တစ်ခုချင်းစီသည် feature တစ်ခုချင်းစီအတွက် mean နှင့် variance ကိုယ်စီ ရရှိသည်။ Feature များသည် class အတွင်း bell curve ပုံစံ လိုက်နာသည့်အခါ ကောင်းစွာ အလုပ်လုပ်သည်။

**Bernoulli Naive Bayes** — feature ကို binary (ပါ/မပါ) အဖြစ် model လုပ်သည်။ Short text သို့မဟုတ် binary feature vector အတွက် အကောင်းဆုံး ဖြစ်သည် —

```math
P(\text{word}_i \mid \text{class}) = \frac{\text{docs in class containing } \text{word}_i + \alpha}{\text{total docs in class} + 2 \alpha}
```

Multinomial နှင့် မတူသည့်အချက်မှာ Bernoulli သည် word မပါခြင်းကို တိုက်ရိုက် penalize လုပ်ခြင်း ဖြစ်သည်။ "free" သည် spam တွင် ပုံမှန်ပါသော်လည်း ဤ email တွင် မပါလျှင် Bernoulli က ၎င်းကို spam ဆန့်ကျင်ဘက် evidence အဖြစ် ရေတွက်သည်။

**When to Use Each Variant** — variant ရွေးချယ်နည်း —

| Variant | Feature Type | Best For | Example |
|---------|-------------|----------|---------|
| Multinomial | Counts or frequencies | Text classification, bag-of-words | Email spam, topic classification |
| Gaussian | Continuous values | Tabular data with normal-ish features | Iris classification, sensor data |
| Bernoulli | Binary (0/1) | Short text, binary feature vectors | SMS spam, presence/absence features |

### Laplace Smoothing

Test data တွင် ပါသော word တစ်လုံးသည် training data ၏ class တစ်ခုတွင် လုံးဝ မပါခဲ့လျှင် smoothing မရှိဘဲ `P(word | class) = 0/N = 0` ဖြစ်သွားသည်။ သုညတစ်ခုသည် product တစ်ခုလုံးကို သုညဖြစ်စေပြီး အခြား evidence မည်မျှပင် အားကောင်းစေကာမူ `P(class | features) = 0` ဖြစ်သွားသည်။ မတွေ့ဖူးသော word တစ်လုံးတည်းက prediction တစ်ခုလုံးကို ဖျက်ဆီးနိုင်သည်။

Laplace smoothing သည် feature count တိုင်းကို count အသေး `alpha` (ပုံမှန်အားဖြင့် 1) ပေါင်းထည့်သည် —

```math
P(\text{word}_i \mid \text{class}) = \frac{\text{count}(\text{word}_i, \text{class}) + \alpha}{\text{total\_words\_in\_class} + \alpha \cdot \text{vocab\_size}}
```

$\alpha=1$ ဖြင့် word တိုင်းသည် အနည်းဆုံး probability အနည်းငယ် ရရှိသည်။ Test email တွင် "discombobulate" ပေါ်လာသော်လည်း spam probability မသေတော့ပေ။ ဤ smoothing တွင် Bayesian အဓိပ္ပာယ်ရှိသည် — word distribution များပေါ်တွင် uniform Dirichlet prior တင်ခြင်းနှင့် ညီမျှသည်။

Alpha မြင့်လျှင် smoothing ပိုအားကောင်းပြီး distribution ပိုညီညာသွားသည်။ Alpha နိမ့်လျှင် model သည် data ကို ပိုယုံကြည်သည်။ Alpha သည် tune လုပ်ရမည့် hyperparameter ဖြစ်သည် —

| Alpha | Effect | When to use |
|-------|--------|-------------|
| 0.001 | Almost no smoothing, trust the data | Very large training set, no unseen features expected |
| 0.1 | Light smoothing | Large training set |
| 1.0 | Standard Laplace smoothing | Default starting point |
| 10.0 | Heavy smoothing, flattens distributions | Very small training set, many unseen features expected |

### Log-Space Computation

1 ထက်ငယ်သော probability ရာချီကို မြှောက်လျှင် floating-point underflow ဖြစ်သည်။ အမှန်တကယ်တန်ဖိုးသည် အလွန်သေးငယ်သော positive number ဖြစ်သော်လည်း floating point တွင် သုည ဖြစ်သွားသည်။ ဖြေရှင်းနည်းမှာ log space တွင် အလုပ်လုပ်ခြင်း ဖြစ်သည် — probability များကို မမြှောက်ဘဲ logarithm များကို ပေါင်းသည် —

```math
\log P(\text{class} \mid x_1, x_2, \ldots, x_n) = \log P(\text{class}) + \sum_i \log P(x_i \mid \text{class})
```

ဤသို့ဖြင့် prediction သည် dot product ဖြစ်သွားသည် —

```text
log_scores = X @ log_feature_probs.T + log_class_priors
prediction = argmax(log_scores)
```

Matrix multiplication ဖြစ်သွားသဖြင့် Naive Bayes prediction အလွန်မြန်သည် — single-layer linear model နှင့် တူညီသော operation ဖြစ်သည်။

### Classification Pipeline

**Figure 1 — Naive Bayes text classification pipeline**

```mermaid
flowchart LR
    A[Raw Text] --> B[Tokenize]
    B --> C[Build Vocabulary]
    C --> D[Count Word Frequencies]
    D --> E[Apply Smoothing]
    E --> F[Compute Log Probabilities]
    F --> G[Predict: argmax log score]
```

**ပုံရှင်းလင်းချက် (Figure 1):** Raw text ကို token ခွဲခြင်းမှ စတင်သည်။ Vocabulary တည်ဆောက်ပြီး word frequency ရေတွက်သည်။ ထို့နောက် Laplace smoothing ထည့်ပြီး log probability တွက်သည်။ နောက်ဆုံးတွင် class တစ်ခုချင်း၏ log score ကို နှိုင်းယှဉ်ကာ argmax ဖြင့် prediction ထုတ်သည်။ Pipeline တစ်ခုလုံးသည် training တွင် single pass၊ prediction တွင် matrix multiplication သာ ဖြစ်သည်။

### Build It — MultinomialNB နှင့် GaussianNB

SOURCE.md ၏ `code/naive_bayes.py` သည် variant နှစ်ခုလုံးကို သုညမှ implement လုပ်ထားသည်။

**MultinomialNB** ၏ အဆင့်များ —

1. `fit(X, y)` — class တစ်ခုချင်းအတွက် feature frequency ရေတွက်သည်။ Laplace smoothing ပေါင်းထည့်ပြီး log probability တွက်သည်။ Class prior (class frequency ၏ log) ကို သိမ်းသည်။
2. `predict_log_proba(X)` — sample တစ်ခုချင်းအတွက် class အားလုံး၏ $\log P(\text{class})$ + $\sum \log P(\text{feature}_i \mid \text{class})$ ကို တွက်သည်။ ၎င်းသည် `X @ log_probs.T + log_priors` matrix multiplication ဖြစ်သည်။
3. `predict(X)` — log probability အမြင့်ဆုံး class ကို ပြန်ပေးသည်။

**GaussianNB** သည် continuous feature အတွက် class တစ်ခုချင်း၊ feature တစ်ခုချင်း၏ mean နှင့် variance ကို ခန့်မှန်းသည်။ Variance တိုင်းကို `1e-9` ပေါင်းထည့်ထားခြင်းဖြင့် zero variance ပြဿနာကို ကာကွယ်သည်။ Prediction တွင် feature တစ်ခုချင်း၏ Gaussian PDF ကို မြှောက်သည် (log space တွင် ပေါင်းသည်)။

**Demo — Text Classification** — synthetic bag-of-words data ဖြင့် class နှစ်ခု (tech article နှင့် sports article) ကို simulate လုပ်သည်။ "Word" 200 လုံး (feature column 200 ခု) ဖန်တီးသည်။ Word 0–39 သည် tech တွင် frequency မြင့်ပြီး sports တွင် နိမ့်သည်။ Word 80–119 သည် sports တွင် မြင့်ပြီး tech တွင် နိမ့်သည်။ Word 40–79 သည် နှစ်ခုလုံးတွင် အလယ်အလတ် ဖြစ်သည်။ ဤသို့ဖြင့် class indicator အားကောင်းသော word နှင့် noise word ရောနေသည့် လက်တွေ့ဆန်သော အခြေအနေ ဖြစ်လာသည်။

**Demo — Continuous Features** — Iris ကဲ့သို့ data (class 3 ခု၊ feature 4 ခု၊ Gaussian cluster) ကို ဖန်တီးပြီး GaussianNB ဖြင့် ခွဲခြားသည်။ Class တစ်ခုချင်းတွင် center (mean vector) နှင့် spread (variance) မတူညီပေ။ ထို့ပြင် alpha အမျိုးမျိုးဖြင့် smoothing comparison၊ training sample 20 မှ 1600 အထိ တိုးစမ်းသည့် training size experiment၊ class တစ်ခုချင်း၏ precision, recall, F1 ပြသော confusion matrix တို့ကိုလည်း ပြသသည်။ Sample အလွန်နည်းချိန်တွင်ပင် NB သည် accuracy ကောင်းရရှိခြင်းမှာ ၎င်း၏ အဓိကအားသာချက် ဖြစ်သည်။

**Prediction Speed** — sample $n$ ခု၊ feature $d$ ခု၊ class $k$ ခုအတွက် —

- MultinomialNB: matrix multiply $(n \times d) \mathbin{@} (d \times k) = O(n \cdot d \cdot k)$
- GaussianNB: Gaussian PDF evaluation $n \cdot k$ ကြိမ်၊ တစ်ကြိမ်လျှင် feature $d$ ခု = $O(n \cdot d \cdot k)$

နှစ်ခုလုံးသည် dimension တိုင်းတွင် linear ဖြစ်သည်။ Training point အားလုံးနှင့် distance တွက်ရသော KNN၊ support vector အားလုံးနှင့် kernel တွက်ရသော RBF SVM တို့နှင့် ယှဉ်လျှင် NB ၏ prediction သည် order of magnitude ချီ၍ ပိုမြန်သည်။

### Use It — လက်တွေ့အသုံးချခြင်း

sklearn တွင် variant နှစ်ခုလုံးသည် one-liner ဖြစ်သည် —

```python
from sklearn.naive_bayes import GaussianNB, MultinomialNB

gnb = GaussianNB()
gnb.fit(X_train, y_train)
mnb = MultinomialNB(alpha=1.0)
mnb.fit(X_train_counts, y_train)
```

Text classification အတွက် `CountVectorizer` နှင့် `Pipeline` ကို တွဲသုံးသည် — vectorizer က raw text ကို count vector ပြောင်းပြီး classifier က သင်ယူသည်။

**TF-IDF with Naive Bayes** — raw word count သည် word တိုင်းကို occurrence တစ်ခုချင်း တန်ဖိုးတူ ပေးသည်။ သို့သော် "the", "is" ကဲ့သို့ common word များသည် class တိုင်းတွင် ပေါများသဖြင့် အချက်အလက် မသယ်ဆောင်ပေ။ TF-IDF (Term Frequency – Inverse Document Frequency) သည် common word ကို downweight လုပ်ပြီး ရှားပါး၍ ခွဲခြားပေးနိုင်သော word ကို upweight လုပ်သည်။ TF-IDF value များသည် non-negative ဖြစ်သဖြင့် MultinomialNB နှင့် အလုပ်လုပ်သည်။ TF-IDF + MultinomialNB (alpha=0.1 ကဲ့သို့ light smoothing) သည် text classification ၏ အားကောင်းဆုံး baseline တစ်ခု ဖြစ်ပြီး training sample 10,000 အောက် data များတွင် ပိုရှုပ်ထွေးသော model များကို မကြာခဏ နိုင်သည်။

**BernoulliNB for Short Text** — tweet, SMS, chat message ကဲ့သို့ short text တွင် BernoulliNB သည် MultinomialNB ထက် သာနိုင်သည်။ Short text တွင် word count နည်းသဖြင့် frequency information သည် noisy ဖြစ်သည်။ Presence/absence သာ ကြည့်သော Bernoulli က ပိုစိတ်ချရသည်။ `CountVectorizer(binary=True)` ဖြင့် count အားလုံးကို 0/1 ပြောင်းရမည် — `binary=True` မပါလျှင် BernoulliNB သည် ၎င်းအတွက် ရည်ရွယ်ဖန်တီးထားခြင်း မဟုတ်သော count များကို မြင်နေရမည် ဖြစ်သည်။

**Calibrating NB Probabilities** — NB ၏ probability များသည် calibration ညံ့သည်။ NB က $P(\text{spam}) = 0.95$ ဟု ပြောသော်လည်း အမှန်တကယ် probability သည် 0.7 ဖြစ်နိုင်သည်။ Threshold သတ်မှတ်ရန် သို့မဟုတ် model အခြားနှင့် ပေါင်းရန် probability စိတ်ချရမှု လိုအပ်လျှင် sklearn ၏ `CalibratedClassifierCV` ကို သုံးရမည် —

```python
from sklearn.calibration import CalibratedClassifierCV

calibrated_nb = CalibratedClassifierCV(MultinomialNB(), cv=5, method="sigmoid")
calibrated_nb.fit(X_train, y_train)
proba = calibrated_nb.predict_proba(X_test)
```

၎င်းသည် NB ၏ raw score ပေါ်တွင် cross-validation ဖြင့် logistic regression တစ်ခု ထပ်တင်ခြင်း ဖြစ်သည်။ ရလဒ် probability များသည် အမှန်တကယ် class frequency နှင့် ပိုနီးကပ်လာသည်။

**Common Gotchas** — မကြာခဏတွေ့ရသော အမှားများ —

1. **Negative feature values** — MultinomialNB သည် non-negative feature လိုအပ်သည်။ Negative value ပါလျှင် (standardized feature ကဲ့သို့) GaussianNB သို့ ပြောင်းရမည်၊ သို့မဟုတ် feature ကို positive ဖြစ်အောင် shift လုပ်ရမည်။
2. **Zero variance features** — GaussianNB သည် variance ဖြင့် စားသည်။ Class တစ်ခုတွင် feature တန်ဖိုးအားလုံး တူညီနေလျှင် တွက်ချက်မှု ပျက်သည်။ Variance တိုင်းကို smoothing term အသေး (`1e-9`) ပေါင်းထည့်ခြင်းဖြင့် ကာကွယ်သည်။
3. **Class imbalance** — Email 99% သည် not-spam ဖြစ်လျှင် prior $P(\text{not-spam}) = 0.99$ သည် အလွန်အားကောင်းပြီး likelihood evidence ကို လွှမ်းမိုးသွားသည်။ Class prior ကို manually သတ်မှတ်နိုင်သည် (sklearn တွင် `class_prior` parameter)။
4. **Feature scaling** — MultinomialNB သည် scaling မလို (count ပေါ်တွင် အလုပ်လုပ်သည်)။ GaussianNB လည်း scaling မလို (per-feature statistic ခန့်မှန်းသဖြင့် ဖြစ်သည်)။ ဤအချက်သည် scale sensitive ဖြစ်သော logistic regression နှင့် SVM ထက် အားသာချက် ဖြစ်သည်။

### Ship It — When Naive Bayes Fails

NB သည် independence ယူဆချက်ကြောင့် probability သာမက **ranking ပါ မှားသွားသည့်အခါ** ကျရှုံးသည်။ ထိုအခြေအနေများမှာ —

1. **Strong feature interactions** — Class သည် feature နှစ်ခု၏ combination ပေါ်တွင် မူတည်ပြီး တစ်ခုချင်းစီပေါ်တွင် မမူတည်လျှင် (XOR ကဲ့သို့ pattern) NB လုံးဝ လွဲသွားမည်။ Feature တစ်ခုချင်းသည် evidence မပေးနိုင်သဖြင့် NB က nonlinear combination မလုပ်နိုင်ပေ။
2. **Highly correlated features with opposing evidence** — Feature A က "spam"၊ feature B က "not-spam" ဟု ပြောပြီး A နှင့် B သည် လက်တွေ့တွင် အမြဲတူညီနေလျှင် NB သည် မရှိသော ဆန့်ကျင်ဘက် evidence ကို မြင်သွားမည်။
3. **Very large training sets** — Data လုံလောက်လာလျှင် logistic regression ကဲ့သို့ discriminative model များသည် အမှန်တကယ် decision boundary ကို သင်ယူပြီး NB ကို ကျော်တက်သွားသည်။ Data နည်းချိန်က အထောက်အကူဖြစ်ခဲ့သော independence ယူဆချက်သည် ယခု model ကို နောက်ပြန်ဆွဲထားသည့် အရာ ဖြစ်လာသည်။

လက်တွေ့တွင် text classification အတွက် ဤ failure mode များ ရှားသည်။ Text feature များသည် များပြားပြီး တစ်ခုချင်း အားပျော့ကာ independence ယူဆချက်၏ error များသည် အချင်းချင်း ပယ်ဖျက်သွားတတ်သည်။ Strongly correlated feature နည်းပါးသော tabular data အတွက်မူ logistic regression သို့မဟုတ် tree-based model ကို ဦးစားပေး စဉ်းစားသင့်သည်။

### Exercises နှင့် Further Reading (SOURCE မှ)

SOURCE.md ၏ လေ့ကျင့်ခန်းများမှာ — (1) alpha 0.01, 0.1, 1.0, 10.0, 100.0 ဖြင့် smoothing experiment ပြုလုပ်ပြီး accuracy peak ရှာခြင်း၊ (2) correlated word နှစ်လုံး၏ joint probability နှင့် independence product နှိုင်းယှဉ်ခြင်း၊ (3) BernoulliNB ကိုယ်တိုင် implement လုပ်ခြင်း၊ (4) training sample 100 မှ 10,000 အထိ NB vs logistic regression နှိုင်းယှဉ်ခြင်း၊ (5) precision နှင့် recall ဖြင့် evaluate လုပ်သော spam filter အပြည့်အစုံ တည်ဆောက်ခြင်း (accuracy သက်သက် မဟုတ် — Imbalanced Data (class အချိုးအစား မညီမျှသော data) တွင် accuracy သည် လှည့်စားနိုင်သဖြင့် ဖြစ်သည်)။ ဤ course ၏ lab သည် ထိုအယူအဆများကို stdlib ဖြင့် လေ့ကျင့်စေသည်။ Further Reading — scikit-learn Naive Bayes docs၊ McCallum & Nigam (1998)၊ Rennie et al. (2003) "Tackling the Poor Assumptions of Naive Bayes Text Classifiers"၊ Ng & Jordan (2001)။

![Bayes spam classification plate](../../images/ch05_bayes_spam.svg)

*Figure — prior နှင့် word likelihood ပေါင်းစပ်ကာ spam posterior တွက်ပုံ။*

**Figure 2 — Posterior ဆုံးဖြတ်ချက် စီးဆင်းပုံ**

```mermaid
flowchart TD
    A[Email အသစ် ရောက်လာသည်] --> B[Tokenize လုပ်ပြီး word count ရေတွက်]
    B --> C[Class တိုင်းအတွက် log prior + sum log likelihood တွက်]
    C --> D{Log score အမြင့်ဆုံး class ရွေးချယ်}
    D -->|spam score မြင့်| E[Spam folder သို့ ပို့]
    D -->|not-spam score မြင့်| F[Inbox တွင် ထား]
```

**ပုံရှင်းလင်းချက် (Figure 2):** Email အသစ်တစ်စောင် ရောက်လာလျှင် token ခွဲပြီး count ရေတွက်သည်။ Class တစ်ခုချင်းအတွက် log prior နှင့် log likelihood ပေါင်းလဒ်ကို တွက်သည်။ Evidence term သည် class အားလုံးအတွက် တူညီသဖြင့် ထည့်တွက်စရာ မလိုပေ။ Log score အမြင့်ဆုံး class က အနိုင်ရပြီး ထိုဆုံးဖြတ်ချက်အတိုင်း email ကို လမ်းကြောင်းပေးသည်။

## နည်းလမ်း နှိုင်းယှဉ်ချက်

Naive Bayes နှင့် Logistic Regression နှစ်ခုလုံးသည် text အတွက် linear classifier ဖြစ်သည်။ ကွာခြားချက်မှာ မည်သည့်အရာကို model လုပ်သည်တွင် ဖြစ်သည် —

| Aspect | Naive Bayes | Logistic Regression |
|--------|------------|-------------------|
| Type | Generative (models $P(X \mid Y)$) | Discriminative (models $P(Y \mid X)$) |
| Training | Count frequencies | Optimize loss function |
| Small data | Better (strong prior helps) | Worse (not enough to estimate weights) |
| Large data | Worse (wrong assumption hurts) | Better (flexible boundary) |
| Features | Assumes independence | Handles correlations |
| Speed | Single pass, very fast | Iterative optimization |
| Calibration | Poor probabilities | Better probabilities |

Generative model သည် data မည်သို့ ဖြစ်ပေါ်လာသည်ကို model လုပ်ပြီး Bayes' theorem ဖြင့် posterior ကို ရယူသည်။ Discriminative model သည် decision boundary ကို တိုက်ရိုက် သင်ယူသည်။ လက်တွေ့စည်းမျဉ်း — Naive Bayes ဖြင့် စတင်ပါ။ Data လုံလောက်လာပြီး NB ၏ accuracy သည် plateau ဖြစ်လာလျှင် logistic regression သို့ ပြောင်းပါ။

Variant သုံးခု၏ နှိုင်းယှဉ်ချက်ကို အထက် "When to Use Each Variant" ဇယားတွင် ဖော်ပြထားသည် — Multinomial သည် count data အတွက် အားကောင်းပြီး zero count ပြဿနာကို smoothing ဖြင့် ဖြေရှင်းရသည်။ Gaussian သည် continuous feature အတွက် သဘာဝကျပြီး zero variance ကို `1e-9` ဖြင့် ကာကွယ်ရသည်။ Bernoulli သည် short text အတွက် သင့်တော်ပြီး word မပါခြင်းကိုပါ evidence အဖြစ် သုံးနိုင်သည်။

## AI နှင့် ဆက်စပ်မှု (AI Connection)

ယနေ့ ဉာဏ်ရည်တု (Artificial Intelligence) system များတွင် Naive Bayes သည် နေရာနှစ်ခု၌ ဆက်လက် အရေးပါသည်။ ပထမ — production ML pipeline ၏ **baseline** အဖြစ် ဖြစ်သည်။ Feature store မှ ထုတ်သော sparse text feature များပေါ်တွင် TF-IDF + MultinomialNB သည် စက္ကန့်ပိုင်းအတွင်း train နိုင်သဖြင့် model monitoring ၏ reference point အဖြစ် သုံးနိုင်သည် — ရှုပ်ထွေးသော model ၏ accuracy သည် ဤ baseline ကို သိသာစွာ မကျော်လျှင် deploy မလုပ်သင့်ပေ။ LLM evaluation တွင်လည်း ရိုးရှင်းသော classifier baseline တစ်ခုထားခြင်းဖြင့် မျိုးဆက်သစ် model ၏ တန်ဖိုးကို တိုင်းတာနိုင်သည်။ ဒုတိယ — **probability calibration** သင်ခန်းစာ ဖြစ်သည်။ NB ၏ overconfident probability (0.99999 ဟု ပြောပြီး အမှန် 0.7 ဖြစ်ခြင်း) သည် ယနေ့ LLM များ၏ confidence နှင့် တူညီသော ပြဿနာ ဖြစ်သည် — model ၏ score ကို ranking အဖြစ် သုံးခြင်းနှင့် probability အဖြစ် ယုံကြည်ခြင်းသည် မတူညီပေ။ Agent tool calling တွင် router classifier အဖြစ် light-weight NB ကို သုံးနိုင်ပြီး၊ RAG system ၏ document routing အဆင့်တွင်လည်း sparse feature ပေါ်တွင် မြန်ဆန်သော ခွဲခြားမှု ပေးနိုင်သည်။

## လက်တွေ့ဥပမာ

အထက်ပါ spam ဥပမာကို Python stdlib ဖြင့် ကိုယ်တိုင်တွက်ကြည့်မည်။ အောက်ပါ snippet ကို run နိုင်သည် —

```python
import math

# SOURCE example: vocabulary = free, money, meeting; alpha = 1
counts_spam = {"free": 80, "money": 60, "meeting": 10}
counts_ham = {"free": 5, "money": 10, "meeting": 100}
vocab = ["free", "money", "meeting"]
alpha = 1.0

def word_probs(counts):
    total = sum(counts.values())
    return {w: (counts[w] + alpha) / (total + alpha * len(vocab)) for w in vocab}

p_spam, p_ham = word_probs(counts_spam), word_probs(counts_ham)
email = {"free": 2, "money": 1, "meeting": 0}

log_spam = math.log(0.4) + sum(n * math.log(p_spam[w]) for w, n in email.items())
log_ham = math.log(0.6) + sum(n * math.log(p_ham[w]) for w, n in email.items())

print(f"P(free|spam)   = {p_spam['free']:.3f}")
print(f"P(meeting|ham) = {p_ham['meeting']:.3f}")
print(f"log score spam     = {log_spam:.3f}")
print(f"log score not-spam = {log_ham:.3f}")
print("prediction:", "spam" if log_spam > log_ham else "not-spam")
```

တကယ် run ရလဒ် —

```text
P(free|spam)   = 0.529
P(meeting|ham) = 0.856
log score spam     = -3.108
log score not-spam = -8.841
prediction: spam
```

SOURCE ၏ လက်တွက်ရလဒ် (-3.109, -8.838) နှင့် အနည်းငယ်ကွာခြားသည်မှာ SOURCE က log တန်ဖိုးများကို ဒသမ ၃ နေရာဖြတ်ပြီးမှ ပေါင်းသောကြောင့် ဖြစ်သည်။ Full precision ဖြင့်တွက်လျှင် -3.108 နှင့် -8.841 ရသည်။ ဆုံးဖြတ်ချက် (spam) မှာမူ တူညီသည်။ Lab ၏ exercise 4 တွင် ဤနည်းလမ်းအတိုင်း spam filter အပြည့်အစုံကို run နိုင်သည်။

## သတိထားရမည့်အချက်များ

- **Unseen token** — smoothing မပါလျှင် မတွေ့ဖူးသော word တစ်လုံးက posterior တစ်ခုလုံးကို သုညဖြစ်စေသည်။ Alpha ကို မမေ့ရ။
- **Underflow** — probability များကို တိုက်ရိုက်မြှောက်လျှင် floating point သုညဖြစ်သွားနိုင်သည်။ Log space တွင်သာ ပေါင်းရမည်။
- **Wrong metric** — Spam သည် Imbalanced Data ဖြစ်တတ်သည်။ Accuracy သက်သက်ကြည့်လျှင် all-ham classifier က 99% ရနိုင်သည်။ Precision နှင့် recall ကို တွဲကြည့်ရမည် — ham ကို spam ဟု မှားပိတ်ခြင်း (false positive) သည် spam လွတ်သွားခြင်းထက် ပိုနစ်နာတတ်သည်။
- **Calibration ကို မယုံရ** — NB ၏ probability ကို threshold သတ်မှတ်ရာတွင် တိုက်ရိုက်မသုံးမီ `CalibratedClassifierCV` ကဲ့သို့ calibration လုပ်သင့်သည်။
- **Leakage** — Vocabulary နှင့် smoothing statistics ကို training data ပေါ်တွင်သာ fit လုပ်ရမည်။ Test data ၏ word များကို vocabulary တည်ဆောက်ရာတွင် ထည့်သွင်းခြင်းသည် leakage ဖြစ်သည်။
- **Drift** — Spam သမားများသည် စကားလုံးပြောင်းလဲတတ်သဖြင့် word distribution သည် အချိန်နှင့်အမျှ drift ဖြစ်သည်။ Model ကို ပုံမှန် retrain လုပ်ရမည်။
- **Variant မှားရွေးခြင်း** — Continuous feature ကို MultinomialNB ပေါ်တင်ခြင်း၊ count data ကို BernoulliNB ပေါ် `binary=True` မပါဘဲ တင်ခြင်းတို့သည် ဆိုးရွားသော အမှားများ ဖြစ်သည်။

## မိမိကိုယ်ကို စစ်ဆေးခြင်း

1. Bayes' theorem တွင် evidence term `P(features)` ကို ဘာကြောင့် လျစ်လျူရှုနိုင်သနည်း။
   **အဖြေ** — Class အားလုံးအတွက် တူညီသော constant ဖြစ်သဖြင့် ranking ကို မပြောင်းလဲစေသောကြောင့် ဖြစ်သည်။
2. Independence ယူဆချက် မှားယွင်းသော်လည်း classification မှန်ကန်နေသည်မှာ အဘယ်ကြောင့်နည်း။
   **အဖြေ** — Classification သည် probability အတိအကျမလိုဘဲ ranking သာလိုသည်။ ယူဆချက်၏ error သည် class အားလုံးကို ဆင်တူစွာ သက်ရောက်သဖြင့် အနိုင်ရ class မပြောင်းလဲပေ။
3. Alpha=1 smoothing တွင် denominator ၌ `alpha * vocab_size` ပေါင်းထည့်သည်မှာ အဘယ်ကြောင့်နည်း။
   **အဖြေ** — Word တိုင်းကို alpha ပေါင်းထည့်သဖြင့် စုစုပေါင်း count သည် vocab_size × alpha တိုးလာသည်။ Probability များ၏ ပေါင်းလဒ် 1 ဖြစ်နေစေရန် denominator ကိုလည်း ညီညာစွာ တိုးရမည် ဖြစ်သည်။
4. Log space တွင် ပေါင်းခြင်းသည် မူရင်း မြှောက်ခြင်းနှင့် မည်သို့ ညီမျှသနည်း။
   **အဖြေ** — $\log(a \cdot b) = \log a + \log b$ ဖြစ်သည်။ Log သည် monotonic increasing ဖြစ်သဖြင့် argmax ရလဒ် မပြောင်းလဲဘဲ underflow ကို ရှောင်နိုင်သည်။

## Technical review notes

- SOURCE.md ၏ formula အားလုံး (Bayes' theorem, independence product, Multinomial/Gaussian/Bernoulli likelihood, Laplace smoothing, log-space sum) ကို မူရင်းအတိုင်း ထိန်းသိမ်းထားသည်။ Variable တိုင်း၏ အဓိပ္ပာယ်ကို မြန်မာလို ရှင်းပြထားသည်။
- SOURCE ၏ spam ဥပမာတွက်ချက်မှုကို ပြန်လည်စစ်ဆေးခဲ့သည် — 81/153 = 0.5294…၊ 101/118 = 0.8559… မှန်ကန်သည်။ သို့သော် log sum (-3.109, -8.838) သည် intermediate log တန်ဖိုးများကို ဒသမ ၃ နေရာ ဖြတ်ထားသောကြောင့် rounding error ပါသည်။ Full precision တွက်ချက်မှုအရ -3.108 နှင့် -8.841 ဖြစ်သည်။ လက်တွေ့ဥပမာတွင် တကယ် run ရလဒ်ကို ဖော်ပြပြီး ဤကွာခြားချက်ကို ရှင်းလင်းထားသည်။
- Gaussian PDF `P(x=1 | mean=0, var=1) = 0.241971` ကို lab exercise 1 တွင် analytic တန်ဖိုး `exp(-0.5)/sqrt(2*pi)` နှင့် တိုက်စစ်ထားသည်။
- သမိုင်းအချက်များ — Thomas Bayes (1701–1761)၊ 1763 တွင် Richard Price က စာတမ်းတင်သွင်းခြင်း၊ Laplace ၏ 1774 ဖွံ့ဖြိုးမှု၊ Sahami et al. (1998)၊ Paul Graham (2002) — တို့သည် well-established အချက်များ ဖြစ်သည်။ SOURCE.md တွင် သမိုင်းအပိုင်း သီးသန့်မပါသဖြင့် ဤအချက်များကို ပြင်ပအသိပညာဖြင့် ဖြည့်စွက်ထားကြောင်း မှတ်တမ်းတင်သည်။ Ng & Jordan (2001)၊ McCallum & Nigam (1998)၊ Rennie et al. (2003) တို့ကို SOURCE ၏ Further Reading မှ တိုက်ရိုက်ကိုးကားသည်။
- Lab သည် brief ၏ 4-exercise plan အတိုင်း ဖြစ်သည် (gaussian_pdf_and_prior, naive_bayes_fit_predict, laplace_smoothing, spam_filter_tiny)။ MODULE_SPEC ၏ အမည်ဟောင်းများ (bayes_rule, log_space စသည်) နှင့် မတူညီသည်မှာ brief plan ကို ဦးစားပေးသောကြောင့် ဖြစ်သည်။ Log-space computation ကို exercise 2–4 အားလုံးတွင် အသုံးပြုထားသည်။
- မသေချာသေးသည့်အချက် — "63% of samples in bootstrap" ကဲ့သို့ ကိန်းဂဏန်းများသည် ဤ module တွင် မပါဝင်ပေ (Module 06 တွင်သာ သက်ဆိုင်သည်)။ SOURCE ၏ synthetic demo (word 200 ခု) သည် numpy ပေါ်မူတည်သဖြင့် ဤ course lab တွင် stdlib toy data ဖြင့် အစားထိုးထားသည်။