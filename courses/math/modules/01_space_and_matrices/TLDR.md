# Module 01 — TLDR (အနှစ်ချုပ်)

> ၃၀ စက္ကန့်အတွင်း ဖတ်ရန် — အသေးစိတ်ကို `explanation.md` တွင် ဆက်ဖတ်ပါ။

## ၅ ချက် အနှစ်ချုပ်
- Vector သည် ဦးတည်ချက်တိုင်းအတွက် ပမာဏကို ဖော်ပြသည့် ကိန်းစာရင်း ဖြစ်ပြီး matrix သည် vector များကို အခြား vector များအဖြစ် ပြောင်းသည့် စက် ဖြစ်သည်။
- Matrix ၏ column များက ယူနစ် vector $\hat{i}$ နှင့် $\hat{j}$ ရောက်သည့်နေရာကို ဆိုသဖြင့် column များကို ကြည့်လျှင် matrix ကို နားလည်ရန် လွယ်သည်။
- Dot product $a \cdot b = \Vert a\Vert \Vert b\Vert \cos \theta$ သည် vector နှစ်ခု ဦးတည်ချက် မည်မျှ တူသည်ကို တိုင်းတာသဖြင့် similarity အတွက် သုံးသည်။
- Determinant $\det(A) = ad - bc$ သည် ဧရိယာ ပြောင်းလဲမှုကို ဆိုပြီး $\det = 0$ ဖြစ်လျှင် matrix သည် singular ဖြစ်သည်။
- $Ax = b$ ကို Gaussian elimination ဖြင့် $O(n^{3})$ အတွင်း ဖြေနိုင်ပြီး neural layer $y = Wx + b$ သည် ဤသင်္ချာပင် ဖြစ်သည်။

## အဓိက formula များ
| formula | ဘာကို ဆိုလိုသည် | ဘယ်အခါ သုံးမည် |
|---|---|---|
| $a \cdot b = \sum_i a_i b_i$ | ဦးတည်ချက် တူညီမှုကို တိုင်းတာသည့် dot product | similarity၊ neuron တစ်ခု၏ weighted sum |
| $\Vert v\Vert = \sqrt{\sum_i v_i^{2}}$ | vector ၏ အလျား (norm) | distance တွက်ရန်နှင့် normalize လုပ်ရန် |
| $\operatorname{proj}_b(a) = (a \cdot b / b \cdot b) b$ | `a` ကို `b` ပေါ်သို့ ချသော projection (ထောင့်မှန်အရိပ်ချခြင်း) | least squares နှင့် attention score |
| $C_{ij} = \sum_k A_{ik} B_{kj}$ | matrix မြှောက်ခြင်း (row × column) | linear layer နှင့် attention ၏ $Q K^{T}$ |
| $\det(A) = ad - bc$ | ဧရိယာ ပြောင်းလဲမှု အတိုင်းအတာ | singular ဖြစ်/မဖြစ် စစ်ရန် |
| $y = Wx + b$ | linear layer ၏ တွက်ချက်မှု | Neural network ၏ layer များ |

## သော့ချက် ၃ ချက် (နားလည်ရန် အရေးကြီးသည်)
1. **Column များက matrix ကို ဖော်ပြသည်။** $A = [[a, b], [c, d]]$ ၏ ပထမ column $[a, c]$ သည် $\hat{i} = [1, 0]$ ရောက်သည့်နေရာ ဖြစ်ပြီး ဒုတိယ column $[b, d]$ သည် $\hat{j} = [0, 1]$ ရောက်သည့်နေရာ ဖြစ်သည်။ ထို့ကြောင့် matrix သည် ဇယားမဟုတ်ဘဲ space တစ်ခုလုံးကို ရွှေ့သည့် transformation တစ်ခု ဖြစ်သည်။
2. **Matrix မြှောက်ခြင်းသည် အစဉ်ကို လိုက်သည်။** $(m \times k)$ matrix ကို $(k \times n)$ matrix နှင့်သာ မြှောက်နိုင်ပြီး ရလဒ်သည် $(m \times n)$ ဖြစ်သည်။ $AB$ နှင့် $BA$ သည် များသောအားဖြင့် မတူပါ — ထို့ကြောင့် layer များ၏ အစဉ်သည် အရေးကြီးသည်။
3. **$\det = 0$ သည် အချက်အလက် ဆုံးရှုံးခြင်း ဖြစ်သည်။** $\det(B) = 0$ ဖြစ်သော $B = [[2, 1], [4, 2]]$ သည် vector အားလုံးကို မျဉ်းတစ်ကြောင်းပေါ် ကျုံ့သဖြင့် input ကို ပြန်လည်ရယူ၍ မရတော့ပါ။ Collinear feature များရှိသည့် $X^{T}X$ သည်လည်း ဤအခြေအနေသို့ ရောက်နိုင်သည်။

