# Module 05 — Structure & PCA: ဖွဲ့စည်းပုံနှင့် အဓိကလမ်းကြောင်း

![pca axes](../../images/ch05_pca_axes.svg)

*Figure — ကျောင်းသားများ၏ စာမေးပွဲ မှတ်နှစ်ခု data cloud နှင့် principal axes နှစ်ခု။ PC1 သည် variance အများဆုံးလမ်းကြောင်း ဖြစ်သည်။*

## ဇာတ်လမ်းအစ

ကျောင်းတစ်ခုတွင် ကျောင်းသား ၁၀၀ ဦးကို သင်္ချာနှင့် ရူပဗေဒ စာမေးပွဲ နှစ်ခု ဖြေဆိုစေသည်။ မှတ်များကို graph ပေါ်တွင်
point တစ်ခုချင်းစီ အဖြစ် ရေးကြည့်လျှင် အနှံ့အပြား မဟုတ်ဘဲ ထောင့်ဖြတ်လမ်းကြောင်းတစ်လျှောက် ရှည်လျားစွာ
ပြန့်နေသော "တိမ်တိုက်" ပုံစံ ဖြစ်နေသည်ကို တွေ့ရသည်။ သင်္ချာမှတ်မြင့်သူသည် ရူပဗေဒမှတ်လည်း မြင့်တတ်သည်။

ဆရာတစ်ဦးက မေးသည် — ကျောင်းသားတိုင်း၏ စွမ်းရည်ကို ကိန်းတစ်ခုတည်းဖြင့် ဖော်ပြလိုလျှင် မည်သည့်ကိန်းကို
ရွေးချယ်မည်နည်း။ အဖြေမှာ "သင်္ချာမှတ်" သို့မဟုတ် "ရူပဗေဒမှတ်" မဟုတ်ဘဲ ထို နှစ်ခုလုံးပါဝင်ပြီး data ကို
အများဆုံး ကွဲပြားစေသည့် ဦးတည်ချက်တစ်ခု ဖြစ်သည် — ထို ဦးတည်ချက်ကို **ပထမ principal component (PC1)** ဟု
ခေါ်သည်။ ၎င်းသည် data cloud ကို အရှည်ဆုံးအလျားအတိုင်း ဖြတ်သည့် လမ်းကြောင်း ဖြစ်သည်။

ဤအကြံကို ယေဘုယျပုံစံသို့ တင်လျှင် **PCA (Principal Component Analysis)** ဖြစ်သည်။ မျက်နှာဓာတ်ပုံ ၁၀၀၀၀ ပုံကို
pixel ၁၀၀၀၀ ခုမှ component ၅၀ ခုသို့ ကျုံ့ခြင်း၊ embedding ၁၅၃၆ dimension ကို 2D သို့ ဆွဲချ၍ graph ရေးခြင်း၊
latent space အတွင်းရှိ feature များ၏ ဆက်စပ်မှုကို ဖော်ထုတ်ခြင်း — အားလုံးသည် eigenvector နှင့်
eigen-decomposition ကို သုံးသည်။ ဤ module တွင် covariance matrix မှစ၍ PCA နှင့် SVD ကို ကိုယ်တိုင် တည်ဆောက်သည်။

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

**Euler နှင့် d'Alembert (1740s–1750s)** — ကြိုးတစ်ချောင်း (vibrating string) ၏ တုန်ခါမှုပုံစံများကို
လေ့လာရာတွင် "ပုံစံ (mode) တစ်ခုစီသည် သင်္ချာတွင် ကိုယ်ပိုင်တန်ဖိုးတစ်ခုနှင့် သက်ဆိုင်သည်" ဟူသော အကြံ ပေါ်လာသည်။
ယနေ့ eigenfunction ဟု ခေါ်သည့် ထို အကြံသည် eigenvalue ၏ အစ ဖြစ်သည်။

**Augustin-Louis Cauchy (1829)** — symmetric matrix ၏ eigenvalues များသည် ကိန်းမှန်ဖြစ်ကြောင်းနှင့်
eigenvectors များသည် orthogonal ဖြစ်ကြောင်းကို သက်သေပြခဲ့သည်။ ထို ရလဒ်သည် covariance matrix ကဲ့သို့သော
symmetric matrix များတွင် အဓိက အခန်းကဏ္ဍ ပါဝင်သည်။

**James Joseph Sylvester (1850) နှင့် Arthur Cayley (1858)** — "eigenvalue" ဟု ခေါ်သည့် အကြံ (eigen = ကိုယ်ပိုင်၊
ဂျာမန်စကားလုံး) ကို Sylvester က သုံးခဲ့ပြီး Cayley က matrix ၏ အက္ခရာသင်္ချာကို တည်ဆောက်ခဲ့သည်။

**Eugenio Beltrami (1873) နှင့် Camille Jordan (1874)** — matrix တစ်ခုကို $U \Sigma V^{T}$ ပုံစံဖြင့် ရေးခြင်း (SVD) ကို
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

### Intuitive Explanation — အရိပ်နှင့် ကင်မရာထောင့် ဥပမာ

PCA ကို နားလည်ရန် အလွယ်ကူဆုံး ဥပမာမှာ **အရိပ်** ဖြစ်သည်။ လက်တစ်ဖက်ကို မီးအလင်းရှေ့တွင် ထား၍
နံရံပေါ်သို့ အရိပ်ချကြည့်ပါ။ လက်ကို လှည့်လိုက်တိုင်း အရိပ်၏ ပုံစံ ပြောင်းသွားသည် — အချို့ထောင့်များတွင်
လက်ချောင်းများ ခွဲခြားမြင်ရပြီး၊ အချို့ထောင့်များတွင် လက်တစ်ဖက်လုံးသည် အစက်အပြောက်တစ်ခုအဖြစ် ကျုံ့သွားသည်။
အရိပ်သည် dimension တစ်ခု လျော့သွားသော်လည်း "မည်သည့်ထောင့်မှ ကြည့်သနည်း" ဆိုသည့်အချက်က အချက်အလက်
မည်မျှ ကျန်ရှိမည်ကို ဆုံးဖြတ်သည်။ PCA သည် data အတွက် **အကောင်းဆုံး ကင်မရာထောင့်** ကို ရှာသည့် နည်း ဖြစ်သည် —
ထောင့်မှန်ကျသော ဦးတည်ချက်များထဲမှ data ၏ ပုံစံကို အများဆုံး ထိန်းသိမ်းနိုင်သည့် ဦးတည်ချက်ကို ရွေးခြင်း ဖြစ်သည်။

