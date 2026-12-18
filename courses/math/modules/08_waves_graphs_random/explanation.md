# Module 08 — Waves, Graphs & Randomness (လှိုင်းများ၊ ဂရပ်များ၊ ကျပန်းဖြစ်မှု)

![fourier walk](../../images/ch08_fourier_walk.svg)

*Figure — အထက် — Fourier transform ဖြင့် လှိုင်းတစ်ခုကို frequency များအဖြစ် ခွဲထားပုံ။ အောက် — 1D random walk
နှင့် ၎င်း၏ `$\sqrt{n}$ ပျံ့နှံ့မှု။*

## ဇာတ်လမ်းအစ

၁၈၀၇ ခုနှစ်တွင် Joseph Fourier သည် ပြင်သစ် သိပ္ပံအကယ်ဒမီသို့ "အပူ ပြန့်ပွားခြင်း" ဆိုင်ရာ စာတမ်းတစ်ခုကို
တင်သွင်းခဲ့သည်။ သူ၏ အကြံသည် လူအများစုအတွက် ထူးဆန်းလွန်းသည် — "မည်သည့် လှိုင်းပုံသဏ္ဍာန်ကိုမဆို
sine နှင့် cosine လှိုင်းများ၏ ပေါင်းလဒ်အဖြစ် ရေးနိုင်သည်"။ လှိုင်းတစ်ခုကို ခွဲကြည့်လျှင်
မည်သည့် frequency မည်မျှ ပါဝင်သည်ဟူသော မေးခွန်းကို ဖြေနိုင်သည့် ကိရိယာတစ်ခု ပေါ်လာသည်။
ထို ကိရိယာကို ယနေ့ audio၊ ပုံ၊ ဆက်သွယ်ရေး၊ နှင့် ML တွင် အခြေခံ ကိန်းများ ခွဲခြမ်းစိတ်ဖြာမှုအဖြစ်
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

သင်ခန်းစာကို အောက်ပါအစဉ်အတိုင်း ဖတ်ရမည် —

1. **Introduction** — သင်ဘာကို လေ့လာမည်ကို သိရမည် (ဤအပိုင်း)။
2. **Intuitive Explanation** — နေ့စဉ်ဘဝ ဥပမာဖြင့် အရင် နားလည်ရမည်။
3. **Visual Explanation** — ပုံနှင့် diagram ဖြင့် မြင်ရမည်။
4. **Mathematical Foundation** — formula နှင့် သင်္ချာအခြေခံကို တိကျစွာ လေ့လာရမည်။
5. **Step-by-Step Examples** — တွက်ချက်ပုံကို အဆင့်ဆင့် လိုက်ရမည်။
6. **AI Connection** — Neural Network နှင့် Transformer တွင် မည်သို့သုံးသည်ကို ချိတ်ဆက်ရမည်။
7. **Python Implementation** — code ဖြင့် လက်တွေ့ စမ်းရမည်။
8. **Knowledge Check** — မိမိကိုယ်တိုင် ပြန်ဖြေရမည်။

## သမိုင်းနောက်ခံ

**Gerolamo Cardano (1545)** — "Ars Magna" တွင် အနုတ်ကိန်း၏ နှစ်ထပ်ကိန်းရင်းကို ပထမဆုံး
စနစ်တကျ သုံးခဲ့သည် (သို့သော် "imaginary" ဟု မခေါ်သေး)။
**Leonhard Euler (1736, 1748)** — ၁၇၃၆ တွင် Königsberg တံတားပြဿနာကို ဖြေရှင်းရာမှ graph
theory ကို စတင်ခဲ့သည်။ ၁၇၄၈ တွင် "Introductio in analysin infinitorum" ၌ `$e^{i\theta} = \cos \theta + i \sin \theta$
ကို ဖော်ပြခဲ့သည်။
**Joseph Fourier (1807, 1822)** — ၁၈၀၇ တွင် စာတမ်းတင်သွင်းပြီး ၁၈၂၂ တွင် "Théorie analytique
de la chaleur" ကို ထုတ်ဝေခဲ့သည်။
**Carl Friedrich Gauss (1805)** — FFT နှင့် တူညီသော အကြံကို မှတ်စုများတွင် ရေးထားခဲ့သော်လည်း
ထုတ်ဝေခဲ့ခြင်း မရှိပါ။
**Louis Bachelier (1900)** — "Théorie de la spéculation" တွင် စတော့စျေးနှုန်းကို random walk ဖြင့်
ပထမဆုံး မော်ဒယ်လုပ်ခဲ့သည်။
**Albert Einstein (1905)** — Brownian motion ၏ ပျံ့နှံ့မှုသည် `$\sqrt{t}$ နှင့် အချိုးကျကြောင်း ပြခဲ့သည်။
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

## အခြေခံသဘောတရား

### Intuitive Explanation — နေ့စဉ်ဘဝ ဥပမာများဖြင့်

**လှိုင်းကို ပါဝင်ပစ္စည်းများအဖြစ် ခွဲခြင်း** — ဟင်းတစ်ခွက်၏ အရသာကို မြည်းကြည့်ရုံဖြင့်
ဆား မည်မျှ၊ ငရုတ် မည်မျှ ပါသည်ကို ခန့်မှန်းနိုင်သကဲ့သို့၊ အသံတစ်ခုကို နားထောင်ရုံဖြင့်
အသံနိမ့် (bass) မည်မျှ၊ အသံမြင့် (treble) မည်မျှ ပါသည်ကို ခန့်မှန်းနိုင်သည်။ Fourier transform သည်
ထို ခန့်မှန်းချက်ကို တိကျသော ကိန်းများအဖြစ် ပြောင်းပေးသည့် ကိရိယာ ဖြစ်သည် — signal တစ်ခုကို
ယူပြီး frequency တစ်ခုချင်းစီ၏ ပမာဏ (magnitude) နှင့် အစချိန် (phase) ကို ထုတ်ပေးသည်။
Piano ၏ key တစ်ခုစီသည် frequency တစ်ခု ဖြစ်သည်ဟု မြင်ယောင်ပါ။ ရှုပ်ထွေးသော အသံတစ်ခုသည်
key များစွာကို တစ်ပြိုင်နက် နှိပ်ထားသကဲ့သို့ ဖြစ်ပြီး Fourier transform က မည်သည့် key ကို
မည်မျှ အားဖြင့် နှိပ်ထားသည်ကို ဖော်ထုတ်ပေးသည်။

**Graph ကို မြေပုံဖြင့် မြင်ခြင်း** — မြို့များကို node၊ မြို့နှစ်မြို့အကြား လမ်းကို edge ဟု
သတ်မှတ်လျှင် လမ်းမြေပုံတစ်ခုလုံးသည် graph တစ်ခု ဖြစ်သည်။ "အစမှတ်မှ လိုရာခရီးသို့ အနည်းဆုံး
လမ်းပိုင်း မည်မျှ ဖြတ်ရမည်နည်း" ဟူသော မေးခွန်းကို ဖြေသည့် နည်းသည် BFS ဖြစ်သည် — ရေလှိုင်း
ပျံ့သကဲ့သို့ အလွှာလိုက် ဖြန့်၍ ရှာခြင်း ဖြစ်သည်။ လူမှုကွန်ရက်တွင် သူငယ်ချင်းများ၏ ဆက်နွယ်မှု၊
internet ၏ router များ ချိတ်ဆက်မှု၊ citation network တွင် စာတမ်းများ ကိုးကားမှု — အားလုံးသည်
graph များ ဖြစ်သည်။ အဓိက အကြံမှာ "အရာဝတ္ထုများ၏ ဂုဏ်သတ္တိထက် ၎င်းတို့အကြား ဆက်နွယ်မှုက
အရေးကြီးသည့် အခါ graph ဖြင့် ဖော်ပြသည်" ဟူ၍ ဖြစ်သည်။

**ကျပန်းဖြစ်မှုကို အစုလိုက် နားလည်ခြင်း** — အရက်သမားတစ်ဦးသည် ခြေလှမ်းတိုင်းတွင်
ရှေ့ သို့မဟုတ် နောက် ကျပန်း ရွေး၍ လှမ်းသည်ဟု ဆိုပါစို့။ ခြေလှမ်းတစ်ခုချင်းစီကို
ခန့်မှန်း၍ မရသော်လည်း ခြေလှမ်း `n` ခု ပြီးနောက် မူလနေရာမှ ပျမ်းမျှ မည်မျှ ဝေးသည်ကို
တိကျစွာ ခန့်မှန်းနိုင်သည် — `$\sqrt{n}$ အချိုးဖြင့် ဝေးသည်။ ခြေလှမ်း ၄၀၀ လှမ်းလျှင် အကွာအဝေးသည်
၄၀၀ မဟုတ်ဘဲ `$\sqrt{400} = 20$ ခန့်သာ ဖြစ်သည်။ အကြောင်းမှာ ရှေ့လှမ်းခြင်းနှင့် နောက်လှမ်းခြင်းများ
အချင်းချင်း ပယ်ဖျက်သွားသောကြောင့် ဖြစ်သည်။ ထို အကြံသည် ရေထဲရှိ ဝတ်မှုန်များ၏ Brownian
motion၊ စတော့စျေးနှုန်း၏ အတက်အကျ၊ neural network ၏ weight initialization နှင့် diffusion
model ၏ noise အားလုံး၏ အခြေခံ ဖြစ်သည်။ တစ်ဦးချင်း ကျပန်းဖြစ်မှုသည် အစုလိုက်တွင်
ခန့်မှန်းနိုင်သော ပုံစံ ဖြစ်လာသည် — ထို အချက်သည် ဤ module ၏ အနှစ်သာရ ဖြစ်သည်။

### Visual Explanation — ပုံများဖြင့် ကြည့်ခြင်း

အထက်ပါ plate ပုံတွင် အပိုင်းသုံးပိုင်း ပါသည်။ အပေါ်ဘက်တွင် square wave (ထောင့်ချိုးလှိုင်း) တစ်ခုကို
sine term ၁ ခု၊ ၃ ခု၊ ၉ ခုဖြင့် အဆင့်ဆင့် တည်ဆောက်ထားပုံကို ပြသည် — term ၁ ခုတည်းဖြင့်
ချောမွေ့သော လှိုင်းတစ်ခုသာ ရသော်လည်း term များလာလေ square wave ၏ ထောင့်ချိုးပုံစံနှင့်
နီးလေ ဖြစ်သည်။ ထို ပုံသည် Fourier ၏ အဓိက အကြံကို မြင်သာစေသည် — ရှုပ်ထွေးသော လှိုင်းသည်
ရိုးရှင်းသော sine လှိုင်းများ၏ ပေါင်းလဒ် ဖြစ်သည်။ အောက်ဘက် လက်ဝဲတွင် 1D random walk
တစ်ခု၏ လမ်းကြောင်းကို ပြထားပြီး မူလနေရာမှ အကွာအဝေးသည် ခြေလှမ်းအရေအတွက်နှင့် မဟုတ်ဘဲ
`$\sqrt{n}$ အချိုးဖြင့်သာ ကြီးထွားကြောင်း ပြသည်။ အောက်ဘက် လက်ယာတွင် node `$A\ldots G$ ရှိသော graph ကို
ပြထားပြီး A မှ စ၍ BFS အလွှာလိုက် ရောက်ရှိပုံကို ပြသည် — B နှင့် C သည် edge တစ်ခုအကွာ၊
D နှင့် E သည် နှစ်ခုအကွာ၊ F နှင့် G သည် သုံးခုအကွာ ဖြစ်သည်။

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
ရလဒ် `$X[k]$ တစ်ခုစီတွင် magnitude နှင့် phase ရှိသည် — magnitude သည် ထို frequency ၏ အားကို
ပြပြီး phase သည် အစချိန်ကို ပြသည်။ `$x[n] = \cos(2\pi\cdot 2n/8)$ (N = 8) အတွက် `$|X[k]|$ သည် k = 2 နှင့်
k = 6 တွင် 4 ဖြစ်ပြီး ကျန်နေရာများတွင် သုည ဖြစ်သည်။ Inverse DFT ဖြင့် မူလ signal ကို ပြန်ရနိုင်သည်။
Spectrum ကို low-pass filtering၊ feature extraction စသည်တို့တွင် သုံးသည်။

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
Random walk သည် အခြေခံ — `n` ခြေလှမ်းပြီးနောက် `$E[S_n^2] = n$ ဖြစ်သဖြင့် `$\sqrt{n}$ အရှိန်ဖြင့်
ပျံ့နှံ့သည်။ ထို ခြေလှမ်းများကို "လက်ရှိ state ပေါ်တွင်သာ မူတည်သည်" ဟု စည်းမျဉ်းချုပ်လျှင်
Markov chain ရသည်။ Transition matrix ၏ stationary distribution သည် ရေရှည်တွင် ရောက်သည့်
ဖြန့်ဖြူးမှု ဖြစ်သည်။ Diffusion model သည် ထို Markov chain ကို ပုံပေါ်တွင် သုံးသည် —
forward chain က ပုံကို noise ဖြစ်အောင် ဖျက်ပြီး reverse chain က noise မှ ပုံကို ပြန်တည်ဆောက်သည်။

