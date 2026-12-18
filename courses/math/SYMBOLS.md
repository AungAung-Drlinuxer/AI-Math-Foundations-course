# AI Math — သင်္ကေတ ဖတ်နည်း (Symbol pronunciation)

သင်္ချာသင်္ကေတကို ကျယ်လောင်စွာ ဖတ်နိုင်ခြင်းသည် AI engineering ကို လေ့လာရာတွင် အရေးကြီးသည်။ Formula တစ်ခုကို မြင်လျှင် ၎င်းကို English လို ချက်ချင်း ဖတ်နိုင်သည့်အခါ အဓိပ္ပာယ်သည် ရှင်းလင်းလာသည်။ ဤဇယားသည် module တစ်ခုစီတွင် တွေ့ရသည့် သင်္ကေတများကို သင်္ကေတ၊ LaTeX၊ English အမည်၊ ဖတ်ပုံ၊ မြန်မာ အသံထွက် နှင့် ဥပမာဖြင့် စုစည်းထားသည်။

## အခြေခံ သင်္ကေတများ — Module 00: Start Here
| သင်္ကေတ | LaTeX | အမည် (English) | ဘယ်လိုဖတ်မည် (English) | မြန်မာ အသံထွက် | ဥပမာ | ဖတ်ပုံ ဥပမာ |
|---|---|---|---|---|---|---|
| = | `=` | equals | is equal to, equals | အီးကွဲလ်(စ်) | `2x + 1 = 5` | two x plus one equals five |
| + | `+` | plus | plus | ပလတ်(စ်) | `2 + 3 = 5` | two plus three equals five |
| − | `-` | minus | minus | မိုင်နတ်(စ်) | `5 - 2 = 3` | five minus two equals three |
| × | `\times` | times | times, multiplied by | ထိုင်မ်(စ်) | `2 \times 3` | two times three |
| ∑ | `\sum` | summation | sum of, sigma | ဆမ်းမေးရှင်း (ဆမ်) | `\sum_{i=1}^{n} x_i` | sum of x sub i, from i equals one to n |
| ∫ | `\int` | integral | integral of | အင်တီဂရယ် | `\int_0^1 f(x)\, dx` | integral from zero to one of f of x, d x |
| ∂ | `\partial` | partial derivative | partial, del | ပါရှယ် | `\partial L / \partial W` | partial L partial W |
| ≈ | `\approx` | approximately equal | is approximately, is roughly | အက်ပရော့ဆီမက်လီ | `\pi \approx 3.1416` | pi is approximately three point one four one six |
| → | `\to` | right arrow | goes to, maps to, tends to | အာရိုး | `x \to u = W x` | x maps to u equals W x |
| ← | `\leftarrow` | left arrow | gets, is assigned, becomes | လက်(ဖ်)ထ် အာရိုး | `\theta \leftarrow \theta - \eta \nabla L` | theta gets theta minus eta grad L |
| ∈ | `\in` | element of | is in, belongs to | အင်န် | `x \in \mathbb{R}` | x is in R |
| ∉ | `\notin` | not an element of | is not in, does not belong to | နော့တ် အင်န် | `5 \notin \{1, 2\}` | five is not in the set one, two |
| ⊂ | `\subset` | subset | is a subset of | ဆပ်ဘ်ဆက် | `\{1,2\} \subset \{1,2,3\}` | the set one, two is a subset of the set one, two, three |
| ∪ | `\cup` | union | union | ယူနီယန် | `\{1,2\} \cup \{2,3\}` | the set one, two union the set two, three |
| ∩ | `\cap` | intersection | intersection | အင်တာဆက်ရှင်း | `\{1,2\} \cap \{2,3\}` | the set one, two intersection the set two, three |
| ℝ | `\mathbb{R}` | real numbers | R, the real numbers | အာ(ရ) | `x \in \mathbb{R}` | x is in R |
| ℝⁿ | `\mathbb{R}^{n}` | real vector space of dimension n | R to the n | အာ တူး သန် အန် | `v \in \mathbb{R}^{n}` | v is in R to the n |
| ℝᵐˣⁿ | `\mathbb{R}^{m \times n}` | real matrix space | R to the m by n | အာ တူး သန် အမ် ဘိုင် အန် | `A \in \mathbb{R}^{m \times n}` | A is in R to the m by n |
| … | `\dots` | ellipsis | dot dot dot, and so on | ဒေါ့တ် ဒေါ့တ် ဒေါ့တ် | `1 + 2 + \dots + 10` | one plus two plus dot dot dot plus ten |
| η | `\eta` | learning rate | eta | အီးတာ | `\eta \partial L / \partial W` | eta partial L partial W |
| softmax | `\operatorname{softmax}` | softmax | softmax | ဆော့ဖ်ထမက်(စ်) | `\operatorname{softmax}(z)_i = \exp(z_i) / \sum_j \exp(z_j)` | softmax of z sub i equals e to the power z sub i, divided by the sum over j of e to the power z sub j |
| exp | `\exp` | exponential | e to the power of, exp | အက်စ်ပိုနန်ရှယ် | `\exp(z_i)` | e to the power z sub i |
| log | `\log` | logarithm | log | လော့ဂ် | `\log \hat{y}` | log of y hat |
| ln | `\ln` | natural logarithm | natural log, ln | နက်ချူရယ် လော့ဂ် | `\ln(0.7)` | natural log of zero point seven |
| ŷ | `\hat{y}` | predicted value, y hat | y hat | ဝိုင် ဟက်(တ်) | `\hat{y} = \operatorname{softmax}(z)` | y hat equals softmax of z |
| xᵢ | `x_{i}` | subscript | x sub i, sub, subscripted | ဆပ်ဘ်စခရစ်ပ် | `x_{i}` | x sub i |
| xⁿ | `x^{n}` | superscript, power | to the power of n, super n | ဆူပါစခရစ်ပ် | `10^{-6}` | ten to the power minus six |

