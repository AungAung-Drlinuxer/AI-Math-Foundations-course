# Module 08 — Waves, Graphs & Randomness (လှိုင်းများ၊ ဂရပ်များ၊ ကျပန်းဖြစ်မှု)

![fourier walk](../../images/ch08_fourier_walk.svg)

*Figure — အထက် — Fourier transform ဖြင့် လှိုင်းတစ်ခုကို frequency များအဖြစ် ခွဲထားပုံ။ အောက် — 1D random walk
နှင့် ၎င်း၏ `√n` ပျံ့နှံ့မှု။*

## ဇာတ်လမ်းအစ

၁၈၀၇ ခုနှစ်တွင် Joseph Fourier သည် ပြင်သစ် သိပ္ပံအကယ်ဒမီသို့ "အပူ ပြန့်ပွားခြင်း" ဆိုင်ရာ စာတမ်းတစ်ခုကို
တင်သွင်းခဲ့သည်။ သူ၏ အကြံသည် လူအများစုအတွက် ထူးဆန်းလွန်းသည် — "မည်သည့် လှိုင်းပုံသဏ္ဍာန်ကိုမဆို
sine နှင့် cosine လှိုင်းများ၏ ပေါင်းလဒ်အဖြစ် ရေးနိုင်သည်"။ လှိုင်းတစ်ခုကို ခွဲကြည့်လျှင်
ဘယ် frequency ဘယ်လောက် ပါသလဲ ဟူသော မေးခွန်းကို ဖြေနိုင်သည့် ကိရိယာတစ်ခု ပေါ်လာသည်။
ထို ကိရိယာကို ယနေ့ audio၊ ပုံ၊ ဆက်သွယ်ရေး၊ နှင့် ML တွင် အခြေခံ ကိန်းဂဏန်းခွဲခြမ်းစိတ်ဖြာမှုအဖြစ်
သုံးသည်။

သို့သော် Fourier ၏ စာတမ်းကို အကယ်ဒမီက လက်ခံခဲ့သလော။ မဟုတ်ပါ — သူ၏ အကြံသည် အကန့်အသတ်မဲ့
ပေါင်းလဒ်များကို တင်းကျပ်စွာ မသက်သေပြထားသဖြင့် ပယ်ချခံရသည်။ နောက်ပိုင်းတွင် သူသည်
အပူစီးကူးမှု ညီမျှခြင်းကို ဖြေရှင်းရန်အတွက် ထို အကြံကို ပြန်လည်တည်ဆောက်ပြီး ၁၈၂၂ ခုနှစ်တွင်
"Théorie analytique de la chaleur" ကို ထုတ်ဝေခဲ့သည်။ ယနေ့ ထို စာအုပ်သည် သင်္ချာ၏ အထင်ကရ
စာအုပ်တစ်အုပ် ဖြစ်သည်။

ထို နှစ်များတွင်ပင် နောက်ထပ် သင်္ချာနယ်ပယ်နှစ်ခု စတင်ပေါ်လာသည်။ ၁၇၃၆ တွင် Leonhard Euler သည်
"Seven Bridges of Königsberg" ပြဿနာကို ဖြေရှင်းရာမှ **graph theory** ၏ အစကို ချခဲ့သည်။
၁၈၂၇ တွင် Robert Brown သည် ရေထဲရှိ ပန်းပွင့်ဝတ်မှုန်များ ကျပန်းလှုပ်ရှားနေသည်ကို မြင်ခဲ့သည်။
၁၉၀၅ တွင် Albert Einstein က ထို "Brownian motion" ကို သင်္ချာဖြင့် ရှင်းပြခဲ့ပြီး ၁၉၀၆ တွင်
Andrey Markov က "Markov chain" ကို တင်ပြခဲ့သည်။

