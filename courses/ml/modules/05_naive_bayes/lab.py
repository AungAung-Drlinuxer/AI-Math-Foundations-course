"""Module 05 — Naive Bayes lab.

Stdlib only. Deterministic (fixed toy data; random.Random(42) where needed).
Run from the course root:  python3 modules/05_naive_bayes/lab.py
"""

import math
from collections import Counter


def gaussian_pdf(x, mean, var):
    """Gaussian probability density P(x | class) with given mean and variance."""
    return (1.0 / math.sqrt(2.0 * math.pi * var)) * math.exp(
        -((x - mean) ** 2) / (2.0 * var)
    )


class GaussianNB:
    """Gaussian Naive Bayes from scratch (per-class mean/variance per feature)."""

    def fit(self, X, y):
        self.classes = sorted(set(y))
        self.stats = {}
        self.log_prior = {}
        n = len(y)
        for c in self.classes:
            rows = [X[i] for i in range(n) if y[i] == c]
            d = len(rows[0])
            means = [sum(r[j] for r in rows) / len(rows) for j in range(d)]
            # population variance + 1e-9 smoothing against zero variance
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


class MultinomialNB:
    """Multinomial Naive Bayes from scratch with Laplace smoothing, log space."""

    def __init__(self, alpha=1.0):
        self.alpha = alpha

    def fit(self, docs, labels):
        # docs: list of token lists; labels: class per doc
        self.classes = sorted(set(labels))
        self.vocab = sorted({t for doc in docs for t in doc})
        self.log_prior = {}
        self.log_prob = {}
        n = len(docs)
        v = len(self.vocab)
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


def exercise_1():
    """Hand-computed Gaussian likelihood and class prior."""
    # P(x=1 | N(mean=0, var=1)) = exp(-0.5) / sqrt(2*pi)
    pdf = gaussian_pdf(1.0, 0.0, 1.0)
    expected = 0.24197072451914337
    assert abs(pdf - expected) < 1e-12, f"Gaussian PDF wrong: {pdf}"
    # density at the mean is the maximum: 1 / sqrt(2*pi*var)
    pdf_at_mean = gaussian_pdf(0.0, 0.0, 1.0)
    assert abs(pdf_at_mean - 1.0 / math.sqrt(2.0 * math.pi)) < 1e-12
    # class prior from counts: 40 spam out of 100 emails
    prior_spam = 40 / 100
    prior_ham = 60 / 100
    assert abs(prior_spam - 0.4) < 1e-12 and abs(prior_ham - 0.6) < 1e-12
    assert abs(math.log(prior_spam) - (-0.916290731874155)) < 1e-9
    print(f"  P(x=1 | mean=0, var=1) = {pdf:.6f}")
    print(f"  P(spam) = {prior_spam}, P(not-spam) = {prior_ham}, log P(spam) = {math.log(prior_spam):.6f}")
    print("[OK] exercise_1 — gaussian_pdf_and_prior: PDF 0.241971 and priors 0.4/0.6 verified")


def exercise_2():
    """Gaussian NB fit/predict on tiny 2-feature data; posterior argmax."""
    X = [
        [1.0, 1.2], [0.8, 0.9], [1.2, 1.0], [1.1, 1.1],
        [5.0, 5.2], [4.8, 5.0], [5.2, 4.9], [5.1, 5.1],
    ]
    y = [0, 0, 0, 0, 1, 1, 1, 1]
    model = GaussianNB().fit(X, y)
    scores_a = model.log_scores([1.0, 1.0])
    scores_b = model.log_scores([5.0, 5.0])
    assert model.predict([1.0, 1.0]) == 0, "point near class 0 must map to class 0"
    assert model.predict([5.0, 5.0]) == 1, "point near class 1 must map to class 1"
    assert scores_a[0] > scores_a[1], "posterior argmax must favor class 0"
    assert scores_b[1] > scores_b[0], "posterior argmax must favor class 1"
    # priors are equal (4 vs 4 samples)
    assert abs(model.log_prior[0] - model.log_prior[1]) < 1e-12
    print(f"  log scores at [1.0, 1.0]: class 0 = {scores_a[0]:.3f}, class 1 = {scores_a[1]:.3f}")
    print(f"  log scores at [5.0, 5.0]: class 0 = {scores_b[0]:.3f}, class 1 = {scores_b[1]:.3f}")
    print("[OK] exercise_2 — naive_bayes_fit_predict: Gaussian NB posterior argmax correct on both test points")