ဇာတ်လမ်းအစ၏ ကျောင်းသားမှတ်များကို ပြန်ကြည့်ပါ။ သင်္ချာမှတ်နှင့် ရူပဗေဒမှတ်သည် အတူတက် အတူကျ ဖြစ်နေသဖြင့်
point များသည် ထောင့်ဖြတ်မျဉ်းတစ်လျှောက် စီနေသည်။ ထို မျဉ်းတစ်လျှောက်တွင် "ယေဘုယျ စွမ်းရည်" ဟု အဓိပ္ပာယ်ဖွင့်နိုင်သော
ဦးတည်ချက်တစ်ခု ရှိသည် — ကျောင်းသားအများစု၏ ကွာခြားချက်သည် ထို ဦးတည်ချက်ပေါ်တွင် ရှိသည်။ ထို ဦးတည်ချက်နှင့်
ထောင့်မှန်ကျသော ဒုတိယဦးတည်ချက်ပေါ်တွင်မူ ကွာခြားချက် အနည်းငယ်သာ ကျန်သည် — ဥပမာ သင်္ချာသာ ထူးချွန်သူနှင့်
ရူပဗေဒသာ ထူးချွန်သူ၏ ကွာခြားချက်။ ထို့ကြောင့် ကိန်းနှစ်ခုအစား ပထမဦးတည်ချက်ပေါ်ရှိ ကိန်းတစ်ခုတည်းဖြင့်
ကျောင်းသားတိုင်းကို အနီးစပ်ဆုံး ကိုယ်စားပြုနိုင်သည်။ ဤသည်မှာ dimensionality reduction ၏ အနှစ်သာရ ဖြစ်သည်။

**Covariance matrix** ကို data cloud ၏ "ပုံသဏ္ဌာန် အကျဉ်းချုပ်" ဟု မြင်ပါ။ Diagonal ပေါ်ရှိ ကိန်းများသည်
feature တစ်ခုချင်းစီ မည်မျှ ပြန့်ကွဲနေသည် (variance) ကို ဆိုပြီး၊ off-diagonal ကိန်းများသည် feature နှစ်ခု
မည်မျှ အတူပြောင်းလဲသည် (covariance) ကို ဆိုသည်။ Covariance ကြီးလျှင် cloud သည် စောင်းနေသည်၊ သုညနီးလျှင်
cloud သည် ဝိုင်းနေသည်။ ထို အကျဉ်းချုပ် matrix ထဲမှ "အဓိကဦးတည်ချက်" များကို ထုတ်ယူခြင်းသည် PCA ဖြစ်သည်။

**Eigenvector** ကို "matrix က ဦးတည်ချက် မပြောင်းဘဲ ဆွဲဆန့်သည့် လမ်းကြောင်း" ဟု မှတ်ပါ။ Matrix တစ်ခုသည်
များသောအားဖြင့် vector များကို လှည့်ပစ်တတ်သော်လည်း အချို့သော ဦးတည်ချက်များသည် လှည့်ခြင်း မခံရဘဲ
အလျားသာ ပြောင်းသည် — ထို ဦးတည်ချက်များသည် eigenvector များ ဖြစ်ပြီး ဆွဲဆန့်သည့် ဆတိုးကိန်းသည် eigenvalue ဖြစ်သည်။
Covariance matrix ၏ eigenvector များသည် data cloud ၏ သဘာဝ ဝင်ရိုးများ ဖြစ်သည်။

**SVD** ကိုမူ "မည်သည့် matrix မဆို လှည့်ခြင်း — ဆွဲဆန့်ခြင်း — ထပ်လှည့်ခြင်း သုံးဆင့်ဖြင့် ဖွဲ့ထားသည်" ဟု မြင်ပါ။
ဆွဲဆန့်သည့် ပမာဏ (singular values) များထဲမှ ကြီးသောအရာများကို ထား၍ ငယ်သောအရာများကို ဖြတ်ပစ်လျှင်
matrix ကို သေးငယ်သော ပုံစံဖြင့် အနီးစပ်ဆုံး သိမ်းဆည်းနိုင်သည် — ဓာတ်ပုံ compression၊ embedding ကျုံ့ခြင်း၊
LoRA တို့၏ အခြေခံ အကြံ ဖြစ်သည်။

### Visual Explanation — ပုံများဖြင့် ကြည့်ခြင်း

အထက်ပါ plate ပုံ (`images/ch05_pca_axes.svg`) တွင် အပြာရောင် point များသည် ကျောင်းသားများ၏
စာမေးပွဲ မှတ်နှစ်ခု data cloud ဖြစ်သည်။ Point များသည် ဘယ်အောက်မှ ညာအထက်သို့ ထောင့်ဖြတ်လမ်းကြောင်းတစ်လျှောက်
ရှည်လျားစွာ ပြန့်နေသည်ကို မြင်နိုင်သည်။ ခရမ်းရောင် မြှားသည် **PC₁** — variance အများဆုံး ဦးတည်ချက် — ဖြစ်ပြီး
cloud ၏ အရှည်ဆုံး ဝင်ရိုးအတိုင်း ညွှန်နေသည်။ လိမ္မော်ရောင် မျဉ်းတိုသည် **PC₂** ဖြစ်ပြီး PC₁ နှင့် ထောင့်မှန်ကျသည်
(PC₂ ⊥ PC₁)။ ထို ဦးတည်ချက်ပေါ်တွင် point များ၏ ပြန့်ကွဲမှုသည် များစွာ ငယ်သည်ကို မြင်နိုင်သည်။
ပုံ၏ အောက်ခြေစာကြောင်းက လုပ်ငန်းစဉ် လေးဆင့်ကို အကျဉ်းချုပ်ထားသည် — (၁) data ကို mean တွင် ဗဟိုချက်ရွှေ့ခြင်း၊
(၂) covariance တွက်ခြင်း၊ (၃) eigenvector ရှာခြင်း၊ (၄) projection ချခြင်း။ ခေါင်းစဉ်အောက်ရှိ စာကြောင်းက
အနှစ်သာရကို ဖော်ပြသည် — မှန်ကန်သော ထောင့်မှ ကြည့်လျှင် တိမ်တိုက်သည် မျဉ်းတစ်ကြောင်း ဖြစ်သွားသည်။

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
တွက်၍ eigen-decomposition လုပ်သည်။ Eigenvalue များကို အကြီးမှ အငယ်သို့ စီပြီး ရှေ့ဆုံး $k$ ခုကို ရွေးသည်။
Data များကို ထို eigenvector များပေါ်သို့ project လျှင် $k$ dimension ရှိသော score $Z$ ရသည်။
ထို $Z$ မှ data ကို ပြန်တည်ဆောက်လျှင် $k$ component ဖြင့် ကိုယ်စားပြုနိုင်သည့် အနီးစပ်ဆုံး ပုံစံ ရသည်။
မိမိဆုံးရှုံးသည့် အချက်အလက်ပမာဏကို explained variance ratio ဖြင့် တိုင်းသည်။

