# Glossary — AI Math Foundations ဝေါဟာရပေါင်းချုပ်

ဤ course တစ်ခုလုံးတွင် သုံးထားသည့် technical term များကို module အလိုက် စုစည်းထားသည်။
Term များကို English အတိုင်းထားပြီး မြန်မာလို အတိုချုပ် ရှင်းပြထားသည်။ အသေးစိတ်ကို သက်ဆိုင်ရာ module ၏
`vocabulary.md` နှင့် `explanation.md` တွင် ဖတ်နိုင်သည်။ Web app တွင် `/glossary/` စာမျက်နှာ၌ ရှာဖွေနိုင်သည်။

## Module 00 — Start Here: သင်္ချာ၏ ဘာသာစကား

| Term | မြန်မာ ရှင်းလင်းချက် | တွေ့ရသည့်နေရာ |
|---|---|---|
| **Variable** | ကိန်းတစ်ခုကို ယာယီအမည်ဖြင့် သိမ်းထားခြင်း။ `x = 3` ဆိုလျှင် `x` သည် ၃ ကို ကိုယ်စားပြုသည်။ | Module 00 · Mathematical Foundation |
| **Function** | input တစ်ခုထည့်လျှင် output တစ်ခုပေးသည့် စည်းမျဉ်း။ `f(x) = 2x + 1` တွင် 3 ထည့်လျှင် 7 ထွက်သည်။ | Module 00 · Intuitive Explanation |
| **Slope** | x တစ်ယူနစ်တိုးလျှင် y မည်မျှပြောင်းသည်ကို ပြသည့်နှုန်း။ `(f(3) − f(1)) / (3 − 1)` ဖြင့် တွက်သည်။ | Module 00 · Step-by-Step ဥပမာ ၁ |
| **Sigma (Σ)** | ကိန်းများကို အားလုံးပေါင်းပါဟု ဆိုသည့် အတိုကောက်သင်္ကေတ။ အပေါ်ခြေ limit အထိ ပါဝင်တွက်သည်။ | Module 00 · Mathematical Foundation |
| **Logarithm (log)** | ဘယ်ပါဝါထည့်လျှင် ဤကိန်းရမည်နည်းဟူသော မေးခွန်း၏အဖြေ။ `log₂ 8 = 3`။ | Module 00 · Intuitive Explanation |
| **Natural log (ln)** | base `e ≈ 2.71828` ရှိသော logarithm။ Python တွင် `math.log(x)`။ ML တွင် အများဆုံးသုံးသည်။ | Module 00 · Mathematical Foundation |
| **exp** | logarithm ၏ Inverse။ `exp(ln 5) = 5`။ softmax တွင် တွေ့ရသည်။ | Module 00 · Mathematical Foundation |
| **Set နှင့် ∈** | ထပ်မနေသော အရာများ၏ အဖွဲ့။ `2 ∈ {1, 2, 3}` သည် 2 သည် ထိုအဖွဲ့ထဲတွင် ပါဝင်သည်ဟု ဖတ်သည်။ | Module 00 · Mathematical Foundation |
| **ℝⁿ** | ကိန်းမှန် n ခုပါသော ကိန်းစာရင်းများ၏ အဖွဲ့။ `[3, 4] ∈ ℝ²`။ | Module 00 · Mathematical Foundation |
| **Vector** | ဦးတည်ချက်တစ်ခုစီအတွက် ဘယ်လောက်ကို ဖော်ပြသည့် ကိန်းစာရင်း။ Python တွင် list ဖြင့်ရေးသည်။ | Module 00 · Intuitive Explanation |
| **Matrix** | row m ခု၊ column n ခုပါသော ကိန်းဇယား။ `A ∈ ℝᵐˣⁿ`။ | Module 00 · Mathematical Foundation |
| **Loss (ဆုံးရှုံးမှု)** | model မည်မျှမှားနေသည်ကို ကိန်းတစ်ခုဖြင့် ဖော်ပြခြင်း။ `L = −Σ y log ŷ`။ | Module 00 · AI Connection |
| **Gradient (∂L/∂W)** | Weight ပြောင်းလျှင် Loss မည်မျှပြောင်းသည်ကို ပြသည့် ဦးတည်ချက်။ | Module 00 · AI Connection |
| **Learning rate (η)** | Weight ပြင်သည့်အခါ တစ်ဆင့်ချင်း မည်မျှရွှေ့မည်ကို သတ်မှတ်သည့် ကိန်း။ | Module 00 · AI Connection |
| **Softmax** | score များကို ပေါင်းလျှင် 1 ဖြစ်သော probability များအဖြစ် ပြောင်းခြင်း။ | Module 00 · AI Connection |
| **One-hot label** | မှန်ကန်သော class နေရာတွင် 1၊ ကျန်နေရာများတွင် 0 ရှိသော label။ `[1, 0, 0]`။ | Module 00 · Step-by-Step ဥပမာ ၄ |
| **Index** | စာရင်းထဲမှ နေရာပြအမည်။ သင်္ချာတွင် 1 မှစပြီး Python တွင် 0 မှစသည်။ | Module 00 · သတိထားရမည့်အချက်များ |
| **assert** | ရှေ့က အချက်မှန်ကြောင်း စစ်သည့် Python command။ မမှန်လျှင် AssertionError ဖြင့်ရပ်သည်။ | Module 00 · Python Implementation |