## Vector နှင့် Matrix — Module 01: Space & Matrices
| သင်္ကေတ | LaTeX | အမည် (English) | ဘယ်လိုဖတ်မည် (English) | မြန်မာ အသံထွက် | ဥပမာ | ဖတ်ပုံ ဥပမာ |
|---|---|---|---|---|---|---|
| · | `\cdot` | dot product | dot | ဒေါ့(တ်) | `a \cdot b` | a dot b |
| ‖v‖ | `\Vert v \Vert` | norm (length) | norm of, the length of | နောမ် | `\Vert[3, 4]\Vert = 5` | norm of three, four equals five |
| θ | `\theta` | angle | theta | သီတာ | `\cos \theta` | cosine theta |
| cos | `\cos` | cosine | cosine | ကိုဆိုင် | `\cos \theta` | cosine of theta |
| sin | `\sin` | sine | sine | ဆိုင် | `\sin \theta` | sine of theta |
| Aᵀ | `A^{T}` | transpose | A transpose | ထရန့်စပို့(စ်) | `Q K^{T}` | Q times K transpose |
| A⁻¹ | `A^{-1}` | inverse | A inverse, A to the power minus one | အင်ဗာ့(စ်) | `A^{-1} A = I` | A inverse times A equals I |
| det | `\det` | determinant | determinant of, det | ဒိတာမီနန့် | `\det(A) = ad - bc` | determinant of A equals a d minus b c |
| proj | `\operatorname{proj}_b(a)` | projection | projection of a onto b, proj sub b of a | ပရောဂျက်ရှင်း | `\operatorname{proj}_b(a)` | projection of a onto b |
| → | `\to` | maps to | maps to, goes to | မ က်(ပ်)ထူး | `W: \mathbb{R}^{n} \to \mathbb{R}^{m}` | W maps R to the n to R to the m |
| ∣ | `\mid` | augmented bar | augmented with, bar | ဘား | `[A \mid b]` | A augmented with b |
| √ | `\sqrt{d_{k}}` | square root | square root of d sub k | စကွဲယားရူးတ် | `Q K^{T} / \sqrt{d_{k}}` | Q K transpose divided by the square root of d sub k |
| softmax | `\operatorname{softmax}` | softmax (attention weights) | softmax | ဆော့ဖ်ထမက်(စ်) | `\operatorname{softmax}(\operatorname{Scores}) V` | softmax of the scores, times V |
| × | `\times` | times (shape) | by, times | ဘိုင် | `\mathbb{R}^{m \times n}` | R to the m by n |
| system | `\begin{aligned}` | system of equations | aligned equations, a system of equations | ဆစ်စတမ် အော့(ဖ်) အီကွေးရှင်း | `\begin{aligned} 2x + y = 5 \\ x + 3y = 10 \end{aligned}` | two x plus y equals five, and x plus three y equals ten |