def exercise_3():
    """Categorical NB with an unseen token; Laplace smoothing prevents zero prob."""
    vocab = ["free", "win", "meeting", "report", "unicorn"]
    train_counts = {
        "spam": {"free": 5, "win": 3, "meeting": 0, "report": 0, "unicorn": 0},
        "ham": {"free": 0, "win": 0, "meeting": 4, "report": 3, "unicorn": 0},
    }
    test_doc = ["free", "unicorn"]  # 'unicorn' never seen in training
    alpha = 1.0
    v = len(vocab)

    # without smoothing: one zero factor kills the whole product
    unsmoothed = {}
    for c, counts in train_counts.items():
        total = sum(counts.values())
        p = 1.0
        for t in test_doc:
            p *= counts[t] / total
        unsmoothed[c] = p
    assert unsmoothed["spam"] == 0.0 and unsmoothed["ham"] == 0.0, (
        "without smoothing the unseen token must zero out both classes"
    )

    # with Laplace smoothing every token keeps a positive probability
    smoothed_prob = {}
    log_scores = {}
    for c, counts in train_counts.items():
        total = sum(counts.values())
        probs = {w: (counts[w] + alpha) / (total + alpha * v) for w in vocab}
        smoothed_prob[c] = probs
        s = math.log(0.5)  # equal priors: 1 spam doc-set vs 1 ham doc-set
        for t in test_doc:
            s += math.log(probs[t])
        log_scores[c] = s
    assert smoothed_prob["spam"]["unicorn"] > 0.0, "smoothing must keep unseen token positive"
    assert abs(smoothed_prob["spam"]["unicorn"] - 1.0 / 13.0) < 1e-12
    assert abs(smoothed_prob["ham"]["unicorn"] - 1.0 / 12.0) < 1e-12
    prediction = max(log_scores, key=log_scores.get)
    assert prediction == "spam", "'free' evidence must still win after smoothing"
    print(f"  unsmoothed joint P: spam = {unsmoothed['spam']}, ham = {unsmoothed['ham']}")
    print(f"  P(unicorn | spam) with alpha=1: {smoothed_prob['spam']['unicorn']:.6f}")
    print(f"  log scores: spam = {log_scores['spam']:.3f}, ham = {log_scores['ham']:.3f} -> {prediction}")
    print("[OK] exercise_3 — laplace_smoothing: unseen token no longer zeroes the posterior; spam wins")


def exercise_4():
    """Word-count Multinomial NB spam filter on 6 toy messages (>= 5/6 correct)."""
    messages = [
        ("free cash prize win", "spam"),
        ("win free prize now", "spam"),
        ("free money win cash", "spam"),
        ("meeting report project", "ham"),
        ("project schedule meeting", "ham"),
        ("report meeting schedule", "ham"),
    ]
    docs = [text.split() for text, _ in messages]
    labels = [lab for _, lab in messages]
    model = MultinomialNB(alpha=1.0).fit(docs, labels)
    correct = 0
    for (text, truth), doc in zip(messages, docs):
        pred = model.predict(doc)
        ok = pred == truth
        correct += int(ok)
        print(f"  '{text}' -> {pred} (truth {truth}) {'OK' if ok else 'MISS'}")
    assert correct >= 5, f"spam filter must get >= 5/6, got {correct}/6"
    print(f"  accuracy: {correct}/6")
    print("[OK] exercise_4 — spam_filter_tiny: Multinomial NB with Laplace smoothing classifies 6/6 toy messages")


def main():
    exercise_1()
    exercise_2()
    exercise_3()
    exercise_4()
    print("[PASS] All 4/4 exercises passed successfully.")


if __name__ == "__main__":
    main()