## Module 01 — Space & Matrices: Vector Space နှင့် Matrix များ

| Term | မြန်မာ ရှင်းလင်းချက် | တွေ့ရသည့်နေရာ |
|---|---|---|
| **Vector** | ဦးတည်ချက်တိုင်းအတွက် ဘယ်လောက်ကို ဖော်ပြသည့် ကိန်းစာရင်း။ `[3, 4]` သည် အရှေ့ ၃၊ မြောက် ၄။ | Module 01 · Intuitive Explanation |
| **Norm (‖v‖)** | vector ၏ အလျား။ `‖[3, 4]‖ = √(9 + 16) = 5`။ | Module 01 · Mathematical Foundation |
| **Dot product** | နေရာတူ ကိန်းများကို မြှောက်ပေါင်းခြင်း။ ဦးတည်ချက် မည်မျှတူသည်ကို တိုင်းတာသည်။ | Module 01 · Mathematical Foundation |
| **Cosine similarity** | dot product ကို norm နှစ်ခု၏ မြှောက်လဒ်ဖြင့် စားခြင်း။ အလျားမတူသော vector များကို နှိုင်းယှဉ်နိုင်သည်။ | Module 01 · Mathematical Foundation |
| **Orthogonal** | ထောင့်မှန်ကျခြင်း။ Dot product သုညဖြစ်လျှင် vector နှစ်ခု orthogonal ဖြစ်သည်။ | Module 01 · Mathematical Foundation |
| **Projection (ထောင့်မှန်အရိပ်ချခြင်း)** | vector တစ်ခုကို အခြား vector ၏ ဦးတည်ချက်ပေါ်သို့ အရိပ်ချခြင်း။ `(a·b / b·b) b`။ | Module 01 · Step-by-Step ဥပမာ ၂ |
| **Residual** | projection ချပြီး ကျန်သည့် အစိတ်အပိုင်း။ ၎င်းသည် ဦးတည်ချက် vector နှင့် ထောင့်မှန်ကျသည်။ | Module 01 · Step-by-Step ဥပမာ ၂ |
| **Matrix** | ကိန်းများကို row နှင့် column ဖြင့် စီထားသည့် ဇယား။ အဝင် vector ကို အထွက် vector အဖြစ် ပြောင်းပေးသည့် စက်။ | Module 01 · Intuitive Explanation |
| **Transpose (Aᵀ)** | row နှင့် column ကို လဲခြင်း။ `(Aᵀ)_{ij} = A_{ji}`။ | Module 01 · Mathematical Foundation |
| **Identity matrix (I)** | ထောင့်ဖြတ်တွင် 1၊ ကျန်နေရာများတွင် 0။ မည်သည့် vector ကိုမျှ မပြောင်းလဲပါ။ | Module 01 · Visual Explanation |
| **Determinant** | transformation ကြောင့် ဧရိယာ (သို့) ထုထည် မည်မျှပြောင်းသည်ကို ပြသည့်ကိန်း။ 2×2 တွင် `ad − bc`။ | Module 01 · Mathematical Foundation |
| **Singular matrix** | determinant သုညဖြစ်သော matrix။ အချက်အလက်ကို ပြန်လည်ရယူ၍မရအောင် ဆုံးရှုံးစေသည်။ | Module 01 · Step-by-Step ဥပမာ ၃ |
| **Kernel** | matrix ကြောင့် သုည vector ဖြစ်သွားသော input များ၏ အစု။ singular matrix တွင် သုညမဟုတ်သော kernel ရှိသည်။ | Module 01 · Step-by-Step ဥပမာ ၃ |
| **System of Linear Equations** | ညီမျှခြင်းများကို တစ်ပြိုင်နက် မှန်ကန်စေသည့် ကိန်းများကို ရှာခြင်း။ `Ax = b` ပုံစံဖြင့် ရေးသည်။ | Module 01 · Mathematical Foundation |
| **Gaussian elimination** | row operations ဖြင့် matrix ကို upper triangular ပြောင်းပြီး အောက်ခြေမှ ပြန်ဖြေသည့်နည်း။ `O(n³)`။ | Module 01 · Mathematical Foundation |
| **Partial pivoting** | column ထဲတွင် absolute value အကြီးဆုံး row ကို pivot အဖြစ်ရွေးခြင်း။ Floating-point error ကို လျော့စေသည်။ | Module 01 · Step-by-Step ဥပမာ ၄ |
| **Back substitution** | upper triangular matrix ကို အောက်ဆုံး row မှ အပေါ်သို့ တစ်ဆင့်ချင်း ပြန်ဖြေခြင်း။ | Module 01 · Mathematical Foundation |
| **Cramer's rule** | determinant များဖြင့် အဖြေရေးသည့် ဖော်မြူလာ။ Elimination ဖြင့်တွက်လျှင်ပင် `O(n⁴)` ဖြစ်သဖြင့် လက်တွေ့တွင် မသုံးသင့်ပါ။ | Module 01 · နည်းလမ်း နှိုင်းယှဉ်ချက် |
| **Rotation matrix** | `[[cos θ, −sin θ], [sin θ, cos θ]]`။ Length နှင့် area ကို မပြောင်းဘဲ လှည့်သည်။ | Module 01 · Step-by-Step ဥပမာ ၅ |
| **Linear layer (y = Wx + b)** | neural network ၏ layer တစ်ခု။ Weight matrix ဖြင့်မြှောက်ပြီး bias ပေါင်းခြင်း။ | Module 01 · AI Connection |
| **Embedding** | စာလုံးတစ်လုံးကို ကိန်းများစွာပါသော vector အဖြစ် ဖော်ပြခြင်း။ Similarity ကို dot product ဖြင့် တိုင်းသည်။ | Module 01 · AI Connection |
| **Attention** | Transformer တွင် `Q Kᵀ / √d_k` ဖြင့် score တွက်ပြီး softmax weight ဖြင့် V ကို ပေါင်းစပ်ခြင်း။ | Module 01 · AI Connection |

