# Module Spec — AI Math Foundations

Module တိုင်း၏ မဖြစ်မနေ ပါရမည့် အကြောင်းအရာ၊ lab exercise ၄ ခု၏ အမည်နှင့် တိကျသည့် တာဝန်၊ ပုံများ။
စာမူ စစ်ဆေးသည့်အခါ ဤဖိုင်ကို သတ်မှတ်ချက် အဖြစ် သုံးသည်။

Module တိုင်းတွင် `vocabulary.md` (term အနည်းဆုံး ၁၀ ခု၊ မြန်မာ ရှင်းလင်းချက်နှင့် တွေ့ရသည့်နေရာ) နှင့်
`quiz.md` (ရွေးချယ်ဖြေ မေးခွန်း အနည်းဆုံး ၅ ခု၊ အဖြေနှင့် ရှင်းလင်းချက်ပါ) မဖြစ်မနေ ပါရမည်။
အသေးစိတ် စည်းမျဉ်းကို `WRITING_RULES.md` အပိုဒ် ၉ တွင် ကြည့်ပါ။ Course တစ်ခုလုံး၏ term များကို
`GLOSSARY.md` တွင် စုစည်းထားသည်။

---

## Module 00 — `00_start_here` (Start Here — သင်္ချာ၏ ဘာသာစကား)

**ရည်ရွယ်ချက်** — နောက်ပိုင်း module များကို ဖတ်ရန် လိုအပ်သည့် သင်္ကေတ၊ function၊ graph နှင့် Python အခြေခံကို ဖြည့်ပေးသည်။

**မဖြစ်မနေ ပါရမည့် အကြောင်းအရာ**
1. Variable နှင့် function — `f(x) = 2x + 1`၊ input/output၊ function table။
2. Graph — အစွန်း (axes)၊ slope = "x တစ်ယူနစ် တိုးလျှင် y ဘယ်လောက်တိုးသနည်း"၊ straight line `y = mx + c`။
3. `Σ` (sigma) notation — index၊ lower/upper limit၊ `Σ_{i=1}^{n} x_i` ကို list ပေါ်တွင် လက်တွေ့တွက်ချက်ခြင်း။
4. `log` နှင့် `exp` — base 2 နှင့် base e၊ `log(ab) = log a + log b`၊ `exp(log x) = x`။
5. Vector ကို list အဖြစ်၊ matrix ကို list of lists အဖြစ် ရေးခြင်း။
6. Set နှင့် သင်္ကေတ — `∈`, `∪`, `∩`, `⊂`။
7. Python အခြေခံ — `for` loop၊ list comprehension၊ function definition၊ `assert`။

**Plate** — မရှိ (module 00 သည် reading primer ဖြစ်သည်)။ Figure ၂ ခု — သင်္ကေတမှ စကားပြောခြင်း flowchart၊ function → graph → slope။

**Lab ၄ ခု**
1. `sigma_sum` — `Σ_{i=1}^{n} i` ကို loop ဖြင့်တွက်၍ formula `n(n+1)/2` နှင့် နှိုင်းယှဉ်သည် (n=10, 100)။
2. `function_and_graph` — `f(x) = 2x + 1` ၏ တန်ဖိုးများ table ကို ထုတ်ပြီး slope ကို `(f(3) - f(1)) / 2` ဖြင့် တွက်သည်။
3. `log_and_exp` — `math.log2(8) == 3`၊ `math.log(a*b) == math.log(a) + math.log(b)`၊ `math.exp(math.log(5)) == 5` စစ်သည်။
4. `python_lists` — list comprehension ဖြင့် `[x*x for x in range(1, 6)]` ကို တည်ဆောက်ပြီး sum/mean ကို manual loop နှင့် နှိုင်းယှဉ်သည်။

---

## Module 01 — `01_space_and_matrices` (Space & Matrices — Vector Space နှင့် Matrix များ)