**Figure 3 — SVD ၏ အဓိပ္ပာယ်**

```mermaid
flowchart LR
  A["A — m × n"] --> R["Vᵀ — n × n<br/>rotate in input space — PC များ"]
  R --> S["Σ — m × n<br/>scale each axis by σ_i"]
  S --> U["U — m × m<br/>rotate in output space"]
  S --> K["keep top k — A ≈ A_k"]
```

**ပုံရှင်းလင်းချက် (Figure 3):** SVD သည် အဆင့်သုံးဆင့်ဖြင့် matrix တစ်ခုကို ဖော်ပြသည် — ပထမ $V^{T}$ သည် input space ကို
လှည့်ပေးသည် (ထို column များသည် PCA ၏ principal directions များ ဖြစ်သည်)။ ထို့နောက် $\Sigma$ သည် axis တစ်ခုချင်းစီကို
singular value များဖြင့် ဆွဲဆန့်/ကျုံ့သည်။ နောက်ဆုံး $U$ သည် output space ကို လှည့်ပေးသည်။ Singular value များ
အလွန်ငယ်သွားလျှင် ထို axis များကို ဖြတ်ပစ်ခြင်းဖြင့် matrix ကို rank $k$ ဖြင့် အနီးစပ်ဆုံး ကိုယ်စားပြုနိုင်သည်။

### Mathematical Foundation — သင်္ချာအခြေခံ

#### Data matrix နှင့် covariance matrix

Data တွင် နမူနာ $n$ ခု၊ feature $d$ ခု ရှိလျှင် $X$ သည် $n \times  d$ matrix ဖြစ်သည်။ Row တစ်ခုစီသည် နမူနာတစ်ခု၊
column တစ်ခုစီသည် feature တစ်ခု ဖြစ်သည်။ ဥပမာ ကျောင်းသား ၅ ဦး၏ သင်္ချာ/ရူပဗေဒ မှတ်များမှာ —

```
X = [[1, 2],
     [2, 4],
     [3, 5],
     [4, 4],
     [5, 5]]
```

**Mean centering** — column တိုင်း၏ mean ကို နုတ်သည်။ $\bar{x} = 3$, $\bar{y} = 4$ ဖြစ်သဖြင့် ဗဟိုချက်ရွှေ့ထားသော matrix သည် —

```
Xc = [[−2, −2],
      [−1,  0],
      [ 0,  1],
      [ 1,  0],
      [ 2,  1]]
```

**Covariance matrix** — $C = Xc^{T} Xc / (n - 1)$ ဖြစ်သည်။ $2\times 2$ matrix တစ်ခုအတွက် —

$$C = [[\operatorname{var}(x), \operatorname{cov}(x, y)], [\operatorname{cov}(x, y), \operatorname{var}(y)]] = [[2.5, 1.5], [1.5, 1.5]]$$

- Diagonal သည် feature တစ်ခုချင်းစီ၏ variance ဖြစ်သည်။ $\operatorname{var}(x) = 10/4 = 2.5$, $\operatorname{var}(y) = 6/4 = 1.5$။
- Off-diagonal $\operatorname{cov}(x, y) = 6/4 = 1.5$ သည် feature နှစ်ခု တွဲဖက်ပြောင်းလဲမှုကို ပြသည်။
- $C$ သည် **symmetric** ဖြစ်သည် ($C = C^{T}$)။ ထို့ကြောင့် ၎င်း၏ eigenvalue များသည် ကိန်းမှန်ဖြစ်ပြီး eigenvectors များသည်
  orthogonal ဖြစ်သည်။
- $\operatorname{trace}(C) = 2.5 + 1.5 = 4$ သည် စုစုပေါင်း variance ဖြစ်သည်။

#### Eigenvector နှင့် eigenvalue

Matrix $A$ အတွက် $A v = \lambda v$ ဖြစ်သည့် သုညမဟုတ်သော vector $v$ ကို **eigenvector** ဟုခေါ်ပြီး $\lambda$ ကို
**eigenvalue** ဟုခေါ်သည်။ အဓိပ္ပာယ်မှာ — matrix $A$ သည် $v$ ၏ ဦးတည်ချက်ကို မပြောင်းလဲစေဘဲ အလျားကိုသာ
$\lambda$ ဆ ဆွဲဆန့် သို့မဟုတ် ကျုံ့စေသည်။

$2\times 2$ symmetric matrix $A = [[a, b], [b, d]]$ အတွက် eigenvalue များကို ပုံမှန် quadratic equation ဖြင့် ရသည် —

$$\lambda = (a + d \pm  \sqrt{(a + d)^{2} - 4(ad - b^{2})}) / 2$$

ကျွန်ုပ်တို့၏ covariance matrix `[[2.5, 1.5], [1.5, 1.5]]` အတွက် $\operatorname{trace} = 4$, $\det = 1.5$ ဖြစ်သဖြင့် —

$\lambda = (4 \pm  \sqrt{16 - 6}) / 2 = (4 \pm  3.1623) / 2$ → $\lambda_{1} \approx  3.5811$, $\lambda_{2} \approx  0.4189$

$\lambda_{1}$ အတွက် eigenvector သည် $v_{1} \approx  [0.8112, 0.5847]$ ဖြစ်သည်။ ၎င်းသည် data cloud သည် အလျားအရှည်ဆုံး
ပြန့်နေသည့် ဦးတည်ချက် ဖြစ်သည်။ $\lambda_{2}$ အတွက် eigenvector $v_{2} \approx  [-0.5847, 0.8112]$ သည် $v_{1}$ နှင့် ထောင့်မှန်ကျသည်။

**Power iteration** — အကြီးဆုံး eigenpair ကို ရှာသည့် နည်းမှာ ရိုးရှင်းသည်။ မည်သည့် vector $v$ မှစ၍
ထပ်ခါတလဲ $w = A v$, $v = w / \| w\|$ ကို လုပ်သည်။ $v$ သည် အကြီးဆုံး eigenvalue ၏ eigenvector သို့ ရောက်သွားပြီး
$\lambda \approx  v^{T} A v$ ဖြစ်သည်။ ဤနည်းသည် PageRank နှင့် spectral clustering များ၏ အခြေခံ ဖြစ်သည်။