## Module 02 — Change & Learning: ပြောင်းလဲမှုနှင့် သင်ယူမှု

| Term | မြန်မာ ရှင်းလင်းချက် | တွေ့ရသည့်နေရာ |
|---|---|---|
| **Derivative** | ကိန်းတစ်ခု အနည်းငယ်ပြောင်းလျှင် function တန်ဖိုး မည်မျှပြောင်းသည်ကို ပြသည့်နှုန်း။ `f'(x)` ဟုရေးသည်။ | Module 02 · အခြေခံသဘောတရား |
| **Partial derivative** | ကိန်းများစွာထဲမှ တစ်ခုတည်းကိုသာ ပြောင်း၍ ကျန်ကို ထိန်းထားပြီး တွက်သည့် derivative။ `∂L/∂w`။ | Module 02 · အခြေခံသဘောတရား |
| **Gradient** | partial derivative များကို vector အဖြစ် စုထားခြင်း။ Function တန်ဖိုး အမြန်ဆုံးတိုးရာ ဦးတည်ချက်ကို ညွှန်သည်။ | Module 02 · အခြေခံသဘောတရား |
| **Chain rule** | အတွင်း function နှင့် အပြင် function ၏ derivative များကို မြှောက်၍ ဆက်တိုက်တွက်သည့် စည်းမျဉ်း။ | Module 02 · အခြေခံသဘောတရား |
| **Computational graph** | တွက်ချက်မှုအဆင့်များကို node နှင့် edge ဖြင့် ဆွဲထားသည့်ပုံ။ Autodiff ၏ အခြေခံ။ | Module 02 · အခြေခံသဘောတရား |
| **Reverse-mode autodiff** | output မှ input သို့ ပြန်ဆင်း၍ gradient တွက်သည့်နည်း။ Backpropagation ၏ သင်္ချာအခြေခံ။ | Module 02 · အခြေခံသဘောတရား |
| **Backpropagation** | neural network ၏ Loss gradient ကို layer တစ်ခုချင်း ပြန်တွက်သည့် လုပ်ငန်းစဉ်။ | Module 02 · အခြေခံသဘောတရား |
| **Gradient descent** | gradient ၏ ဆန့်ကျင်ဘက်သို့ အဆင့်ဆင့်ရွှေ့၍ အနိမ့်ဆုံးတန်ဖိုးကို ရှာသည့်နည်း။ | Module 02 · အခြေခံသဘောတရား |
| **Learning rate** | တစ်ဆင့်ချင်း မည်မျှရွှေ့မည်ကို သတ်မှတ်သည့်ကိန်း။ ကြီးလျှင် လွန်ကဲ၊ ငယ်လျှင် နှေးသည်။ | Module 02 · Optimizer များ |
| **SGD** | data အနည်းငယ် (mini-batch) ဖြင့် gradient ခန့်မှန်း၍ Weight ပြင်သည့် optimizer။ | Module 02 · Optimizer များ |
| **Momentum** | ယခင် gradient များ၏ အရှိန်ကို သိမ်းထားပြီး ယခုအဆင့်တွင် ဆက်သုံးခြင်း။ `β = 0.9` ဆိုလျှင် 90% ထိန်းသည်။ | Module 02 · Optimizer များ |
| **Adam** | momentum နှင့် gradient ၏ ပမာဏကိုပါ ချိန်ညှိသည့် optimizer။ 2014 တွင် တင်ပြခဲ့သည်။ | Module 02 · Optimizer များ |
| **Minimum** | function တန်ဖိုး အနိမ့်ဆုံးဖြစ်သည့်နေရာ။ Gradient သုညဖြစ်သော်လည်း minimum ဟု အာမမခံနိုင်ပါ။ | Module 02 · အခြေခံသဘောတရား |