၂၀၂၀ ပြည့်နှစ်တွင် Ho၊ Jain၊ Abbeel တို့၏ "Denoising Diffusion Probabilistic Models" စာတမ်းသည်
ထို ရှေးကျသော အကြံများကို ပြန်ပေါင်းစပ်ခဲ့သည် — ပုံတစ်ပုံကို Gaussian noise ဖြင့် အဆင့်ဆင့်
ဖျက်ဆီးပြီး ထို noise ကို ပြန်ဖယ်ရှားရန် neural network ကို သင်ပေးခြင်း။ ယနေ့ image/video
generative model များစွာသည် ထို အကြံပေါ်တွင် တည်သည်။ ဤ module တွင် ထို အကြံသုံးခု —
လှိုင်း၊ ဂရပ်၊ ကျပန်းဖြစ်မှု — ကို သင်သည်။

## သမိုင်းနောက်ခံ

**Gerolamo Cardano (1545)** — "Ars Magna" တွင် အနုတ်ကိန်း၏ နှစ်ထပ်ကိန်းရင်းကို ပထမဆုံး
စနစ်တကျ သုံးခဲ့သည် (သို့သော် "imaginary" ဟု မခေါ်သေး)။
**Leonhard Euler (1736, 1748)** — ၁၇၃၆ တွင် Königsberg တံတားပြဿနာကို ဖြေရှင်းရာမှ graph
theory ကို စတင်ခဲ့သည်။ ၁၇၄၈ တွင် "Introductio in analysin infinitorum" ၌ `e^{iθ} = cos θ + i sin θ`
ကို ဖော်ပြခဲ့သည်။
**Joseph Fourier (1807, 1822)** — ၁၈၀၇ တွင် စာတမ်းတင်သွင်းပြီး ၁၈၂၂ တွင် "Théorie analytique
de la chaleur" ကို ထုတ်ဝေခဲ့သည်။
**Carl Friedrich Gauss (1805)** — FFT နှင့် တူညီသော အကြံကို မှတ်စုများတွင် ရေးထားခဲ့သော်လည်း
ထုတ်ဝေခဲ့ခြင်း မရှိပါ။
**Louis Bachelier (1900)** — "Théorie de la spéculation" တွင် စတော့စျေးနှုန်းကို random walk ဖြင့်
ပထမဆုံး မော်ဒယ်လုပ်ခဲ့သည်။
**Albert Einstein (1905)** — Brownian motion ၏ ပျံ့နှံ့မှုသည် `√t` နှင့် အချိုးကျကြောင်း ပြခဲ့သည်။
**Andrey Markov (1906)** — "Extension of the law of large numbers to dependent events" တွင်
Markov chain ကို တင်ပြခဲ့သည်။
**James Cooley နှင့် John Tukey (1965)** — "An algorithm for the machine calculation of complex
Fourier series" တွင် FFT ကို ဖော်ပြခဲ့သည်။
**Sohl-Dickstein et al. (2015)၊ Ho et al. (2020)** — diffusion model များ။

![Joseph Fourier](../../images/fourier.jpg)

*ပုံ — Joseph Fourier, public domain, Wikimedia Commons*

![Leonhard Euler](../../images/euler.jpg)

*ပုံ — Leonhard Euler (Johann Ernst Handmann ပန်းချီ), public domain, Wikimedia Commons*

![Andrey Markov](../../images/markov.jpg)

*ပုံ — Andrey Markov, public domain, Wikimedia Commons*

**Figure 1 — Signal မှ Spectrum သို့ — DFT / FFT pipeline**

```mermaid
flowchart LR
  A["signal x[n]<br/>ဥပမာ အသံဟောင် 8 sample"] --> B["frame ခွဲခြင်း<br/>window (Hann) ထည့်ခြင်း"]
  B --> C["DFT / FFT<br/>X[k] = Σ x[n] e^{−2πikn/N}"]
  C --> D["magnitude |X[k]|<br/>phase ∠X[k]"]
  D --> E["spectrum<br/>ဥပမာ k=2 တွင် peak 4"]
  C --> F["inverse DFT / IFFT<br/>x[n] ပြန်ရ"]
  E --> G["low-pass / feature<br/>embedding / ခွဲခြမ်းစိတ်ဖြာ"]
```