## သင်္ကေတများ ဖတ်ပုံ
| သင်္ကေတ | English ဖတ်ပုံ | မြန်မာ အသံထွက် |
|---|---|---|
| $\cdot$ | "dot" | ဒေါ့ |
| $\Vert v\Vert$ | "norm of v" | နောမ်မ် အော့ဖ် ဗီ |
| $\theta$ | "theta" | သီးတာ |
| $A^{T}$ | "A transpose" | အေ ထရန်စပို့စ် |
| $A^{-1}$ | "A inverse" | အေ အင်ဗာ့စ် |
| $\det$ | "determinant of" | ဒိတာမိနန့် |
| $\mathbb{R}^{m \times n}$ | "R to the m by n" | အာ တူး သာ့ အေမ် ဘိုင် အန် |

> သင်္ကေတ အားလုံး၏ ဖတ်ပုံ အပြည့်အစုံကို `../../SYMBOLS.md` တွင် ကြည့်ပါ။

## လက်တွေ့ အသုံးဝင်သည့်နေရာ (AI engineering)
- **Linear layer** — PyTorch ၏ `nn.Linear` သည် $y = Wx + b$ ကို တွက်သည်; activation မပါလျှင် layer များစွာ ဆက်ခြင်းသည် $W_{2}W_{1}$ ဖြစ်သဖြင့် layer တစ်ခုတည်းနှင့် အတူတူ ဖြစ်သွားသည်။
- **Embedding similarity** — RAG တွင် query vector နှင့် document vector ၏ cosine similarity $(e_1 \cdot e_2)/(\Vert e_1\Vert \Vert e_2\Vert)$ ဖြင့် အနီးဆုံး document ကို ရွေးသည်။
- **Transformer attention** — $\operatorname{softmax}(Q K^{T} / \sqrt{d_k}) V$ သည် matrix မြှောက်ခြင်း သုံးခုသာ ဖြစ်သဖြင့် attention ကို နားလည်ခြင်းသည် matrix မြှောက်ခြင်းကို နားလည်ခြင်း ဖြစ်သည်။
- **Numerical stability** — $A^{-1}$ ကို လက်တွေ့တွင် တိုက်ရိုက် မတွက်ဘဲ Gaussian elimination ဖြင့် ဖြေသည်; $\det \approx 0$ ဖြစ်သော ill-conditioned စနစ်များကို ရှောင်ရန် regularization ကို သုံးသည်။

## မေးခွန်း ၃ ခု — အဖြေနှင့်
**မေးခွန်း 1။** $u = [1, 2, 2]$ ၏ norm နှင့် $v = [2, 1, 2]$ နှင့် dot product ကို ရှာပါ။
**အဖြေ —** $\Vert u\Vert = \sqrt{1 + 4 + 4} = \sqrt{9} = 3$ ဖြစ်သည်။ $u \cdot v = 1\times 2 + 2\times 1 + 2\times 2 = 8$ ဖြစ်သည်။ ထို့ကြောင့် $\cos \theta = 8/(3 \times 3) = 8/9 \approx 0.8889$ ဖြစ်ပြီး ဦးတည်ချက် နီးစပ်သည်။

**မေးခွန်း 2။** $A = [[2, 1], [1, 3]]$ နှင့် $b = [5, 10]$ အတွက် $Ax = b$ ကို ဖြေပါ။
**အဖြေ —** ညီမျှခြင်းနှစ်ခုမှာ $2x + y = 5$ နှင့် $x + 3y = 10$ ဖြစ်သည်။ ပထမမှ $y = 5 - 2x$ ထည့်လျှင် $x + 15 - 6x = 10$ ဖြစ်သဖြင့် $-5x = -5$ → $x = 1$ ရပြီး $y = 3$ ဖြစ်သည်။ $\det(A) = 6 - 1 = 5 \ne 0$ ဖြစ်သဖြင့် အဖြေ တစ်ခုတည်း ရှိသည်။

**မေးခွန်း 3။** Matrix တစ်ခု singular ဖြစ်လျှင် determinant နှင့် ဧရိယာတွင် ဘာဖြစ်သနည်း။ ဥပမာတစ်ခု ပေးပါ။
**အဖြေ —** $\det = 0$ ဖြစ်လျှင် unit square သည် ဧရိယာ သုညရှိသော line segment သို့ ကျုံ့သွားသည်။ ဥပမာ $B = [[2, 1], [4, 2]]$ တွင် $\det(B) = 2\times 2 - 1\times 4 = 0$ ဖြစ်ပြီး column နှစ်ခုသည် တစ်ကြောင်းတည်းပေါ် ကျသဖြင့် input ကို ပြန်လည်ရယူ၍ မရတော့ပါ။