## Module 03 — Uncertainty & Evidence (မသေချာမှုနှင့် သက်သေခံချက်)

| Term | မြန်မာ ရှင်းလင်းချက် | တွေ့ရသည့်နေရာ |
|---|---|---|
| **Random variable** | မသေချာသော ရလဒ်ကို ကိန်းဖြင့် ကိုယ်စားပြုခြင်း။ ဥပမာ ဒိုင်ခုံပစ်ရလဒ်။ | Module 03 · အခြေခံသဘောတရား |
| **PMF** | ဖြစ်နိုင်ခြေရှိ ရလဒ်တစ်ခုချင်းစီ၏ probability ကို ပြသည့် function။ ပေါင်းလျှင် 1 ဖြစ်ရမည်။ | Module 03 · Distribution များ |
| **PDF** | ဆက်တိုက်တန်ဖိုးများအတွက် probability သိပ်သည်းဆ။ ဧရိယာဖြင့် probability ရသည်။ | Module 03 · Distribution များ |
| **Expectation (E[X])** | ရလဒ်များကို probability ဖြင့် အလေးချိန်ပေး၍ ပျမ်းမျှတွက်ခြင်း။ | Module 03 · အခြေခံသဘောတရား |
| **Variance** | တန်ဖိုးများ ပျမ်းမျှမှ မည်မျှကွဲပြားသည်ကို တိုင်းခြင်း။ `E[X²] − E[X]²`။ | Module 03 · အခြေခံသဘောတရား |
| **Bernoulli(p)** | အောင်မြင်/မအောင်မြင် နှစ်ရလဒ်သာရှိသော distribution။ Mean `p`၊ variance `p(1 − p)`။ | Module 03 · Distribution များ |
| **Poisson(λ)** | အချိန်ကာလတစ်ခုအတွင်း ဖြစ်ပွားမှုအရေအတွက်။ Mean နှင့် variance နှစ်ခုလုံး `λ`။ | Module 03 · Distribution များ |
| **Conditional probability** | အခြေအနေတစ်ခု ဖြစ်ပြီးသည့်နောက် ကျန်အရာ၏ probability။ `P(A | B)`။ | Module 03 · အခြေခံသဘောတရား |
| **Bayes' theorem** | prior၊ likelihood နှင့် evidence မှ posterior ကို တွက်သည့် ဖော်မြူလာ။ | Module 03 · အခြေခံသဘောတရား |
| **Prior / Posterior** | သက်သေမရမီ ယုံကြည်မှု (prior) နှင့် သက်သေရပြီးနောက် ပြင်ဆင်ထားသည့် ယုံကြည်မှု (posterior)။ | Module 03 · အခြေခံသဘောတရား |
| **Sampling** | distribution မှ နမူနာတန်ဖိုးများ ထုတ်ယူခြင်း။ Simulation ၏ အခြေခံ။ | Module 03 · Sampling နည်းလမ်းများ |
| **Inverse CDF sampling** | Uniform(0,1) နမူနာကို CDF ၏ inverse ဖြင့် ပြောင်း၍ လိုချင်သော distribution မှ နမူနာယူခြင်း။ | Module 03 · Sampling နည်းလမ်းများ |
| **Monte Carlo** | ကျပန်းနမူနာများစွာဖြင့် ခန့်မှန်းတွက်ချက်သည့်နည်း။ Law of large numbers ကို အားကိုးသည်။ | Module 03 · အခြေခံသဘောတရား |