**ပုံရှင်းလင်းချက် (Figure 1):** Signal ကို အရင်ဆုံး frame များအဖြစ် ခွဲပြီး (အဆုံးများ မှုတ်မခံရအောင်
window function ထည့်သည်)။ ထို့နောက် DFT သို့မဟုတ် FFT ဖြင့် frequency domain သို့ ပြောင်းသည်။
ရလဒ် `X[k]` တစ်ခုစီတွင် magnitude နှင့် phase ရှိသည် — magnitude သည် ထို frequency ၏ အားကို
ပြပြီး phase သည် အစချိန်ကို ပြသည်။ `x[n] = cos(2π·2n/8)` (N = 8) အတွက် `|X[k]|` သည် k = 2 နှင့်
k = 6 တွင် 4 ဖြစ်ပြီး ကျန်နေရာများတွင် သုည ဖြစ်သည်။ Inverse DFT ဖြင့် မူလ signal ကို ပြန်ရနိုင်သည်။
Spectrum ကို low-pass filtering၊ feature extraction စသည်တို့တွင် သုံးသည်။

## အခြေခံသဘောတရား

### Complex numbers

`i = √−1`၊ `i² = −1`။ Complex number `z = a + bi` — `a` သည် real part၊ `b` သည် imaginary part။

- ** addition** — `(a + bi) + (c + di) = (a + c) + (b + d)i`
- **မြှောက်ခြင်း** — `(a + bi)(c + di) = (ac − bd) + (ad + bc)i`
- **Conjugate** — `z̄ = a − bi`။ `z z̄ = a² + b² = |z|²`
- **Division** — `z / w = z w̄ / |w|²`
- **Modulus** — `|z| = √(a² + b²)` = origin မှ အကွာအဝေး
- **Argument** — `arg(z) = atan2(b, a)` = real axis မှ ထောင့် (radian)
- **Polar form** — `z = r e^{iθ} = r(cos θ + i sin θ)`။ မြှောက်ခြင်းတွင် modulus မြှောက်၍ argument ပေါင်းသည်။

ဥပမာ `(3 + 4j)(1 − 2j) = 3 − 6j + 4j − 8j² = 11 − 2j`။ `|3 + 4j| = 5`၊
`conjugate = 3 − 4j`။ **Euler's identity** — `e^{iπ} = cos π + i sin π = −1`။
ထို ဖော်မြူလာသည် Fourier transform ၏ အခြေခံ ဖြစ်သည်။

### Fourier transform

**DFT (Discrete Fourier Transform)** — အရှည် `N` ရှိသော signal `x[0…N−1]` အတွက်

`X[k] = Σ_{n=0}^{N−1} x[n] e^{−2πi kn/N}`   (k = 0…N−1)

`X[k]` သည် frequency `k` ၏ coefficient ဖြစ်သည်။ **Magnitude** `|X[k]|` သည် ထို frequency ၏
အားကို ပြပြီး **phase** `arg(X[k])` သည် အစချိန်ကို ပြသည်။ Real signal အတွက် `X[N−k] = conj(X[k])`
ဖြစ်သဖြင့် spectrum သည် conjugate-symmetric ဖြစ်သည်။

**ဥပမာ** — `N = 8`၊ `x[n] = cos(2π·2n/8)` (frequency 2 ၏ pure cosine)။
`|X[k]| = [0, 0, 4, 0, 0, 0, 4, 0]` — peak နှစ်ခုသည် k = 2 နှင့် k = 6 (conjugate pair) တွင် ရှိသည်။
**Parseval's theorem** — `Σ |x[n]|² = (1/N) Σ |X[k]|²`။ ဤဥပမာတွင် နှစ်ဖက်လုံး `4` ဖြစ်သည်။

**FFT (Fast Fourier Transform)** — DFT ကို တိုက်ရိုက်တွက်လျှင် `O(N²)` ဖြစ်သည်။
Cooley–Tukey algorithm သည် `N` ကို နှစ်ပိုင်းခွဲ၍ (even/odd indices) ထပ်ခါ တွက်ခြင်းဖြင့်
`O(N log N)` သို့ လျော့ချသည်။ `N = 1024` တွင် DFT ၏ မြှောက်ခြင်း `~10⁶` နှင့် FFT ၏ `~10⁴`
ဖြစ်သဖြင့် ရာဂဏန်းအထိ မြန်သည်။ **Convolution theorem** — time domain တွင် convolution လုပ်ခြင်းသည်
frequency domain တွင် element-wise မြှောက်ခြင်းနှင့် တူသည်။ ထို့ကြောင့် CNN ၏ convolution များကို
FFT ဖြင့် တွက်နိုင်သည်။