### Mathematical Foundation — သင်္ချာအခြေခံ

#### Complex numbers

`$i = \sqrt{-1}$၊ `$i^2 = -1$။ Complex number `$z = a + bi$ — `a` သည် real part၊ `b` သည် imaginary part။

- **Addition** — `$(a + bi) + (c + di) = (a + c) + (b + d)i$
- **မြှောက်ခြင်း** — `$(a + bi)(c + di) = (ac - bd) + (ad + bc)i$
- **Conjugate** — `$\bar{z} = a - bi$။ `$z \bar{z} = a^2 + b^2 = |z|^2$
- **Division** — `$z / w = z \bar{w} / |w|^2$
- **Modulus** — `$|z| = \sqrt{a^2 + b^2}$ = origin မှ အကွာအဝေး
- **Argument** — `$\arg(z) = \operatorname{atan2}(b, a)$ = real axis မှ ထောင့် (radian)
- **Polar form** — `$z = r e^{i\theta} = r(\cos \theta + i \sin \theta)$။ မြှောက်ခြင်းတွင် modulus မြှောက်၍ argument ပေါင်းသည်။

ဥပမာ `$(3 + 4j)(1 - 2j) = 3 - 6j + 4j - 8j^2 = 11 - 2j$။ `$|3 + 4j| = 5$၊
`$\text{conjugate} = 3 - 4j$။ **Euler's identity** — `$e^{i\pi} = \cos \pi + i \sin \pi = -1$။
ထို ဖော်မြူလာသည် Fourier transform ၏ အခြေခံ ဖြစ်သည်။

