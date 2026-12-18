# Module 05 — TLDR (အနှစ်ချုပ်)

> ၃၀ စက္ကန့်အတွင်း ဖတ်ရန် — အသေးစိတ်ကို `explanation.md` တွင် ဆက်ဖတ်ပါ။

## ၅ ချက် အနှစ်ချုပ်
- PCA သည် data ကို အများဆုံး ကွဲပြားစေသည့် ဦးတည်ချက်များ (principal component များ) ကို ရှာသည်။
- လုပ်ငန်းစဉ်မှာ center → covariance → eigendecomposition → sort → project ဖြစ်သည်။
- Eigenvector သည် matrix က ဦးတည်ချက် မပြောင်းဘဲ ဆွဲဆန့်သည့် လမ်းကြောင်း၊ eigenvalue သည် ဆွဲဆန့်သည့် ဆတိုးကိန်း ဖြစ်သည်။
- SVD သည် မည်သည့် matrix ကိုမဆို $U \Sigma V^{T}$ ဖြင့် ဖွဲ့ပြီး PCA ကို ပိုတည်ငြိမ်စွာ တွက်နိုင်သည်။
- Low-rank approximation (Eckart–Young) သည် ငယ်သော singular value များကို ဖြတ်ပစ်၍ matrix ကို ကျုံ့သည် — file compression နှင့် LoRA ၏ အခြေခံ ဖြစ်သည်။

## အဓိက formula များ
| formula | ဘာကို ဆိုလိုသည် | ဘယ်အခါ သုံးမည် |
|---|---|---|
| $C = Xc^{T} Xc / (n - 1)$ | covariance matrix | feature များ၏ variance/covariance ကို စုစည်းသည့်အခါ |
| $A v = \lambda v$ | eigenvector နှင့် eigenvalue | matrix က ဆွဲဆန့်သည့် ဦးတည်ချက် ရှာသည့်အခါ |
| $\operatorname{Var}(\operatorname{projection}) = u^{T} C u$ | ဦးတည်ချက် $u$ ပေါ်ရှိ variance | principal direction ရှာသည့်အခါ |
| $A = U \Sigma V^{T}$ | SVD factorization | မည်သည့် matrix ကိုမဆို decompose လုပ်သည့်အခါ |
| $A_k = \sum_{i=1}^{k} \sigma_i u_i v_i^{T}$ | အနီးဆုံး rank-$k$ matrix | compression နှင့် noise reduction |
| $\operatorname{ratio} = \lambda_k / \sum_i \lambda_i$ | explained variance ratio | component အရေအတွက် ရွေးသည့်အခါ |

## သော့ချက် ၃ ချက် (နားလည်ရန် အရေးကြီးသည်)
1. **PCA သည် covariance matrix ၏ eigendecomposition ဖြစ်သည်** — Unit vector $u$ တစ်လျှောက် project ၍ ရသည့် variance သည် $u^{T} C u$ ဖြစ်ပြီး ၎င်းကို အများဆုံးဖြစ်စေသည့် $u$ သည် $C$ ၏ အကြီးဆုံး eigenvalue ၏ eigenvector ပင် ဖြစ်သည်။ ဥပမာ $C = [[2.5, 1.5], [1.5, 1.5]]$ အတွက် $\lambda_1 \approx 3.5811$၊ $\lambda_2 \approx 0.4189$ ဖြစ်ပြီး PC1 သည် variance ၏ $3.5811 / 4 \approx 0.8953$ (၈၉.၅%) ကို ထိန်းထားသည်။
2. **SVD နှင့် PCA သည် တူညီသည်** — Mean-centered $Xc$ ကို SVD လုပ်လျှင် $V$ ၏ column များသည် PC များပင် ဖြစ်ပြီး $\sigma_k^{2} / (n - 1)$ သည် $\lambda_k$ ဖြစ်သည်။ Singular values များသည် $A^{T}A$ ၏ eigenvalue များ၏ square root ဖြစ်သည် — ဥပမာ $A = [[3, 1], [1, 3]]$ အတွက် $\sigma = [4, 2]$ ဖြစ်သည်။
3. **Mean centering နှင့် scale ချိန်ညှ်ခြင်းသည် မဖြစ်မနေ လိုသည်** — PCA သည် variance အပေါ် အခြေခံသဖြင့် data ကို center မလုပ်လျှင် PC ဦးတည်ချက်များ မှားနိုင်သည်။ Feature များ၏ unit မတူလျှင် variance ကြီးသည့် feature က PC ကို လွှမ်းမိုးသဖြင့် standardize လုပ်ပြီးမှ PCA လုပ်ရသည်။

