# Module 08 — Exercises

Exercise တိုင်းကို ကိုယ်တိုင်ရေးပြီး `python3 modules/08_waves_graphs_random/lab.py` ဖြင့် စစ်ပါ။

## Exercise 1 — complex_arithmetic

**လိုအပ်ချက်** — Complex number ၏ arithmetic နှင့် polar form ကို စစ်ပါ။

**အဆင့်များ**
1. `(3 + 4j) * (1 − 2j)` သည် $11 - 2j$ ဖြစ်ကြောင်း စစ်ပါ။
2. `(3 + 4j).conjugate() == 3 − 4j`, `abs(3 + 4j) == 5.0` စစ်ပါ။
3. `(3 + 4j) / (1 − 2j)` ကို တွက်၍ ပြန်မြှောက်လျှင် မူလကိန်း ပြန်ရကြောင်း စစ်ပါ။
4. `cmath.exp(1j * math.pi) + 1` သည် tolerance `1e-12` အတွင်း 0 ဖြစ်ကြောင်း စစ်ပါ။
5. Polar form $r \cdot e^{i\theta}$ ကို ပြန်တည်ဆောက်၍ `|z·w| == |z||w|` နှင့် `arg(z·w) == arg(z) + arg(w)` စစ်ပါ။

**အောင်မြင်မှု စစ်နည်း** — output တွင် `(3+4j)*(1−2j) = (11-2j)` နှင့် `e^{iπ} + 1 = 1.22e-16j` ပါသည်။

## Exercise 2 — dft_peak

**လိုအပ်ချက်** — 8-point DFT ကို ကိုယ်တိုင်တွက်၍ spectrum ကို ဖတ်ပါ။

**အဆင့်များ**
1. `x = [cos(2π·2n/8) for n in range(8)]` တည်ဆောက်ပါ။
2. $X[k] = \sum x[n]\, e^{-2\pi i kn/8}$ ကို `cmath` ဖြင့် တွက်ပါ။
3. $|X[2]|$ နှင့် $|X[6]|$ သည် 4.0 ဖြစ်ကြောင်း၊ ကျန် `k` များတွင် `< 1e-9` ဖြစ်ကြောင်း စစ်ပါ။
4. Parseval — `Σ x[n]² == (1/8) Σ |X[k]|² == 4.0` စစ်ပါ။ Inverse DFT ဖြင့် `x` ကို ပြန်ရကြောင်း စစ်ပါ။

**အောင်မြင်မှု စစ်နည်း** — output တွင် `magnitudes |X[k]| = [0.0, 0.0, 4.0, 0.0, 0.0, 0.0, 4.0, 0.0]` ပါသည်။

## Exercise 3 — bfs_layers

**လိုအပ်ချက်** — 7-node graph ပေါ်တွင် BFS နှင့် DFS ကို run ပါ။

**အဆင့်များ**
1. `graph` — `A: [B, C]`, `B: [A, D, E]`, `C: [A, E]`, `D: [B, F]`, `E: [B, C, G]`, `F: [D]`, `G: [E]`။
2. `bfs_layers(graph, "A")` — $\{A:0, B:1, C:1, D:2, E:2, F:3, G:3\}$ စစ်ပါ။
3. `dfs(graph, "A")` — node ၇ ခုလုံး ရောက်ကြောင်း စစ်ပါ။
4. Adjacency matrix တည်ဆောက်၍ symmetric ဖြစ်ကြောင်း၊ degree(A) = 2၊ degree(E) = 3 စစ်ပါ။

**အောင်မြင်မှု စစ်နည်း** — output တွင် `BFS layers from A: {'A': 0, 'B': 1, 'C': 1, 'D': 2, 'E': 2, 'F': 3, 'G': 3}` ပါသည်။

## Exercise 4 — random_walk_scaling

**လိုအပ်ချက်** — 1D random walk ကို simulate ၍ $E[S_n^2] = n$ ကို စစ်ပါ။

**အဆင့်များ**
1. `rng = random.Random(3)`, `trials = 2000`, `steps = 400`။
2. Trial တိုင်းတွင် ခြေလှမ်း ၄၀၀ လှမ်း ($+1$ သို့မဟုတ် $-1$၊ ဖြစ်နိုင်ခြေ တူ)။
3. $\operatorname{mean} S_n$ သည် `0` ဝန်းကျင် ($|\operatorname{mean}| < 4$) ဖြစ်ကြောင်း၊ $\operatorname{mean} S_n^2$ သည် `400` ၏ 15% အတွင်း
   ရှိကြောင်း စစ်ပါ။
4. $\text{ratio} = \operatorname{mean} S_n^2 / 400$ ကို print ပါ။

**အောင်မြင်မှု စစ်နည်း** — output တွင် `mean S_n² = 416.62 (expect 400, ratio 1.0415)` ပါသည်။
