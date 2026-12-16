# Module 01 — Space & Matrices: အာကာသနှင့် ကိန်းဂဏန်းများ

![matrix grid](../../images/ch01_space_grid.svg)

*Figure — matrix `A = [[1.5, 0.5], [0.2, 1.1]]` သည် grid တစ်ခုလုံးကို ရွှေ့ပြောင်းပုံ။ Columns နှစ်ခုသည် `î` နှင့် `ĵ` ရောက်သည့်နေရာများ ဖြစ်သည်။*

## ဇာတ်လမ်းအစ

ဟန်မင်းဆက် လက်ထက် (ဘီစီ ၂ ရာစု – အေဒီ ၂ ရာစု) နန်းတွင်းသို့ ကောက်နှံ အမျိုးအစား သုံးမျိုးကို မတူညီသော အိုးများဖြင့်
တင်းတောင်းတင်လာသည်။ ကောက်ခံအရာရှိတစ်ဦးသည် အိုးတစ်လုံးစီ၏ အလေးချိန်ကို မသိရ။ သိတာက အောက်ပါအချက်များသာ။

- အိုး A ၃ လုံးနှင့် အိုး B ၂ လုံးကို ပေါင်းလျှင် ၁၉ ယူနစ်။
- အိုး A ၁ လုံးနှင့် အိုး B ၄ လုံးကို ပေါင်းလျှင် ၂၂ ယူနစ်။

မသိသော ကိန်းနှစ်ခု (A ၏ အလေးချိန်၊ B ၏ အလေးချိန်) ရှိပြီး ညီမျှခြင်း နှစ်ခု ရှိသည်။ ဤသို့ ညီမျှခြင်းများကို တစ်ပြိုင်နက်
ဖြေရှင်းခြင်းသည် သင်္ချာသမိုင်း၏ အရှည်ကြာဆုံး လက်တွေ့ပြဿနာများထဲမှ တစ်ခု ဖြစ်သည်။ ထို ပြဿနာကို ယနေ့ neural network
တိုင်းတွင် ထပ်ခါထပ်ခါ တွေ့ရသည် — `y = Wx + b` သည် linear equation အစုအဝေးတစ်ခုပင် ဖြစ်သည်။

ဤ module သည် အစမှ စသည်။ Vector ဆိုသည်မှာ ဘာနည်း၊ matrix တစ်ခုသည် ကိန်းများကို ဘယ်လိုရွှေ့သည်နည်း၊
ထို matrix များကို ဘယ်လိုမြှောက်သည်နည်း၊ `Ax = b` ကို လက်ဖြင့် ဘယ်လိုဖြေသည်နည်း။ နောက်ဆုံး၌ matrix တစ်ခုသည်
neural network layer တစ်ခု အဘယ်ကြောင့် ဖြစ်သည်ကို နားလည်လာမည်။

## သမိုင်းနောက်ခံ

**Nine Chapters on the Mathematical Art (Jiuzhang Suanshu, c. 200 BCE – 2nd c. CE)** — ရှေးတရုတ် သင်္ချာကျမ်းကြီး
ကိုးပိုင်းတွင် "Fang Cheng" (ညီမျှခြင်း စနစ်များ) ဟူသော အခန်းပါသည်။ ထိုအခန်းတွင် မသိသော ကိန်းများ များစွာပါသော
linear system များကို ကိန်းဂဏန်းတုတ်များဖြင့် ဇယားပုံစံ စီ၍ ကော်လံအလိုက် နုတ်ခြင်း၊ မြှောက်ခြင်းဖြင့် ဖြေရှင်းသည့် နည်းပါသည်။
ယနေ့ Gaussian elimination ဟု ခေါ်သည့် နည်းနှင့် တူသည် — Gauss မတိုင်မီ အနှစ် ၂၀၀၀ ခန့် က ဖြစ်သည်။