#### Fourier transform

**DFT (Discrete Fourier Transform)** — အရှည် `N` ရှိသော signal `$x[0\ldots N-1]$ အတွက်

$$X[k] = \sum_{n=0}^{N-1} x[n]\, e^{-2\pi i kn/N} \qquad (k = 0,\ldots,N-1)$$

`$X[k]$ သည် frequency `k` ၏ coefficient ဖြစ်သည်။ **Magnitude** `$|X[k]|$ သည် ထို frequency ၏
အားကို ပြပြီး **phase** `$\arg(X[k])$ သည် အစချိန်ကို ပြသည်။ Real signal အတွက် `$X[N-k] = \operatorname{conj}(X[k])$
ဖြစ်သဖြင့် spectrum သည် conjugate-symmetric ဖြစ်သည်။

**ဥပမာ** — `$N = 8$၊ `$x[n] = \cos(2\pi\cdot 2n/8)$ (frequency 2 ၏ pure cosine)။
`$|X[k]| = [0, 0, 4, 0, 0, 0, 4, 0]$ — peak နှစ်ခုသည် k = 2 နှင့် k = 6 (conjugate pair) တွင် ရှိသည်။
**Parseval's theorem** — `$\sum |x[n]|^2 = (1/N) \sum |X[k]|^2$။ ဤဥပမာတွင် နှစ်ဖက်လုံး `4` ဖြစ်သည်။

**FFT (Fast Fourier Transform)** — DFT ကို တိုက်ရိုက်တွက်လျှင် `$O(N^2)$ ဖြစ်သည်။
Cooley–Tukey algorithm သည် `N` ကို နှစ်ပိုင်းခွဲ၍ (even/odd indices) ထပ်ခါ တွက်ခြင်းဖြင့်
`$O(N \log N)$ သို့ လျော့ချသည်။ `$N = 1024$ တွင် DFT ၏ မြှောက်ခြင်း `$\sim 10^6$ နှင့် FFT ၏ `$\sim 10^4$
ဖြစ်သဖြင့် ရာဂဏန်းအထိ မြန်သည်။ **Convolution theorem** — time domain တွင် convolution လုပ်ခြင်းသည်
frequency domain တွင် element-wise မြှောက်ခြင်းနှင့် တူသည်။ ထို့ကြောင့် CNN ၏ convolution များကို
FFT ဖြင့် တွက်နိုင်သည်။

#### Graph theory

**Graph** `$G = (V, E)$ — node များ (vertices) နှင့် ထို node များကို ဆက်သော edge များ။