#### PCA — variance အများဆုံးဦးတည်ချက်

Unit vector $u$ ($\| u\|  = 1$) တစ်လျှောက် data များကို project လုပ်လျှင် ရသည့် variance သည် —

$$\operatorname{Var}(projection) = u^{T} C u$$

ဤတန်ဖိုးကို $\| u\|  = 1$ ဖြစ်သည့် အခြေအနေတွင် အများဆုံးဖြစ်စေသည့် $u$ သည် $C$ ၏ အကြီးဆုံး eigenvalue ၏
eigenvector ပင် ဖြစ်သည်။ ထို့ကြောင့် **PCA သည် covariance matrix ၏ eigen-decomposition** ဖြစ်သည်။

- $\operatorname{PC1}$ = $C$ ၏ အကြီးဆုံး eigenvalue ၏ eigenvector — variance အများဆုံး ဦးတည်ချက်
- $\operatorname{PC2}$ = ဒုတိယအကြီးဆုံး eigenvalue ၏ eigenvector — PC1 နှင့် ထောင့်မှန်ကျသော နောက်ထပ် variance အများဆုံးဦးတည်ချက်
- $\lambda_k$ = PC $k$ တစ်လျှောက် variance
- **Explained variance ratio** = $\lambda_k / \sum  \lambda_i$ — component တစ်ခုက စုစုပေါင်း variance ၏ မည်မျှကို ထိန်းထားသည်ကို ပြသည်။

ကျွန်ုပ်တို့၏ ဥပမာတွင် $\lambda_{1} / (\lambda_{1} + \lambda_{2}) = 3.5811 / 4 = 0.8953$ ဖြစ်သဖြင့် PC1 တစ်ခုတည်းက
စုစုပေါင်း variance ၏ ၈၉.၅% ကို ထိန်းထားသည်။ ဆိုသည်မှာ data ၏ အချက်အလက်၏ ၈၉.၅% ကို ကိန်းတစ်ခုတည်းဖြင့်
ကိုယ်စားပြုနိုင်သည်။

#### SVD — $A = U \Sigma V^{T}$

မည်သည့် $m \times  n$ matrix $A$ ကိုမဆို —

$$A = U \Sigma V^{T}$$

ဟု ရေးနိုင်သည်။

- $U$ — $m \times  m$ orthogonal matrix; column များကို **left singular vectors** ဟုခေါ်သည်
- $\Sigma$ — $m \times  n$ diagonal; diagonal တွင် **singular values** $\sigma_{1} \ge  \sigma_{2} \ge  \dots  \ge  0$
- $V$ — $n \times  n$ orthogonal matrix; column များကို **right singular vectors** ဟုခေါ်သည်

**PCA နှင့် ဆက်စပ်မှု** — Mean-centered $Xc$ ကို SVD လုပ်လျှင် $V$ ၏ column များသည် PC များ ပင် ဖြစ်ပြီး
$\sigma_k^{2} / (n - 1)$ သည် $\lambda_k$ ဖြစ်သည်။ ထို့ကြောင့် PCA ကို $\operatorname{eig}(Xc^{T}Xc)$ ဖြင့်လည်းကောင်း၊ $\operatorname{svd}(Xc)$ ဖြင့်လည်းကောင်း
တွက်နိုင်သည်။ ဒုတိယနည်းသည် numerical အရ ပိုတည်ငြိမ်သည် (အထူးသဖြင့် $d$ ကြီးလျှင်)။

**Low-rank approximation (Eckart–Young)** — ရှေ့ဆုံး $k$ singular values နှင့် သက်ဆိုင်သည့် —

$$A_k = \sigma_{1} u_{1} v_{1}^{T} + \dots  + \sigma_k u_k v_k^{T}$$

သည် $A$ ကို rank $k$ matrix များထဲတွင် Frobenius norm အရ အနီးဆုံးဖြစ်စေသည်။ ကျန်သည့် error ၏ အရွယ်မှာ
$\sqrt{\sigma_{k+1}^{2} + \dots  + \sigma_r^{2}}$ ဖြစ်သည်။ ဥပမာ $A = [[3, 1], [1, 3]]$ တွင် $\sigma = [4, 2]$ ဖြစ်သဖြင့် rank-1 approximation
၏ error သည် $\sigma_{2} = 2$ ဖြစ်သည်။

#### ML တွင် အသုံးချခြင်း

- **Dimensionality reduction** — feature ၁၀၀၀ မှ ၅၀ သို့ ကျုံ့ပြီး training မြန်စေသည်။
- **Visualization** — 2D/3D သို့ ဆွဲချ၍ data ၏ ဖွဲ့စည်းပုံကို မြင်နိုင်သည်။
- **Whitening** — PC များ၏ variance ကို 1 ဖြစ်အောင် ချိန်ညှိခြင်း — training ကို မြန်စေသည်။
- **Compression** — ပုံများ၊ embedding များကို rank $k$ ဖြင့် သိမ်းဆည်းခြင်း။
- **Noise reduction** — ငယ်သော singular value များသည် noise အဖြစ် များသောအားဖြင့် သတ်မှတ်နိုင်သည်။
- **LoRA** — weight matrix ၏ update ကို rank $r$ matrix နှစ်ခုဖြင့် ကိုယ်စားပြုခြင်း။
- **Spectral clustering** — similarity graph ၏ Laplacian ၏ eigenvector များကို cluster အမှတ်အသားအဖြစ် သုံးခြင်း။

### Step-by-Step Examples — ကိန်းများဖြင့် လက်တွေ့တွက်ခြင်း

အောက်ပါ ဥပမာများ၏ ကိန်းများအားလုံးကို `python3` ဖြင့် run ၍ စစ်ဆေးထားသည်။ ဥပမာ ၁၊ ၃၊ ၄ တို့သည်
lab ၏ exercise များနှင့် တိုက်ရိုက် ကိုက်ညီပြီး ဥပမာ ၂ သည် အထက်ပါ ကျောင်းသား ၅ ဦး ဥပမာကို ဆက်လက် တွက်ပြသည်။

**ဥပမာ ၁ — Mean centering နှင့် covariance matrix (lab ၏ data)**

Lab တွင် သုံးသော data မှာ `(1, 2), (3, 4), (5, 7), (7, 8)` ဖြစ်သည် ($n = 4$)။

1. Mean များ — $\bar{x} = (1 + 3 + 5 + 7) / 4 = 16 / 4 = 4$၊ $\bar{y} = (2 + 4 + 7 + 8) / 4 = 21 / 4 = 5.25$။
2. Centering — row တိုင်းမှ mean ကို နုတ်လျှင် $Xc$ ၏ row များသည်
   $(-3, -3.25), (-1, -1.25), (1, 1.75), (3, 2.75)$ ဖြစ်သည်။