### Graph theory

**Graph** `G = (V, E)` — node များ (vertices) နှင့် ထို node များကို ဆက်သော edge များ။

- **Adjacency list** — node တိုင်းအတွက် neighbour list။ Memory `O(V + E)`။
- **Adjacency matrix** — `A[i][j] = 1` (edge ရှိလျှင်)။ Memory `O(V²)`။ သို့သော် matrix
  multiply ဖြင့် path များကို တွက်နိုင်သည်။
- **Degree** — node တစ်ခုသို့ ဆက်နေသော edge အရေအတွက် (adjacency list ၏ အရှည်၊ matrix ၏ row sum)။
- **Path** — node တစ်ခုမှ အခြားတစ်ခုသို့ edge များဖြင့် ဆက်ထားသည့် အစဉ်။ **Cycle** — အစနှင့်အဆုံး
  တူညီသော path။

**BFS (Breadth-First Search)** — queue ကို သုံး၍ အလွှာလိုက် (layer by layer) လျှောက်သည်။
Unweighted graph တွင် **edge အနည်းဆုံး အကွာအဝေး** ကို ပေးသည်။ Complexity `O(V + E)`။
**DFS (Depth-First Search)** — stack (သို့မဟုတ် recursion) ဖြင့် ဖြစ်နိုင်သလောက် နက်သို့ ဆင်းသည်။
Connectivity နှင့် cycle ရှာရန် သုံးသည်။ Complexity `O(V + E)`။

**ဥပမာ** — node ၇ ခု `A…G` ရှိသော graph — edges `A–B, A–C, B–D, B–E, C–E, D–F, E–G`။
A မှ BFS လျှင် layers — `{A: 0, B: 1, C: 1, D: 2, E: 2, F: 3, G: 3}`။ ထို layer နံပါတ်သည်
A မှ အနည်းဆုံး edge အရေအတွက် ဖြစ်သည်။

### Stochastic processes

**Random walk** — အဆင့်တိုင်းတွင် ကျပန်းခြေလှမ်းတစ်ခု လှမ်းသည့် လမ်းကြောင်း။ 1D တွင်
`S_n = Σ_{i=1}^{n} X_i`၊ `X_i ∈ {+1, −1}` တူညီဖြစ်နိုင်ခြေ ဖြင့်။ `E[X_i] = 0`၊ `Var(X_i) = 1` ဖြစ်သဖြင့်

`E[S_n] = 0`၊  `E[S_n²] = n`၊  `sd(S_n) = √n`

ထို့ကြောင့် ခြေလှမ်း ၄၀၀ ပြီးနောက် အကွာအဝေးသည် `√400 = 20` ခန့် ဖြစ်သည် — ခြေလှမ်းအရေအတွက်ထက်
အများကြီး သေးသည်။ 2000 trials × 400 steps ဖြင့် simulation လုပ်လျှင် `mean S_n² = 416.62`
ဖြစ်သည် (သီအိုရီတန်ဖိုး 400 နှင့် 4% ကွာသည် — sampling variation ဖြစ်သည်)။

**Markov chain** — အခြေအနေ (state) များအကြား ကူးပြောင်းမှုသည် **လက်ရှိ state ပေါ်တွင်သာ**
မူတည်သည့် stochastic process (memoryless)။ **Transition matrix** `P` ၏ `P[i][j]` သည်
state `i` မှ `j` သို့ ကူးပြောင်းခြေနှုန်းဖြစ်ပြီး row တိုင်း၏ sum = 1 ဖြစ်သည်။
`P` ၏ eigenvalue 1 အတွက် left eigenvector `π` (`πP = π`) သည် **stationary distribution** ဖြစ်သည် —
အချိန်ကြာလာလျှင် chain သည် ထို distribution ကို ရောက်သည်။