## ပြောင်းလဲမှုနှင့် သင်ယူမှု — Module 02: Change & Learning
| သင်္ကေတ | LaTeX | အမည် (English) | ဘယ်လိုဖတ်မည် (English) | မြန်မာ အသံထွက် | ဥပမာ | ဖတ်ပုံ ဥပမာ |
|---|---|---|---|---|---|---|
| f′(x) | `f'(x)` | derivative | f prime of x, the derivative of f | ဒိရီဗေးတစ်ဗ် | `f'(x)` | f prime of x |
| d/dx | `\frac{d}{dx}` | derivative operator | d by d x, the derivative | ဒိ ဘိုင် ဒိ အစ် | `\frac{d}{dx} f(x)` | d by d x of f of x |
| ∂/∂x | `\partial / \partial x` | partial derivative operator | partial by partial x | ပါရှယ် ဘိုင် ပါရှယ် အစ် | `\partial L / \partial x` | partial L partial x |
| ∂L/∂w | `\partial L / \partial w` | partial derivative of the loss | partial L partial w | ပါရှယ် အဲ(လ်) ပါရှယ် ဒဗလျူ | `\partial L / \partial w` | partial L partial w |
| ∇ | `\nabla` | gradient | gradient, nabla, del | နာ့ဗ်လာ | `\nabla L` | grad L, or the gradient of L |
| ∇L(θ) | `\nabla L(\theta)` | gradient of the loss | gradient of L at theta | ဂရေဒိယန့် | `\theta \leftarrow \theta - \eta \nabla L(\theta)` | theta gets theta minus eta grad L of theta |
| lim | `\lim` | limit | the limit as | လိမိတ် | `\lim_{h \to 0} \frac{f(x + h) - f(x)}{h}` | the limit as h goes to zero of f of x plus h minus f of x, over h |
| h→0 | `h \to 0` | approaches zero | h goes to zero | အိချ် ဂိုးစ် တူး ဇီးရိုး | `h \to 0` | h goes to zero |
| η | `\eta` | learning rate | eta | အီးတာ | `\theta \leftarrow \theta - \eta \nabla L` | theta gets theta minus eta grad L |
| θ | `\theta` | parameters | theta | သီတာ | `\theta_t` | theta sub t |
| β | `\beta` | momentum coefficient | beta | ဘီတာ | `v \leftarrow \beta v + g` | v gets beta v plus g |
| σ | `\sigma` | sigmoid | sigma, sigmoid | ဆစ်ဂမိုး(ဒ်) | `\sigma(x) = 1 / (1 + e^{-x})` | sigmoid of x equals one over one plus e to the power minus x |
| ε | `\epsilon` | small constant, epsilon | epsilon | အဲပ်ဆီလွန် | `\sqrt{\hat{v}_t} + \epsilon` | square root of v hat sub t, plus epsilon |
| θₜ | `\theta_{t}` | parameter at step t | theta sub t | သီတာ ဆပ်ဘ် ထီး | `\theta_{t} = \theta_{t-1} - \eta g_t` | theta sub t equals theta sub t minus one, minus eta g sub t |
| gₜ | `g_t` | gradient at step t | g sub t | ဂျီ ဆပ်ဘ် ထီး | `g_t` | g sub t |
| m̂ | `\hat{m}` | m hat (first moment) | m hat | အမ် ဟက်(တ်) | `\hat{m}_t = m_t / (1 - \beta_{1}^{t})` | m hat sub t |
| ← | `\leftarrow` | update, assignment | gets, is updated to | အပ်ဒိတ် လုပ် | `\theta \leftarrow \theta - \eta \nabla L` | theta is updated to theta minus eta grad L |

