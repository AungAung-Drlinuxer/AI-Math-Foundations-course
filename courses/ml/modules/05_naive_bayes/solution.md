# Module 05 — Lab Solutions

အောက်ပါ code များသည် [lab.py](lab.py) ၏ အလုပ်လုပ်သော implementation ဖြစ်သည်။ Run ရလဒ်များသည် course root မှ `python3 modules/05_naive_bayes/lab.py` ဖြင့် တကယ် run ခဲ့သော output များ ဖြစ်သည်။

## Exercise 1 — gaussian_pdf_and_prior

```python
import math

def gaussian_pdf(x, mean, var):
    return (1.0 / math.sqrt(2.0 * math.pi * var)) * math.exp(
        -((x - mean) ** 2) / (2.0 * var)
    )

pdf = gaussian_pdf(1.0, 0.0, 1.0)
assert abs(pdf - 0.24197072451914337) < 1e-12
assert abs(gaussian_pdf(0.0, 0.0, 1.0) - 1.0 / math.sqrt(2.0 * math.pi)) < 1e-12
prior_spam, prior_ham = 40 / 100, 60 / 100
assert abs(prior_spam - 0.4) < 1e-12 and abs(prior_ham - 0.6) < 1e-12
assert abs(math.log(prior_spam) - (-0.916290731874155)) < 1e-9
```

**အဘယ်ကြောင့် ဤနည်းဖြင့် ဖြေရှင်းသနည်း** — Gaussian PDF formula သည် SOURCE ၏ GaussianNB likelihood ဖြစ်သည်။ x = 1, mean = 0, var = 1 တွင် exponent သည် -0.5 ဖြစ်သဖြင့် analytic တန်ဖိုး $e^{-0.5}/\sqrt{2\pi}$ ကို တိုက်ရိုက်တွက်နိုင်သည်။ ၎င်းနှင့် တိုက်စစ်ခြင်းဖြင့် implementation ၏ constant များ (2π, 2·var) မှန်ကန်ကြောင်း သက်သေပြသည်။ Prior သည် class count / total count ဖြစ်ပြီး log prior သည် log-space prediction ၏ bias term ဖြစ်သည်။

တကယ် run ရလဒ် —

```text
  P(x=1 | mean=0, var=1) = 0.241971
  P(spam) = 0.4, P(not-spam) = 0.6, log P(spam) = -0.916291
[OK] exercise_1 — gaussian_pdf_and_prior: PDF 0.241971 and priors 0.4/0.6 verified
```

## Exercise 2 — naive_bayes_fit_predict

```python
class GaussianNB:
    def fit(self, X, y):
        self.classes = sorted(set(y))
        self.stats = {}
        self.log_prior = {}
        n = len(y)
        for c in self.classes:
            rows = [X[i] for i in range(n) if y[i] == c]
            d = len(rows[0])
            means = [sum(r[j] for r in rows) / len(rows) for j in range(d)]
            variances = [
                sum((r[j] - means[j]) ** 2 for r in rows) / len(rows) + 1e-9
                for j in range(d)
            ]
            self.stats[c] = (means, variances)
            self.log_prior[c] = math.log(len(rows) / n)
        return self

    def log_scores(self, x):
        scores = {}
        for c in self.classes:
            means, variances = self.stats[c]
            s = self.log_prior[c]
            for j, xj in enumerate(x):
                s += math.log(gaussian_pdf(xj, means[j], variances[j]))
            scores[c] = s
        return scores

    def predict(self, x):
        scores = self.log_scores(x)
        return max(scores, key=scores.get)
```

**အဘယ်ကြောင့် ဤနည်းဖြင့် ဖြေရှင်းသနည်း** — Fit အဆင့်တွင် class တစ်ခုချင်း၊ feature တစ်ခုချင်း၏ mean နှင့် population variance ကို ရေတွက်သည်။ Variance ကို `1e-9` ပေါင်းထည့်ခြင်းသည် SOURCE ၏ zero-variance gotcha ကို ကာကွယ်သည်။ Predict အဆင့်တွင် feature တိုင်း၏ log PDF ကို ပေါင်းခြင်းသည် independence ယူဆချက်အရ probability မြှောက်ခြင်းနှင့် ညီမျှပြီး underflow ကို ရှောင်သည်။ Log သည် monotonic ဖြစ်သဖြင့် argmax သည် posterior argmax အတိုင်း ဖြစ်သည်။ Cluster နှစ်ခု ကွာဝေးသဖြင့် မှားယွင်း class ၏ log score သည် -1000 ကျော်အထိ နိမ့်ကျသွားသည်။

တကယ် run ရလဒ် —

```text
  log scores at [1.0, 1.0]: class 0 = 1.457, class 1 = -1024.829
  log scores at [5.0, 5.0]: class 0 = -983.686, class 1 = 1.457
[OK] exercise_2 — naive_bayes_fit_predict: Gaussian NB posterior argmax correct on both test points
```

## Exercise 3 — laplace_smoothing