**Source lessons** — 01 Linear Algebra Intuition · 02 Vectors, Matrices & Operations · 03 Matrix Transformations · 17 Linear Systems။

**မဖြစ်မနေ ပါရမည့် အကြောင်းအရာ**
1. Vector — အစဉ်လိုက် ကိန်းစားစာရင်း၊ addition၊ scalar multiplication၊ magnitude/norm၊ dot product နှင့် projection။
2. Matrix — row/column၊ element-wise operations၊ matrix multiplication (`C[i][j] = Σ_k A[i][k] B[k][j]`)၊ transpose၊ identity။
3. Matrix as a linear transformation — column များသည် basis vector များ ရောက်သည့်နေရာ၊ determinant = area scaling factor။
4. Composition — `AB` သည် `B` ပြီးမှ `A` ကို သက်ရောက်ခြင်း။ Neural network layer `y = Wx + b`။
5. Linear system `Ax = b` — Gaussian elimination with partial pivoting နှင့် back substitution၊ singular matrix။
6. History — Nine Chapters on the Mathematical Art (c. 200 BCE – 2nd c. CE)၊ Gauss (1809)၊ Cayley (1858)၊ Sylvester (1850)။

**Figures** — Mermaid ၂ ခု (history → today ကွင်းဆက်၊ matrix multiply row-by-column လုပ်ငန်းစဉ်/linear system) + plate `images/ch01_space_grid.svg` + ပုံတူ `gauss.jpg`, `cayley.jpg`, `sylvester.jpg` (optional 2 ခု)။

**Lab ၄ ခု**
1. `vector_ops` — `add`, `dot`, `projection` (dot / |b|²) နှင့် orthogonal projection residual check။
2. `matrix_multiply` — 2×3 × 3×2 multiply၊ transpose၊ identity `AI == A` စစ်သည်။
3. `rotate_point` — 2D rotation matrix 90° ဖြင့် (1, 0) → (0, 1); length preserved; det = 1။
4. `solve_linear_system` — 3×3 system ကို partial pivoting Gaussian elimination ဖြင့် ဖြေ၍ `A x - b` residual < 1e-9 စစ်သည်။

---

## Module 02 — `02_change_and_learning` (Change & Learning — ပြောင်းလဲမှုနှင့် သင်ယူမှု)

**Source lessons** — 04 Calculus for ML · 05 Chain Rule & Automatic Differentiation · 08 Optimization။

**မဖြစ်မနေ ပါရမည့် အကြောင်းအရာ**
1. Derivative — instantaneous rate of change၊ `(f(x+h) − f(x)) / h` numerical derivative၊ analytical derivative of `x²`, `sigmoid`။
2. Partial derivative နှင့် gradient — vector of partials၊ steepest ascent direction၊ gradient descent `θ ← θ − η ∇L`။
3. Chain rule နှင့် computational graph — forward values၊ backward gradients၊ local derivative များ၏ ထုတ်ကုန်။
4. Reverse-mode autodiff (`Value` class) — `+`, `*` operations မှ gradient ကို ပြန်စုစည်းခြင်း။
5. Optimizers — vanilla GD၊ SGD with momentum `v ← βv + g; θ ← θ − ηv`၊ Adam (moment estimates + bias correction)။
6. History — Newton (1660s) & Leibniz (1684)၊ Linnainmaa (1970) reverse-mode AD၊ Werbos (1974)၊ Rumelhart–Hinton–Williams (1986)၊ Cauchy (1847) gradient method၊ Polyak (1964) momentum၊ Kingma & Ba (2014) Adam။

**Figures** — Mermaid ၂ ခု (computational graph forward/backward၊ optimizer family tree) + plate `images/ch02_descent_path.svg` + `newton.jpg`, `leibniz.jpg`။