### Diffusion

**Diffusion** သည် random walk မှ စိတ်ကူးကို ယူသည် — အမှုန်များ ကျပန်းလှုပ်ရှားခြင်းက အချိန်ကြာလျှင်
ပျံ့နှံ့သွားသည်။ **Generative diffusion model** တွင် ထို အကြံကို ပြောင်းပြန်လှန်သည် —

1. **Forward process (noise)** — ပုံ `x₀` ကို Gaussian noise ဖြင့် အဆင့်ဆင့် ရောစပ်သည်။
   `q(x_t | x_{t−1}) = N(√(1 − β_t) x_{t−1}, β_t I)`။ လုံလောက်သော အဆင့်ပြီးနောက် `x_T`
   သည် နီးပါး `N(0, I)` ဖြစ်သည်။
2. **Reverse process (denoise)** — neural network `ε_θ(x_t, t)` သည် ထည့်ထားသော noise ကို
   ခန့်မှန်းရန် သင်ယူသည်။ ထို့နောက် `x_{t−1}` ကို တွက်ထုတ်ပြီး ပြန်လည်သန့်စင်သည်။
3. **Sampling** — `x_T ~ N(0, I)` မှစ၍ အဆင့် T ကြိမ် denoise လုပ်လျှင် ပုံသစ်တစ်ပုံ ထွက်လာသည်။

ထို အကြံကို Sohl-Dickstein et al. (2015) က စတင်ပြီး Ho et al. (2020) ၏ DDPM က
ပုံရိပ်အရည်အသွေးကို မြင့်တင်ခဲ့သည်။ ယနေ့ video/audio/image model များစွာ ထို အကြောင်းပေါ်တွင်
တည်သည်။

**Figure 2 — Random walk မှ Markov chain မှ Diffusion သို့**

```mermaid
flowchart TD
  RW["random walk<br/>S_n = Σ X_i, E[S_n²] = n"] --> MC["Markov chain<br/>P(state → state), πP = π"]
  MC --> DF["diffusion model"]
  DF --> F["forward (noise)<br/>x_t = √(1−β) x_{t−1} + √β ε"]
  F --> R["reverse (denoise)<br/>ε_θ(x_t, t) ခန့်မှန်း"]
  R --> S["sample<br/>x_T ~ N(0, I) → x₀"]
  RW --> D2["ပျံ့နှံ့မှု √n<br/>Brownian motion"]
  D2 --> DF
```

**ပုံရှင်းလင်းချက် (Figure 2):** Flowchart သည် concept သုံးခု၏ ဆက်နွယ်မှုကို ပြသည်။
Random walk သည် အခြေခံ — `n` ခြေလှမ်းပြီးနောက် `E[S_n²] = n` ဖြစ်သဖြင့် `√n` အရှိန်ဖြင့်
ပျံ့နှံ့သည်။ ထို ခြေလှမ်းများကို "လက်ရှိ state ပေါ်တွင်သာ မူတည်သည်" ဟု စည်းမျဉ်းချုပ်လျှင်
Markov chain ရသည်။ Transition matrix ၏ stationary distribution သည် ရေရှည်တွင် ရောက်သည့်
ဖြန့်ဖြူးမှု ဖြစ်သည်။ Diffusion model သည် ထို Markov chain ကို ပုံပေါ်တွင် သုံးသည် —
forward chain က ပုံကို noise ဖြစ်အောင် ဖျက်ပြီး reverse chain က noise မှ ပုံကို ပြန်တည်ဆောက်သည်။

## နည်းလမ်း နှိုင်းယှဉ်ချက်

