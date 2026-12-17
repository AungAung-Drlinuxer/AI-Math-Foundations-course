# Module 21 — Quiz

မေးခွန်း ၆ ခု။ ရွေးချယ်စရာ ၄ ခုစီ။ အဖြေမှန်နှင့် ရှင်းလင်းချက်ကို အောက်တွင် ဖော်ပြထားသည်။

**မေးခွန်း 1။** Payment basket ၏ amount distribution ပြောင်းလဲသော်လည်း amount တစ်ခုချင်း၏ fraud risk rule မပြောင်းလဲပါ။ ဤသည်မှာ မည်သည့် drift နည်း။

- A. Concept drift
- B. Covariate drift
- C. Prior drift
- D. Label delay

**အဖြေ — B။** `P(x)` ပြောင်းလဲပြီး `P(y | x)` မပြောင်းလဲသဖြင့် covariate drift ဖြစ်သည်။ Input monitor က မြင်နိုင်ပြီး model သည် input တစ်ခုချင်းအတွက် မှန်ကန်နေဆဲ ဖြစ်နိုင်သည်။

**မေးခွန်း 2။** Bin share `[0.5, 0.5]` (reference) နှင့် `[0.8, 0.2]` (current) အတွက် PSI သည် မည်မျှနည်း။

- A. 0.1695
- B. 0.3000
- C. 0.4159
- D. 0.6000

**အဖြေ — C။** `(0.8−0.5)·ln(0.8/0.5) + (0.2−0.5)·ln(0.2/0.5) = 0.3·ln(1.6) + 0.3·ln(2.5) = 0.415888` ဖြစ်သည်။ 0.25 အထက်ဖြစ်သဖြင့် significant shift band တွင် ကျသည်။

**မေးခွန်း 3။** Two-sample KS statistic `D` ၏ အဓိပ္ပာယ်မှာ အဘယ်နည်း။

- A. Sample နှစ်ခု၏ mean ကွာခြားချက်
- B. Empirical CDF နှစ်ခုကြား အကြီးဆုံး ဒေါင်လိုက်ကွာဟချက်
- C. Bin share နှစ်ခု၏ KL divergence
- D. Sample နှစ်ခု၏ variance အချိုး

**အဖြေ — B။** `D = max_x |F_reference(x) − F_current(x)|` ဖြစ်သည်။ တူညီသော sample အတွက် 0, လုံးဝမထပ်သော sample အတွက် 1 ဖြစ်ပြီး bin ခွဲရန် မလိုပါ။

**မေးခွန်း 4။** Feature 50 ခုကို နာရီတိုင်း alpha = 0.05 ဖြင့် စစ်လျှင် ဘာမှမပြောင်းသည့်တိုင် တစ်ရက်လျှင် false alarm မည်မျှ ခန့်မှန်းရသနည်း။

- A. 1.2 ခု
- B. 12 ခု
- C. 60 ခု
- D. 1200 ခု

**အဖြေ — C။** 50 feature × 24 နာရီ × 0.05 = 60 ခု ဖြစ်သည်။ ထို့ကြောင့် Bonferroni correction, effect size requirement နှင့် persistence rule တို့ဖြင့် alert rate ကို လျှော့ချရမည်။

**မေးခွန်း 5။** Concept drift အတည်ပြုပြီးနောက် ပထမဆုံး လုပ်သင့်သည့် action မှာ အဘယ်နည်း။

- A. Label အဟောင်းများဖြင့် ချက်ချင်း retrain လုပ်ခြင်း
- B. Label အသစ် စုဆောင်းခြင်း
- C. Decision threshold ကို ကျပန်းရွှေ့ခြင်း
- D. Input monitor များကို ပိတ်ထားခြင်း

**အဖြေ — B။** Concept drift တွင် `P(y | x)` ပြောင်းလဲသဖြင့် label အဟောင်းဖြင့် retrain လျှင် concept အဟောင်းကိုပင် ပြန်သင်ပေးမည်။ Label အသစ် အရင်စုပြီးမှ retrain လုပ်ရမည်။

**မေးခွန်း 6။** Sample အလွန်ကြီးသည့်အခါ KS p-value သုညသို့ ချဉ်းကပ်သွားသော်လည်း alert မထုတ်သင့်သည့် အကြောင်းရင်းမှာ အဘယ်နည်း။

- A. P-value သည် sample size နှင့် မသက်ဆိုင်သောကြောင့်
- B. လက်တွေ့အရေးမပါသော ကွာဟချက်ပင် significant ဖြစ်လာနိုင်ပြီး effect size `D` ကိုပါ စစ်ရမည်သောကြောင့်
- C. KS test သည် sample ကြီးလျှင် အလုပ်မလုပ်တော့သောကြောင့်
- D. P-value သုညဖြစ်လျှင် တွက်ချက်မှု မှားယွင်းနေသောကြောင့်

**အဖြေ — B။** Window တစ်ခုလျှင် event တစ်သန်းရှိလျှင် 0.02 standard deviation ရွေ့ခြင်းပင် significant ဖြစ်လာသည်။ ထို့ကြောင့် `D` effect size နှင့် p-value နှစ်ခုလုံး threshold ဖြတ်မှသာ alert ထုတ်ရမည်။