3. ပေါင်းလဒ်များ — $\sum (x - \bar{x})^{2} = 9 + 1 + 1 + 9 = 20$၊
   $\sum (y - \bar{y})^{2} = 10.5625 + 1.5625 + 3.0625 + 7.5625 = 22.75$၊
   $\sum (x - \bar{x})(y - \bar{y}) = 9.75 + 1.25 + 1.75 + 8.25 = 21$။
4. $n - 1 = 3$ ဖြင့် စားလျှင် — $\operatorname{var}(x) = 20/3 \approx  6.6667$၊ $\operatorname{var}(y) = 22.75/3 \approx  7.5833$၊
   $\operatorname{cov}(x, y) = 21/3 = 7$။ ထို့ကြောင့် $C = [[6.6667, 7], [7, 7.5833]]$ ဖြစ်သည်။
5. စစ်ဆေးခြင်း — $C$ သည် symmetric ဖြစ်ပြီး diagonal နှစ်ခုလုံး အပေါင်း ဖြစ်သည်။
   $\operatorname{trace}(C) = 6.6667 + 7.5833 = 14.25$ သည် စုစုပေါင်း variance ဖြစ်သည်။
   Correlation $= 7 / \sqrt{6.6667 \times  7.5833} \approx  0.984495$ ဖြစ်သဖြင့် feature နှစ်ခုသည် အလွန်အားကောင်းသော
   အပေါင်း ဆက်စပ်မှု ရှိသည် — cloud သည် မျဉ်းနီးပါး ဖြစ်နေသည်။

**ဥပမာ ၂ — ကျောင်းသား ၅ ဦး၏ covariance မှ eigenvalues နှင့် PC1 ရှာခြင်း**

အထက်ပါ $C = [[2.5, 1.5], [1.5, 1.5]]$ အတွက် quadratic formula ကို အဆင့်ဆင့် သုံးသည် —

1. $\operatorname{trace} = a + d = 2.5 + 1.5 = 4$
2. $\det = ad - b^{2} = 2.5 \times  1.5 - 1.5^{2} = 3.75 - 2.25 = 1.5$
3. Discriminant — $\sqrt{\operatorname{trace}^{2} - 4 \det} = \sqrt{16 - 6} = \sqrt{10} \approx  3.1623$
4. $\lambda_{1} = (4 + 3.1623) / 2 \approx  3.5811$၊ $\lambda_{2} = (4 - 3.1623) / 2 \approx  0.4189$
5. Eigenvector — $(C - \lambda_{1} I) v = 0$ မှ $v_{1} \propto  [b, \lambda_{1} - a] = [1.5, 1.0811]$ ရသည်။
   Normalize လုပ်လျှင် $v_{1} \approx  [0.8112, 0.5847]$ ဖြစ်သည်။ $v_{2} \approx  [-0.5847, 0.8112]$ သည် $v_{1}$ နှင့်
   ထောင့်မှန်ကျသည် (dot product $= 0$)။
6. စစ်ဆေးခြင်း — $C v_{1} \approx  [2.9052, 2.0939]$ ဖြစ်ပြီး $\lambda_{1} v_{1} \approx  [2.9052, 2.0939]$ နှင့် တူညီသည်။
   $A v = \lambda v$ မှန်ကန်သည်။
7. Explained variance ratio — $\lambda_{1} / (\lambda_{1} + \lambda_{2}) = 3.5811 / 4 \approx  0.8953$။ PC1 တစ်ခုတည်းက
   variance ၏ ၈၉.၅% ကို ထိန်းထားသည်။

**ဥပမာ ၃ — Power iteration ဖြင့် အကြီးဆုံး eigenpair ရှာခြင်း (lab exercise 2)**

$A = [[4, 1], [1, 3]]$၊ အစ vector $v = [1, 0]$။

1. ပထမ iteration — $A v = [4, 1]$၊ $\| A v\|  = \sqrt{17} \approx  4.1231$၊
   $v \leftarrow  [4/4.1231, 1/4.1231] \approx  [0.9701, 0.2425]$။ ဤအဆင့်တွင် $\lambda \approx  v^{T} A v \approx  4.4118$။
2. ဒုတိယ iteration — $A v \approx  [4.1231, 1.6977]$၊ norm $\approx  4.4590$၊
   $v \approx  [0.9247, 0.3808]$၊ $\lambda \approx  4.5592$။
3. တတိယ iteration — $v \approx  [0.8920, 0.4520]$၊ $\lambda \approx  4.6021$။ တစ်ဆင့်ချင်းတိုင်း $\lambda$ သည်
   အကြီးဆုံး eigenvalue သို့ ချဉ်းကပ်နေသည်ကို တွေ့ရသည်။
4. Iteration ၂၀၀ ပြည့်လျှင် — $\lambda \approx  4.618034$၊ $v \approx  [0.850651, 0.525731]$။
   Exact တန်ဖိုးမှာ $(7 + \sqrt{5}) / 2 \approx  4.618034$ ဖြစ်သဖြင့် ကိုက်ညီသည်။
5. Trace စစ်ဆေးခြင်း — $\lambda_{2} = (7 - \sqrt{5}) / 2 \approx  2.381966$ ဖြစ်ပြီး
   $\lambda_{1} + \lambda_{2} = 7 = \operatorname{trace}(A)$ ဖြစ်သည်။ $A v = \lambda v$ ကိုလည်း တိုက်ရိုက် စစ်ဆေးနိုင်သည်။

**ဥပမာ ၄ — Lab data ပေါ်တွင် PC1 ရှာ၍ project လုပ်ခြင်း (lab exercise 3)**

ဥပမာ ၁ ၏ $C = [[6.6667, 7], [7, 7.5833]]$ ပေါ်တွင် power iteration ကို သုံးသည် —

1. Iteration ၂၀၀ ပြီးလျှင် PC1 ဦးတည်ချက် $v \approx  [0.683617, 0.729841]$ ရသည်။
2. $\lambda_{1} = v^{T} C v \approx  14.139989$။ စုစုပေါင်း variance $= \operatorname{trace}(C) = 14.25$။
3. Explained variance ratio — $14.139989 / 14.25 \approx  0.9923$ ဖြစ်သဖြင့် PC1 တစ်ခုတည်းက
   variance ၏ ၉၉.၂၃% ကို ထိန်းထားသည်။ Correlation `0.984495` နှင့် ကိုက်ညီစွာ cloud သည်
   မျဉ်းနီးပါး ဖြစ်နေကြောင်း ထပ်မံ အတည်ပြုသည်။