## Module 04 — Information & Loss (သတင်းအချက်အလက်နှင့် Loss (ဆုံးရှုံးမှု))

| Term | မြန်မာ ရှင်းလင်းချက် | တွေ့ရသည့်နေရာ |
|---|---|---|
| **Surprisal (−log p)** | ဖြစ်ခဲသော အဖြစ်အပျက်တစ်ခု၏ မထင်မှတ်မှုပမာဏ။ Probability ငယ်လျှင် surprisal ကြီးသည်။ | Module 04 · အခြေခံသဘောတရား |
| **Bit** | log base 2 ဖြင့် တိုင်းသည့် သတင်းအချက်အလက်ယူနစ်။ | Module 04 · အခြေခံသဘောတရား |
| **Entropy (H)** | distribution တစ်ခု၏ ပျမ်းမျ surprisal။ မသေချာမှု မည်မျှရှိသည်ကို တိုင်းသည်။ | Module 04 · အခြေခံသဘောတရား |
| **Cross-entropy** | အမှန် distribution p အတွက် q ၏ code ဖြင့် ရေးသည့် ပျမ်းမျ surprisal။ Loss အဖြစ် သုံးသည်။ | Module 04 · အခြေခံသဘောတရား |
| **KL divergence** | distribution နှစ်ခု ကွာခြားမှုကို တိုင်းခြင်း။ `CE(p, q) − H(p)`။ သုညအောက် မရောက်ပါ။ | Module 04 · အခြေခံသဘောတရား |
| **Perplexity** | cross-entropy ကို ပြန်ဖော်ထားသည့် ကိန်း။ Language model ၏ ခန့်မှန်းနိုင်စွမ်းကို တိုင်းသည်။ | Module 04 · အခြေခံသဘောတရား |
| **Logits** | softmax မတိုင်မီ model ၏ အကြမ်း score များ။ အပေါင်းအနုတ် ကန့်သတ်မရှိပါ။ | Module 04 · Softmax နှင့် logits |
| **Softmax** | logits ကို exp တင်ပြီး ပေါင်းလဒ်ဖြင့် စား၍ probability အဖြစ် ပြောင်းခြင်း။ | Module 04 · Softmax နှင့် logits |
| **Cross-entropy loss** | မှန်ကန်သော class ၏ probability ကို −log ယူခြင်း။ မှန်ကန်လေ နည်းလေ ဖြစ်သည်။ | Module 04 · အသုံးချခြင်း |
| **Label smoothing** | one-hot label ကို အနည်းငယ် ဖြန့်ပေး၍ overconfidence ကို လျော့စေသည့်နည်း။ | Module 04 · သတိထားရမည့်အချက်များ |