**Gabriel Cramer (1750)** — "Introduction à l'analyse des lignes courbes algébriques" တွင် determinant များကို သုံး၍
linear system ၏ အဖြေကို ဖော်မြူလာဖြင့် ရေးနည်း (Cramer's rule) ကို ပေးခဲ့သည်။ သင်္ချာအဖြေအတွက် လှပသော်လည်း
ကိန်းဂဏန်း တွက်ချက်မှုတွင် မသုံးသင့်ပါ — များစွာသော မြှောက်ခြင်း လိုအပ်သဖြင့် နှေးပြီး မတည်ငြိမ်ပါ။

**Carl Friedrich Gauss (1809)** — "Theoria Motus Corporum Coelestium" တွင် least squares ပြဿနာများကို ဖြေရှင်းရန်
မသိသော ကိန်းများကို တစ်ခုချင်း ဖယ်ထုတ်သည့် နည်းကို စနစ်တကျ ဖော်ပြခဲ့သည်။ နည်းသည်ရှေးကျသော်လည်း
"Gaussian elimination" ဟူသော အမည်သည် ၂၀ ရာစုမှ ဖြစ်သည်။

**Arthur Cayley (1858)** — "A Memoir on the Theory of Matrices" တွင် matrix ကို ကိန်းတစ်ခုကဲ့သို့ ပေါင်း၊ မြှောက်၊
ပြောင်းပြန်ယူနိုင်သည့် အရာဝတ္ထုအဖြစ် သတ်မှတ်ခဲ့သည်။ "matrix" ဟူသော စကားလုံးကို သူ့မတိုင်မီ **J. J. Sylvester (1850)**
က သုံးခဲ့သည် — determinant ၏ "ဝမ်းဗိုက်" (womb) ဟု အဓိပ္ပာယ်ဖွင့်ဆိုခဲ့သည်။

**1925 — Werner Heisenberg** ၏ matrix mechanics သည် quantum mechanics ကို matrix ဖြင့် ဖော်ပြခဲ့သည်။
**1943 — Warren McCulloch နှင့် Walter Pitts** ၏ neuron model သည် input များကို အလေးနှင့် မြှောက်ပေါင်းသည့်
weighted sum ကို သုံးခဲ့သည်။ **1958 — Frank Rosenblatt** ၏ perceptron သည် ထို weighted sum ကို အလေးများ
ပြင်ဆင့်နည်းဖြင့် သင်ယူခဲ့သည်။ ယနေ့ transformer ၏ `attention` တွက်ချက်မှုသည် `Q`, `K`, `V` matrix များကို
မြှောက်ခြင်းဖြင့် လုပ်သည်။ Linear algebra သည် AI ၏ အခြေခံ ဘာသာစကား ဖြစ်လာသည်။

![Carl Friedrich Gauss](../../images/gauss.jpg)

*ပုံ — Carl Friedrich Gauss, public domain, Wikimedia Commons*

![Arthur Cayley](../../images/cayley.jpg)

*ပုံ — Arthur Cayley, public domain, Wikimedia Commons*

**Figure 1 — Linear algebra သမိုင်း၏ ကွင်းဆက်**

```mermaid
flowchart LR
  A["Nine Chapters<br/>c. 200 BCE"] --> B["Gauss<br/>1809"]
  B --> C["Cayley 1858<br/>matrix algebra"]
  C --> D["Heisenberg 1925<br/>matrix mechanics"]
  D --> E["Perceptron 1958<br/>weighted sum"]
  E --> F["Transformer 2017<br/>Q, K, V matrices"]
```

**ပုံရှင်းလင်းချက် (Figure 1):** "ကိန်းများကို ဇယားဖြင့်စီ၍ တစ်ပြိုင်နက် ဖြေခြင်း" ဟူသော အကြံသည် ရှေးတရုတ်နိုင်ငံမှ စခဲ့သည်။
Gauss သည် ထိုနည်းကို နက္ခတ္တဗေဒ တွက်ချက်မှုတွင် စနစ်တကျ သုံးခဲ့သည်။ Cayley သည် matrix ကို ကိုယ်ပိုင်
အက္ခရာသင်္ချာ ရှိသည့် အရာဝတ္ထုအဖြစ် သတ်မှတ်ခဲ့သည်။ ၂၀ ရာစုတွင် quantum mechanics နှင့် neural network နှစ်ခုလုံးက
ထို အက္ခရာသင်္ချာကို အခြေခံအဖြစ် သုံးခဲ့သည်။ ထို့ကြောင့် matrix မြှောက်ခြင်းကို နားလည်ခြင်းသည်
နောက်ဆုံးအဆင့် transformer ၏ attention တွက်ချက်မှုကိုပါ နားလည်ခြင်း ဖြစ်သည်။

## အခြေခံသဘောတရား

### Vector နှင့် vector operations

**Vector** ဆိုသည်မှာ အစဉ်လိုက် ကိန်းစာရင်းတစ်ခု ဖြစ်သည်။ `v = [3, 4]` သည် 2-dimensional vector တစ်ခု ဖြစ်သည်။
Geometrically ဤသည် origin (0, 0) မှ point (3, 4) သို့ ဦးတည်သည့် မြှားတစ်စင်း ဖြစ်သည်။

| လုပ်ဆောင်ချက် | Formula | ဥပမာ |
|---|---|---|
| Addition | `(a + b)_i = a_i + b_i` | `[1, 2] + [3, 4] = [4, 6]` |
| Scalar multiplication | `(c a)_i = c · a_i` | `3 × [1, 2] = [3, 6]` |
| Norm (length) | `‖v‖ = √(Σ v_i²)` | `‖[3, 4]‖ = √(9 + 16) = 5` |
| Dot product | `a · b = Σ a_i b_i` | `[1, 2] · [3, 4] = 3 + 8 = 11` |

Dot product ၏ အဓိပ္ပာယ်သည် "vector နှစ်ခု မည်မျှ တူညီသော ဦးတည်ချက်ရှိသနည်း" ကို တိုင်းတာခြင်း ဖြစ်သည်။
`a · b = ‖a‖ ‖b‖ cos θ` ဖြစ်သဖြင့် angle `θ` ကို ရှာနိုင်သည်။ Dot product ကို matrix မြှောက်ခြင်း၏
အုတ်မြစ်အဖြစ် နောက်ပိုင်း တွင်တွေ့ရမည်။

**Projection** — vector `a` ကို vector `b` ပေါ်သို့ ထောင့်မှန်ကျ ချသည့် vector ကို အောက်ပါအတိုင်း တွက်သည်။

`proj_b(a) = (a · b / b · b) b`

`a · b / b · b` သည် scalar ဖြစ်ပြီး `b` ကို မည်မျှ ဆွဲဆန့်ရမည်ကို ဆိုသည်။ `residual = a − proj_b(a)` သည် `b` နှင့်
ထောင့်မှန်ကျသည် — `residual · b = 0` ဖြစ်သည်။ ဤအချက်ကို lab ၏ exercise 1 တွင် စစ်သည်။

### Matrix နှင့် matrix operations

**Matrix** ဆိုသည်မှာ row နှင့် column ဖြင့် စီထားသည့် ကိန်းဇယားတစ်ခု ဖြစ်သည်။ `A = [[1, 2], [3, 4]]` သည် 2×2 matrix ဖြစ်သည်
(row 2 ခု၊ column 2 ခု)။ `A ∈ ℝᵐˣⁿ` ဆိုသည်မှာ row m ခု၊ column n ခု ရှိသည်ဟု ဆိုသည်။

- **Element-wise operation** — နေရာတူ ကိန်းများကို တစ်ခုချင်း ပေါင်း/မြှောက်ခြင်း။
- **Transpose** `Aᵀ` — row နှင့် column ကို လဲခြင်း။ `(Aᵀ)_{ij} = A_{ji}`။
- **Identity matrix** `I` — ထောင့်ဖြတ်တွင် 1၊ ကျန်နေရာများတွင် 0။ `AI = IA = A`။
- **Matrix multiplication** — `C = AB` ဖြစ်လျှင် `C_{ij} = Σ_k A_{ik} B_{kj}`။

Matrix multiplication ၏ ဤ row-by-column စည်းမျဉ်းသည် ရိုးရှင်းသော လုပ်ဆောင်ချက်တစ်ခု ဖြစ်သည် — `A` ၏ အတန်း row `i` နှင့်
`B` ၏ ညာဘက် column `j` ကို dot product ယူခြင်း ဖြစ်သည်။ ဥပမာ —

```
A = [[1, 2, 3],          B = [[7, 8],
     [4, 5, 6]]               [9, 10],
                              [11, 12]]

C = A B = [[1·7 + 2·9 + 3·11,  1·8 + 2·10 + 3·12],
           [4·7 + 5·9 + 6·11,  4·8 + 5·10 + 6·12]]
        = [[58, 64], [139, 154]]
```

Shape စည်းမျဉ်း — `(m × k)` matrix ကို `(k × n)` matrix နှင့်သာ မြှောက်နိုင်သည်။ အလယ်အကျယ် `k` နှစ်ခု တူရမည်။
ရလဒ်၏ shape သည် `(m × n)` ဖြစ်သည်။ `(2×3) × (3×2) → (2×2)` ဖြစ်သည်။

Matrix multiplication သည် **commutative မဟုတ်ပါ** — `AB ≠ BA` ဖြစ်တတ်သည်။ ထို့ကြောင့် "A ကို B နှင့်မြှောက်သည်" ဟု
အစဉ်ကို တိကျစွာ ပြောရမည်။

### Matrix သည် အာကာသကို ရွှေ့သည့် စက်

Matrix `A = [[a, b], [c, d]]` ကို vector `x = [x1, x2]` နှင့် မြှောက်လျှင် ရလဒ်သည် point အသစ်တစ်ခု ဖြစ်သည်။

`A x = [a·x1 + b·x2, c·x1 + d·x2]`

ထို အဓိပ္ပာယ်ကို နားလည်ရန် အလွယ်ဆုံးနည်းမှာ **column များကို ကြည့်ခြင်း** ဖြစ်သည်။ `A` ၏ ပထမ column `[a, c]` သည်
`[1, 0]` (x-axis ပေါ်ရှိ ယူနစ် vector `î`) ရောက်သွားသည့်နေရာ ဖြစ်ပြီး ဒုတိယ column `[b, d]` သည် `[0, 1]` (`ĵ`) ရောက်သွားသည့်နေရာ
ဖြစ်သည်။ `A = [[1.5, 0.5], [0.2, 1.1]]` သည် grid ကို ဘယ်လိုဆွဲဆန့်သွားသည်ကို အပေါ်ရှိ plate ပုံတွင် မြင်နိုင်သည်။

**Determinant** `det(A) = ad − bc` သည် ထို transformation ကြောင့် area မည်မျှ ပြောင်းသွားသည်ကို ဆိုသည်။
`det = 1.55` ဖြစ်လျှင် area 1.55 ဆ ကြီးလာသည်။ `det = 0` ဖြစ်လျှင် အာကာသတစ်ခုလုံး မျဉ်းတစ်ကြောင်းပေါ် ကျုံ့သွားသည် —
ထို matrix သည် information ကို ပြန်မရနိုင်အောင် ဖျက်ပစ်သည်။ ထို matrix ကို **singular** ဟု ခေါ်သည်။

**Rotation** — 2D ကို angle `θ` ဖြင့် လှည့်သည့် matrix မှာ —

`R(θ) = [[cos θ, −sin θ], [sin θ, cos θ]]`

`θ = 90°` ဖြစ်လျှင် `R = [[0, −1], [1, 0]]` ဖြစ်ပြီး `[1, 0]` ကို `[0, 1]` သို့ ရွှေ့သည်။ `det = cos²θ + sin²θ = 1` ဖြစ်သဖြင့်
length နှင့် area မပြောင်းပါ။

**Composition** — `B` ကို အရင်သက်ရောက်ပြီး `A` ကို နောက်မှ သက်ရောက်လျှင် `A(Bx) = (AB)x` ဖြစ်သည်။
Matrix နှစ်ခု ဆက်ခြင်းသည် matrix တစ်ခုတည်းနှင့် တူသည်။ Neural network ၏ layer နှစ်ခုသည် ထိုသို့ ဆက်သည်။

Linear layer တစ်ခုကို `y = Wx + b` ဟု ရေးသည်။ `W` သည် weight matrix၊ `x` သည် input vector၊ `b` သည် bias vector ဖြစ်သည်။
`Wx` သည် input ကို ရွှေ့ခြင်း၊ `+ b` သည် ရွှေ့ပြီးနေရာမှ ထပ်ရွှေ့ခြင်း (shift) ဖြစ်သည်။ Nonlinear activation function မပါလျှင်
layer များစွာ ဆက်သည်မှာ layer တစ်ခုတည်းနှင့် တူသွားမည် — ထို့ကြောင့် activation function ကို ထည့်ရသည်။

**Figure 2 — Matrix transformation ကို ဖတ်သည့်အစဉ်**

```mermaid
flowchart LR
  A["input vector x"] --> M["matrix A — columns tell where î and ĵ land"]
  M --> P["A x — new point"]
  P --> D["det A — area scale"]
  D --> N["neural layer y = Wx + b"]
```

**ပုံရှင်းလင်းချက် (Figure 2):** Matrix ကို ဖတ်သည့်အခါ ဂဏန်းဇယားကို မကြည့်ဘဲ column များကို ကြည့်ရသည်။ ပထမ column သည် x-axis ပေါ်ရှိ
ယူနစ် vector ရောက်မည့်နေရာ ဖြစ်ပြီး ဒုတိယ column သည် y-axis ယူနစ် vector ရောက်မည့်နေရာ ဖြစ်သည်။ ထိုနေရာနှစ်ခုကို သိလျှင်
vector တိုင်း ရောက်မည့်နေရာကို `A x` ဖြင့် တွက်နိုင်သည်။ `det A` သည် area မည်မျှ ပြောင်းသည်ကို ဆိုပြီး
neural layer ၏ weight matrix သည် ထိုအလုပ်ကိုပင် လုပ်သည်။

### Linear system `Ax = b`

`Ax = b` ဆိုသည်မှာ ညီမျှခြင်းများစုစည်းမှု ဖြစ်သည်။ `2×2` ဥပမာ —

`2x + y = 5`
`x + 3y = 10`

Matrix ပုံစံဖြင့် `A = [[2, 1], [1, 3]]`, `x = [x, y]`, `b = [5, 10]` ဖြစ်သည်။ ဖြေလျှင် `x = 1`, `y = 3` ဖြစ်သည် —
စစ်ကြည့်ပါ — `2(1) + 3 = 5` နှင့် `1 + 3(3) = 10` နှစ်ခုလုံး မှန်ကန်သည်။

**Gaussian elimination with partial pivoting** သည် ဤစနစ်ကို ဖြေသည့် နည်းလမ်းဖြစ်သည်။ အဆင့်များမှာ —

1. `A` နှင့် `b` ကို augment matrix `[A | b]` အဖြစ် ရေးသည်။
2. Column `k = 0 … n−1` တစ်ခုချင်းစီအတွက် ထို column ထဲတွင် absolute value အကြီးဆုံးပါသော row ကို **pivot row** အဖြစ် ရွေးပြီး
   `k`-th row နှင့် လဲသည် (partial pivoting)။
3. `k` row အောက်ရှိ row တစ်ခုချင်းစီအတွက် `factor = M[r][k] / M[k][k]` ကို တွက်ပြီး `row[r] −= factor × row[k]` ဖြင့်
   column `k` ကို 0 ဖြစ်စေသည် (forward elimination)။
4. အောက်ခြေမှ အပေါ်သို့ ပြန်တက်ပြီး `x[r] = (M[r][n] − Σ_{c>r} M[r][c] x[c]) / M[r][r]` ဖြင့် ဖြေသည် (back substitution)။

Pivoting သည် အဘယ်ကြောင့် လိုသနည်း။ Pivot ငယ်လျှင် ထို ကိန်းဖြင့် စားသည့်အခါ error ကြီးထွားနိုင်သည်။ အကြီးဆုံး pivot ကို
ရွေးခြင်းဖြင့် error ကို လျော့နည်းစေသည်။ Pivot တစ်ခုခု 0 ဖြစ်နေလျှင် matrix သည် singular ဖြစ်ပြီး ဖြေရှင်းချက်
မရှိ သို့မဟုတ် အဆုံးမရှိ ဖြစ်သည်။

**Figure 3 — `Ax = b` ဖြေရှင်းသည့် လုပ်ငန်းစဉ်**

```mermaid
flowchart TD
  S["Ax = b"] --> M["augment [A | b]"]
  M --> P["column k — pivot = largest |M[r][k]|"]
  P --> SW["swap pivot row with row k"]
  SW --> EL["eliminate rows below — factor = M[r][k] / M[k][k]"]
  EL --> EQ{"k < n − 1 ?"}
  EQ -- "yes" --> P
  EQ -- "no" --> BK["back substitution from row n−1 up"]
  BK --> CH["check residual — A x − b ≈ 0"]
```

**ပုံရှင်းလင်းချက် (Figure 3):** Elimination သည် matrix ကို အပေါ်ဘက် တြိဂံ (upper triangular) ပုံစံသို့ ပြောင်းသည့် လုပ်ငန်းစဉ် ဖြစ်သည်။
Column တစ်ခုချင်းစီတွင် pivot ကို ရွေး၊ row ကို လဲ၊ အောက်ရှိ row များ၏ ထို column ကို 0 ဖြစ်စေသည်။ Column အားလုံး
ပြီးသည့်အခါ အပေါ်ဘက် တြိဂံ matrix ရပြီး အောက်ခြေမှ စ၍ တစ်ဆင့်ချင်း ကိန်းတန်ဖိုးများကို ပြန်တွက်သည်။
နောက်ဆုံးတွင် `A x − b` ၏ residual ကို စစ်၍ အဖြေမှန်ကြောင်း အတည်ပြုသည်။

## နည်းလမ်း နှိုင်းယှဉ်ချက်

| နည်းလမ်း | လုပ်ဆောင်ချက် | အားသာချက် | အားနည်းချက် |
|---|---|---|---|
| Cramer's rule | determinant များ တွက်၍ ဖြေခြင်း | ဖော်မြူလာ ရိုးရှင်း၊ သင်္ချာတွင် လှပ | တွက်ချက်မှု `O(n!)` ကဲ့သို့ မြန်ဆန်စွာ ကြီးထွား၊ pivot မရှိ |
| Gaussian elimination (no pivot) | row operations ဖြင့် triangular ပြောင်းခြင်း | `O(n³)`၊ ကိန်းဂဏန်း တွက်ရန် သင့် | pivot 0 သို့မဟုတ် ငယ်လျှင် မတည်ငြိမ် |
| Gaussian elimination with partial pivoting | pivot ကို အကြီးဆုံး row မှ ရွေးခြင်း | `O(n³)`၊ တည်ငြိမ်မှု များစွာ ကောင်း | row လဲခြင်း အနည်းငယ် ပိုလုပ်ရ |
| Matrix inverse `x = A⁻¹ b` | `A⁻¹` ကို တွက်၍ မြှောက်ခြင်း | သဘောတရား ရှင်းလင်း | `A⁻¹` တွက်ချက်မှု ကြီး၊ tolerance နည်း၊ လက်တွေ့တွင် မသုံးသင့် |

## လက်တွေ့ဥပမာ

```python
import math

v = [3.0, 4.0]
print("norm =", math.hypot(*v))

W = [[2.0, 1.0], [0.0, 3.0]]
x = [1.0, 2.0]
b = [0.5, -1.0]
y = [sum(W[i][j] * x[j] for j in range(2)) + b[i] for i in range(2)]
print("y =", y)
```

Run ရလဒ် —

```
norm = 5.0
y = [4.5, 5.0]
```

လိုင်းတိုင်း၏ တာဝန် — `math.hypot(3, 4)` သည် `√(3² + 4²) = 5` ကို တွက်သည်။ `W` သည် 2×2 weight matrix၊ `x` သည် input vector၊
`b` သည် bias ဖြစ်သည်။ List comprehension သည် row တစ်ခုချင်းစီအတွက် `Σ_j W[i][j] x[j]` ကို တွက်ပြီး `b[i]` ကို ပေါင်းသည်။
ရလဒ်သည် `y = Wx + b` — neural layer တစ်ခု၏ အတိအကျ တွက်ချက်မှု ဖြစ်သည်။ `y[0] = 2×1 + 1×2 + 0.5 = 4.5` ဖြစ်ပြီး
`y[1] = 0×1 + 3×2 − 1 = 5.0` ဖြစ်သည်။

## သတိထားရမည့်အချက်များ

- **Shape ကို အရင်စစ်ပါ** — `A` ၏ column အရေအတွက်နှင့် `B` ၏ row အရေအတွက် တူရမည်။ မတူလျှင် matrix multiplication
  မလုပ်နိုင်ပါ။
- **Matrix multiplication သည် commutative မဟုတ်ပါ** — `AB` နှင့် `BA` သည် များသောအားဖြင့် မတူပါ။
- **Row vector နှင့် column vector** — သင်္ချာတွင် vector ကို column အဖြစ် သတ်မှတ်လေ့ရှိသည်။ `Wx` တွင် `x` သည် column
  vector ဖြစ်ပြီး `W` ၏ column အရေအတွက်နှင့် `x` ၏ အရေအတွက် တူရမည်။
- **`det ≈ 0` ကို သတိထားပါ** — determinant သည် တိကျစွာ 0 မဟုတ်ဘဲ 10⁻¹² ကဲ့သို့ ငယ်နေလျှင်လည်း matrix သည်
  singular နီးပါး ဖြစ်ပြီး ဖြေရှင်းချက် မတည်ငြိမ်ပါ။
- **Inverse ကို လက်တွေ့တွင် မတွက်ပါ** — `x = A⁻¹ b` ဟု သင်္ချာတွင် ရေးသော်လည်း code တွင် `solve(A, b)`
  (elimination) ကို သုံးသည်။ `A⁻¹` တွက်ခြင်းသည် ပိုနှေးပြီး error ပိုများသည်။
- **Matrix ကို patchwise list of lists** အဖြစ် ရေးပြီး `A[i][j]` ကို i = row, j = column အဖြစ် မှတ်ပါ။

## မိမိကိုယ်ကို စစ်ဆေးခြင်း

**မေးခွန်း ၁။** `A = [[2, 1], [0, 3]]`, `x = [4, 5]` ဖြစ်လျှင် `Ax` ကို ရှာပါ။
**အဖြေ။** `[2×4 + 1×5, 0×4 + 3×5] = [13, 15]` ဖြစ်သည်။

**မေးခွန်း ၂။** `A = [[3, 1], [6, 2]]` ၏ determinant သည် မည်မျှနည်း။ ထို matrix သည် singular ဖြစ်သလား။
**အဖြေ။** `det = 3×2 − 1×6 = 0` ဖြစ်သည်။ Singular ဖြစ်သည် — column နှစ်ခုသည် တစ်ခုတည်းသော ဦးတည်ချက်ကို ညွှန်သဖြင့်
area ကို 0 အထိ ကျုံ့သွားစေသည်။

**မေးခွန်း ၃။** `90°` rotation matrix ကို `[1, 0]` နှင့် မြှောက်လျှင် ဘာရသနည်း။ Norm ပြောင်းသလား။
**အဖြေ။** `[[0, −1], [1, 0]] [1, 0] = [0, 1]` ရသည်။ Norm သည် 1 မှ 1 ဖြစ်နေသဖြင့် မပြောင်းပါ။ Rotation သည် length ကို ထိန်းသည်။

**မေးခွန်း ၄။** `Ax = b` တွင် partial pivoting ကို အဘယ်ကြောင့် သုံးသနည်း။
**အဖြေ။** Pivot ငယ်လျှင် ထို ကိန်းဖြင့် စားသည့်အခါ floating-point error ကြီးထွားနိုင်သဖြင့် ဖြစ်သည်။ Column ထဲတွင်
absolute value အကြီးဆုံး row ကို pivot အဖြစ် ရွေးခြင်းဖြင့် ထို error ကို လျော့နည်းစေသည်။

## Technical review notes

- သမိုင်းအချက်များ — Nine Chapters ၏ "Fang Cheng" အခန်းကို c. 200 BCE – 2nd c. CE အဖြစ် ဖော်ပြထားသည်။ Cramer's rule
  1750၊ Gauss "Theoria Motus" 1809၊ Sylvester ၏ "matrix" 1850၊ Cayley ၏ memoir 1858၊ Heisenberg ၏ matrix mechanics 1925 တို့ကို
  စစ်ဆေးထားသည်။ "Gaussian elimination" အမည်သည် Gauss ၏ အမည်မှ လာသော်လည်း နည်းသည် ရှေးကျကြောင်း
  သင်္ချာသမိုင်းတွင် အသိအမှတ်ပြုထားသည်။
- Source lessons 01, 02, 03, 17 ၏ ရည်ရွယ်ချက်များနှင့် ကိုက်ညီကြောင်း စစ်ဆေးထားသည်။ Source တွင် ထည့်ထားသည့် code
  (Julia, TypeScript မူကွဲများ) ကို ဤ course တွင် Python standard library ဖြင့်သာ ပြန်ရေးထားသည်။
- `A = [[1.5, 0.5], [0.2, 1.1]]` ၏ det = `1.5 × 1.1 − 0.5 × 0.2 = 1.65 − 0.10 = 1.55` ကို တွက်စစ်ထားသည်။
- Demo output နှင့် lab output များသည် `python3` ဖြင့် run ၍ ရသည့် တကယ် ရလဒ်များ ဖြစ်သည်။
