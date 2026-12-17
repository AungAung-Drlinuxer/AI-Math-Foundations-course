# Module 01 — Vocabulary

ဤ module တွင် သုံးထားသည့် technical term များကို English အတိုင်းထားပြီး မြန်မာလို အတိုချုပ် ရှင်းပြထားသည်။
ပထမအကြိမ် တွေ့သည့်နေရာကို ညာဘက်ကော်လံတွင် ဖော်ပြထားသည်။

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

ဝေါဟာရများကို `WRITING_RULES.md` ၏ သတ်မှတ်ချက်နှင့်အညီ သုံးထားသည်။
