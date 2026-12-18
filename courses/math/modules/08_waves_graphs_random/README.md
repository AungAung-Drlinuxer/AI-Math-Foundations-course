# Module 08 — Waves, Graphs & Randomness (လှိုင်းများ၊ ဂရပ်များ၊ ကျပန်းဖြစ်မှု)

> Source lessons recaps — 19 Complex Numbers · 20 Fourier Transform · 21 Graph Theory · 22 Stochastic Processes။
> Type — Build (lessons ၄ ခု ကို ပေါင်းစပ်)။ Lab — ၄ exercise။

![fourier walk](../../images/ch08_fourier_walk.svg)

*Figure — Fourier transform သည် လှိုင်းကို frequency အပိုင်းအစများအဖြစ် ခွဲပြီး random walk သည် ကာလကြာလာလျှင် √n အရှိန်ဖြင့် ပျံ့နှံ့ပုံ။*

## ရည်ရွယ်ချက်

Complex number ၏ arithmetic နှင့် polar form ကို ကျွမ်းကျွမ်းစေရန်၊ DFT ကို ကိုယ်တိုင်တွက်၍
spectrum နှင့် Parseval energy ကို ဖတ်တတ်စေရန်၊ graph ကို adjacency list/matrix ဖြင့် ကိုယ်စားပြု၍
BFS/DFS ကို ရေးနိုင်စေရန်၊ random walk ၏ $E[S_n^2] = n$ ကို simulation ဖြင့် စစ်နိုင်စေရန် ဖြစ်သည်။
နောက်ဆုံးတွင် noise မှ data သို့ — diffusion model များ၏ သင်္ချာအစကို မြင်တတ်ရမည်။

## လိုအပ်ချက် (Prerequisites)

- Module 01 — vector၊ matrix၊ eigenvalue
- Module 03 — probability၊ expectation၊ variance
- Module 05 — SVD (low-rank structure)
- Python `cmath`, `collections.deque`

## အကြောင်းအရာ စာရင်း

| အစဉ် | အကြောင်းအရာ | အကျဉ်းချုပ် |
|---|---|---|
| 1 | Complex numbers | $i = \sqrt{-1}$၊ add/mul/div/conjugate၊ modulus/argument၊ polar $r e^{i\theta}$ |
| 2 | Euler's formula | $e^{i\theta} = \cos \theta + i \sin \theta$၊ $e^{i\pi} = -1$ |
| 3 | DFT | $X[k] = \sum x[n]\, e^{-2\pi i kn/N}$၊ magnitude/phase spectrum |
| 4 | FFT | Cooley–Tukey $O(N \log N)$၊ convolution theorem |
| 5 | Graph | adjacency matrix/list၊ degree၊ path/cycle |
| 6 | BFS / DFS | shortest edge path / connectivity + cycle |
| 7 | Random walk | $E[S_n^2] = n$၊ $\sqrt{n}$ spreading |
| 8 | Markov chain | transition matrix၊ stationary distribution |
| 9 | Diffusion | noise → denoise၊ generative diffusion models |

## Exercise ၄ ခု

| # | Exercise | တစ်လိုင်း ရည်ရွယ်ချက် |
|---|---|---|
| 1 | `complex_arithmetic` | `(3+4j)*(1−2j) == 11−2j`၊ `abs(3+4j) == 5`၊ $e^{i\pi}+1 \approx 0$ စစ်ခြင်း |
| 2 | `dft_peak` | 8-point $\cos(2\pi\cdot 2n/8)$ → $k=2, 6$ တွင် peak၊ Parseval စစ်ခြင်း |
| 3 | `bfs_layers` | 7-node graph → layers $\{A:0, B:1, C:1, D:2, E:2, F:3, G:3\}$ စစ်ခြင်း |
| 4 | `random_walk_scaling` | 2000 trials × 400 steps → $\operatorname{mean} S_n^2 \approx 400$ စစ်ခြင်း |

## ဖိုင်စာရင်း

| ဖိုင် | အလုပ်တာဝန် |
|---|---|
| `README.md` | ဤဖိုင် |
| `explanation.md` | အဓိက သင်ခန်းစာ |
| `exercise.md` | Exercise ၄ ခု |
| `solution.md` | အဖြေ ၄ ခု (တကယ် run ရလဒ်နှင့်တကွ) |
| `lab.py` | Offline lab |

## Lab ကို run ခြင်း

```bash
python3 modules/08_waves_graphs_random/lab.py
python3 run_all_labs.py --module 08 --verbose
```

## အရေးကြီး

ဤ course ၏ သမိုင်းအချက်များနှင့် သင်္ချာဖော်ပြချက်များကို စစ်ဆေးထားသည်။ သို့သော် library version နှင့် API များသည်
ပြောင်းလဲနိုင်သဖြင့် run မီ မိမိ version ၏ official documentation ကို စစ်ပါ။