- **Adjacency list** — node တိုင်းအတွက် neighbour list။ Memory `$O(V + E)$။
- **Adjacency matrix** — `$A[i][j] = 1$ (edge ရှိလျှင်)။ Memory `$O(V^2)$။ သို့သော် matrix
  multiply ဖြင့် path များကို တွက်နိုင်သည်။
- **Degree** — node တစ်ခုသို့ ဆက်နေသော edge အရေအတွက် (adjacency list ၏ အရှည်၊ matrix ၏ row sum)။
- **Path** — node တစ်ခုမှ အခြားတစ်ခုသို့ edge များဖြင့် ဆက်ထားသည့် အစဉ်။ **Cycle** — အစနှင့်အဆုံး
  တူညီသော path။

**BFS (Breadth-First Search)** — queue ကို သုံး၍ အလွှာလိုက် (layer by layer) လျှောက်သည်။
Unweighted graph တွင် **edge အနည်းဆုံး အကွာအဝေး** ကို ပေးသည်။ Complexity `$O(V + E)$။
**DFS (Depth-First Search)** — stack (သို့မဟုတ် recursion) ဖြင့် ဖြစ်နိုင်သလောက် နက်သို့ ဆင်းသည်။
Connectivity နှင့် cycle ရှာရန် သုံးသည်။ Complexity `$O(V + E)$။

**ဥပမာ** — node ၇ ခု `$A\ldots G$ ရှိသော graph — edges `A–B, A–C, B–D, B–E, C–E, D–F, E–G`။
A မှ BFS လျှင် layers — `$\{A: 0, B: 1, C: 1, D: 2, E: 2, F: 3, G: 3\}$။ ထို layer နံပါတ်သည်
A မှ အနည်းဆုံး edge အရေအတွက် ဖြစ်သည်။

#### Stochastic processes

**Random walk** — အဆင့်တိုင်းတွင် ကျပန်းခြေလှမ်းတစ်ခု လှမ်းသည့် လမ်းကြောင်း။ 1D တွင်
`$S_n = \sum_{i=1}^{n} X_i$၊ `$X_i \in \{+1, -1\}$ တူညီဖြစ်နိုင်ခြေ ဖြင့်။ `$E[X_i] = 0$၊ `$\operatorname{Var}(X_i) = 1$ ဖြစ်သဖြင့်

`$E[S_n] = 0$၊  `$E[S_n^2] = n$၊  `$\operatorname{sd}(S_n) = \sqrt{n}$

ထို့ကြောင့် ခြေလှမ်း ၄၀၀ ပြီးနောက် အကွာအဝေးသည် `$\sqrt{400} = 20$ ခန့် ဖြစ်သည် — ခြေလှမ်းအရေအတွက်ထက်
အများကြီး သေးသည်။ 2000 trials × 400 steps ဖြင့် simulation လုပ်လျှင် `$\operatorname{mean} S_n^2 = 416.62$
ဖြစ်သည် (သီအိုရီတန်ဖိုး 400 နှင့် 4% ကွာသည် — sampling variation ဖြစ်သည်)။

**Markov chain** — အခြေအနေ (state) များအကြား ကူးပြောင်းမှုသည် **လက်ရှိ state ပေါ်တွင်သာ**
မူတည်သည့် stochastic process (memoryless)။ **Transition matrix** `P` ၏ `$P[i][j]$ သည်
state `i` မှ `j` သို့ ကူးပြောင်းခြေနှုန်းဖြစ်ပြီး row တိုင်း၏ sum = 1 ဖြစ်သည်။
`P` ၏ eigenvalue 1 အတွက် left eigenvector `$\pi$ (`$\pi P = \pi$) သည် **stationary distribution** ဖြစ်သည် —
အချိန်ကြာလာလျှင် chain သည် ထို distribution ကို ရောက်သည်။

#### Diffusion

**Diffusion** သည် random walk မှ စိတ်ကူးကို ယူသည် — အမှုန်များ ကျပန်းလှုပ်ရှားခြင်းက အချိန်ကြာလျှင်
ပျံ့နှံ့သွားသည်။ **Generative diffusion model** တွင် ထို အကြံကို ပြောင်းပြန်လှန်သည် —

1. **Forward process (noise)** — ပုံ `$x_0$ ကို Gaussian noise ဖြင့် အဆင့်ဆင့် ရောစပ်သည်။
   `$q(x_t \mid x_{t-1}) = N(\sqrt{1 - \beta_t}\, x_{t-1}, \beta_t I)$။ လုံလောက်သော အဆင့်ပြီးနောက် `$x_T$
   သည် နီးပါး `$N(0, I)$ ဖြစ်သည်။
2. **Reverse process (denoise)** — neural network `$\varepsilon_\theta(x_t, t)$ သည် ထည့်ထားသော noise ကို
   ခန့်မှန်းရန် သင်ယူသည်။ ထို့နောက် `$x_{t-1}$ ကို တွက်ထုတ်ပြီး ပြန်လည်သန့်စင်သည်။
3. **Sampling** — `$x_T \sim N(0, I)$ မှစ၍ အဆင့် T ကြိမ် denoise လုပ်လျှင် ပုံသစ်တစ်ပုံ ထွက်လာသည်။

ထို အကြံကို Sohl-Dickstein et al. (2015) က စတင်ပြီး Ho et al. (2020) ၏ DDPM က
ပုံရိပ်အရည်အသွေးကို မြင့်တင်ခဲ့သည်။ ယနေ့ video/audio/image model များစွာ ထို အကြောင်းပေါ်တွင်
တည်သည်။

### Step-by-Step Examples — ကိန်းများဖြင့် လက်တွေ့တွက်ခြင်း

**ဥပမာ ၁ — Complex number မြှောက်ခြင်း၊ modulus နှင့် polar form**

`$z = 3 + 4j$၊ `$w = 1 - 2j$ ဖြစ်သည်။

1. မြှောက်ခြင်း — `$(3 + 4j)(1 - 2j) = 3\cdot 1 - 3\cdot 2j + 4j\cdot 1 - 4j\cdot 2j = 3 - 6j + 4j - 8j^2$။
   `$j^2 = -1$ ဖြစ်သဖြင့် `$-8j^2 = +8$။ Real part — `$3 + 8 = 11$။ Imaginary part — `$-6 + 4 = -2$။
   ရလဒ် `$11 - 2j$ ဖြစ်သည်။
2. Modulus — `$|z| = \sqrt{3^2 + 4^2} = \sqrt{25} = 5$၊ `$|w| = \sqrt{1^2 + (-2)^2} = \sqrt{5} \approx 2.2361$။
3. Conjugate — `$\bar{z} = 3 - 4j$။
4. Polar form ဖြင့် စစ်ခြင်း — `$|z\cdot w| = \sqrt{11^2 + 2^2} = \sqrt{125} \approx 11.1803$ ဖြစ်ပြီး
   `$|z||w| = 5\sqrt{5} = \sqrt{125} \approx 11.1803$ နှင့် တူသည်။ Argument များမှာ `$\arg(z) \approx 0.9273$ rad၊
   `$\arg(w) \approx -1.1071$ rad ဖြစ်သဖြင့် `$\arg(z\cdot w) \approx 0.9273 - 1.1071 = -0.1799$ rad ဖြစ်သည် —
   modulus မြှောက်၍ argument ပေါင်းသည့် စည်းမျဉ်း မှန်ကန်သည်။
5. Division — `$z / w = z \bar{w} / |w|^2 = (3 + 4j)(1 + 2j) / 5 = (3 + 6j + 4j + 8j^2) / 5 = (-5 + 10j) / 5 = -1 + 2j$။

**ဥပမာ ၂ — DFT ကို လက်ဖြင့် တွက်ခြင်း (N = 8)**

`$x[n] = \cos(2\pi\cdot 2n/8)$ ကို 8 မှတ်ဖြင့် နမူနာယူလျှင် `$x = [1, 0, -1, 0, 1, 0, -1, 0]$ ဖြစ်သည်။
`$X[2]$ ကို တွက်ရန် kernel `$e^{-2\pi i\cdot 2n/8} = e^{-i\pi n/2}$ ကို သုံးသည် —

| n | x[n] | kernel | x[n] × kernel |
|---|---|---|---|
| 0 | 1 | 1 | 1 |
| 2 | −1 | −1 | 1 |
| 4 | 1 | 1 | 1 |
| 6 | −1 | −1 | 1 |

(မကိန်း n များတွင် `$x[n] = 0$ ဖြစ်သဖြင့် ပေါင်းလဒ်တွင် မပါဝင်ပါ။) ပေါင်းလျှင် `$X[2] = 1 + 1 + 1 + 1 = 4$
ဖြစ်သည်။ ထို့အတူ `$X[6] = 4$ ဖြစ်ပြီး ကျန် k များတွင် term များ အချင်းချင်း ပယ်ဖျက်သွားသဖြင့်
`$|X[k]| = 0$ ဖြစ်သည်။ ရလဒ်မှာ `$|X| = [0, 0, 4, 0, 0, 0, 4, 0]$ ဖြစ်သည်။