## Module 05 — Structure: PCA & SVD (ပုံသဏ္ဍာန်ကို ရှာဖွေခြင်း)

| Term | မြန်မာ ရှင်းလင်းချက် | တွေ့ရသည့်နေရာ |
|---|---|---|
| **Data matrix** | ဥပမာတစ်ခုကို row တစ်ခု၊ feature တစ်ခုကို column တစ်ခုအဖြစ် စီထားသည့် matrix။ | Module 05 · အခြေခံသဘောတရား |
| **Centering** | feature တစ်ခုချင်းစီ၏ mean ကို နုတ်၍ data ကို origin ပတ်လည် ရွှေ့ခြင်း။ PCA ၏ ပထမအဆင့်။ | Module 05 · အခြေခံသဘောတရား |
| **Covariance matrix** | feature နှစ်ခု မည်သို့ အတူပြောင်းသည်ကို ပြသည့် matrix။ Diagonal တွင် variance များ ရှိသည်။ | Module 05 · အခြေခံသဘောတရား |
| **Eigenvector** | matrix ဖြင့်မြှောက်လျှင် ဦးတည်ချက်မပြောင်းဘဲ အလျားသာ ပြောင်းသည့် vector။ | Module 05 · အခြေခံသဘောတရား |
| **Eigenvalue** | eigenvector ၏ အလျား မည်မျှပြောင်းသည်ကို ပြသည့်ကိန်း `λ`။ | Module 05 · အခြေခံသဘောတရား |
| **Power iteration** | matrix ကို ထပ်ခါထပ်ခါ မြှောက်၍ အကြီးဆုံး eigenvalue ၏ eigenvector ကို ရှာသည့်နည်း။ | Module 05 · အခြေခံသဘောတရား |
| **Principal component (PC)** | variance အများဆုံးရှိသည့် ဦးတည်ချက်။ Covariance matrix ၏ eigenvector များ ဖြစ်သည်။ | Module 05 · PCA |
| **Explained variance ratio** | PC တစ်ခုက စုစုပေါင်း variance ၏ မည်မျှကို ဖမ်းယူသည်ကို ပြသည့် အချိုး။ | Module 05 · PCA |
| **PCA** | data ကို variance အများဆုံး ဦးတည်ချက်များပေါ်သို့ projection ချ၍ dimension လျော့သည့်နည်း။ | Module 05 · PCA |
| **SVD (A = UΣVᵀ)** | matrix တိုင်းကို rotation–scaling–rotation သုံးဆင့်အဖြစ် ခွဲခြမ်းသည့်နည်း။ | Module 05 · SVD |
| **Singular value (σ)** | SVD ၏ Σ diagonal ပေါ်ရှိ scaling တန်ဖိုးများ။ `AᵀA` ၏ eigenvalue များ၏ square root။ | Module 05 · SVD |
| **Rank** | matrix ၏ သီးခြားလွတ်လပ်သော ဦးတည်ချက် အရေအတွက်။ သုညမဟုတ်သော singular value အရေအတွက်နှင့် တူသည်။ | Module 05 · SVD |
| **Eckart–Young theorem** | rank-k ဖြင့် အနီးစပ်ဆုံး ကိုယ်စားပြုလျှင် error သည် ဖြတ်ပစ်သည့် singular value များ၏ ပေါင်းလဒ်ဖြစ်သည်ဟု ဆိုသည့် သီအိုရီ။ | Module 05 · SVD |
| **Low-rank approximation** | singular value အကြီးများကိုသာ ထား၍ matrix ကို ချုံ့ရေးခြင်း။ Compression နှင့် denoising တွင် သုံးသည်။ | Module 05 · ML တွင် အသုံးချခြင်း |

## Module 06 — Numbers in the Machine (စက်ထဲက ကိန်းများ)