4. Projection — centered point တစ်ခုချင်းစီ၏ score သည် $s = (x - \bar{x}) v_{1} + (y - \bar{y}) v_{2}$ ဖြစ်သည်။
   ပထမ point `(1, 2)` အတွက် $s_{1} = (-3)(0.683617) + (-3.25)(0.729841) \approx  -4.4228$။
   ကျန် score များမှာ $-1.5959, 1.9608, 4.0579$ ဖြစ်သည်။
5. စစ်ဆေးခြင်း — score များ၏ variance $\sum  s^{2} / (n - 1) \approx  14.139989$ သည် $\lambda_{1}$ နှင့် တူညီသည်။
   "PC1 တစ်လျှောက် variance သည် λ₁ ဖြစ်သည်" ဟူသော အဓိပ္ပာယ်ကို ကိန်းများဖြင့် တိုက်ရိုက် မြင်ရသည်။

**ဥပမာ ၅ — SVD နှင့် rank-1 approximation (Eckart–Young)**

$A = [[3, 1], [1, 3]]$ အတွက် —

1. $A^{T}A = [[10, 6], [6, 10]]$ (ဤ matrix သည် symmetric ဖြစ်သည်)။
2. $A^{T}A$ ၏ eigenvalues — $\operatorname{trace} = 20$, $\det = 100 - 36 = 64$ ဖြစ်သဖြင့်
   $(20 \pm  \sqrt{400 - 256}) / 2 = (20 \pm  12) / 2$ → `16` နှင့် `4`။
3. Singular values — $\sigma_{1} = \sqrt{16} = 4$၊ $\sigma_{2} = \sqrt{4} = 2$။
4. $\sigma_{1}$ ၏ singular vectors — $u_{1} = v_{1} = [1/\sqrt{2}, 1/\sqrt{2}] \approx  [0.7071, 0.7071]$။
5. Rank-1 approximation — $A_{1} = \sigma_{1} u_{1} v_{1}^{T} = 4 \times  [[0.5, 0.5], [0.5, 0.5]] = [[2, 2], [2, 2]]$။
6. Error — $A - A_{1} = [[1, -1], [-1, 1]]$ ဖြစ်သဖြင့် Frobenius error
   $= \sqrt{1 + 1 + 1 + 1} = 2 = \sigma_{2}$။ Eckart–Young theorem နှင့် တိကျစွာ ကိုက်ညီသည်။

Lab ၏ exercise 4 တွင်မူ rank-1 matrix ကိုယ်တိုင်ကို စစ်သည် — $u = [1, 2]$, $v = [3, 1]$ ဖြင့်
$A = u v^{T} = [[3, 1], [6, 2]]$ ဖွဲ့လျှင် $\det = 3 \times  2 - 1 \times  6 = 0$ ဖြစ်သဖြင့် rank သည် 1 ဖြစ်သည်။
$A^{T}A$ ပေါ်တွင် power iteration လုပ်လျှင် $\sigma_{1} = \sqrt{50} \approx  7.071068$ ရပြီး $\sigma_{2} = 0$ ဖြစ်သည်။
Singular triple တစ်ခုတည်းဖြင့် ပြန်တည်ဆောက်လျှင် error သည် $10^{-15}$ အဆင့် (numerically exact) ဖြစ်သည် —
rank-1 matrix အတွက် rank-1 approximation သည် အပြည့်အဝ တိကျသည်။

## နည်းလမ်း နှိုင်းယှဉ်ချက်

| နည်းလမ်း | ဘာကို decompose လုပ်သနည်း | ရသည့်အရာ | မှတ်ချက် |
|---|---|---|---|
| PCA (covariance eigen) | $C = Xc^{T}Xc / (n-1)$ | eigenvector = PC၊ eigenvalue = variance | $d$ ငယ်လျှင် သင့် |
| SVD (centered) | $Xc = U \Sigma V^{T}$ | $V$ = PC၊ $\sigma^{2}/(n-1)$ = eigenvalue | numerical အရ ပိုတည်ငြိမ် |
| SVD (raw, not centered) | $X = U \Sigma V^{T}$ | $V$ = PC မဟုတ်၊ mean ပါဝင် | Mean ကို နုတ်ရန် မမေ့ရ |
| Low-rank approximation | $A \approx  A_k$ | အနီးဆုံး rank-$k$ matrix | error = ကျန် singular values |

## AI နှင့် ဆက်စပ်မှု (AI Connection)

**Embedding နှင့် dimensionality reduction** — စာလုံးတစ်လုံး၏ embedding သည် dimension ၁၅၃၆ ကဲ့သို့
မြင့်မားသော vector ဖြစ်သည်။ ထို vector များကို တိုက်ရိုက် graph ရေး၍ မရသဖြင့် PCA ဖြင့် 2D သို့ ဆွဲချကာ
cluster များ၊ ဆက်စပ်မှုများကို မြင်အောင် ကြည့်သည်။ သမိုင်းပိုင်းတွင် ဖော်ပြခဲ့သော LSA (1990) သည်
စာရွက်စာတမ်း–စကားလုံး matrix ၏ truncated SVD ဖြင့် ထိုအလုပ်ကို စတင် လုပ်ခဲ့သည် — ယနေ့ embedding
visualization ၏ ဘိုးဘေး ဖြစ်သည်။ Feature များကို PCA ဖြင့် ဖြတ်ပြီးမှ model သင်ခြင်းသည်လည်း
training ကို မြန်စေသော နည်းလမ်း ဖြစ်သည်။

**Whitening နှင့် training** — Whitening သည် PC တစ်ခုချင်းစီ၏ variance ကို 1 ဖြစ်အောင် ချိန်ညှိခြင်း ဖြစ်သည်။
ဥပမာ ၂ ၏ PC1 တွင် variance $\lambda_{1} \approx  3.5811$ ရှိသဖြင့် ထို ဦးတည်ချက်ပေါ်ရှိ score များကို
$1/\sqrt{\lambda_{1}} \approx  0.5284$ ဖြင့် မြှောက်လျှင် variance 1 ဖြစ်သွားသည်။ Feature အားလုံး၏ scale ညီသွားလျှင်
gradient ၏ ဦးတည်ချက်များ ညီမျှလာပြီး training သည် မြန်ဆန် တည်ငြိမ်လာသည်။