Parseval ကို စစ်ခြင်း — time domain တွင် `$\sum |x[n]|^2 = 1 + 1 + 1 + 1 = 4$။ Frequency domain တွင်
`$(1/N) \sum |X[k]|^2 = (1/8)(4^2 + 4^2) = (1/8)(16 + 16) = 32/8 = 4$။ နှစ်ဖက်လုံး `4` ဖြစ်သဖြင့်
စွမ်းအင် မဆုံးရှုံးကြောင်း အတည်ပြုသည်။

**ဥပမာ ၃ — BFS အလွှာများနှင့် adjacency matrix ၏ ဂုဏ်သတ္တိ**

Edges `A–B, A–C, B–D, B–E, C–E, D–F, E–G` ရှိသော graph တွင် A မှ BFS လျှောက်ပုံ —

1. Layer 0 — `$\{A\}$ ကို queue ထဲ ထည့်သည်။
2. A ၏ neighbour များ B, C ကို layer 1 အဖြစ် မှတ်သည် — `$\{B: 1, C: 1\}$။
3. B ၏ neighbour D, E (A ကို ကျော်)၊ C ၏ neighbour E (မှတ်ပြီး) — layer 2 — `$\{D: 2, E: 2\}$။
4. D ၏ neighbour F၊ E ၏ neighbour G — layer 3 — `$\{F: 3, G: 3\}$။

ရလဒ် `$\{A: 0, B: 1, C: 1, D: 2, E: 2, F: 3, G: 3\}$ ဖြစ်သည်။ Degree များမှာ `$\deg(A) = 2$၊
`$\deg(E) = 3$ ဖြစ်ပြီး adjacency matrix ၏ row sum များနှင့် တူသည်။ Matrix သည် symmetric
ဖြစ်သည် (undirected graph ဖြစ်သောကြောင့်)။ `$A^2$ ၏ `(i, j)` element သည် node `i` မှ `j` သို့
edge နှစ်ခုဖြင့် သွားနိုင်သော လမ်းကြောင်း အရေအတွက် ဖြစ်သည် — ဤ graph တွင် `$(A^2)[A][E] = 2$
ဖြစ်သည် (A→B→E နှင့် A→C→E လမ်းကြောင်းနှစ်ခု)။ `$(A^2)[A][G] = 0$ ဖြစ်သည် — A မှ G သို့
edge နှစ်ခုဖြင့် မရောက်နိုင်ပါ။

**ဥပမာ ၄ — Random walk ၏ √n scaling ကို simulation ဖြင့် စစ်ခြင်း**

`random.Random(3)` ဖြင့် seed သတ်မှတ်ပြီး 2000 trials × 400 steps ကို run သည် —

1. Trial တစ်ခုစီတွင် `pos = 0` မှစ၍ ခြေလှမ်း ၄၀၀ လှမ်းသည်။ ခြေလှမ်းတိုင်းတွင်
   `rng.random() < 0.5` ဖြစ်လျှင် `$+1$၊ မဟုတ်လျှင် `$-1$ ပေါင်းသည်။
2. သီအိုရီအရ `$E[S_n] = 0$၊ `$E[S_n^2] = n = 400$၊ `$\operatorname{sd}(S_n) = \sqrt{400} = 20$ ဖြစ်သည်။
3. Simulation ရလဒ် — `$\operatorname{mean} S_n = -0.226$ (သုည နှင့် နီးသည်)၊ `$\operatorname{mean} S_n^2 = 416.62$။
4. Ratio — `$416.62 / 400 = 1.0415$ ဖြစ်သဖြင့် သီအိုရီတန်ဖိုးထက် 4.16% ပိုသည် —
   sampling variation ဖြစ်ပြီး lab ၏ 15% tolerance အတွင်း ရှိသည်။

