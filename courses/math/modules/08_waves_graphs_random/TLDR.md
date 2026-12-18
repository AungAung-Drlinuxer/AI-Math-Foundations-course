# Module 08 — TLDR (အနှစ်ချုပ်)

> ၃၀ စက္ကန့်အတွင်း ဖတ်ရန် — အသေးစိတ်ကို `explanation.md` တွင် ဆက်ဖတ်ပါ။

## ၅ ချက် အနှစ်ချုပ်

- Complex number သည် `$i = \sqrt{-1}$` ဖြင့် လှိုင်း၏ magnitude နှင့် phase ကို တွဲဖော်ပြရန် ခွင့်ပြုသည်။
- Fourier transform သည် signal တစ်ခုကို frequency အပိုင်းများအဖြစ် ခွဲပြီး FFT က `$O(N \log N)$` ဖြင့် တွက်သည်။
- Graph သည် node နှင့် edge ဖြင့် ဆက်နွယ်မှုကို ဖော်ပြပြီး BFS သည် unweighted shortest path ကို ပေးသည်။
- Random walk ၏ spread သည် `$\sqrt{n}$` အရှိန်ဖြင့် ကြီးထွားသည် — ခြေလှမ်း ၄၀၀ တွင် distance သည် ၂၀ ခန့်သာ ဖြစ်သည်။
- Markov chain သည် memoryless ဖြစ်ပြီး diffusion model သည် ထို အကြံကို ပြောင်းပြန်လှန်၍ ပုံကို ဖန်တီးသည်။

## အဓိက formula များ

| formula | ဘာကို ဆိုလိုသည် | ဘယ်အခါ သုံးမည် |
|---|---|---|
| $X[k] = \sum_{n=0}^{N-1} x[n] \, e^{-2\pi i kn/N}$ | DFT၊ signal မှ spectrum သို့ | frequency ခွဲခြမ်းစိတ်ဖြာရန် |
| $z = r e^{i\theta}$ | complex number ၏ polar form | မြှောက်ခြင်းနှင့် လှိုင်းလှည့်ခြင်း တွက်ရန် |
| $E[S_n] = 0, \; E[S_n^2] = n$ | random walk ၏ spread | Brownian motion ခန့်မှန်းရန် |
| $\pi P = \pi$ | stationary distribution | Markov chain ၏ stationary distribution ရှာရန် |
| $q(x_t \mid x_{t-1}) = N(\sqrt{1-\beta_t}\, x_{t-1}, \beta_t I)$ | diffusion ၏ forward process | generative model တည်ဆောက်ရန် |

## သော့ချက် ၃ ချက် (နားလည်ရန် အရေးကြီးသည်)

1. **Fourier ၏ အဓိကအကြံ** — ရှုပ်ထွေးသော လှိုင်းတိုင်းကို sine/cosine လှိုင်းများ၏ ပေါင်းလဒ်အဖြစ် ရေးနိုင်သည်။ DFT သည် အရှည် `N` ရှိသော signal ကို frequency `N` ခုသို့ ပြောင်းပြီး `$X[k]$` ၏ magnitude က အားကို၊ phase က အစချိန်ကို ပြသည်။ Real signal ၏ spectrum သည် conjugate-symmetric ဖြစ်သဖြင့် `k` နှင့် `N-k` နှစ်ခုလုံးတွင် peak ပေါ်သည် — ၎င်းကို frequency နှစ်ခု ပါသည် ဟု မမှတ်ရ။

2. **Graph traversal** — BFS သည် queue ကို သုံး၍ အလွှာလိုက် လျှောက်သဖြင့် unweighted graph တွင် edge အနည်းဆုံး distance ကို ပေးသည်။ DFS သည် ဖြစ်နိုင်သလောက် နက်သို့ ဆင်းသဖြင့် connectivity နှင့် cycle ရှာရာတွင် သုံးသည်။ နှစ်ခုလုံး၏ complexity သည် `$O(V + E)$` ဖြစ်သည်။ Weighted graph တွင် Dijkstra လိုအပ်သည်။

3. **Randomness မှ ခန့်မှန်းနိုင်မှုသို့** — တစ်ခြေလှမ်းချင်းစီ ကျပန်းဖြစ်သော်လည်း ခြေလှမ်း `n` ခုပြီးနောက် mean squared displacement သည် `$E[S_n^2] = n$` ဖြစ်သဖြင့် distance သည် `$\sqrt{n}$` အရှိန်ဖြင့် ကြီးသည်။ Diffusion model သည် ထို ကျပန်းဖျက်ဆီးမှုကို ပြောင်းပြန်လှန်၍ ပုံဖန်တီးသည် — randomness သည် ဖျက်ဆီးသူသာ မဟုတ်ဘဲ generative model ၏ ကုန်ကြမ်း ဖြစ်သည်။

