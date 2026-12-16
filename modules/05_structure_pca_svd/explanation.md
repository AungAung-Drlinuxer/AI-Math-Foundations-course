# Module 05 — Structure & PCA: ဖွဲ့စည်းပုံနှင့် အဓိကလမ်းကြောင်း

![pca axes](../../images/ch05_pca_axes.svg)

*Figure — ကျောင်းသားများ၏ စာမေးပွဲ မှတ်နှစ်ခု data cloud နှင့် principal axes နှစ်ခု။ PC1 သည် variance အများဆုံးလမ်းကြောင်း ဖြစ်သည်။*

## ဇာတ်လမ်းအစ

ကျောင်းတစ်ခုတွင် ကျောင်းသား ၁၀၀ ဦးကို သင်္ချာနှင့် ရူပဗေဒ စာမေးပွဲ နှစ်ခု ဖြေဆိုစေသည်။ မှတ်များကို graph ပေါ်တွင်
point တစ်ခုချင်းစီ အဖြစ် ရေးကြည့်လျှင် အနှံ့အပြား မဟုတ်ဘဲ ထောင့်ဖြတ်လမ်းကြောင်းတစ်လျှောက် ရှည်လျားစွာ
ပြန့်နေသော "တိမ်တိုက်" ပုံစံ ဖြစ်နေသည်ကို တွေ့ရသည်။ သင်္ချာမှတ်မြင့်သူသည် ရူပဗေဒမှတ်လည်း မြင့်တတ်သည်။

ဆရာတစ်ဦးက မေးသည် — "ကျောင်းသားတိုင်း၏ စွမ်းရည်ကို ကိန်းတစ်ခုတည်းဖြင့် ဖော်ပြလိုလျှင် ဘယ်လိုကိန်းကို ရွေးမည်နည်း။"
အဖြေမှာ "သင်္ချာမှတ်" သို့မဟုတ် "ရူပဗေဒမှတ်" မဟုတ်ဘဲ ထို နှစ်ခုလုံးပါဝင်ပြီး data ကို အများဆုံး ကွဲပြားစေသည့်
ဦးတည်ချက်တစ်ခု ဖြစ်သည် — ထို ဦးတည်ချက်ကို **ပထမ principal component (PC1)** ဟု ခေါ်သည်။ ၎င်းသည် data cloud ကို
အရှည်ဆုံးအလျားအတိုင်း ဖြတ်သည့် လမ်းကြောင်း ဖြစ်သည်။

ဤအကြံကို ယေဘုယျပုံစံသို့ တင်လျှင် **PCA (Principal Component Analysis)** ဖြစ်သည်။ မျက်နှာဓာတ်ပုံ ၁၀၀၀၀ ပုံကို
pixel ၁၀၀၀၀ ခုမှ component ၅၀ ခုသို့ ကျုံ့ခြင်း၊ embedding ၁၅၃၆ dimension ကို 2D သို့ ဆွဲချ၍ graph ရေးခြင်း၊
ကြားနေရာများတွင် feature များ ဆက်စပ်မှုကို ဖော်ထုတ်ခြင်း — အားလုံးသည် eigenvector နှင့် eigen-decomposition ကို
သုံးသည်။ ဤ module တွင် covariance matrix မှစ၍ PCA နှင့် SVD ကို ကိုယ်တိုင် တည်ဆောက်သည်။

## သမိုင်းနောက်ခံ

**Euler နှင့် d'Alembert (1740s–1750s)** — ကြိုးတစ်ချောင်း (vibrating string) ၏ တုန်ခါမှုပုံစံများကို
လေ့လာရာတွင် "ပုံစံ (mode) တစ်ခုစီသည် သင်္ချာတွင် ကိုယ်ပိုင်တန်ဖိုးတစ်ခုနှင့် သက်ဆိုင်သည်" ဟူသော အကြံ ပေါ်လာသည်။
ယနေ့ eigenfunction ဟု ခေါ်သည့် ထို အကြံသည် eigenvalue ၏ အစ ဖြစ်သည်။