**Linear layer၊ SVD နှင့် LoRA** — Neural network ၏ layer တစ်ခုသည် $y = Wx + b$ ဖြစ်သည်။
Weight matrix $W$ ကို SVD ဖြင့် $W = U \Sigma V^{T}$ ဟု ဖွဲ့ကြည့်လျှင် layer သည် input ကို လှည့်ပြီး
singular value များဖြင့် ဆွဲဆန့်ကာ ထပ်လှည့်သည့် စက် ဖြစ်ကြောင်း မြင်ရသည် — Figure 3 ၏ အဓိပ္ပာယ် အတိုင်း ဖြစ်သည်။
ကြီးသော singular value များသည် layer ၏ အဓိက လုပ်ဆောင်ချက်ကို သယ်ဆောင်ပြီး ငယ်သောအရာများသည်
အသေးအဖွဲ ဖြစ်သည်။ **LoRA** သည် ထို အချက်ကို တိုက်ရိုက် အသုံးချသည် — pre-trained weight $W$ ကို မပြောင်းဘဲ
update ကို rank $r$ matrix နှစ်ခု $\Delta W = B A$ ဖြင့်သာ သင်ယူသည်။ ဥပမာ $d = 1024$ ရှိသော layer တစ်ခုတွင်
မူရင်း parameter $d^{2} = 1,048,576$ ခု ရှိသော်လည်း rank $r = 8$ ဖြင့် $2 d r = 16,384$ ခုသာ လိုသည် —
မူရင်း၏ ၁.၅၆၂၅% မျှသာ ဖြစ်သည်။ ဤသည်မှာ low-rank approximation ၏ လက်တွေ့ တန်ဖိုး ဖြစ်သည်။

**Transformer attention** — Attention တွင် $Q = X W_Q$, $K = X W_K$ မှ $\operatorname{Scores} = Q K^{T} / \sqrt{d_k}$ ကို တွက်သည်။
$Q K^{T}$ သည် dot product များ၏ matrix ဖြစ်ပြီး $Xc^{T}Xc$ ကဲ့သို့သော Gram matrix ပင် ဖြစ်သည် —
၎င်း၏ singular value များနှင့် eigenvector များသည် attention ၏ အဓိက ဦးတည်ချက်များကို ဖော်ပြသည်။
$\sqrt{d_k}$ ဖြင့် စားခြင်းသည် dot product ၏ variance ကို dimension အလိုက် ထိန်းညှိပေးခြင်း ဖြစ်ပြီး
ထို့နောက် softmax က score များကို weight များအဖြစ် ပြောင်းကာ $V$ ကို ပေါင်းစပ်သည်။
Attention matrix များသည် low-rank ဖွဲ့စည်းပုံ ရှိတတ်သဖြင့် ၎င်းတို့ကို SVD ဖြင့် လေ့လာခြင်း၊
ကျုံ့ခြင်းသည် ယနေ့ သုတေသန ခေါင်းစဉ်တစ်ခု ဖြစ်သည်။

**Training loop နှင့် spectral norm** — Training တစ်ကြိမ်စီသည် forward ($y = Wx + b$ နှင့် activation များ) →
loss တွက် → backward (gradient များ) → optimizer step (weight ပြင်) ဟူသော သံသရာ ဖြစ်သည်။
ထို သံသရာတွင် weight matrix ၏ အကြီးဆုံး singular value $\sigma_{1}$ (spectral norm) သည် layer တစ်ခုက
input ကို မည်မျှ ဆွဲဆန့်နိုင်သည်ကို ကန့်သတ်ပေးသည်။ $\sigma_{1}$ ကြီးလွန်းလျှင် activation နှင့် gradient များ
ပေါက်ကွဲနိုင်ပြီး ငယ်လွန်းလျှင် ပျောက်ကွယ်နိုင်သည်။ **Spectral normalization** သည် $W$ ကို $\sigma_{1}$ ဖြင့်
စား၍ ထိန်းသိမ်းသည့် နည်း ဖြစ်ပြီး ထို $\sigma_{1}$ ကို ဤ module တွင် လေ့လာခဲ့သော power iteration ဖြင့်ပင်
ခန့်မှန်း တွက်ချက်သည်။ Lab ၏ exercise 2 သည် ထို algorithm ၏ အသေးစား ပုံစံ ဖြစ်သည်။

## လက်တွေ့ဥပမာ — Python Implementation

အောက်ပါ snippet သည် ဥပမာ ၂ ၏ eigenvalue တွက်ချက်မှုကို Python standard library ဖြင့် ပြန်လည် တွက်ပြသည်။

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

လိုင်းတိုင်း၏ တာဝန် — `tr` သည် $\operatorname{trace}(C) = 4$ ဖြစ်ပြီး စုစုပေါင်း variance ဖြစ်သည်။ $\det$ သည် $2.5 \times  1.5 - 1.5^{2} = 1.5$ ဖြစ်သည်။
`disc` သည် $\sqrt{16 - 6} \approx  3.1623$ ဖြစ်သဖြင့် $\lambda_{1} = 3.581139$, $\lambda_{2} = 0.418861$ ရသည်။ `l1 / tr` သည်
PC1 တစ်ခုတည်းက ထိန်းထားသည့် variance အချိုး `0.8953` ဖြစ်သည်။ ဆိုသည်မှာ ကိန်းတစ်ခုတည်းဖြင့် data ၏
၈၉.၅% ကို ကိုယ်စားပြုနိုင်သည်။

## သတိထားရမည့်အချက်များ

- **Mean centering ကို မမေ့ပါနှင့်** — PCA သည် variance အပေါ်တွင် အခြေခံသဖြင့် data ကို ဗဟိုချက်ရွှေ့ရမည်။
  မလုပ်လျှင် PC1 သည် mean ၏ ဦးတည်ချက်ကို ညွှန်သွားနိုင်သည်။
- **Scale (unit) ကို ချိန်ညှိပါ** — feature တစ်ခုက cm၊ တစ်ခုက km ဖြစ်လျှင် variance ကြီးသည့် feature က PC ကို
  လွှမ်းမိုးနိုင်သည်။ Standardize (mean 0, std 1) လုပ်ပြီးမှ PCA လုပ်ခြင်းသည် များသောအားဖြင့် သင့်သည်။
- **Covariance တွင် $n - 1$** — နမူနာ covariance ကို $n - 1$ ဖြင့် စားသည်။ $n$ ဖြင့် စားလျှင် နည်းနည်း ငယ်သွားသည်။
  $n$ ကြီးလျှင် ကွာခြားချက် မသိမသာ ဖြစ်သွားသော်လည်း formula ကို တိကျစွာ သုံးရမည်။