## မသေချာမှုနှင့် သက်သေခံချက် — Module 03: Uncertainty & Evidence
| သင်္ကေတ | LaTeX | အမည် (English) | ဘယ်လိုဖတ်မည် (English) | မြန်မာ အသံထွက် | ဥပမာ | ဖတ်ပုံ ဥပမာ |
|---|---|---|---|---|---|---|
| P(E) | `P(E)` | probability | probability of, P of | ပရော့ဘာဘီလီတီ | `P(E) = 0.0590` | probability of E equals zero point zero five nine |
| P(A∣B) | `P(A \mid B)` | conditional probability | probability of A given B | ဂစ်ဗင် | `P(A \mid B)` | probability of A given B |
| ∣ | `\mid` | conditional bar | given, conditional on | ဂစ်ဗင် ဘား | `P(H \mid E)` | probability of H given E |
| ¬ | `\lnot` | negation | not | နော့တ် | `P(\lnot E \mid H)` | probability of not E given H |
| Ω | `\Omega` | sample space | omega, the sample space | အိုမေးဂါ | `\Omega` | omega, the sample space |
| ∼ | `\sim` | distributed as | is distributed as, is drawn from | ဒစ်ထရီဗျူတက် | `X \sim N(0, 1)` | X is distributed as normal with mean zero and variance one |
| N(μ,σ²) | `N(\mu, \sigma^{2})` | normal distribution | normal with mean mu and variance sigma squared | နောမ်မ ဒစ်ထရီဗျူးရှင်း | `X \sim N(\mu, \sigma^{2})` | X is distributed as normal with mean mu and variance sigma squared |
| μ | `\mu` | mean | mu | မြူး | `\mu` | mu, the mean |
| σ² | `\sigma^{2}` | variance | sigma squared | ဆစ်ဂမာ စကွဲယား(ဒ်) | `\sigma^{2}` | sigma squared, the variance |
| Var | `\operatorname{Var}` | variance | variance of | ဗေးရီးယန့်(စ်) | `\operatorname{Var}(X)` | variance of X |
| Uniform | `\operatorname{Uniform}` | uniform distribution | uniform | ယူနီဖောင် | `U \sim \operatorname{Uniform}(0, 1)` | U is distributed as uniform on zero to one |
| Normal | `\operatorname{Normal}` | normal distribution | normal | နောမ်မ | `\operatorname{Normal}(\mu, \sigma^{2})` | normal with mean mu and variance sigma squared |
| ∏ | `\prod` | product | product of | ပရော်ဒတ်(စ်) | `\prod_i P(\text{word}_i)` | product over i of the probability of word sub i |
| ∝ | `\propto` | proportional to | proportional to | ပရောပိုးရှင်နယ် | `v_{1} \propto [b, \lambda]` | v sub one is proportional to b, lambda |
| λ | `\lambda` | rate parameter | lambda | လမ်ဒါ | `e^{-\lambda} \lambda^{k} / k!` | e to the power minus lambda, times lambda to the power k, over k factorial |
| ∑ | `\sum` | sum | sum of | ဆမ်းမေးရှင်း | `P(E) = \sum_H P(H) P(E \mid H)` | sum over H of probability of H times probability of E given H |
| π | `\pi` | pi | pi | ပိုင် | `\pi` | pi |
| → | `\to` | converges to | approaches, converges to | အက်ပရိုးချ် | `X_n \to \mu` | X sub n approaches mu |
| e⁻² | `e^{-2}` | exponential of a number | e to the power minus two | အီး တူး သန် ပေါဝါ | `e^{-2}` | e to the power minus two |

## သတင်းအချက်အလက်နှင့် Loss — Module 04: Information & Loss
| သင်္ကေတ | LaTeX | အမည် (English) | ဘယ်လိုဖတ်မည် (English) | မြန်မာ အသံထွက် | ဥပမာ | ဖတ်ပုံ ဥပမာ |
|---|---|---|---|---|---|---|
| I(x) | `I(x)` | information content, surprisal | information of, surprisal of | အင်ဖော်မေးရှင်း | `I(x) = -\log_{2} p(x)` | information of x equals minus log base two of p of x |
| H(p) | `H(p)` | entropy | H of p, the entropy of p | အင်ထရိုပီ | `H(p) = -\sum p(x) \log_{2} p(x)` | H of p equals minus the sum of p of x, log base two p of x |
| log₂ | `\log_{2}` | log base two | log base two | လော့ဂ် ဘေ့စ် ထူး | `\log_{2} p(x)` | log base two of p of x |
| CE | `\operatorname{CE}` | cross entropy | cross entropy, C E | ခရော့စ် အင်ထရိုပီ | `\operatorname{CE}(p, q) = -\sum p(x) \log_{2} q(x)` | cross entropy of p and q equals minus the sum of p of x, log base two q of x |
| KL | `\operatorname{KL}` | KL divergence | K L divergence | ကေးအဲ ဒိုင်ဗာဂျန့် | `\operatorname{KL}(p \Vert q)` | K L divergence of p from q |
| ‖ | `\Vert` | double bar (KL separator) | from, parallel | ပါရာလယ် | `\operatorname{KL}(p \Vert q)` | K L of p parallel q, or K L of p from q |
| softmax | `\operatorname{softmax}` | softmax | softmax | ဆော့ဖ်ထမက်(စ်) | `\operatorname{softmax}(z)_i = \exp(z_i) / \sum_j \exp(z_j)` | softmax of z sub i |
| NLL | `\operatorname{NLL}` | negative log likelihood | negative log likelihood, N L L | နက်ဂတစ်ဗ် လော့ဂ် လိုက်ကလီဟုဒ် | `\operatorname{NLL} = -\sum \log q_{\theta}(y_i \mid x_i)` | N L L equals minus the sum over i of log q sub theta of y sub i given x sub i |
| perplexity | `\operatorname{perplexity}` | perplexity | perplexity | ပါပလက်(စ်)ဆီတီ | `\operatorname{perplexity} = \exp(H)` | perplexity equals e to the power H |
| L(θ) | `L(\theta)` | loss | L of theta, the loss | အဲ(လ်) | `L(\theta) = -(1/n) \sum \log q_{\theta}(y_i \mid x_i)` | L of theta equals minus one over n, sum over i of log q sub theta of y sub i given x sub i |
| qθ | `q_{\theta}` | predicted distribution | q sub theta | ကျူး ဆပ်ဘ် သီတာ | `q_{\theta}(y_i \mid x_i)` | q sub theta of y sub i given x sub i |
| yᵢ∣xᵢ | `y_i \mid x_i` | given | y sub i given x sub i | ဂစ်ဗင် | `y_i \mid x_i` | y sub i given x sub i |
| ŷᵢ | `\hat{y}_i` | predicted probability | y hat sub i | ဝိုင် ဟက်(တ်) | `\hat{y}_i` | y hat sub i |
| ∞ | `\infty` | infinity | infinity | အင်ဖိနတီ | `\lim_{n \to \infty}` | the limit as n goes to infinity |
| ≥ | `\ge` | greater than or equal | is greater than or equal to | ဂရေတာ အော အီးကွဲလ် | `\operatorname{CE} \ge H(p)` | cross entropy is greater than or equal to the entropy of p |
| ∂ | `\partial` | partial derivative | partial | ပါရှယ် | `\partial L / \partial q` | partial L partial q |
| exp | `\exp` | exponential | e to the power, exp | အက်စ်ပိုနန် | `\exp(z_i)` | e to the power z sub i |
| ∑ | `\sum` | sum | sum of | ဆမ်းမေးရှင်း | `\sum p(x) I(x)` | sum over x of p of x times information of x |
| × | `\times` | times | times | ထိုင်မ်(စ်) | `p(x) \times I(x)` | p of x times information of x |