**Augustin-Louis Cauchy (1829)** — symmetric matrix ၏ eigenvalues များသည် ကိန်းမှန်ဖြစ်ကြောင်းနှင့်
eigenvectors များသည် orthogonal ဖြစ်ကြောင်းကို သက်သေပြခဲ့သည်။ ထို ရလဒ်သည် covariance matrix ကဲ့သို့သော
symmetric matrix များတွင် အဓိက အခန်းကဏ္ဍ ပါဝင်သည်။

**James Joseph Sylvester (1850) နှင့် Arthur Cayley (1858)** — "eigenvalue" ဟု ခေါ်သည့် အကြံ (eigen = ကိုယ်ပိုင်၊
ဂျာမန်စကားလုံး) ကို Sylvester က သုံးခဲ့ပြီး Cayley က matrix ၏ အက္ခရာသင်္ချာကို တည်ဆောက်ခဲ့သည်။

**Eugenio Beltrami (1873) နှင့် Camille Jordan (1874)** — matrix တစ်ခုကို `U Σ Vᵀ` ပုံစံဖြင့် ရေးခြင်း (SVD) ကို
သီးခြားစီ ရှာဖွေတွေ့ရှိခဲ့သည်။ SVD သည် ယနေ့ numerical linear algebra ၏ အခြေခံ ကိရိယာ ဖြစ်သည်။

**Karl Pearson (1901)** — "On lines and planes of closest fit to systems of points in space" စာတမ်းတွင်
data point များကို အနီးဆုံးမျဉ်း/ပြင်ဖြင့် ကိုယ်စားပြုခြင်း (principal axis) ကို မိတ်ဆက်ခဲ့သည်။
ယနေ့ PCA ဟုခေါ်သည့် နည်း၏ အစောဆုံး ပုံစံ ဖြစ်သည်။

**Harold Hotelling (1933)** — "Analysis of a complex of statistical variables into principal components"
စာတမ်းတွင် PCA ကို စနစ်တကျ ဖော်ပြခဲ့သည်။ "principal component" ဟူသော ဝေါဟာရကို သူက မိတ်ဆက်ခဲ့သည်။

**Carl Eckart နှင့် Gale Young (1936)** — "The approximation of one matrix by another of lower rank"
စာတမ်းတွင် low-rank approximation ၏ အကောင်းဆုံးအဖြေသည် SVD ၏ ရှေ့ဆုံး singular values များမှ ရကြောင်း
သက်သေပြခဲ့သည်။

**Kari Karhunen (1947) နှင့် Michel Loève (1947–1948)** — stochastic process များကို eigenfunction များဖြင့်
ဖြည်ခြင်း (Karhunen–Loève expansion) ကို ဖော်ပြခဲ့သည်။ ယနေ့ signal processing နှင့် Gaussian process များတွင်
သုံးသည်။

**Gene Golub နှင့် William Kahan (1965)** — "Calculating the singular values and pseudo-inverse of a matrix"
စာတမ်းတွင် SVD ကို တွက်ချက်နိုင်သည့် တည်ငြိမ်သော algorithm (bidiagonalization + QR iteration) ကို ဖော်ပြခဲ့သည်။
ယနေ့ library များတွင် သုံးသည့် SVD routine များ၏ အခြေခံ ဖြစ်သည်။

**Scott Deerwester et al. (1990)** — "Indexing by Latent Semantic Analysis" စာတမ်းတွင် စာရွက်စာတမ်းနှင့်
စကားလုံး matrix ၏ truncated SVD ကို သုံး၍ "latent semantic analysis (LSA)" ကို တင်ပြခဲ့သည်။
၎င်းသည် embedding များ၏ အစောဆုံး အသုံးချမှုများထဲမှ တစ်ခု ဖြစ်သည်။