| ကိရိယာ | ဘယ်အတွက် | Complexity | သတိ |
|---|---|---|---|
| DFT | spectrum တိုက်ရိုက်တွက်ရန် | `O(N²)` | `N` ကြီးလျှင် နှေး |
| FFT | spectrum မြန်မြန်တွက်ရန် | `O(N log N)` | `N` သည် 2 ၏ ထပ်ကိန်း ဖြစ်လျှင် အကောင်းဆုံး |
| Adjacency list | sparse graph | `O(V + E)` memory | edge ရှာရန် `O(degree)` |
| Adjacency matrix | dense graph၊ matrix ops | `O(V²)` memory | sparse တွင် memory ဖြစ်နိုင် |
| BFS | unweighted shortest path | `O(V + E)` | weighted graph တွင် Dijkstra လိုသည် |
| DFS | connectivity၊ cycle | `O(V + E)` | shortest path မပေးပါ |
| Random walk simulation | expectation ခန့်မှန်း | `O(trials × steps)` | seed ဖြင့် ပြန်ထုတ်နိုင်အောင် |

## လက်တွေ့ဥပမာ

```python
import cmath, math
N = 8
x = [math.cos(2 * math.pi * 2 * n / N) for n in range(N)]
X = [sum(x[n] * cmath.exp(-2j * math.pi * k * n / N) for n in range(N)) for k in range(N)]
print("x[n] =", [round(v, 3) for v in x])
print("|X[k]| =", [round(abs(v), 1) for v in X])
print("energy: time =", sum(v**2 for v in x), "freq =", sum(abs(v)**2 for v in X) / N)
```

Run ရလဒ် —

```
x[n] = [1.0, 0.0, -1.0, -0.0, 1.0, 0.0, -1.0, -0.0]
|X[k]| = [0.0, 0.0, 4.0, 0.0, 0.0, 0.0, 4.0, 0.0]
energy: time = 4.0 freq = 4.0
```

လိုင်းတိုင်း၏ တာဝန် — `x` သည် frequency 2 ၏ pure cosine ကို 8 မှတ်ဖြင့် နမူနာယူထားခြင်း ဖြစ်သည်။
`X` သည် တစ်ကြောင်းတည်း list comprehension ဖြင့် DFT ကို တိုက်ရိုက်တွက်သည်။ `|X[k]|` တွင်
k = 2 နှင့် k = 6 တွင် 4.0 ပေါ်ပြီး ကျန်နေရာများ 0.0 ဖြစ်သည် — signal တွင် frequency တစ်ခုတည်း
ပါကြောင်း တိကျစွာ ပြသည်။ နောက်ဆုံးလိုင်းသည် Parseval ကို စစ်သည် — time energy 4.0 နှင့်
frequency energy 4.0 တူသည်။

## သတိထားရမည့်အချက်များ

- **DFT ၏ normalization** — `1/N` ကို forward တွင် ထည့်သလော၊ inverse တွင် ထည့်သလော library
  အလိုက် ကွဲပြားသည်။ NumPy `fft` သည် forward တွင် မထည့်ပါ။
- **Real signal ၏ spectrum သည် symmetric** — ထို့ကြောင့် k နှင့် N−k နှစ်ခုလုံးတွင် peak ပေါ်သည်။
  ၎င်းကို "frequency နှစ်ခု ပါသည်" ဟု မမှတ်ရ။
- **FFT ၏ အရှည်** — radix-2 FFT သည် `N = 2^k` ကို လိုသည်။ မဟုတ်လျှင် zero-padding လုပ်သည်
  (သို့မဟုတ် Bluestein algorithm ကို သုံးသည်)။
- **Window function** — frame များ၏ အဆုံးတွင် signal ရုတ်တရတ် ပြတ်လျှင် spectral leakage
  ဖြစ်သည်။ Hann/Hamming window ကို သုံးသည်။
- **Graph ရွေးချယ်မှု** — sparse graph (edge နည်း) အတွက် adjacency list၊ dense အတွက် matrix။
  Matrix သည် memory `O(V²)` ဖြစ်သဖြင့် node ၁၀၀,၀၀၀ တွင် မဖြစ်နိုင်ပါ။
- **BFS ၏ အာမခံချက်** — "edge အနည်းဆုံး" ကို ပေးသည်၊ "အလေးချိန် အနည်းဆုံး" ကို မပေးပါ။
  Weighted graph အတွက် Dijkstra ကို သုံးသည်။
