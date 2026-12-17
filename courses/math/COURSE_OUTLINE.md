# Course Outline — AI Math Foundations

ဤ course သည် module ၉ ခုဖြင့် တည်ဆောက်ထားသည်။ Module တိုင်းတွင် exercise ၄ ခုနှင့် lab ၁ ခု ပါဝင်သည်။
Source — [`aiengineeringfromscratch.com/phase/math-foundations`](https://aiengineeringfromscratch.com/phase/math-foundations)
(Phase 01: Math Foundations, lesson ၂၂ ခု, MIT)။

## သင်ယူသည့် လမ်းကြောင်း

သင်္ချာ၏ အခန်းကဏ္ဍများကို အစဉ်လိုက် လေ့လာသည် — **Vector Space → ပြောင်းလဲမှု (change) → မသေချာမှု (uncertainty)
→ သတင်းအချက်အလက် (information) → ပုံသဏ္ဍာန် (structure) → ကိန်းဂဏန်း တိကျမှု (numerics) → တိုင်းတာမှု (measurement)
→ လှိုင်း၊ ဂရပ်၊ ကျပန်း (waves, graphs, randomness)**။ နောက်ဆုံးတွင် ဤအပိုင်းအားလုံးသည် ယနေ့ transformer ၏
`attention`, loss function `cross-entropy`, optimizer `Adam` စသည့် အစိတ်အပိုင်းများတွင် မည်သို့ ပေါင်းစပ်သည်ကို မြင်နိုင်မည်။

| # | Module | Source lessons | အဓိက အယူအဆ | ဇာတ်လမ်း အချက် |
|---|---|---|---|---|
| 00 | Start Here | — (အခြေခံ) | သင်္ကေတ၊ function၊ graph၊ `Σ`၊ `log`၊ Python list | သင်္ချာစကားကို စတင်ဖတ်ခြင်း |
| 01 | Space & Matrices | 01, 02, 03, 17 | vector, dot product, matrix transformation, `Ax = b` | Nine Chapters → Gauss → Cayley & Sylvester → `y = Wx + b` |
| 02 | Change & Learning | 04, 05, 08 | derivative, chain rule, autodiff, gradient descent, momentum, Adam | Newton & Leibniz → Linnainmaa & Werbos → Rumelhart 1986 → Adam 2014 |
| 03 | Uncertainty & Evidence | 06, 07, 16 | random variable, PMF/PDF, Bayes' theorem, sampling | Pascal–Fermat 1654 → Bayes 1763 → Laplace → Ulam & von Neumann 1946 |
| 04 | Information & Loss | 09 | surprise, entropy, cross-entropy, KL divergence, perplexity | Boltzmann 1872 → Shannon 1948 → Kullback–Leibler 1951 → cross-entropy loss |
| 05 | Structure: PCA & SVD | 10, 11 | covariance, eigenvector, principal component, `A = UΣVᵀ` | Pearson 1901 → Hotelling 1933 → Eckart–Young 1936 → embeddings |
| 06 | Numbers in the Machine | 12, 13 | tensor rank/shape, broadcasting, float precision, softmax stability | IEEE 754 (1985) → NumPy 2006 → TensorFlow 2015 → mixed precision 2017 |
| 07 | Measuring & Judging | 14, 15, 18 | L1/L2, cosine, Mahalanobis, correlation, convexity | Euclid → Pearson 1895 → Mahalanobis 1936 → Jensen 1906 → convex optimization |
| 08 | Waves, Graphs & Randomness | 19, 20, 21, 22 | complex numbers, DFT/FFT, graph BFS/DFS, Markov chain, random walk, diffusion | Cardano 1545 → Euler 1748 → Fourier 1822 → Cooley–Tukey 1965 → Markov 1906 → diffusion models |

## Module 00 — Start Here (သင်္ချာ၏ ဘာသာစကား)

- **ရည်ရွယ်ချက်** — နောက်ပိုင်း module များတွင် လိုအပ်သည့် သင်္ကေတနှင့် Python အခြေခံကို ဖြည့်ပေးသည်။
- **အကြောင်းအရာ** — variable နှင့် function၊ graph နှင့် slope၊ `Σ` (sum)၊ `log` နှင့် `exp`၊ set နှင့် `∈`၊ vector ကို list အဖြစ်ရေးခြင်း၊ Python loop/comprehension။
- **Lab** — `sigma_sum`, `function_and_graph`, `log_and_exp`, `python_lists`။

## Module 01 — Space & Matrices (Vector Space နှင့် Matrix များ)

- **ရည်ရွယ်ချက်** — vector နှင့် matrix ကို ဂဏန်းစားဇယားအဖြစ် မဟုတ်ဘဲ "Vector Space ကို ရွှေ့သည့် စက်" အဖြစ် နားလည်သည်။
  Linear system `Ax = b` ကို Gaussian elimination ဖြင့် ဖြေရှင်းသည်။
- **Source lessons** —
  [01 Linear Algebra Intuition](https://aiengineeringfromscratch.com/learn/math-foundations/linear-algebra-intuition),
  [02 Vectors, Matrices & Operations](https://aiengineeringfromscratch.com/learn/math-foundations/vectors-matrices-operations),
  [03 Matrix Transformations](https://aiengineeringfromscratch.com/learn/math-foundations/matrix-transformations),
  [17 Linear Systems](https://aiengineeringfromscratch.com/learn/math-foundations/linear-systems)။
- **Lab** — `vector_ops`, `matrix_multiply`, `rotate_point`, `solve_linear_system`။

## Module 02 — Change & Learning (ပြောင်းလဲမှုနှင့် သင်ယူမှု)

- **ရည်ရွယ်ချက်** — derivative ကို "အနိမ့်ဆုံးသို့ ဦးတည်သည့် အရိပ်အမြွက်" အဖြစ် နားလည်ပြီး
  chain rule မှ reverse-mode autodiff ကို ကိုယ်တိုင်တည်ဆောက်သည်။ Gradient descent၊ momentum နှင့် Adam ကို နှိုင်းယှဉ်သည်။
- **Source lessons** —
  [04 Calculus for ML](https://aiengineeringfromscratch.com/learn/math-foundations/calculus-for-ml),
  [05 Chain Rule & Automatic Differentiation](https://aiengineeringfromscratch.com/learn/math-foundations/chain-rule-and-autodiff),
  [08 Optimization](https://aiengineeringfromscratch.com/learn/math-foundations/optimization)။
- **Lab** — `numeric_derivative`, `chain_rule_graph`, `descent_to_minimum`, `momentum_step`။

## Module 03 — Uncertainty & Evidence (မသေချာမှုနှင့် သက်သေခံချက်)

- **ရည်ရွယ်ချက်** — probability distribution၊ expectation၊ Bayes' theorem ကို တွက်ချက်နည်းနှင့်
  sampling (inverse CDF၊ rejection၊ importance) ကို လက်တွေ့ နားလည်သည်။
- **Source lessons** —
  [06 Probability and Distributions](https://aiengineeringfromscratch.com/learn/math-foundations/probability-and-distributions),
  [07 Bayes' Theorem](https://aiengineeringfromscratch.com/learn/math-foundations/bayes-theorem),
  [16 Sampling Methods](https://aiengineeringfromscratch.com/learn/math-foundations/sampling-methods)။
- **Lab** — `categorical_expectation`, `bayes_posterior`, `monty_hall_enumeration`, `inverse_cdf_sampling`။

## Module 04 — Information & Loss (သတင်းအချက်အလက်နှင့် Loss (ဆုံးရှုံးမှု))

- **ရည်ရွယ်ချက်** — surprise `−log p` မှ entropy၊ cross-entropy၊ KL divergence ကို တည်ဆောက်ပြီး
  classification နှင့် language model ၏ loss သည် ဘာကြောင့် cross-entropy ဖြစ်သည်ကို ရှင်းပြသည်။
- **Source lesson** —
  [09 Information Theory](https://aiengineeringfromscratch.com/learn/math-foundations/information-theory)။
- **Lab** — `entropy_bits`, `cross_entropy_and_kl`, `perplexity`, `softmax_gradient`။

## Module 05 — Structure: PCA & SVD (ပုံသဏ္ဍာန်ကို ရှာဖွေခြင်း)

- **ရည်ရွယ်ချက်** — covariance matrix ၏ eigenvector များသည် data ၏ အဓိကဦးတည်ချက်များ ဖြစ်သည်ကို
  power iteration ဖြင့် ရှာပြီး PCA နှင့် SVD `A = UΣVᵀ` ၏ ဆက်စပ်မှုကို နားလည်သည်။
- **Source lessons** —
  [10 Dimensionality Reduction](https://aiengineeringfromscratch.com/learn/math-foundations/dimensionality-reduction),
  [11 Singular Value Decomposition](https://aiengineeringfromscratch.com/learn/math-foundations/singular-value-decomposition)။
- **Lab** — `center_and_covariance`, `power_iteration`, `pca_projection`, `svd_rank_one`။

## Module 06 — Numbers in the Machine (စက်ထဲက ကိန်းများ)

- **ရည်ရွယ်ချက်** — tensor ၏ rank/shape/broadcasting ကို နားလည်ပြီး
  floating point ၏ ကန့်သတ်ချက် (overflow၊ underflow၊ rounding) ကို လက်တွေ့မြင်သည်။
  Stable softmax နှင့် Kahan summation ကို ကိုယ်တိုင်ရေးသည်။
- **Source lessons** —
  [12 Tensor Operations](https://aiengineeringfromscratch.com/learn/math-foundations/tensor-operations),
  [13 Numerical Stability](https://aiengineeringfromscratch.com/learn/math-foundations/numerical-stability)။
- **Lab** — `shape_rules`, `stable_softmax`, `logsumexp_identity`, `kahan_sum`။

## Module 07 — Measuring & Judging (တိုင်းတာခြင်းနှင့် အကဲဖြတ်ခြင်း)

- **ရည်ရွယ်ချက်** — distance နှင့် similarity တိုင်းတာမှုများ (L1၊ L2၊ cosine၊ Mahalanobis၊ Jaccard၊ edit distance)၊
  စာရင်းအင်း (mean၊ variance၊ correlation) နှင့် convexity ကို နားလည်သည်။
- **Source lessons** —
  [14 Norms and Distances](https://aiengineeringfromscratch.com/learn/math-foundations/norms-and-distances),
  [15 Statistics for ML](https://aiengineeringfromscratch.com/learn/math-foundations/statistics-for-ml),
  [18 Convex Optimization](https://aiengineeringfromscratch.com/learn/math-foundations/convex-optimization)။
- **Lab** — `distance_metrics`, `correlation_pearson_spearman`, `spread_and_zscore`, `convexity_and_jensen`။

## Module 08 — Waves, Graphs & Randomness (လှိုင်းများ၊ ဂရပ်များ၊ ကျပန်းဖြစ်မှု)

- **ရည်ရွယ်ချက်** — complex number၊ Fourier transform (DFT နှင့် FFT)၊ graph traversal (BFS/DFS) နှင့်
  stochastic process (random walk၊ Markov chain၊ diffusion) ကို နားလည်သည်။
- **Source lessons** —
  [19 Complex Numbers for AI](https://aiengineeringfromscratch.com/learn/math-foundations/complex-numbers),
  [20 The Fourier Transform](https://aiengineeringfromscratch.com/learn/math-foundations/fourier-transform),
  [21 Graph Theory for ML](https://aiengineeringfromscratch.com/learn/math-foundations/graph-theory),
  [22 Stochastic Processes](https://aiengineeringfromscratch.com/learn/math-foundations/stochastic-processes)။
- **Lab** — `complex_arithmetic`, `dft_peak`, `bfs_layers`, `random_walk_scaling`။