| Term | မြန်မာ ရှင်းလင်းချက် | တွေ့ရသည့်နေရာ |
|---|---|---|
| **Tensor** | dimension များစွာရှိသော ကိန်းအစု။ Rank၊ shape၊ dtype ဖြင့် ဖော်ပြသည်။ | Module 06 · အခြေခံသဘောတရား |
| **Rank / Shape** | rank သည် dimension အရေအတွက်၊ shape သည် dimension တစ်ခုချင်းစီ၏ အကျယ်။ `(2, 3)` သည် rank 2။ | Module 06 · အခြေခံသဘောတရား |
| **Broadcasting** | shape မတူသော tensor များကို စည်းမျဉ်းအတိုင်း ချဲ့၍ element-wise တွက်နိုင်စေခြင်း။ | Module 06 · အခြေခံသဘောတရား |
| **IEEE 754** | floating point ကို သိမ်းသည့် စံသတ်မှတ်ချက်။ Sign၊ exponent၊ mantissa သုံးပိုင်း ပါသည်။ | Module 06 · Floating point |
| **Machine epsilon (ε)** | 1 နှင့် နောက်ထပ် ကိုယ်စားပြုနိုင်သော ကိန်းအကြား ကွာခြားချက်။ Double တွင် `≈ 2.22 × 10⁻¹⁶`။ | Module 06 · Floating point |
| **Overflow / Underflow** | ကိန်း ကြီးလွန်း၍ infinity ဖြစ်ခြင်း (overflow)၊ ငယ်လွန်း၍ သုညဖြစ်ခြင်း (underflow)။ | Module 06 · Floating point |
| **Stable softmax** | logits မှ အကြီးဆုံးကို နုတ်ပြီးမှ exp တင်ခြင်း။ Overflow ကို ကာကွယ်သည်။ | Module 06 · Softmax stability |
| **Log-sum-exp** | `log Σ exp` ကို တည်ငြိမ်စွာ တွက်သည့်နည်း။ `max + log Σ exp(x − max)`။ | Module 06 · Softmax stability |
| **Kahan summation** | rounding error ကို compensation term ဖြင့် ပြန်ဖြည့်၍ ပေါင်းသည့်နည်း။ | Module 06 · အခြေခံသဘောတရား |
| **Mixed precision** | တွက်ချက်မှုကို precision နိမ့်ဖြင့် လုပ်ပြီး အရေးကြီးသည့်နေရာတွင် precision မြင့် သုံးခြင်း။ GPU တွင် မြန်စေသည်။ | Module 06 · Mixed precision |
| **FLOPs** | floating point operation အရေအတွက်။ Matmul `(m×k)(k×n)` တွင် `2mkn` ခန့်။ | Module 06 · အခြေခံသဘောတရား |

## Module 07 — Measuring & Judging (တိုင်းတာခြင်းနှင့် အကဲဖြတ်ခြင်း)

| Term | မြန်မာ ရှင်းလင်းချက် | တွေ့ရသည့်နေရာ |
|---|---|---|
| **Norm** | vector ၏ အလျားကို တိုင်းသည့်နည်း။ L1၊ L2၊ L∞ စသည်ဖြင့် ရှိသည်။ | Module 07 · Norms နှင့် distances |
| **L1 distance (Manhattan)** | coordinate ကွာခြားချက်များ၏ absolute value ပေါင်းလဒ်။ | Module 07 · Norms နှင့် distances |
| **L2 distance (Euclidean)** | ကွာခြားချက်များကို နှစ်ထပ်တင်ပေါင်းပြီး square root ယူခြင်း။ | Module 07 · Norms နှင့် distances |
| **L∞ distance (Chebyshev)** | coordinate ကွာခြားချက်များထဲမှ အကြီးဆုံး။ | Module 07 · Norms နှင့် distances |
| **Cosine similarity** | ဦးတည်ချက် တူညီမှုကို တိုင်းခြင်း။ အလျားကို ဖယ်ထားသည်။ | Module 07 · Norms နှင့် distances |
| **Mahalanobis distance** | covariance ကို ထည့်စဉ်းစားသည့် အကွာအဝေး။ Feature များ ဆက်စပ်နေလျှင် Euclidean ထက် သင့်တော်သည်။ | Module 07 · Norms နှင့် distances |
| **Mean / Variance** | ပျမ်းမျှတန်ဖိုးနှင့် ပျံ့နှံ့မှု။ Sample variance တွင် `n − 1` ဖြင့် စားသည်။ | Module 07 · Descriptive statistics |
| **Z-score** | တန်ဖိုးတစ်ခုသည် mean မှ standard deviation မည်မျှ ဝေးသည်ကို ပြခြင်း။ | Module 07 · Descriptive statistics |
| **Pearson correlation** | linear ဆက်စပ်မှုကို တိုင်းခြင်း။ −1 မှ 1 အကြား။ | Module 07 · Correlation |
| **Spearman correlation** | အဆင့် (rank) ဖြင့် တွက်သည့် correlation။ Monotonic ဆက်စပ်မှုကို ဖမ်းယူသည်။ | Module 07 · Correlation |
| **Convex function** | မျဉ်းတစ်ကြောင်းဆွဲလျှင် function ၏ အပေါ်ဘက်တွင် ရှိနေသည့် ပုံစံ။ Local minimum သည် global minimum ဖြစ်သည်။ | Module 07 · Convexity |
| **Jensen's inequality** | convex function တွင် `f(E[X]) ≤ E[f(X)]` ဖြစ်သည်ဟု ဆိုသည့် နိယာမ။ | Module 07 · Convexity |
| **Hessian** | second derivative များ၏ matrix။ Positive definite ဖြစ်လျှင် convex ဖြစ်သည်။ | Module 07 · Convexity |