## ဖွဲ့စည်းပုံ, PCA နှင့် SVD — Module 05: Structure & PCA
| သင်္ကေတ | LaTeX | အမည် (English) | ဘယ်လိုဖတ်မည် (English) | မြန်မာ အသံထွက် | ဥပမာ | ဖတ်ပုံ ဥပမာ |
|---|---|---|---|---|---|---|
| C | `C` | covariance matrix | C, the covariance matrix | ကိုဗေးရီးယန့် မေထရစ်(စ်) | `C` | the covariance matrix C |
| var | `\operatorname{var}` | variance | variance of | ဗေးရီးယန့်(စ်) | `\operatorname{var}(x)` | variance of x |
| cov | `\operatorname{cov}` | covariance | covariance of | ကိုဗေးရီးယန့်(စ်) | `\operatorname{cov}(x, y)` | covariance of x and y |
| trace | `\operatorname{trace}` | trace | trace of, the trace | ထရေ့(စ်) | `\operatorname{trace}(C)` | trace of C |
| λ | `\lambda` | eigenvalue | lambda, the eigenvalue | အိုင်ဂန်ဗယ်လူး | `C v = \lambda v` | C v equals lambda times v |
| eig | `\operatorname{eig}` | eigenvalue | eigen, eigenvalues of | အိုင်ဂန် | `\operatorname{eig}(C)` | eigenvalues of C |
| v₁ | `v_{1}` | eigenvector | v sub one | ဗီ ဆပ်ဘ် ဝမ် | `v_{1}` | v sub one |
| Σ | `\Sigma` | singular values | capital sigma, the singular values | ဆစ်ဂမာ | `A = U \Sigma V^{T}` | A equals U sigma V transpose |
| σₖ | `\sigma_{k}` | singular value | sigma sub k | ဆစ်ဂမာ ဆပ်ဘ် ကေ | `\sigma_{k} u_{k} v_{k}^{T}` | sigma sub k, u sub k, v sub k transpose |
| svd | `\operatorname{svd}` | singular value decomposition | S V D, the singular value decomposition | အက်စ်ဗွီဒိ | `A = \operatorname{svd}(X)` | A equals S V D of X |
| PC1 | `\operatorname{PC1}` | first principal component | P C one | ပီစီ ဝမ် | `\operatorname{PC1}` | P C one, the first principal component |
| Δ | `\Delta` | delta, change | delta, the change in | ဒဲလ်တာ | `\Delta W` | delta W, the change in W |
| ± | `\pm` | plus or minus | plus or minus | ပလတ်စ် အော မိုင်နတ်စ် | `\lambda = (a + d \pm \sqrt{(a+d)^{2} - 4(ad - b^{2})}) / 2` | lambda equals a plus d, plus or minus the square root of a plus d squared minus four a d minus b squared, over two |
| √ | `\sqrt` | square root | square root of | စကွဲယားရူး | `\sqrt{(a + d)^{2} - 4(ad - b^{2})}` | the square root of a plus d squared minus four a d minus b squared |
| x̄ | `\bar{x}` | sample mean | x bar | အစ် ဘား | `\bar{x}` | x bar, the sample mean |
| ∝ | `\propto` | proportional to | proportional to | ပရောပိုးရှင်နယ် | `v_{1} \propto [b, \lambda]` | v sub one is proportional to b, lambda |
| ≠ | `\ne` | not equal | is not equal to | နော့တ် အီးကွဲလ် | `a \ne 0` | a is not equal to zero |
| cond | `\text{condition number}` | condition number | condition number | ကွန်ဒိရှင်း နမ်ဘာ | `\text{condition number}(A)` | the condition number of A |