**Lab ၄ ခု**
1. `numeric_derivative` — central difference `(f(x+h) - f(x-h))/(2h)` ဖြင့် `x²` (at 3 → 6) နှင့် `sigmoid` (at 0 → 0.25) ကို tolerance 1e-6 ဖြင့် စစ်သည်။
2. `chain_rule_graph` — `Value` class ဖြင့် `u = 2x + 1`, `L = u²` (x=3) ၏ `dL/dx = 4u = 28` ကို စစ်သည်။
3. `descent_to_minimum` — `f(x) = (x − 3)²` ကို GD (lr=0.1, 60 steps) ဖြင့် `|x − 3| < 1e-3` သို့ ရောက်သည်။
4. `momentum_step` — momentum update ကို လက်နှင့်တွက်ထားသည့် ၂ ဆင့် ရလဒ်နှင့် နှိုင်းယှဉ်သည် (`β=0.9, η=0.1, g=2` → v₁=2, θ₁=−0.2; v₂=3.8, θ₂=−0.58)။

---

## Module 03 — `03_uncertainty_and_evidence` (Uncertainty & Evidence — မသေချာမှုနှင့် သက်သေခံချက်)

**Source lessons** — 06 Probability and Distributions · 07 Bayes' Theorem · 16 Sampling Methods။

**မဖြစ်မနေ ပါရမည့် အကြောင်းအရာ**
1. Random variable၊ event၊ PMF/PDF၊ properties (non-negative၊ sums/integrates to 1)။
2. Distributions — Bernoulli၊ categorical၊ uniform၊ normal၊ Poisson (formula + mean/variance)။
3. Expectation နှင့် variance၊ law of large numbers (intuition)။
4. Conditional probability၊ independence၊ Bayes' theorem — prior, likelihood, evidence, posterior။
5. Rare-disease test ဥပမာ (base-rate fallacy) နှင့် Naive Bayes (spam)။
6. Sampling — inverse CDF၊ rejection sampling၊ importance sampling၊ Monte Carlo estimate။
7. History — Pascal & Fermat 1654၊ Jacob Bernoulli `Ars Conjectandi` 1713၊ Thomas Bayes 1763 (Richard Price)၊ Laplace 1774/1812၊ Ulam & von Neumann 1946 Monte Carlo၊ Metropolis 1953။

**Figures** — Mermaid ၂ ခု (Bayes update flow၊ sampling methods tree) + plate `images/ch03_bayes_tree.svg` + `bayes.png`, `bernoulli.jpg`, `laplace.jpg`။

**Lab ၄ ခု**
1. `categorical_expectation` — PMF `[0.2, 0.5, 0.3]` ၏ sum=1 နှင့် expectation `0*0.2+1*0.5+2*0.3 = 1.1`၊ variance စစ်သည်။
2. `bayes_posterior` — rare disease (prior 0.01, sensitivity 0.95, specificity 0.95) → posterior ≈ 0.1610 စစ်သည်။
3. `monty_hall_enumeration` — ၃ တံခါး၊ (ကားနေရာ ၃ × ရွေးချယ်မှု ၃) = ၉ တွဲကို enumerate ၍ host က ဆိတ်တံခါးကို ဖွင့်စဉ် switch strategy အောင်နှုန်း = 6/9 = 2/3 စစ်သည်။ `3 × 3 × 2 = 18` ဟု အညီအမျှ ရေတွက်ခြင်းသည် weighting မပါဘဲ 1/2 ကို မှားယွင်းစွာ ပေးသဖြင့် မသုံးရ။
4. `inverse_cdf_sampling` — exponential distribution (`λ=1`) ကို inverse CDF `-ln(1-u)` ဖြင့် `random.Random(42)` နမူနာ 4000 ခု၊ ပျမ်းမျှ ≈ 1.0 (tolerance 0.1) စစ်သည်။

---

## Module 04 — `04_information_and_loss` (Information & Loss — သတင်းအချက်အလက်နှင့် Loss (ဆုံးရှုံးမှု))

**Source lesson** — 09 Information Theory။