ခြေလှမ်း ၄၀၀ လှမ်းသော်လည်း ပျမ်းမျှ အကွာအဝေးသည် ၂၀ ခန့်သာ ဖြစ်သည် — ကျပန်းဖြစ်မှုသည်
အစုလိုက်တွင် ခန့်မှန်းနိုင်သော `$\sqrt{n}$ ပုံစံ ဖြစ်ကြောင်း တွေ့ရသည်။

**ဥပမာ ၅ — Markov chain ၏ stationary distribution**

State နှစ်ခုရှိသော chain ၏ transition matrix `$P = [[0.9, 0.1], [0.5, 0.5]]$ ဖြစ်သည်
(row တိုင်း၏ sum = 1)။ Stationary distribution `$\pi = [\pi_1, \pi_2]$ သည် `$\pi P = \pi$ ကို ဖြေရမည် —

1. `$0.9\pi_1 + 0.5\pi_2 = \pi_1$ → `$0.5\pi_2 = 0.1\pi_1$ → `$\pi_1 = 5\pi_2$။
2. `$\pi_1 + \pi_2 = 1$ ဖြစ်သဖြင့် `$5\pi_2 + \pi_2 = 1$ → `$\pi_2 = 1/6 \approx 0.1667$၊ `$\pi_1 = 5/6 \approx 0.8333$။
3. စစ်ခြင်း — `$\pi P = [0.8333 \times 0.9 + 0.1667 \times 0.5, 0.8333 \times 0.1 + 0.1667 \times 0.5] = [0.8333, 0.1667] = \pi$။

`[1, 0]` မှစ၍ 50 ကြိမ် ကူးပြောင်းလျှင် `[0.8333, 0.1667]` သို့ ရောက်သည် — အစ state မည်သို့ပင်
ဖြစ်စေ ရေရှည်တွင် stationary distribution ကို ရောက်ကြောင်း တွေ့ရသည်။

## နည်းလမ်း နှိုင်းယှဉ်ချက်

| ကိရိယာ | ဘယ်အတွက် | Complexity | သတိ |
|---|---|---|---|
| DFT | spectrum တိုက်ရိုက်တွက်ရန် | `$O(N^2)$ | `N` ကြီးလျှင် နှေး |
| FFT | spectrum မြန်မြန်တွက်ရန် | `$O(N \log N)$ | `N` သည် 2 ၏ ထပ်ကိန်း ဖြစ်လျှင် အကောင်းဆုံး |
| Adjacency list | sparse graph | `$O(V + E)$ memory | edge ရှာရန် `$O(\operatorname{degree})$ |
| Adjacency matrix | dense graph၊ matrix ops | `$O(V^2)$ memory | sparse တွင် memory ဖြစ်နိုင် |
| BFS | unweighted shortest path | `$O(V + E)$ | weighted graph တွင် Dijkstra လိုသည် |
| DFS | connectivity၊ cycle | `$O(V + E)$ | shortest path မပေးပါ |
| Random walk simulation | expectation ခန့်မှန်း | `$O(\text{trials} \times \text{steps})$ | seed ဖြင့် ပြန်ထုတ်နိုင်အောင် |

## AI နှင့် ဆက်စပ်မှု (AI Connection)

**Positional encoding — Transformer ထဲရှိ Fourier လှိုင်းများ** — Transformer သည် token များကို
တစ်ပြိုင်နက် လက်ခံသဖြင့် အစဉ်လိုက် နေရာကို ကိုယ်တိုင် မသိပါ။ ထို့ကြောင့် token ၏ နေရာ `pos` ကို
sinusoidal vector ဖြင့် ဖော်ပြပြီး embedding ပေါ် ပေါင်းထည့်သည် —

$$\begin{aligned} \operatorname{PE}(\text{pos}, 2i) &= \sin\left(\text{pos} / 10000^{2i/d}\right) \\ \operatorname{PE}(\text{pos}, 2i+1) &= \cos\left(\text{pos} / 10000^{2i/d}\right) \end{aligned}$$

ဤတွင် `d` သည် embedding dimension ဖြစ်ပြီး dimension pair တစ်ခုစီသည် မတူညီသော frequency
ရှိသည့် sine/cosine လှိုင်းတစ်စုံ ဖြစ်သည် — Fourier ၏ "လှိုင်းများဖြင့် ဖော်ပြခြင်း" အကြံကို
တိုက်ရိုက် သုံးထားခြင်း ဖြစ်သည်။ ဥပမာ `$d = 4$၊ `pos = 5` အတွက် ပထမ pair သည်
`$[\sin 5, \cos 5] = [-0.9589, 0.2837]$၊ ဒုတိယ pair သည် `$[\sin 0.05, \cos 0.05] = [0.0500, 0.9988]$
ဖြစ်သည် — frequency မြင့်သော pair က နေရာအနီးအဝေးကို ခွဲခြားပေးပြီး frequency နိမ့်သော pair က
နေရာဝေးဝေးကို ခွဲခြားပေးသည်။ ထို့ကြောင့် positional encoding သည် နေရာတစ်ခုကို frequency
အမျိုးမျိုး၏ ပေါင်းစပ်မှုအဖြစ် ဖော်ပြသည့် Fourier-style ကိုယ်စားပြုမှု ဖြစ်သည်။

**Graph neural network — adjacency matrix သည် message passing ဖြစ်သည်** — GNN ၏ layer
တစ်ခုကို `$H' = \sigma(A H W)$ ဟု ရေးနိုင်သည်။ `H` သည် node တစ်ခုစီ၏ feature vector များ၊
`A` သည် adjacency matrix (self-loop ပါဝင်နိုင်သည်)၊ `W` သည် weight matrix ဖြစ်သည်။
`$A H$ သည် node တစ်ခုစီအတွက် neighbour များ၏ feature များကို ပေါင်းခြင်း (message passing)
ဖြစ်ပြီး `W` ဖြင့် မြှောက်ခြင်းသည် Module 01 ၏ `$y = Wx + b$ linear layer ပင် ဖြစ်သည်။
ဥပမာ — node နှစ်ခု ချိတ်ဆက်ထားသော graph တွင် `$A = [[1, 1], [1, 1]]$၊ `$H = [[1, 0], [0, 1]]$၊
`$W = [[2, 0], [0, 3]]$ ဖြစ်လျှင် `$A H = [[1, 1], [1, 1]]$ ဖြစ်ပြီး `$A H W = [[2, 3], [2, 3]]$
ဖြစ်သည် — node နှစ်ခုလုံးသည် neighbour ၏ အချက်အလက်ကို ရရှိသွားသည်။ Attention ၏
`$Q K^{T} / \sqrt{d_k}$ score များကို graph ၏ edge weight အဖြစ် မြင်နိုင်သည် — token အားလုံး ချိတ်ဆက်ထားသော
fully-connected graph တစ်ခုပင် ဖြစ်သည်။ Softmax သည် ထို score များကို ပေါင်းလျှင် 1 ဖြစ်သော
weight များအဖြစ် ပြောင်းသည် (ဥပမာ `[1, 2, 3]` → `[0.0900, 0.2447, 0.6652]`)။