- **Markov chain ၏ memoryless ဂုဏ်** — အနာဂတ်သည် လက်ရှိ state ပေါ်တွင်သာ မူတည်ရမည်။
  မူတည်လျှင် (ဥပမာ လက်ရှိ + ယမန် state) higher-order chain ကို သုံးရသည်။
- **Stationary distribution** — irreducible နှင့် aperiodic ဖြစ်လျှင် ထူးခြားသည်။
  မဟုတ်လျှင် limit cycle ဖြစ်နိုင်သည်။
- **Random walk simulation ၏ variance** — trial 2000 ဖြင့် MSD ၏ ခန့်မှန်းချက်သည်
  400 ဝန်းကျင်တွင် ±5–10% လှုပ်ရှားနိုင်သည်။ seed ကို သတ်မှတ်ထားရမည်။
- **Diffusion model ၏ time step** — `T` နှင့် `β_t` schedule သည် ရလဒ်အရည်အသွေးကို များစွာ
  သက်ရောက်သည်။

## မိမိကိုယ်ကို စစ်ဆေးခြင်း

**မေးခွန်း ၁။** `(3 + 4j)(1 − 2j)` ကို တွက်ပါ။ `|3 + 4j|` နှင့် conjugate ကို ရေးပါ။
**အဖြေ။** `11 − 2j`၊ `|3 + 4j| = 5`၊ conjugate `3 − 4j`။

**မေးခွန်း ၂။** `N = 8`၊ `x[n] = cos(2π·2n/8)` ၏ `|X[k]|` သည် ဘယ်နေရာတွင် ဘယ်လောက် ပေါ်သနည်း။
**အဖြေ။** k = 2 နှင့် k = 6 တွင် 4 စီ ပေါ်ပြီး ကျန်နေရာများတွင် သုည။

**မေးခွန်း ၃။** Random walk တွင် ခြေလှမ်း ၄၀၀ ပြီးနောက် `E[S_n²]` နှင့် `sd(S_n)` သည် မည်မျှနည်း။
**အဖြေ။** `E[S_n²] = 400`၊ `sd(S_n) = 20`။

**မေးခွန်း ၄။** BFS နှင့် DFS ၏ အဓိက ကွာခြားချက်ကို ရေးပါ။
**အဖြေ။** BFS သည် အလွှာလိုက်လျှောက်၍ unweighted shortest path ကို ပေးသည်။ DFS သည်
ဖြစ်နိုင်သလောက် နက်သို့ဆင်း၍ connectivity/cycle အတွက် သုံးသည်။ နှစ်ခုလုံး `O(V + E)`။

## Technical review notes

- သမိုင်းအချက်များ — Cardano 1545 ("Ars Magna")၊ Euler 1736 (Königsberg) / 1748 ("Introductio")၊
  Fourier 1807 (စာတမ်း) / 1822 ("Théorie analytique de la chaleur")၊ Gauss 1805 (FFT-like မှတ်စု)၊
  Bachelier 1900၊ Einstein 1905၊ Markov 1906၊ Cooley–Tukey 1965၊ Sohl-Dickstein et al. 2015၊
  Ho et al. 2020 (DDPM) တို့ကို စစ်ဆေးထားသည်။
- Random walk simulation — `random.Random(3)`၊ 2000 trials × 400 steps → `mean S_n = −0.226`၊
  `mean S_n² = 416.62` (ratio 1.0415) — သီအိုရီတန်ဖိုး 400 နှင့် 15% tolerance အတွင်း ရှိသည်။
- DFT ဥပမာ — `x[n] = cos(2π·2n/8)` → `|X| = [0, 0, 4, 0, 0, 0, 4, 0]`၊ Parseval နှစ်ဖက်လုံး 4.0။
- Graph — edges `A–B, A–C, B–D, B–E, C–E, D–F, E–G` → BFS layers `{A:0, B:1, C:1, D:2, E:2, F:3, G:3}`။
- Lab output နှင့် demo output များသည် `python3` ဖြင့် run ၍ ရသည့် တကယ် ရလဒ်များ ဖြစ်သည်။