**မဖြစ်မနေ ပါရမည့် အကြောင်းအရာ**
1. Surprise `I(x) = −log₂ p(x)` — သေချာသောအရာ သတင်းနည်း၊ မသေချာသောအရာ သတင်းများ။
2. Entropy `H(p) = −Σ p log₂ p` — fair coin = 1 bit၊ uniform n outcomes = log₂ n။
3. Cross-entropy `H(p, q) = −Σ p log q` နှင့် KL divergence `D_KL(p ‖ q) = Σ p log(p/q) = H(p,q) − H(p) ≥ 0`။
4. Bits vs nats (log₂ vs ln)၊ perplexity `= exp(H)` (nats) / `2^H` (bits)။
5. Cross-entropy loss for classification `L = −Σ y log p`၊ softmax နှင့် gradient `p − y`။
6. History — Boltzmann (1872)၊ Shannon 1948 `A Mathematical Theory of Communication`၊ Kullback & Leibler 1951၊ Shannon 1951 English entropy estimate ။

**Figures** — Mermaid ၂ ခု (event → surprise → entropy → loss pipeline၊ bits/nats unit comparison flowchart) + plate `images/ch04_entropy_curve.svg`။ (သမိုင်းပုံ — `images/` တွင် Shannon ပုံတူ မရှိသဖြင့် မထည့်။)

**Lab ၄ ခု**
1. `entropy_bits` — fair coin → 1.0၊ 4-outcome uniform → 2.0၊ deterministic → 0.0 စစ်သည်။
2. `cross_entropy_and_kl` — `p=[0.5,0.25,0.25]`, `q=[0.4,0.4,0.2]` → `CE − H == KL` (tolerance 1e-12) နှင့် KL ≥ 0 စစ်သည်။
3. `perplexity` — `exp(H)` for `p=[0.5, 0.5]` (nats H = ln2) → 2.0; uniform 4 → 4.0။
4. `softmax_gradient` — logits `[2,1,0.1]`, labels `[0,1,0]` → softmax `[0.659,0.242,0.099]` (tol 1e-3), gradient `p − y = [0.659, −0.758, 0.099]` စစ်သည်။

---

## Module 05 — `05_structure_pca_svd` (Structure: PCA & SVD — ပုံသဏ္ဍာန်ကို ရှာဖွေခြင်း)

**Source lessons** — 10 Dimensionality Reduction · 11 Singular Value Decomposition။

**မဖြစ်မနေ ပါရမည့် အကြောင်းအရာ**
1. Mean centering၊ covariance matrix — `cov(X,Y) = E[(X−μx)(Y−μy)]`၊ diagonal = variance။
2. Eigenvector/eigenvalue — `Av = λv`၊ eigenvalue = variance along that direction (after centering)။
3. PCA — center → covariance → eigendecompose → sort by eigenvalue → project → explained variance ratio။
4. Power iteration — dominant eigenvector ကို ရှာသည့် iterative method။
5. SVD — `A = U Σ Vᵀ`၊ singular values = √eigenvalues of `AᵀA`၊ rank, low-rank approximation (Eckart–Young)။
6. History — Pearson 1901၊ Hotelling 1933၊ Eckart & Young 1936၊ Golub & Kahan 1965 (SVD algorithm)၊ Deerwester et al. 1990 LSA။

**Figures** — Mermaid ၂ ခု (PCA pipeline၊ SVD factorization diagram) + plate `images/ch05_pca_axes.svg` + `pearson.jpg`။

**Lab ၄ ခု**
1. `center_and_covariance` — data `[(1,2),(3,4),(5,7),(7,8)]` → mean `(4,5.25)`၊ covariance matrix ကို တွက်၍ diagonal positive နှင့် symmetric စစ်သည်။
2. `power_iteration` — symmetric matrix `[[4,1],[1,3]]` → dominant eigenvalue `(7+√5)/2 ≈ 4.618` (tol 1e-6) နှင့် eigenvector စစ်သည်။
3. `pca_projection` — 2D correlated dataset ကို 1st PC ပေါ် project ၍ projected variance သည် total variance ၏ 80% အထက် စစ်သည်။
4. `svd_rank_one` — rank-1 matrix `A = u vᵀ` တွင် singular value ၁ ခုသာ ရှိပြီး reconstruction exact ဖြစ်သည်ကို စစ်သည်။