## သင်္ကေတများ ဖတ်ပုံ

| သင်္ကေတ | ဖတ်ပုံ (English) | မြန်မာ အသံထွက် |
|---|---|---|
| $e^{i\theta}$ | "e to the power i theta" | အီး တူး ပေါင်ဝါ အိုင် သေးတာ |
| $X[k]$ | "X sub k" | အက်စ် ဆပ်ဘ်ကေ |
| $e^{-2\pi i kn/N}$ | "e to the power minus two pi i k n over N" | အီး တူး ပေါင်ဝါ မိုင်းနပ်စ် သွမ်ပီ အိုင် ကေ အန် အိုဗာ အန် |
| $\sqrt{n}$ | "square root of n" | စကွဲ ရူတ် အော့ဖ် အန် |
| $E[S_n^2]$ | "expected S-sub-n squared" | အက်စ်ပက်တက် အက်စ် ဆပ်ဘ်အန် စကွဲယား |
| $G = (V, E)$ | "graph of V and E" | ဂရပ် အော့ဖ် ဗီ အီး |
| $O(N \log N)$ | "big O of N log N" | ဘစ်ဂ်အို အော့ဖ် အန် လော့ဂ် အန် |
| $\pi P = \pi$ | "pi P equals pi" | ပိုင် ပီ အיקוואלס ပိုင် |

သင်္ကေတ အားလုံး၏ ဖတ်ပုံကို [`../../SYMBOLS.md`](../../SYMBOLS.md) တွင် ကြည့်ပါ။

## လက်တွေ့ အသုံးဝင်သည့်နေရာ (AI engineering)

- Transformer ၏ positional encoding သည် မတူညီသော frequency ရှိ sine/cosine လှိုင်းများဖြင့် token ၏ နေရာကို ဖော်ပြသည် — Fourier အကြံ၏ တိုက်ရိုက် အသုံးချမှု ဖြစ်သည်။
- Graph neural network တွင် `$H' = \sigma(A H W)$` ဖြင့် adjacency matrix သည် neighbour message passing ဖြစ်လာသည်။
- Diffusion model ၏ training loss သည် `$\|\varepsilon - \varepsilon_\theta(x_t, t)\|^2$` ဖြစ်ပြီး network က noise ကို ခန့်မှန်းရန် သင်ယူသည်။
- Weight initialization၊ dropout နှင့် minibatch ရွေးချယ်မှု — training အဆင့်တိုင်းတွင် randomness ပါဝင်သည်။
- Audio နှင့် vision တွင် FFT ဖြင့် spectrum ကို ထုတ်ပြီး feature အဖြစ် သုံးသည်။

## မေးခွန်း ၃ ခု — အဖြေနှင့်

**မေးခွန်း 1။** `$(3 + 4j) / (1 - 2j)$` ကို တွက်ပါ။
**အဖြေ —** conjugate `$1 + 2j$` ဖြင့် မြှောက်လျှင် `$(3 + 4j)(1 + 2j) = -5 + 10j$` ရပြီး `$|1 - 2j|^2 = 5$` ဖြင့် စားသဖြင့် `$-1 + 2j$` ရသည်။

**မေးခွန်း 2။** `$N = 8$`၊ `$x[n] = \cos(2\pi \cdot 2n/8)$` အတွက် Parseval ၏ နှစ်ဖက်လုံးသည် မည်မျှနည်း။
**အဖြေ —** time domain တွင် `$\sum |x[n]|^2 = 1 + 1 + 1 + 1 = 4$` ဖြစ်ပြီး frequency domain တွင် `$(1/8)(4^2 + 4^2) = 4$` ဖြစ်သည်။ နှစ်ဖက်လုံး `4` ဖြစ်သဖြင့် စွမ်းအင် မဆုံးရှုံးကြောင်း အတည်ပြုသည်။

**မေးခွန်း 3။** Transition matrix `$P = [[0.9, 0.1], [0.5, 0.5]]$` ရှိ Markov chain ၏ stationary distribution သည် မည်မျှနည်း။
**အဖြေ —** `$\pi P = \pi$` မှ `$0.9\pi_1 + 0.5\pi_2 = \pi_1$` ဖြစ်သဖြင့် `$\pi_1 = 5\pi_2$` ရသည်။ `$\pi_1 + \pi_2 = 1$` နှင့် တွဲဖြေလျှင် `$\pi = [5/6, 1/6] \approx [0.8333, 0.1667]$` ရသည်။