## သင်္ကေတများ ဖတ်ပုံ
| သင်္ကေတ | ဖတ်ပုံ (English) | မြန်မာ အသံထွက် |
|---|---|---|
| $\lambda$ | \"lambda, the eigenvalue\" | လမ်ဘ်ဒါ |
| $v^{T}$ | \"v transpose\" | ထရန်စပို့စ် |
| $\Sigma$ | \"capital Sigma, the singular value matrix\" | ဆစ်မာ |
| $\sigma_k$ | \"sigma sub k, the k-th singular value\" | ဆစ်မာ |
| $\bar{x}$ | \"x bar, the mean of x\" | အိတ်စ်ဘား |
| $\operatorname{cov}(x, y)$ | \"covariance of x and y\" | ကိုဗေးရီးယန့်စ် |
| $\|u\|$ | \"norm of u\" | နောမ် |
| $\operatorname{trace}(C)$ | \"trace of C\" | ထရေ့စ် |

သင်္ကေတ အားလုံး၏ ဖတ်ပုံ အပြည့်အစုံကို `../../SYMBOLS.md` တွင် ကြည့်ပါ။

## လက်တွေ့ အသုံးဝင်သည့်နေရာ (AI engineering)
- **Embedding visualization နှင့် dimensionality reduction** — dimension မြင့် embedding များကို PCA ဖြင့် 2D/3D သို့ ဆွဲချ၍ cluster များကို မြင်အောင် ကြည့်သည်။ Feature ၁၀၀၀ မှ ၅၀ သို့ ကျုံ့ပြီး training မြန်စေသည်။
- **Whitening** — PC တစ်ခုချင်းစီ၏ variance ကို 1 ဖြစ်အောင် ချိန်ညှိ၍ gradient ဦးတည်ချက်များ ညီမျှလာစေသည်။
- **Linear layer နှင့် LoRA** — Layer တစ်ခု၏ $W$ ကို SVD ဖြင့် ဖွဲ့ကြည့်လျှင် layer သည် rotate–scale–rotate စက် ဖြစ်သည်။ LoRA သည် update ကို rank $r$ matrix နှစ်ခု $B A$ ဖြင့်သာ သင်ယူသည် — $d = 1024$ တွင် parameter $1{,}048{,}576$ အစား $r = 8$ ဖြင့် $16{,}384$ ခုသာ လိုသဖြင့် $1.5625\%$ မျှသာ ဖြစ်သည်။
- **Spectral norm နှင့် training stability** — Weight matrix ၏ အကြီးဆုံး singular value ကို power iteration ဖြင့် ခန့်မှန်းပြီး spectral normalization ဖြင့် activation/gradient ပေါက်ကွဲခြင်းကို ထိန်းသည်။
- **Transformer attention** — $Q K^{T}$ သည် Gram matrix ဖြစ်ပြီး ၎င်း၏ singular value များသည် attention ၏ အဓိက ဦးတည်ချက်များကို ဖော်ပြသည်။

## မေးခွန်း ၃ ခု — အဖြေနှင့်
**မေးခွန်း 1။** $C = [[2.5, 1.5], [1.5, 1.5]]$ အတွက် eigenvalue များနှင့် PC1 ၏ explained variance ratio ကို ရှာပါ။
**အဖြေ —** $\operatorname{trace} = 4$၊ $\det = 1.5$ ဖြစ်သဖြင့် $\lambda = (4 \pm \sqrt{16 - 6})/2$ မှ $\lambda_1 \approx 3.5811$၊ $\lambda_2 \approx 0.4189$ ရသည်။ Ratio သည် $3.5811 / 4 \approx 0.8953$ ဖြစ်သဖြင့် PC1 တစ်ခုတည်းက variance ၏ ၈၉.၅% ကို ထိန်းထားသည်။

**မေးခွန်း 2။** Mean-centered $Xc$ ၏ singular values နှင့် covariance ၏ eigenvalue များ ဆက်စပ်မှုကို ရေးပါ။
**အဖြေ —** $Xc$ ကို SVD လုပ်လျှင် $V$ သည် PC များ ဖြစ်ပြီး $\sigma_k^{2} / (n - 1) = \lambda_k$ ဖြစ်သည်။ ထို့ကြောင့် PCA ကို $\operatorname{eig}(Xc^{T}Xc)$ ဖြင့်လည်းကောင်း၊ $\operatorname{svd}(Xc)$ ဖြင့်လည်းကောင်း တွက်နိုင်သည်။

**မေးခွန်း 3။** $d$ ကြီးသည့်အခါ PCA ကို covariance eigen ထက် SVD ဖြင့် တွက်ခြင်းသည် အဘယ်ကြောင့် ပိုသင့်သနည်း။
**အဖြေ —** $Xc^{T}Xc$ ကို တည်ဆောက်လျှင် condition number သည် square ဖြစ်သွားသဖြင့် numerical precision ဆုံးရှုံးနိုင်သည်။ $Xc$ ပေါ်တွင် တိုက်ရိုက် SVD လုပ်ခြင်းသည် ထို ဆုံးရှုံးမှုကို ရှောင်ပြီး ပိုတည်ငြိမ်သည်။