**၂၀ ရာစုနှောင်းပိုင်းမှ ယနေ့အထိ** — Eigenfaces (Turk & Pentland, 1991) သည် PCA ဖြင့် မျက်နှာပုံများကို
ခွဲခြားခဲ့သည်။ ယနေ့တွင် PCA ကို dimensionality reduction၊ visualization (t-SNE/UMAP မတိုင်မီ အဆင့်)၊
whitening၊ spectral clustering နှင့် LoRA ကဲ့သို့သော low-rank adaptation များတွင် တွေ့ရသည်။

![Karl Pearson](../../images/pearson.jpg)

*ပုံ — Karl Pearson, public domain, Wikimedia Commons*

**Figure 1 — Geometry မှ PCA သို့**

```mermaid
flowchart LR
  A["vibrating string modes<br/>Euler 1740s"] --> B["symmetric matrices<br/>real eigenvalues · Cauchy 1829"]
  B --> C["matrix algebra<br/>Cayley 1858"]
  C --> D["SVD<br/>Beltrami 1873"]
  D --> E["principal axes<br/>Pearson 1901"]
  E --> F["PCA<br/>Hotelling 1933"]
  F --> G["low-rank approximation<br/>Eckart–Young 1936"]
  G --> H["embeddings · LoRA · eigenfaces"]
```

**ပုံရှင်းလင်းချက် (Figure 1):** Eigenvalue အကြံသည် တုန်ခါနေသော ကြိုးမှ စတင်ခဲ့သည် — ကြိုးတစ်ချောင်းသည်
အချို့သော ပုံစံများဖြင့်သာ တုန်ခါနိုင်ပြီး ထို ပုံစံတိုင်းသည် ကိုယ်ပိုင်တန်ဖိုးတစ်ခုနှင့် သက်ဆိုင်သည်။ Cauchy က
symmetric matrix များ၏ eigenvalue များသည် ကိန်းမှန်ဖြစ်ကြောင်း သက်သေပြခဲ့သည်။ Cayley က matrix အက္ခရာသင်္ချာကို
တည်ဆောက်ပြီး Beltrami က SVD ကို ရှာတွေ့ခဲ့သည်။ Pearson နှင့် Hotelling တို့က ထို ကိရိယာများကို data point များ၏
"အဓိကဦးတည်ချက်" ကို ရှာရာ၌ သုံးခဲ့သည်။ Eckart နှင့် Young က low-rank approximation ၏ အကောင်းဆုံးအဖြေကို
ပေးခဲ့သဖြင့် ယနေ့ embedding နှင့် LoRA ကဲ့သို့သော နည်းများအထိ ဆက်လက်သက်ရောက်နေသည်။

## အခြေခံသဘောတရား

### Data matrix နှင့် covariance matrix

Data တွင် နမူနာ `n` ခု၊ feature `d` ခု ရှိလျှင် `X` သည် `n × d` matrix ဖြစ်သည်။ Row တစ်ခုစီသည် နမူနာတစ်ခု၊
column တစ်ခုစီသည် feature တစ်ခု ဖြစ်သည်။ ဥပမာ ကျောင်းသား ၅ ဦး၏ သင်္ချာ/ရူပဗေဒ မှတ်များမှာ —

```
X = [[1, 2],
     [2, 4],
     [3, 5],
     [4, 4],
     [5, 5]]
```

**Mean centering** — column တိုင်း၏ mean ကို နုတ်သည်။ `x̄ = 3`, `ȳ = 4` ဖြစ်သဖြင့် ဗဟိုချက်ရွှေ့ထားသော matrix သည် —

```
Xc = [[−2, −2],
      [−1,  0],
      [ 0,  1],
      [ 1,  0],
      [ 2,  1]]
```

**Covariance matrix** — `C = Xcᵀ Xc / (n − 1)` ဖြစ်သည်။ `2×2` matrix တစ်ခုအတွက် —

`C = [[var(x), cov(x, y)], [cov(x, y), var(y)]] = [[2.5, 1.5], [1.5, 1.5]]`