## စက်ထဲက ကိန်းများ — Module 06: Numbers in the Machine
| သင်္ကေတ | LaTeX | အမည် (English) | ဘယ်လိုဖတ်မည် (English) | မြန်မာ အသံထွက် | ဥပမာ | ဖတ်ပုံ ဥပမာ |
|---|---|---|---|---|---|---|
| ε | `\varepsilon` | machine epsilon | machine epsilon, epsilon | မာရှင်း အဲပ်ဆီလွန် | `\varepsilon = 2^{-52}` | machine epsilon equals two to the power minus fifty two |
| frac | `\frac{a}{b}` | fraction | over, divided by | ဖရက်(ရှင်း) | `\frac{a}{b}` | a over b, or a divided by b |
| ∑ | `\sum` | sum | sum of | ဆမ်းမေးရှင်း | `\sum_j \exp(z_j - m)` | sum over j of e to the power z sub j minus m |
| exp | `\exp` | exponential | e to the power, exp | အက်စ်ပိုနန် | `\exp(z_i - m)` | e to the power z sub i minus m |
| log | `\log` | logarithm | log | လော့ဂ် | `\log \sum_i \exp(z_i)` | log of the sum over i of e to the power z sub i |
| logsumexp | `\operatorname{logsumexp}` | log-sum-exp | log sum exp | လော့ဂ် ဆမ်း အက်စ်ပို | `\operatorname{logsumexp}(z)` | log sum exp of z |
| zᵢ | `z_{i}` | logit | z sub i | ဇက် ဆပ်ဘ် အိုင် | `z_{i}` | z sub i, the i-th logit |
| m | `m` | max logit | m, the maximum of the logits | အမ် | `m = \max_i z_i` | m equals the max over i of z sub i |
| max | `\max` | maximum | max, the maximum | မက်စ် | `\max_i z_i` | max over i of z sub i |
| nats | `\text{nats}` | nats | nats | နက်(တ်)စ် | `\text{nats}` | nats, natural units of information |
| bits | `\text{bits}` | bits | bits | ဘစ်(တ်)စ် | `\text{bits}` | bits, base two units of information |
| ∇ | `\nabla` | gradient | gradient, nabla, del | နာ့ဗ်လာ | `\nabla f` | grad f |
| √ | `\sqrt` | square root | square root of | စကွဲယားရူး | `\sqrt{x}` | the square root of x |
| sin | `\sin` | sine | sine | ဆိုင် | `\sin x` | sine of x |
| cos | `\cos` | cosine | cosine | ကိုဆိုင် | `\cos x` | cosine of x |
| η | `\eta` | eta | eta | အီးတာ | `\eta` | eta |
| 2⁻⁵² | `2^{-52}` | power of two | two to the power minus fifty two | တူး တူး သန် ပေါဝါ | `2^{-52}` | two to the power minus fifty two |