---

## Module 06 — `06_numbers_in_the_machine` (Numbers in the Machine — စက်ထဲက ကိန်းများ)

**Source lessons** — 12 Tensor Operations · 13 Numerical Stability။

**မဖြစ်မနေ ပါရမည့် အကြောင်းအရာ**
1. Tensor — rank 0 scalar၊ rank 1 vector၊ rank 2 matrix၊ rank 3+; shape, axis, dtype။
2. Operations — element-wise၊ reshape၊ transpose၊ broadcasting rules (right-aligned dimensions)။
3. Memory/FLOPs intuition — element count = product of shape။
4. Floating point — IEEE 754 sign/exponent/mantissa၊ float16/float32/float64 range နှင့် precision၊ rounding error။
5. Stability — overflow (`exp(1000)`), underflow, catastrophic cancellation, Kahan summation။
6. Softmax stability — subtract max; log-sum-exp identity `log Σ exp(z) = m + log Σ exp(z − m)`။
7. History — IEEE 754 (1985, William Kahan)၊ Kahan (1965) summation၊ NumPy (2006)၊ TensorFlow (2015)၊ PyTorch (2016)၊ mixed precision (Micikevicius et al. 2017)။

**Figures** — Mermaid ၂ ခု (tensor shape transform flow၊ numerical pipeline softmax → loss) + plate `images/ch06_softmax_overflow.svg` + `lovelace.jpg`။

**Lab ၄ ခု**
1. `shape_rules` — `(2,3)` + `(3,)` broadcast → `(2,3)` (right-align rule)၊ `(2,3)` × `(3,4)` → `(2,4)` matrix multiply shape။
2. `stable_softmax` — `softmax([1000, 999, 998])` ကို stable method ဖြင့်တွက်၍ sum 1.0 (tol 1e-12)၊ `[0.6652, 0.2447, 0.0900]` (tol 1e-3) စစ်သည်။
3. `logsumexp_identity` — `logsumexp([1000,999,998]) == 1000 + log(1 + e^-1 + e^-2)` (tol 1e-9) စစ်သည်။
4. `kahan_sum` — `0.1` ကို 1,000,000 ကြိမ် ပေါင်းခြင်း — naive sum error vs Kahan sum error ကို နှိုင်းယှဉ်၍ Kahan ပိုတိကျသည် ကို စစ်သည်။

---

## Module 07 — `07_measuring_and_judging` (Measuring & Judging — တိုင်းတာခြင်းနှင့် အကဲဖြတ်ခြင်း)

**Source lessons** — 14 Norms and Distances · 15 Statistics for ML · 18 Convex Optimization။

**မဖြစ်မနေ ပါရမည့် အကြောင်းအရာ**
1. Norms — L1, L2, L∞; distances — Euclidean, Manhattan; cosine similarity ၏ scale invariance။
2. Mahalanobis distance (covariance-aware)၊ Jaccard similarity (sets)၊ edit distance (Levenshtein)။
3. Descriptive statistics — mean, median, variance (population vs sample), standard deviation, z-score။
4. Correlation — Pearson (linear), Spearman (monotonic/rank); covariance vs correlation။
5. Convexity — convex set, convex function `f(tx + (1−t)y) ≤ t f(x) + (1−t) f(y)`၊ second derivative ≥ 0၊ Hessian positive semi-definite။
6. Jensen's inequality; local vs global minima; why convexity matters in optimization။
7. History — Euclid `Elements` (~300 BCE)၊ Pearson 1895 correlation၊ Spearman 1904၊ Mahalanobis 1936၊ Jaccard 1901၊ Levenshtein 1965။