- Diagonal သည် feature တစ်ခုချင်းစီ၏ variance ဖြစ်သည်။ `var(x) = 10/4 = 2.5`, `var(y) = 6/4 = 1.5`။
- Off-diagonal `cov(x, y) = 6/4 = 1.5` သည် feature နှစ်ခု တွဲဖက်ပြောင်းလဲမှုကို ပြသည်။
- `C` သည် **symmetric** ဖြစ်သည် (`C = Cᵀ`)။ ထို့ကြောင့် ၎င်း၏ eigenvalue များသည် ကိန်းမှန်ဖြစ်ပြီး eigenvectors များသည်
  orthogonal ဖြစ်သည်။
- `trace(C) = 2.5 + 1.5 = 4` သည် စုစုပေါင်း variance ဖြစ်သည်။

### Eigenvector နှင့် eigenvalue

Matrix `A` အတွက် `A v = λ v` ဖြစ်သည့် သုညမဟုတ်သော vector `v` ကို **eigenvector** ဟုခေါ်ပြီး `λ` ကို
**eigenvalue** ဟုခေါ်သည်။ အဓိပ္ပာယ်မှာ — matrix `A` သည် `v` ၏ ဦးတည်ချက်ကို မပြောင်းလဲစေဘဲ အလျားကိုသာ
`λ` ဆ ဆွဲဆန့် သို့မဟုတ် ကျုံ့စေသည်။

`2×2` symmetric matrix `A = [[a, b], [b, d]]` အတွက် eigenvalue များကို ပုံမှန် quadratic equation ဖြင့် ရသည် —

`λ = (a + d ± √((a + d)² − 4(ad − b²))) / 2`

ကျွန်ုပ်တို့၏ covariance matrix `[[2.5, 1.5], [1.5, 1.5]]` အတွက် `trace = 4`, `det = 1.5` ဖြစ်သဖြင့် —

`λ = (4 ± √(16 − 6)) / 2 = (4 ± 3.1623) / 2` → `λ₁ ≈ 3.5811`, `λ₂ ≈ 0.4189`

`λ₁` အတွက် eigenvector သည် `v₁ ≈ [0.8112, 0.5847]` ဖြစ်သည်။ ၎င်းသည် data cloud သည် အလျားအရှည်ဆုံး
ပြန့်နေသည့် ဦးတည်ချက် ဖြစ်သည်။ `λ₂` အတွက် eigenvector `v₂ ≈ [−0.5847, 0.8112]` သည် `v₁` နှင့် ထောင့်မှန်ကျသည်။

**Power iteration** — အကြီးဆုံး eigenpair ကို ရှာသည့် နည်းမှာ ရိုးရှင်းသည်။ မည်သည့် vector `v` မှစ၍
ထပ်ခါတလဲ `w = A v`, `v = w / ‖w‖` ကို လုပ်သည်။ `v` သည် အကြီးဆုံး eigenvalue ၏ eigenvector သို့ ရောက်သွားပြီး
`λ ≈ vᵀ A v` ဖြစ်သည်။ ဤနည်းသည် PageRank နှင့် spectral clustering များ၏ အခြေခံ ဖြစ်သည်။

### PCA — variance အများဆုံးဦးတည်ချက်

Unit vector `u` (`‖u‖ = 1`) တစ်လျှောက် data များကို project လုပ်လျှင် ရသည့် variance သည် —

`Var(projection) = uᵀ C u`

ဤတန်ဖိုးကို `‖u‖ = 1` ဖြစ်သည့် အခြေအနေတွင် အများဆုံးဖြစ်စေသည့် `u` သည် `C` ၏ အကြီးဆုံး eigenvalue ၏
eigenvector ပင် ဖြစ်သည်။ ထို့ကြောင့် **PCA သည် covariance matrix ၏ eigen-decomposition** ဖြစ်သည်။

- `PC1` = `C` ၏ အကြီးဆုံး eigenvalue ၏ eigenvector — variance အများဆုံး ဦးတည်ချက်
- `PC2` = ဒုတိယအကြီးဆုံး eigenvalue ၏ eigenvector — PC1 နှင့် ထောင့်မှန်ကျသော နောက်ထပ် variance အများဆုံးဦးတည်ချက်
- `λ_k` = PC `k` တစ်လျှောက် variance
- **Explained variance ratio** = `λ_k / Σ λ_i` — component တစ်ခုက စုစုပေါင်း variance ၏ မည်မျှကို ထိန်းထားသည်ကို ပြသည်။