**Diffusion model ၏ training loop — noise ခန့်မှန်းခြင်း** — DDPM ၏ training သည် forward →
loss → backward → optimizer step အစဉ်ကို သုံးသည်။ Forward တွင် ပုံ `$x_0$ မှ noise `$\varepsilon$ ကို
ကျပန်း နမူနာယူပြီး time step `t` တွင် `$x_t = \sqrt{1 - \beta_t}\, x_{t-1} + \sqrt{\beta_t}\, \varepsilon$ ဖြင့် ပုံကို
ဖျက်ဆီးသည်။ ထို့နောက် network `$\varepsilon_\theta(x_t, t)$ က ထည့်ထားသော noise ကို ခန့်မှန်းသည်။ Loss သည်
`$\|\varepsilon - \varepsilon_\theta(x_t, t)\|^2$ ဖြစ်သည် — မှန်ကန်သော noise နှင့် ခန့်မှန်းချက်အကြား squared error ဖြစ်သည်။
Backward တွင် ထို Loss ၏ gradient ကို weight များအထိ ပြန်ပို့ပြီး optimizer step က weight များကို
ပြင်သည်။ ဥပမာ — `$\beta = 0.02$၊ `$x_0 = 1.0$၊ `$\varepsilon = 0.5$ ဖြစ်လျှင် တစ်ဆင့်တည်း forward သည်
`$x_1 = \sqrt{0.98} \times 1.0 + \sqrt{0.02} \times 0.5 \approx 0.98995 + 0.07071 = 1.06066 \approx 1.0607$ ဖြစ်သည် — signal အနည်းငယ်
ကျုံ့ပြီး noise အနည်းငယ် ရောသွားသည်။ ထို အဆင့်ကို T ကြိမ် ထပ်လျှင် signal ပျောက်ပြီး
pure noise ဖြစ်သွားသည်။ Sampling အခါတွင် ထို လုပ်ငန်းစဉ်ကို ပြောင်းပြန် လှန်သည် —
`$x_T \sim N(0, I)$ မှစ၍ network ၏ noise ခန့်မှန်းချက်ကို အဆင့်ဆင့် နုတ်ကာ ပုံသစ်တစ်ပုံ
တည်ဆောက်သည်။ Randomness သည် ဤနေရာတွင် ဖျက်ဆီးသူသာ မဟုတ်ဘဲ generative model ၏
ကုန်ကြမ်း ဖြစ်သည်။

**Randomness နှင့် training** — Weight initialization၊ dropout၊ minibatch ရွေးချယ်မှု၊
data augmentation — training ၏ အဆင့်တိုင်းတွင် ကျပန်းဖြစ်မှု ပါဝင်သည်။ Random walk ၏
`$\sqrt{n}$ scaling ကို နားလည်ခြင်းသည် stochastic gradient descent ၏ noise မည်မျှ စုပေါင်းလာသည်၊
averaging (ဥပမာ gradient accumulation) က noise ကို မည်မျှ လျော့ချသည်ကို ခန့်မှန်းနိုင်စေသည်။

## လက်တွေ့ဥပမာ — Python Implementation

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
`X` သည် တစ်ကြောင်းတည်း list comprehension ဖြင့် DFT ကို တိုက်ရိုက်တွက်သည်။ `$|X[k]|$ တွင်
k = 2 နှင့် k = 6 တွင် 4.0 ပေါ်ပြီး ကျန်နေရာများ 0.0 ဖြစ်သည် — signal တွင် frequency တစ်ခုတည်း
ပါကြောင်း တိကျစွာ ပြသည်။ နောက်ဆုံးလိုင်းသည် Parseval ကို စစ်သည် — time energy 4.0 နှင့်
frequency energy 4.0 တူသည်။

## သတိထားရမည့်အချက်များ

- **DFT ၏ normalization** — `$1/N$ ကို forward တွင် ထည့်သလော၊ inverse တွင် ထည့်သလော library
  အလိုက် ကွဲပြားသည်။ NumPy `fft` သည် forward တွင် မထည့်ပါ။
- **Real signal ၏ spectrum သည် symmetric** — ထို့ကြောင့် k နှင့် N−k နှစ်ခုလုံးတွင် peak ပေါ်သည်။
  ၎င်းကို "frequency နှစ်ခု ပါသည်" ဟု မမှတ်ရ။
- **FFT ၏ အရှည်** — radix-2 FFT သည် `$N = 2^k$ ကို လိုသည်။ မဟုတ်လျှင် zero-padding လုပ်သည်
  (သို့မဟုတ် Bluestein algorithm ကို သုံးသည်)။
- **Window function** — frame များ၏ အဆုံးတွင် signal ရုတ်တရတ် ပြတ်လျှင် spectral leakage
  ဖြစ်သည်။ Hann/Hamming window ကို သုံးသည်။