```python
vocab = ["free", "win", "meeting", "report", "unicorn"]
train_counts = {
    "spam": {"free": 5, "win": 3, "meeting": 0, "report": 0, "unicorn": 0},
    "ham": {"free": 0, "win": 0, "meeting": 4, "report": 3, "unicorn": 0},
}
test_doc = ["free", "unicorn"]
alpha, v = 1.0, len(vocab)

# smoothing မပါ — zero factor က product တစ်ခုလုံးကို သုညဖြစ်စေသည်
unsmoothed = {}
for c, counts in train_counts.items():
    total = sum(counts.values())
    p = 1.0
    for t in test_doc:
        p *= counts[t] / total
    unsmoothed[c] = p

# Laplace smoothing ဖြင့်
log_scores = {}
for c, counts in train_counts.items():
    total = sum(counts.values())
    probs = {w: (counts[w] + alpha) / (total + alpha * v) for w in vocab}
    s = math.log(0.5)
    for t in test_doc:
        s += math.log(probs[t])
    log_scores[c] = s
prediction = max(log_scores, key=log_scores.get)
assert prediction == "spam"
```

**အဘယ်ကြောင့် ဤနည်းဖြင့် ဖြေရှင်းသနည်း** — "unicorn" သည် class နှစ်ခုလုံးတွင် count 0 ဖြစ်သဖြင့် smoothing မပါလျှင် likelihood product နှစ်ခုလုံး သုညဖြစ်ပြီး ခွဲခြား၍ မရတော့ပေ။ Alpha = 1 ပေါင်းထည့်လျှင် P(unicorn | spam) = 1/13, P(unicorn | ham) = 1/12 ဖြစ်လာသည် — denominator တွင် total + alpha·vocab_size ပေါင်းရခြင်းမှာ word တိုင်းကို alpha ပေါင်းသဖြင့် ဖြစ်သည်။ ထို့နောက် "free" ၏ spam likelihood (6/13) သည် ham likelihood (1/12) ထက် များစွာကြီးသဖြင့် spam အနိုင်ရသည်။ Unseen token တစ်ခုက prediction ကို မဖျက်ဆီးနိုင်တော့ပေ။

တကယ် run ရလဒ် —

```text
  unsmoothed joint P: spam = 0.0, ham = 0.0
  P(unicorn | spam) with alpha=1: 0.076923
  log scores: spam = -4.031, ham = -5.663 -> spam
[OK] exercise_3 — laplace_smoothing: unseen token no longer zeroes the posterior; spam wins
```

## Exercise 4 — spam_filter_tiny

```python
from collections import Counter

class MultinomialNB:
    def __init__(self, alpha=1.0):
        self.alpha = alpha

    def fit(self, docs, labels):
        self.classes = sorted(set(labels))
        self.vocab = sorted({t for doc in docs for t in doc})
        self.log_prior, self.log_prob = {}, {}
        n, v = len(docs), len(self.vocab)
        for c in self.classes:
            counts = Counter()
            n_c = 0
            for doc, lab in zip(docs, labels):
                if lab == c:
                    counts.update(doc)
                    n_c += 1
            total = sum(counts.values())
            self.log_prior[c] = math.log(n_c / n)
            self.log_prob[c] = {
                w: math.log((counts[w] + self.alpha) / (total + self.alpha * v))
                for w in self.vocab
            }
        return self

    def predict(self, doc):
        best_c, best_s = None, -math.inf
        for c in self.classes:
            s = self.log_prior[c]
            for t in doc:
                if t in self.log_prob[c]:
                    s += self.log_prob[c][t]
            if s > best_s:
                best_c, best_s = c, s
        return best_c
```

**အဘယ်ကြောင့် ဤနည်းဖြင့် ဖြေရှင်းသနည်း** — ဤ implementation သည် SOURCE ၏ MultinomialNB fit/predict အဆင့်များအတိုင်း ဖြစ်သည် — count, smoothing, log probability, prior။ Spam word များ (free, win, cash, prize, money) နှင့် ham word များ (meeting, report, project, schedule) သီးခြားစီ ဖြစ်သဖြင့် class တစ်ခုချင်း၏ word distribution ကွဲပြားသည်။ Vocabulary တွင် မပါသော token ("now") ကို ကျော်သွားခြင်းသည် unseen word handling ၏ ရိုးရှင်းသော နည်းလမ်း ဖြစ်သည်။ Message 6 ခုလုံး မှန်ကန်စွာ ခွဲခြားနိုင်သည်။

တကယ် run ရလဒ် —

```text
  'free cash prize win' -> spam (truth spam) OK
  'win free prize now' -> spam (truth spam) OK
  'free money win cash' -> spam (truth spam) OK
  'meeting report project' -> ham (truth ham) OK
  'project schedule meeting' -> ham (truth ham) OK
  'report meeting schedule' -> ham (truth ham) OK
  accuracy: 6/6
[OK] exercise_4 — spam_filter_tiny: Multinomial NB with Laplace smoothing classifies 6/6 toy messages
[PASS] All 4/4 exercises passed successfully.
```