## Module 08 — Waves, Graphs & Randomness (လှိုင်းများ၊ ဂရပ်များ၊ ကျပန်းဖြစ်မှု)

| Term | မြန်မာ ရှင်းလင်းချက် | တွေ့ရသည့်နေရာ |
|---|---|---|
| **Complex number** | `a + bj` ပုံစံ ကိန်း။ `j² = −1`။ လှိုင်းနှင့် လှည့်ပတ်မှုကို ဖော်ပြရာတွင် သုံးသည်။ | Module 08 · Complex numbers |
| **Conjugate** | `a + bj` ၏ conjugate သည် `a − bj`။ မြှောက်လျှင် `a² + b²` ရသည်။ | Module 08 · Complex numbers |
| **Modulus** | complex number ၏ အလျား `|a + bj| = √(a² + b²)`။ | Module 08 · Complex numbers |
| **DFT** | signal ကို frequency အလိုက် ခွဲခြမ်းသည့် transform။ `O(N²)`။ | Module 08 · Fourier transform |
| **FFT** | DFT ကို `O(N log N)` ဖြင့် တွက်သည့် algorithm။ Cooley–Tukey 1965။ | Module 08 · Fourier transform |
| **Frequency bin** | DFT output ၏ k-th နေရာ။ Signal ထဲရှိ frequency တစ်ခု၏ ပမာဏကို ပြသည်။ | Module 08 · Fourier transform |
| **Graph (node, edge)** | အမှတ်များနှင့် ၎င်းတို့အကြား ဆက်သွယ်မှုများ။ ကွန်ရက်၊ molecule၊ social network တို့ကို ကိုယ်စားပြုသည်။ | Module 08 · Graph theory |
| **BFS** | အလွှာလိုက် ဖြန့်လျှောက်သည့်နည်း။ Unweighted shortest path ကို ပေးသည်။ | Module 08 · Graph theory |
| **DFS** | ဖြစ်နိုင်သလောက် နက်အောင် ဆင်းလျှောက်သည့်နည်း။ Connectivity နှင့် cycle ရှာရာတွင် သုံးသည်။ | Module 08 · Graph theory |
| **Markov chain** | နောက်အခြေအနေသည် လက်ရှိအခြေအနေပေါ်တွင်သာ မူတည်သည့် ကျပန်းလုပ်ငန်းစဉ်။ | Module 08 · Stochastic processes |
| **Random walk** | ကျပန်းဦးတည်ချက်ဖြင့် တစ်လှမ်းချင်း ရွှေ့ခြင်း။ `E[S_n²] = n`၊ `sd = √n`။ | Module 08 · Stochastic processes |
| **Diffusion model** | data ကို noise အဖြစ် တဖြည်းဖြည်း ပြောင်းပြီး ပြန်ဖယ်ထုတ်သည့်နည်းဖြင့် သင်ယူသည့် generative model။ | Module 08 · Diffusion |

စုစုပေါင်း term 126 ခု၊ quiz မေးခွန်း 47 ခု ပါဝင်သည်။