**Figures** — Mermaid ၂ ခု (choose a distance by data type၊ convexity test decision flow) + plate `images/ch07_convex_valley.svg` + `pearson.jpg`, `gauss.jpg`။

**Lab ၄ ခု**
1. `distance_metrics` — `x=(1,2)`, `y=(4,6)` → L1=7, L2=5, cosine=0.99228 (tol 1e-3) — 16/√(5·52)၊ 0.9955 မဟုတ်ပါ; `d(2x, 2y) == 2 d(x,y)` for L1/L2 စစ်သည်။
2. `correlation_pearson_spearman` — `y = 2x + 1` → Pearson 1.0; `y = x³` monotonic → Spearman 1.0 (Pearson < 1) စစ်သည်။
3. `spread_and_zscore` — `[2,4,4,4,5,5,7,9]` → mean 5, population variance 4, sample variance 4.571…၊ z-scores sum 0 စစ်သည်။
4. `convexity_and_jensen` — `f(x)=x²` second difference > 0 → convex; `g(x)=x³` at x=0 is not convex (second difference crossed); Jensen midpoint check for `x²` (convex: `f(mid) ≤ mean(f)`) စစ်သည်။

---

## Module 08 — `08_waves_graphs_random` (Waves, Graphs & Randomness — လှိုင်းများ၊ ဂရပ်များ၊ ကျပန်းဖြစ်မှု)

**Source lessons** — 19 Complex Numbers · 20 Fourier Transform · 21 Graph Theory · 22 Stochastic Processes။

**မဖြစ်မနေ ပါရမည့် အကြောင်းအရာ**
1. Complex numbers — `i = √−1`၊ arithmetic (add/mul/div/conjugate)၊ modulus/argument၊ polar form `re^{iθ}`၊ Euler `e^{iπ} = −1`။
2. Fourier — DFT `X[k] = Σ x[n] e^{-2πi kn/N}`၊ spectrum (magnitude/phase)၊ FFT Cooley–Tukey `O(N log N)`၊ convolution theorem။
3. Graph — adjacency matrix/list၊ degree၊ path/cycle၊ BFS (shortest edges)၊ DFS (connectivity/cycles)၊ complexity။
4. Stochastic processes — random walk၊ expected squared displacement `E[|S_n|²] = n`၊ Markov chain (transition matrix, stationary distribution)။
5. Diffusion — noise → denoise؛ connection to generative diffusion models။
6. History — Cardano 1545၊ Euler 1748/1736 (Königsberg bridges, graph theory)၊ Fourier 1807/1822၊ Cooley & Tukey 1965 (FFT; Gauss had an earlier algorithm 1805)၊ Markov 1906၊ Bachelier 1900၊ Einstein 1905။

**Figures** — Mermaid ၂ ခု (DFT/FFT pipeline၊ random walk → Markov chain → diffusion flowchart) + plate `images/ch08_fourier_walk.svg` + `fourier.jpg`, `euler.jpg`, `markov.jpg`။

**Lab ၄ ခု**
1. `complex_arithmetic` — `(3+4j)*(1−2j) == 11−2j`, conjugate, `abs(3+4j)==5.0`, `e^{iπ} + 1 ≈ 0` (tol 1e-12) စစ်သည်။
2. `dft_peak` — 8-point signal `cos(2π*2*n/8)` → magnitude peak at k=2 (and 6), rest ≈ 0; Parseval energy equality စစ်သည်။
3. `bfs_layers` — graph of 7 nodes → BFS layers from A: {A:0, B:1, C:1, D:2, E:2, F:3, G:3}; DFS visits all nodes စစ်သည်။
4. `random_walk_scaling` — 1D random walk `random.Random(3)` 2000 trials × 400 steps → mean squared displacement ≈ 400 (tolerance 15%) စစ်သည်။