ကျွန်ုပ်တို့၏ ဥပမာတွင် `λ₁ / (λ₁ + λ₂) = 3.5811 / 4 = 0.8953` ဖြစ်သဖြင့် PC1 တစ်ခုတည်းက
စုစုပေါင်း variance ၏ ၈၉.၅% ကို ထိန်းထားသည်။ ဆိုသည်မှာ data ၏ အချက်အလက်၏ ၈၉.၅% ကို ကိန်းတစ်ခုတည်းဖြင့်
ကိုယ်စားပြုနိုင်သည်။

**Figure 2 — PCA ၏ လုပ်ငန်းစဉ်**

```mermaid
flowchart TD
  X["data X — n × d"] --> C["centre columns — x̄ နုတ်"]
  C --> COV["C = XcᵀXc / (n − 1)"]
  COV --> EIG["eigendecomposition — C = V Λ Vᵀ"]
  EIG --> SORT["sort λ descending"]
  SORT --> KEEP["keep top k eigenvectors V_k"]
  KEEP --> Z["scores Z = Xc V_k"]
  Z --> REC["reconstruct X̂ ≈ Z V_kᵀ + x̄"]
```

**ပုံရှင်းလင်းချက် (Figure 2):** PCA သည် column များကို ဗဟိုချက်ရွှေ့ခြင်းမှ စသည်။ ထို့နောက် covariance matrix ကို
တွက်၍ eigen-decomposition လုပ်သည်။ Eigenvalue များကို အကြီးမှ အငယ်သို့ စီပြီး ရှေ့ဆုံး `k` ခုကို ရွေးသည်။
Data များကို ထို eigenvector များပေါ်သို့ project လျှင် `k` dimension ရှိသော score `Z` ရသည်။
ထို `Z` မှ data ကို ပြန်တည်ဆောက်လျှင် `k` component ဖြင့် ကိုယ်စားပြုနိုင်သည့် အနီးစပ်ဆုံး ပုံစံ ရသည်။
မိမိဆုံးရှုံးသည့် အချက်အလက်ပမာဏကို explained variance ratio ဖြင့် တိုင်းသည်။

### SVD — `A = U Σ Vᵀ`

မည်သည့် `m × n` matrix `A` ကိုမဆို —

`A = U Σ Vᵀ`

ဟု ရေးနိုင်သည်။

- `U` — `m × m` orthogonal matrix; column များကို **left singular vectors** ဟုခေါ်သည်
- `Σ` — `m × n` diagonal; diagonal တွင် **singular values** `σ₁ ≥ σ₂ ≥ … ≥ 0`
- `V` — `n × n` orthogonal matrix; column များကို **right singular vectors** ဟုခေါ်သည်

**PCA နှင့် ဆက်စပ်မှု** — Mean-centered `Xc` ကို SVD လုပ်လျှင် `V` ၏ column များသည် PC များ ပင် ဖြစ်ပြီး
`σ_k² / (n − 1)` သည် `λ_k` ဖြစ်သည်။ ထို့ကြောင့် PCA ကို `eig(XcᵀXc)` ဖြင့်လည်းကောင်း၊ `svd(Xc)` ဖြင့်လည်းကောင်း
တွက်နိုင်သည်။ ဒုတိယနည်းသည် numerical အရ ပိုတည်ငြိမ်သည် (အထူးသဖြင့် `d` ကြီးလျှင်)။

**Low-rank approximation (Eckart–Young)** — ရှေ့ဆုံး `k` singular values နှင့် သက်ဆိုင်သည့် —

`A_k = σ₁ u₁ v₁ᵀ + … + σ_k u_k v_kᵀ`