- **Graph ရွေးချယ်မှု** — sparse graph (edge နည်း) အတွက် adjacency list၊ dense အတွက် matrix။
  Matrix သည် memory `$O(V^2)$ ဖြစ်သဖြင့် node ၁၀၀,၀၀၀ တွင် မဖြစ်နိုင်ပါ။
- **BFS ၏ အာမခံချက်** — "edge အနည်းဆုံး" ကို ပေးသည်၊ "အလေးချိန် အနည်းဆုံး" ကို မပေးပါ။
  Weighted graph အတွက် Dijkstra ကို သုံးသည်။
- **Markov chain ၏ memoryless ဂုဏ်** — အနာဂတ်သည် လက်ရှိ state ပေါ်တွင်သာ မူတည်ရမည်။
  မူတည်လျှင် (ဥပမာ လက်ရှိ + ယမန် state) higher-order chain ကို သုံးရသည်။
- **Stationary distribution** — irreducible နှင့် aperiodic ဖြစ်လျှင် ထူးခြားသည်။
  မဟုတ်လျှင် limit cycle ဖြစ်နိုင်သည်။
- **Random walk simulation ၏ variance** — trial 2000 ဖြင့် MSD ၏ ခန့်မှန်းချက်သည်
  400 ဝန်းကျင်တွင် ±5–10% လှုပ်ရှားနိုင်သည်။ seed ကို သတ်မှတ်ထားရမည်။
- **Diffusion model ၏ time step** — `T` နှင့် `$\beta_t$ schedule သည် ရလဒ်အရည်အသွေးကို များစွာ
  သက်ရောက်သည်။

## မိမိကိုယ်ကို စစ်ဆေးခြင်း — Knowledge Check

**မေးခွန်း ၁။** `$(3 + 4j)(1 - 2j)$ ကို တွက်ပါ။ `$|3 + 4j|$ နှင့် conjugate ကို ရေးပါ။
**အဖြေ။** `$11 - 2j$၊ `$|3 + 4j| = 5$၊ conjugate `$3 - 4j$။

**မေးခွန်း ၂။** `$N = 8$၊ `$x[n] = \cos(2\pi\cdot 2n/8)$ ၏ `$|X[k]|$ သည် ဘယ်နေရာတွင် ဘယ်လောက် ပေါ်သနည်း။
**အဖြေ။** k = 2 နှင့် k = 6 တွင် 4 စီ ပေါ်ပြီး ကျန်နေရာများတွင် သုည။

**မေးခွန်း ၃။** Random walk တွင် ခြေလှမ်း ၄၀၀ ပြီးနောက် `$E[S_n^2]$ နှင့် `$\operatorname{sd}(S_n)$ သည် မည်မျှနည်း။
**အဖြေ။** `$E[S_n^2] = 400$၊ `$\operatorname{sd}(S_n) = 20$။

**မေးခွန်း ၄။** BFS နှင့် DFS ၏ အဓိက ကွာခြားချက်ကို ရေးပါ။
**အဖြေ။** BFS သည် အလွှာလိုက်လျှောက်၍ unweighted shortest path ကို ပေးသည်။ DFS သည်
ဖြစ်နိုင်သလောက် နက်သို့ဆင်း၍ connectivity/cycle အတွက် သုံးသည်။ နှစ်ခုလုံး `$O(V + E)$။

## Technical review notes

- သမိုင်းအချက်များ — Cardano 1545 ("Ars Magna")၊ Euler 1736 (Königsberg) / 1748 ("Introductio")၊
  Fourier 1807 (စာတမ်း) / 1822 ("Théorie analytique de la chaleur")၊ Gauss 1805 (FFT-like မှတ်စု)၊
  Bachelier 1900၊ Einstein 1905၊ Markov 1906၊ Cooley–Tukey 1965၊ Sohl-Dickstein et al. 2015၊
  Ho et al. 2020 (DDPM) တို့ကို စစ်ဆေးထားသည်။
- Random walk simulation — `random.Random(3)`၊ 2000 trials × 400 steps → `$\operatorname{mean} S_n = -0.226$၊
  `$\operatorname{mean} S_n^2 = 416.62$ (ratio 1.0415) — သီအိုရီတန်ဖိုး 400 နှင့် 15% tolerance အတွင်း ရှိသည်။
- DFT ဥပမာ — `$x[n] = \cos(2\pi\cdot 2n/8)$ → `$|X| = [0, 0, 4, 0, 0, 0, 4, 0]$၊ Parseval နှစ်ဖက်လုံး 4.0။
- Graph — edges `A–B, A–C, B–D, B–E, C–E, D–F, E–G` → BFS layers `$\{A:0, B:1, C:1, D:2, E:2, F:3, G:3\}$။
- Lab output နှင့် demo output များသည် `python3` ဖြင့် run ၍ ရသည့် တကယ် ရလဒ်များ ဖြစ်သည်။
- ဤ revision တွင် သင်ခန်းစာကို 8-part standard (Introduction → Intuitive Explanation →
  Visual Explanation → Mathematical Foundation → Step-by-Step Examples → AI Connection →
  Python Implementation → Knowledge Check) အစဉ်ဖြင့် ပြန်ဖွဲ့ထားသည်။ Step-by-Step ဥပမာ ၅ ခု
  (complex arithmetic၊ DFT လက်တွက်၊ BFS/A²၊ random walk simulation၊ Markov stationary
  distribution) နှင့် AI Connection အပိုင်း (positional encoding၊ GNN message passing၊
  diffusion training loop) ကို ထည့်ထားသည်။ ကိန်းအားလုံး (`$11 - 2j$၊ `$\sqrt{125} \approx 11.1803$၊
  `$\arg \approx -0.1799$၊ `$-1 + 2j$၊ Parseval 4၊ `$(A^2)[A][E] = 2$၊ `$\operatorname{mean} S_n^2 = 416.62$၊
  `$\pi = [5/6, 1/6]$၊ PE `$[-0.9589, 0.2837, 0.0500, 0.9988]$၊ softmax `[0.0900, 0.2447, 0.6652]`၊
  `$A H W = [[2, 3], [2, 3]]$၊ `$x_1 = 1.0607$) ကို `python3` ဖြင့် run ၍ ပြန်လည်စစ်ဆေးထားသည်။
  Formula၊ variable၊ code block၊ Run ရလဒ်၊ သမိုင်းအချက်နှင့် ပုံများကို မူရင်းအတိုင်း ထိန်းထားသည်။
