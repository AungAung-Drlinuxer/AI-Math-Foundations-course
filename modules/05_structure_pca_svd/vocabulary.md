# Module 05 — Vocabulary

ဤ module တွင် သုံးထားသည့် technical term များကို English အတိုင်းထားပြီး မြန်မာလို အတိုချုပ် ရှင်းပြထားသည်။
ပထမအကြိမ် တွေ့သည့်နေရာကို ညာဘက်ကော်လံတွင် ဖော်ပြထားသည်။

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

ဝေါဟာရများကို `WRITING_RULES.md` ၏ သတ်မှတ်ချက်နှင့်အညီ သုံးထားသည်။