သည် `A` ကို rank `k` matrix များထဲတွင် Frobenius norm အရ အနီးဆုံးဖြစ်စေသည်။ ကျန်သည့် error ၏ အရွယ်မှာ
`√(σ_{k+1}² + … + σ_r²)` ဖြစ်သည်။ ဥပမာ `A = [[3, 1], [1, 3]]` တွင် `σ = [4, 2]` ဖြစ်သဖြင့် rank-1 approximation
၏ error သည် `σ₂ = 2` ဖြစ်သည်။

**Figure 3 — SVD ၏ အဓိပ္ပာယ်**

```mermaid
flowchart LR
  A["A — m × n"] --> R["Vᵀ — n × n<br/>rotate in input space — PC များ"]
  R --> S["Σ — m × n<br/>scale each axis by σ_i"]
  S --> U["U — m × m<br/>rotate in output space"]
  S --> K["keep top k — A ≈ A_k"]
```

**ပုံရှင်းလင်းချက် (Figure 3):** SVD သည် အဆင့်သုံးဆင့်ဖြင့် matrix တစ်ခုကို ဖော်ပြသည် — ပထမ `Vᵀ` သည် input space ကို
လှည့်ပေးသည် (ထို column များသည် PCA ၏ principal directions များ ဖြစ်သည်)။ ထို့နောက် `Σ` သည် axis တစ်ခုချင်းစီကို
singular value များဖြင့် ဆွဲဆန့်/ကျုံ့သည်။ နောက်ဆုံး `U` သည် output space ကို လှည့်ပေးသည်။ Singular value များ
အလွန်ငယ်သွားလျှင် ထို axis များကို ဖြတ်ပစ်ခြင်းဖြင့် matrix ကို rank `k` ဖြင့် အနီးစပ်ဆုံး ကိုယ်စားပြုနိုင်သည်။

### ML တွင် အသုံးချခြင်း

- **Dimensionality reduction** — feature ၁၀၀၀ မှ ၅၀ သို့ ကျုံ့ပြီး training မြန်စေသည်။
- **Visualization** — 2D/3D သို့ ဆွဲချ၍ data ၏ ဖွဲ့စည်းပုံကို မြင်နိုင်သည်။
- **Whitening** — PC များ၏ variance ကို 1 ဖြစ်အောင် ချိန်ညှိခြင်း — training ကို မြန်စေသည်။
- **Compression** — ပုံများ၊ embedding များကို rank `k` ဖြင့် သိမ်းဆည်းခြင်း။
- **Noise reduction** — ငယ်သော singular value များသည် noise အဖြစ် များသောအားဖြင့် သတ်မှတ်နိုင်သည်။
- **LoRA** — weight matrix ၏ update ကို rank `r` matrix နှစ်ခုဖြင့် ကိုယ်စားပြုခြင်း။
- **Spectral clustering** — similarity graph ၏ Laplacian ၏ eigenvector များကို cluster အမှတ်အသားအဖြစ် သုံးခြင်း။

## နည်းလမ်း နှိုင်းယှဉ်ချက်

| နည်းလမ်း | ဘာကို decompose လုပ်သနည်း | ရသည့်အရာ | မှတ်ချက် |
|---|---|---|---|
| PCA (covariance eigen) | `C = XcᵀXc / (n−1)` | eigenvector = PC၊ eigenvalue = variance | `d` ငယ်လျှင် သင့် |
| SVD (centered) | `Xc = U Σ Vᵀ` | `V` = PC၊ `σ²/(n−1)` = eigenvalue | numerical အရ ပိုတည်ငြိမ် |
| SVD (raw, not centered) | `X = U Σ Vᵀ` | `V` = PC မဟုတ်၊ mean ပါဝင် | Mean ကို နုတ်ရန် မမေ့ရ |
| Low-rank approximation | `A ≈ A_k` | အနီးဆုံး rank-`k` matrix | error = ကျန် singular values |

## လက်တွေ့ဥပမာ