## တိုင်းတာခြင်းနှင့် အကဲဖြတ်ခြင်း — Module 07: Measuring & Judging
| သင်္ကေတ | LaTeX | အမည် (English) | ဘယ်လိုဖတ်မည် (English) | မြန်မာ အသံထွက် | ဥပမာ | ဖတ်ပုံ ဥပမာ |
|---|---|---|---|---|---|---|
| ‖x‖ | `\Vert x \Vert` | norm | norm of x, the length of x | နောမ် | `\Vert x \Vert_{2}` | the two norm of x |
| ‖x−y‖ | `\Vert x - y \Vert` | distance | the distance between x and y | ဒစ်စတန့်(စ်) | `\Vert x - y \Vert` | the distance from x to y |
| mean | `\operatorname{mean}` | mean | mean of, the average | မီး(န်) | `\operatorname{mean}(x)` | the mean of x |
| sd | `\operatorname{sd}` | standard deviation | standard deviation, S D | စတန်ဒတ် ဒိဗီယေးရှင်း | `\operatorname{sd}(x)` | the standard deviation of x |
| σ | `\sigma` | standard deviation | sigma | ဆစ်ဂမာ | `\sigma = 1.1180` | sigma equals one point one one eight |
| x̄ | `\bar{x}` | sample mean | x bar | အစ် ဘား | `\bar{x} = (1/n) \sum x_i` | x bar equals one over n times the sum of x sub i |
| var | `\operatorname{var}` | variance | variance of | ဗေးရီးယန့် | `\operatorname{var}(x) = (1/n) \sum (x_i - \bar{x})^{2}` | variance of x equals one over n, sum of x sub i minus x bar squared |
| cov | `\operatorname{cov}` | covariance | covariance of | ကိုဗေးရီးယန့် | `\operatorname{cov}(x, y)` | covariance of x and y |
| ∪ | `\cup` | union | union | ယူနီယန် | `A \cup B` | A union B |
| ∩ | `\cap` | intersection | intersection | အင်တာဆက်ရှင်း | `A \cap B` | A intersection B |
| ∈ | `\in` | is in | is in, belongs to | အင်န် | `x \in C` | x is in the set C |
| ∞ | `\infty` | infinity | infinity | အင်ဖိနတီ | `\infty` | infinity |
| ∇ | `\nabla` | gradient | gradient, nabla | နာ့ဗ်လာ | `\nabla f` | grad f |
| ≤ | `\le` | less than or equal | is less than or equal to | လက်(စ်) သန် အော အီးကွဲလ် | `f(t x + (1 - t) y) \le t f(x) + (1 - t) f(y)` | f of t x plus one minus t y, is less than or equal to t f of x plus one minus t f of y |
| ⟺ | `\Leftrightarrow` | if and only if | if and only if | အစ်အင်းအုပ်လီ အစ် | `d(x, y) = 0 \Leftrightarrow x = y` | the distance from x to y is zero, if and only if x equals y |
| … | `\ldots` | ellipsis | and so on | ဒေါ့တ်ဒေါ့တ်ဒေါ့တ် | `x_{1}, \ldots, x_{n}` | x sub one, and so on, up to x sub n |
| A | `\Vert A \Vert` | matrix norm | norm of A | နောမ် | `\Vert A \Vert` | the norm of A |
| t | `t` | interpolation weight | t | ထီး | `t x + (1 - t) y` | t x plus one minus t times y |
| max | `\max` | maximum | max | မက်စ် | `\max_i x_i` | max over i of x sub i |