- **Eigenvector ၏ အမှတ်အသား (sign) မတည်ငြိမ်ပါ** — $v$ နှင့် $-v$ သည် နှစ်ခုလုံး PC ဖြစ်သည်။ Run တစ်ခုနှင့်တစ်ခု
  လက္ခဏာ ပြောင်းနိုင်သဖြင့် graph များတွင် "ဘယ်ဘက်/ညာဘက်" ကို ဂရုပြုရသည်။
- **PCA သည် linear နှင့် unsupervised** ဖြစ်သည် — မျဉ်းကွေးဖွဲ့စည်းပုံ (manifold) များကို မဖမ်းနိုင်ပါ။
  Label ကို မသုံးသဖြင့် variance အများဆုံးဦးတည်ချက်သည် classification အတွက် အကောင်းဆုံးဦးတည်ချက်
  မဟုတ်နိုင်ပါ။
- **Outlier များကို ဂရုပြုပါ** — Variance သည် square ဖြစ်သဖြင့် outlier တစ်ခုက PC များကို များစွာ လှည့်နိုင်သည်။
- **Explained variance ကို component အရေအတွက် ရွေးရန် သုံးသောအခါ** — ၉၅% ကျခြင်းသည် heuristic တစ်ခုသာ ဖြစ်သည်။
  Downstream task ပေါ်တွင် မူတည်သည်။
- **PCA ≠ feature selection** — PC များသည် feature များ၏ linear combination များဖြစ်ပြီး မူလ feature တစ်ခုချင်းစီ
  မဟုတ်ပါ။

## မိမိကိုယ်ကို စစ်ဆေးခြင်း — Knowledge Check

**မေးခွန်း ၁။** $C = [[4, 0], [0, 1]]$ အတွက် PC1 နှင့် explained variance ratio ကို ရှာပါ။
**အဖြေ။** $C$ သည် diagonal ဖြစ်သဖြင့် eigenvector များသည် axis များပင် ဖြစ်သည်။ $\lambda_{1} = 4$ (x-axis)၊ $\lambda_{2} = 1$ (y-axis)။
PC1 သည် x-axis ဖြစ်ပြီး ratio = $4 / 5 = 0.8$ ဖြစ်သည်။

**မေးခွန်း ၂။** $\operatorname{trace}(C) = 10$ ဖြစ်ပြီး $\lambda_{1} = 7$ ဖြစ်လျှင် ကျန် eigenvalue များ၏ ပေါင်းလဒ်ကို ရှာပါ။
**အဖြေ။** Eigenvalue များ၏ ပေါင်းလဒ်သည် trace ဖြစ်သဖြင့် ကျန်သည် `3` ဖြစ်သည်။

**မေးခွန်း ၃။** $A = [[3, 1], [1, 3]]$ ၏ singular values များကို ရှာပါ။
**အဖြေ။** $A^{T}A = A^{2} = [[10, 6], [6, 10]]$ ၏ eigenvalue များသည် 16 နှင့် 4 ဖြစ်သဖြင့် singular values များသည်
$\sqrt{16} = 4$ နှင့် $\sqrt{4} = 2$ ဖြစ်သည်။

**မေးခွန်း ၄။** $A = [[3, 1], [1, 3]]$ ကို rank-1 ဖြင့် အနီးစပ်ဆုံး ကိုယ်စားပြုလျှင် error သည် မည်မျှနည်း။
**အဖြေ။** Eckart–Young အရ error သည် ဖြတ်ပစ်သည့် singular value $\sigma_{2} = 2$ ဖြစ်သည်။

## Technical review notes

- သမိုင်းအချက်များ — Euler/d'Alembert ၏ vibrating string modes (1740s–1750s)၊ Cauchy 1829 (symmetric matrix ၏
  real eigenvalues)၊ Sylvester ၏ "eigenvalue" (1850 ဝန်းကျင်)၊ Cayley 1858၊ Beltrami 1873 နှင့် Jordan 1874 (SVD)၊
  Pearson 1901 (principal axes)၊ Hotelling 1933 (PCA)၊ Eckart & Young 1936 (low-rank approximation)၊
  Karhunen 1947 / Loève 1947–48 (KL expansion)၊ Turk & Pentland 1991 (eigenfaces) တို့ကို စစ်ဆေးထားသည်။
  "eigen" ဟူသော စကားလုံးကို Sylvester က သုံးခဲ့သည်ဟု ယေဘုယျအားဖြင့် လက်ခံထားသော်လည်း အသုံးပြုမှု
  အသေးစိတ်ကို စာတမ်းမူအရ ထပ်စစ်နိုင်သည်။
- ဥပမာကိန်းများ — $C = [[2.5, 1.5], [1.5, 1.5]]$ အတွက် $\lambda = 3.581138830, 0.418861170$၊ $v_{1} = [0.811242, 0.584710]$၊
  explained variance `0.8953`၊ $A = [[3,1],[1,3]]$ ၏ $\sigma = [4, 2]$၊ rank-1 error `2` တို့ကို `python3` ဖြင့်
  run ၍ စစ်ထားသည်။
- Lab ၏ `power_iteration` သည် 2×2 symmetric matrix များအတွက် $v \leftarrow  A v / \| A v\|$ ကို ၂၀၀ ကြိမ်
  လုပ်ပြီး eigenvalue ကို $v^{T} A v$ ဖြင့် ရသည်။ `svd_rank_one` သည် $A = u v^{T}$ အတွက် $A^{T}A$ ပေါ်တွင်
  power iteration လုပ်ကာ singular value တစ်ခုတည်းသာ ရှိကြောင်း စစ်သည်။
- Lab output နှင့် demo output များသည် `python3` ဖြင့် run ၍ ရသည့် တကယ် ရလဒ်များ ဖြစ်သည်။
- ဤ revision တွင် သင်ခန်းစာကို 8-part standard (Introduction → Intuitive → Visual → Mathematical →
  Step-by-Step → AI Connection → Python Implementation → Knowledge Check) အတိုင်း ပြန်ဖွဲ့ထားသည်။
  Intuitive/Visual wrapper၊ Step-by-Step ဥပမာ ၅ ခုနှင့် AI Connection အပိုင်းကို ထည့်သွင်းပြီး
  ကိန်းအားလုံး (lab data ၏ mean/covariance/correlation၊ power iteration အဆင့်များ၊ PC1 ratio 0.9923၊
  rank-1 error 2၊ LoRA parameter 16,384 / 1,048,576 = 1.5625%) ကို `python3` ဖြင့် run ၍
  ပြန်လည် စစ်ဆေးထားသည်။ Formula၊ code block၊ Run ရလဒ်နှင့် သမိုင်းအချက်များကို မပြောင်းထားပါ။