```python
import math
C = [[2.5, 1.5], [1.5, 1.5]]
tr = C[0][0] + C[1][1]
det = C[0][0] * C[1][1] - C[0][1] * C[1][0]
disc = math.sqrt(tr * tr - 4 * det)
l1, l2 = (tr + disc) / 2, (tr - disc) / 2
print("λ1, λ2 =", round(l1, 6), round(l2, 6))
print("variance kept by PC1 =", round(l1 / tr, 4))
```

Run ရလဒ် —

```
λ1, λ2 = 3.581139 0.418861
variance kept by PC1 = 0.8953
```

လိုင်းတိုင်း၏ တာဝန် — `tr` သည် `trace(C) = 4` ဖြစ်ပြီး စုစုပေါင်း variance ဖြစ်သည်။ `det` သည် `2.5 × 1.5 − 1.5² = 1.5` ဖြစ်သည်။
`disc` သည် `√(16 − 6) ≈ 3.1623` ဖြစ်သဖြင့် `λ₁ = 3.581139`, `λ₂ = 0.418861` ရသည်။ `l1 / tr` သည်
PC1 တစ်ခုတည်းက ထိန်းထားသည့် variance အချိုး `0.8953` ဖြစ်သည်။ ဆိုသည်မှာ ကိန်းတစ်ခုတည်းဖြင့် data ၏
၈၉.၅% ကို ကိုယ်စားပြုနိုင်သည်။

## သတိထားရမည့်အချက်များ

- **Mean centering ကို မမေ့ပါနှင့်** — PCA သည် variance အပေါ်တွင် အခြေခံသဖြင့် data ကို ဗဟိုချက်ရွှေ့ရမည်။
  မလုပ်လျှင် PC1 သည် mean ၏ ဦးတည်ချက်ကို ညွှန်သွားနိုင်သည်။
- **Scale (unit) ကို ချိန်ညှိပါ** — feature တစ်ခုက cm၊ တစ်ခုက km ဖြစ်လျှင် variance ကြီးသည့် feature က PC ကို
  လွှမ်းမိုးနိုင်သည်။ Standardize (mean 0, std 1) လုပ်ပြီးမှ PCA လုပ်ခြင်းသည် များသောအားဖြင့် သင့်သည်။
- **Covariance တွင် `n − 1`** — နမူနာ covariance ကို `n − 1` ဖြင့် စားသည်။ `n` ဖြင့် စားလျှင် နည်းနည်း ငယ်သွားသည်။
  `n` ကြီးလျှင် ကွာခြားချက် မသိမသာ ဖြစ်သွားသော်လည်း formula ကို တိကျစွာ သုံးရမည်။
- **Eigenvector ၏ အမှတ်အသား (sign) မတည်ငြိမ်ပါ** — `v` နှင့် `−v` သည် နှစ်ခုလုံး PC ဖြစ်သည်။ Run တစ်ခုနှင့်တစ်ခု
  လက္ခဏာ ပြောင်းနိုင်သဖြင့် graph များတွင် "ဘယ်ဘက်/ညာဘက်" ကို ဂရုပြုရသည်။
- **PCA သည် linear နှင့် unsupervised** ဖြစ်သည် — မျဉ်းကွေးဖွဲ့စည်းပုံ (manifold) များကို မဖမ်းနိုင်ပါ။
  Label ကို မသုံးသဖြင့် variance အများဆုံးဦးတည်ချက်သည် classification အတွက် အကောင်းဆုံးဦးတည်ချက်
  မဟုတ်နိုင်ပါ။
- **Outlier များကို ဂရုပြုပါ** — Variance သည် square ဖြစ်သဖြင့် outlier တစ်ခုက PC များကို များစွာ လှည့်နိုင်သည်။
- **Explained variance ကို component အရေအတွက် ရွေးရန် သုံးသောအခါ** — ၉၅% ကျခြင်းသည် heuristic တစ်ခုသာ ဖြစ်သည်။
  Downstream task ပေါ်တွင် မူတည်သည်။
- **PCA ≠ feature selection** — PC များသည် feature များ၏ linear combination များဖြစ်ပြီး မူလ feature တစ်ခုချင်းစီ
  မဟုတ်ပါ။

## မိမိကိုယ်ကို စစ်ဆေးခြင်း