## လှိုင်းများ, ဂရပ်များနှင့် ကျပန်းဖြစ်မှု — Module 08: Waves, Graphs & Randomness
| သင်္ကေတ | LaTeX | အမည် (English) | ဘယ်လိုဖတ်မည် (English) | မြန်မာ အသံထွက် | ဥပမာ | ဖတ်ပုံ ဥပမာ |
|---|---|---|---|---|---|---|
| i | `i` | imaginary unit | i | အိုင် | `e^{i\pi} = -1` | e to the power i pi equals minus one |
| e^{iθ} | `e^{i\theta}` | complex exponential | e to the power i theta | အီး တူး ပေါဝါ အိုင် သီတာ | `e^{i\theta}` | e to the power i theta |
| ∣z∣ | `\lvert z \rvert` | modulus | modulus of z, the absolute value of z | မောဂျူလတ်(စ်) | `\lvert z \rvert = \sqrt{a^{2} + b^{2}}` | the modulus of z equals the square root of a squared plus b squared |
| arg | `\arg` | argument (phase) | arg, the argument of | အာဂျူမန့်(တ်) | `\arg(z)` | the argument of z |
| conj | `\operatorname{conj}` | complex conjugate | complex conjugate, conjugate of | ကွန်ဂျူဂိတ် | `z \operatorname{conj}(w) / \lvert w \rvert^{2}` | z times the conjugate of w, over the modulus of w squared |
| z̄ | `\bar{z}` | complex conjugate | z bar, the conjugate of z | ဇက် ဘား | `\bar{z}` | z bar, the conjugate of z |
| θ | `\theta` | phase angle | theta, the phase | သီတာ | `\arg(z) \approx 0.785` | the argument of z is approximately zero point seven eight five |
| X[k] | `X[k]` | Fourier coefficient | X of k | အက်စ် အော့ဖ် ကေ | `X[k] = \sum_{n=0}^{N-1} x[n] e^{-2\pi i k n / N}` | X of k equals the sum from n equals zero to N minus one, of x of n times e to the power minus two pi i k n, over N |
| ∑_{n=0}^{N-1} | `\sum_{n=0}^{N-1}` | bounded sum | sum from n equals zero to N minus one | ဆမ်း ဖရမ် အန် | `\sum_{n=0}^{N-1}` | sum from n equals zero to N minus one |
| 2π | `2\pi` | two pi | two pi | တူး ပိုင် | `e^{-2\pi i}` | e to the power minus two pi i |
| ∼ | `\sim` | distributed as, roughly | is distributed as, roughly | ဒစ်ထရီဗျူတက် | `x_T \sim N(0, I)` | x sub T is distributed as normal with mean zero and identity covariance |
| PE | `\operatorname{PE}` | positional encoding | P E, positional encoding | ပီအီး | `\operatorname{PE}(\text{pos}, 2i)` | positional encoding of pos and two i |
| sin | `\sin` | sine | sine | ဆိုင် | `\sin(\text{pos} / 10000^{2i/d})` | sine of pos, over one zero zero zero zero to the power two i over d |
| cos | `\cos` | cosine | cosine | ကိုဆိုင် | `\cos(2\pi \cdot 2n / N)` | cosine of two pi times two n, over N |
| deg | `\deg` | degree | degrees | ဒိဂရီ | `\deg(A) = 2` | the degree of A equals two |
| ° | `^{\circ}` | degree symbol | degrees | ဒိဂရီ | `\theta = 90^{\circ}` | theta equals ninety degrees |
| ε | `\varepsilon` | epsilon (noise) | epsilon | အဲပ်ဆီလွန် | `\varepsilon` | epsilon, the noise term |
| β | `\beta` | beta | beta | ဘီတာ | `\beta_t` | beta sub t |
| σ | `\sigma` | noise scale | sigma | ဆစ်ဂမာ | `\sigma` | sigma, the noise scale |
| mean | `\operatorname{mean}` | mean | mean of | မီး(န်) | `\operatorname{mean}(x)` | the mean of x |
| Var | `\operatorname{Var}` | variance | variance of | ဗေးရီးယန့်(စ်) | `\operatorname{Var}(x)` | variance of x |

## ဖတ်နည်း အလေ့အထ ကောင်းများ

- Operator ကို အရင်ဖတ်ပါ။ `\sum` တွေ့လျှင် "sum of" ဟု အရင်ဆိုပြီး bound များကို နောက်မှ ဖတ်ပါ။
- Subscript ကို "sub" ဟု ဖတ်ပါ — `x_{i}` သည် "x sub i" ဖြစ်သည်။
- Superscript ကို "squared"၊ "to the power" ဟု ဖတ်ပါ — `x^{2}` သည် "x squared" ဖြစ်သည်။
- Letter နှစ်လုံးနှင့် အထက် ပါသော အမည်များကို စာလုံးအဖြစ် ဖတ်ပါ — `\det` သည် "det"၊ `\operatorname{softmax}` သည် "softmax" ဖြစ်သည်။
- Matrix equation `Ax = b` ကို "A times x equals b" ဟု ဖတ်ပါ။
- Integral ကို "the integral of ... d x" ဟု ဖတ်ပါ။
- Limit ကို "the limit as h goes to zero of ..." ဟု ဖတ်ပါ။
- Piecewise definition ကို "if ... then ..." ဟု ဖတ်ပါ။
- Fraction ကို "over" ဟု ဖတ်ပါ — `a / b` သည် "a over b" ဖြစ်သည်။
- Conditional probability ၏ bar ကို "given" ဟု ဖတ်ပါ — `P(A \mid B)` သည် "probability of A given B" ဖြစ်သည်။
- Gradient ကို "grad" ဟု သာမက "gradient" သို့မဟုတ် "nabla" ဟုလည်း ဖတ်နိုင်သည်။
- `\left`, `\right`, `\qquad`, `\text` သည် layout နှင့် spacing အတွက် command များသာ ဖြစ်သဖြင့် ဖတ်ရာတွင် အသံမထွက်ပါ။
- သင်္ကေတတစ်ခုချင်းစီကို ဖတ်ပြီး စာကြောင်းတစ်ကြောင်းအဖြစ် ချိတ်ဆက်ပါ။