**မေးခွန်း ၁။** `C = [[4, 0], [0, 1]]` အတွက် PC1 နှင့် explained variance ratio ကို ရှာပါ။
**အဖြေ။** `C` သည် diagonal ဖြစ်သဖြင့် eigenvector များသည် axis များပင် ဖြစ်သည်။ `λ₁ = 4` (x-axis)၊ `λ₂ = 1` (y-axis)။
PC1 သည် x-axis ဖြစ်ပြီး ratio = `4 / 5 = 0.8` ဖြစ်သည်။

**မေးခွန်း ၂။** `trace(C) = 10` ဖြစ်ပြီး `λ₁ = 7` ဖြစ်လျှင် ကျန် eigenvalue များ၏ ပေါင်းလဒ်ကို ရှာပါ။
**အဖြေ။** Eigenvalue များ၏ ပေါင်းလဒ်သည် trace ဖြစ်သဖြင့် ကျန်သည် `3` ဖြစ်သည်။

**မေးခွန်း ၃။** `A = [[3, 1], [1, 3]]` ၏ singular values များကို ရှာပါ။
**အဖြေ။** `AᵀA = A² = [[10, 6], [6, 10]]` ၏ eigenvalue များသည် 16 နှင့် 4 ဖြစ်သဖြင့် singular values များသည်
`√16 = 4` နှင့် `√4 = 2` ဖြစ်သည်။

**မေးခွန်း ၄။** `A = [[3, 1], [1, 3]]` ကို rank-1 ဖြင့် အနီးစပ်ဆုံး ကိုယ်စားပြုလျှင် error သည် မည်မျှနည်း။
**အဖြေ။** Eckart–Young အရ error သည် ဖြတ်ပစ်သည့် singular value `σ₂ = 2` ဖြစ်သည်။

## Technical review notes

- သမိုင်းအချက်များ — Euler/d'Alembert ၏ vibrating string modes (1740s–1750s)၊ Cauchy 1829 (symmetric matrix ၏
  real eigenvalues)၊ Sylvester ၏ "eigenvalue" (1850 ဝန်းကျင်)၊ Cayley 1858၊ Beltrami 1873 နှင့် Jordan 1874 (SVD)၊
  Pearson 1901 (principal axes)၊ Hotelling 1933 (PCA)၊ Eckart & Young 1936 (low-rank approximation)၊
  Karhunen 1947 / Loève 1947–48 (KL expansion)၊ Turk & Pentland 1991 (eigenfaces) တို့ကို စစ်ဆေးထားသည်။
  "eigen" ဟူသော စကားလုံးကို Sylvester က သုံးခဲ့သည်ဟု ယေဘုယျအားဖြင့် လက်ခံထားသော်လည်း အသုံးပြုမှု
  အသေးစိတ်ကို စာတမ်းမူအရ ထပ်စစ်နိုင်သည်။
- ဥပမာကိန်းများ — `C = [[2.5, 1.5], [1.5, 1.5]]` အတွက် `λ = 3.581138830, 0.418861170`၊ `v₁ = [0.811242, 0.584710]`၊
  explained variance `0.8953`၊ `A = [[3,1],[1,3]]` ၏ `σ = [4, 2]`၊ rank-1 error `2` တို့ကို `python3` ဖြင့်
  run ၍ စစ်ထားသည်။
- Lab ၏ `power_iteration` သည် 2×2 symmetric matrix များအတွက် `v ← A v / ‖A v‖` ကို ၂၀၀ ကြိမ်
  လုပ်ပြီး eigenvalue ကို `vᵀ A v` ဖြင့် ရသည်။ `svd_rank_one` သည် `A = u vᵀ` အတွက် `AᵀA` ပေါ်တွင်
  power iteration လုပ်ကာ singular value တစ်ခုတည်းသာ ရှိကြောင်း စစ်သည်။
- Lab output နှင့် demo output များသည် `python3` ဖြင့် run ၍ ရသည့် တကယ် ရလဒ်များ ဖြစ်သည်။
