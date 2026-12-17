# Module 11 — Quiz

**မေးခွန်း 1။** Filter method နှင့် wrapper method ၏ အဓိက ကွာခြားချက်မှာ အဘယ်နည်း။
- A. Filter သည် model train လုပ်၍ ရွေးပြီး wrapper သည် statistical score ဖြင့် ရွေးသည်။
- B. Filter သည် model မပါဘဲ statistical score ဖြင့် ရွေးပြီး wrapper သည် model performance ဖြင့် subset ရွေးသည်။
- C. Filter သည် nonlinear ဆက်နွယ်မှုကိုသာ ဖမ်းနိုင်ပြီး wrapper သည် linear ကိုသာ ဖမ်းနိုင်သည်။
- D. နှစ်ခုလုံးသည် training အတွင်း၌ပင် selection လုပ်သည်။

**အဖြေ — B။** Filter သည် variance, mutual information ကဲ့သို့ statistical measure ဖြင့် feature တစ်ခုချင်းစီကို score ပေးသည်။ Wrapper သည် model ကို ထပ်ခါထပ်ခါ train လုပ်၍ performance ကို score အဖြစ် သုံးသည်။ Training အတွင်း selection လုပ်ခြင်းမှာ embedded method ဖြစ်သည်။

**မေးခွန်း 2။** Feature တစ်ခုသည် target နှင့် Pearson correlation သုည ဖြစ်သော်လည်း mutual information မြင့်နေသည်။ အကြောင်းရင်းမှာ အဘယ်နည်း။
- A. Correlation တွက်ချက်မှု မှားယွင်းနေသည်။
- B. Mutual information သည် noise ကို အမြဲ မြင့်အောင် တွက်တတ်သည်။
- C. ဆက်နွယ်မှုသည် quadratic ကဲ့သို့ nonlinear ဖြစ်၍ correlation က မဖမ်းနိုင်သော်လည်း MI က ဖမ်းနိုင်သည်။
- D. Feature ၏ variance သုည ဖြစ်နေသည်။

**အဖြေ — C။** Correlation သည် linear ဆက်နွယ်မှုကိုသာ တိုင်းသည်။ Quadratic သို့မဟုတ် periodic ဆက်နွယ်မှုတွင် correlation သုည ဖြစ်နိုင်သော်လည်း dependency ရှိနေသဖြင့် MI မြင့်သည်။ ဤအချက်သည် MI ၏ အဓိက အားသာချက် ဖြစ်သည်။

**မေးခွန်း 3။** L1 (Lasso) penalty သည် weight ကို သုည အတိအကျ ချနိုင်သည့် အကြောင်းရင်းမှာ အဘယ်နည်း။
- A. L1 ၏ diamond ပုံ constraint region ၏ ထောင့်စွန်းတွင် optimal solution တည်တတ်၍ ထိုနေရာတွင် weight သုည ဖြစ်သည်။
- B. L1 သည် weight တိုင်းကို အမြဲ သုည ဖြစ်အောင် သတ်မှတ်သည်။
- C. L1 သည် gradient ကို လုံးဝ မတွက်ဘဲ ရွေးချယ်သည်။
- D. L1 ၏ စက်ဝိုင်းပုံ constraint တွင် ထောင့် မရှိသောကြောင့် ဖြစ်သည်။

**အဖြေ — A။** L1 penalty သည် weight space တွင် စိန်ပုံ (diamond) constraint ဖန်တီးပြီး solution သည် ထောင့်စွန်းတွင် တည်တတ်သည်။ ထောင့်တွင် weight တစ်ခု သို့မဟုတ် တစ်ခုထက်ပို၍ သုည ဖြစ်သည်။ စက်ဝိုင်းပုံ constraint မှာ L2 (ridge) ဖြစ်ပြီး weight ကျုံ့သော်လည်း သုည ရောက်ခဲသည်။

**မေးခွန်း 4။** Sample ၁၀၀၀ တွင် ၉၉၉ ခု၌ တန်ဖိုး 0.0 ဖြစ်သော feature ကို အဘယ်နည်းဖြင့် အရင်ဆုံး ဖယ်သင့်သနည်း။
- A. Permutation importance
- B. Variance threshold
- C. Recursive Feature Elimination
- D. Forward selection

**အဖြေ — B။** Near-constant feature ၏ variance သည် သုညနီးပါး ဖြစ်သဖြင့် variance threshold ဖြင့် ကုန်ကျစရိတ် သုညနီးပါးဖြင့် ဖယ်နိုင်သည်။ Target ကို မကြည့်ရသဖြင့် preprocessing အဆင့်အဖြစ် အသင့်တော်ဆုံး ဖြစ်သည်။ ကျန်နည်းများသည် မလိုအပ်ဘဲ ကုန်ကျစရိတ် မြင့်သည်။

**မေးခွန်း 5။** Random forest ၏ tree importance တွင် customer ID column သည် အရေးအကြီးဆုံး ဟု ပေါ်လာသည်။ ပထမဆုံး လုပ်သင့်သည့်အရာမှာ အဘယ်နည်း။
- A. ID column ကို model ၏ အဓိက feature အဖြစ် သတ်မှတ်သည်။
- B. Tree အရေအတွက် တိုး၍ ပြန် train လုပ်သည်။
- C. Permutation importance ဖြင့် sanity check လုပ်သည်။
- D. Threshold လျှော့၍ ID ကို ဆက်ထားသည်။

**အဖြေ — C။** ID ကဲ့သို့ high cardinality feature သည် sample တိုင်းကို ခွဲနိုင်သဖြင့် tree importance တွင် cardinality bias ကြောင့် အရေးကြီးဟု ထင်ရသည်။ Permutation importance တွင် shuffle လုပ်သော်လည်း performance မကျပါက ထို feature သည် အမှန်တကယ် အရေးမကြီးကြောင်း သိနိုင်သည်။

**မေးခွန်း 6။** Signal feature နှင့် ၎င်း၏ near-copy နှစ်ခုလုံး dataset ထဲတွင် ရှိနေသည်။ Permutation importance တွင် နှစ်ခုလုံး သုညနီးပါး ပေါ်လာသည်။ အကြောင်းရင်းနှင့် အဖြေမှာ အဘယ်နည်း။
- A. Model သည် feature နှစ်ခုလုံးကို လုံးဝ မသုံးသောကြောင့် ဖြစ်သည်။ နှစ်ခုလုံး ဖယ်ရမည်။
- B. တစ်ခုကို shuffle လုပ်သော်လည်း ကျန်တစ်ခုက အချက်အလက်ကို အစားထိုးပေးနိုင်သောကြောင့် ဖြစ်သည်။ Redundancy ဖယ်ပြီးမှ တိုင်းရမည်။
- C. Shuffle အကြိမ်ရေ နည်းလွန်းသောကြောင့် ဖြစ်သည်။ အကြိမ် ၁၀၀၀ လုပ်ရမည်။
- D. Permutation importance သည် correlated feature များအတွက် အမြဲ မှားယွင်းသောကြောင့် ဤနည်းကို လုံးဝ မသုံးသင့်။

**အဖြေ — B။** Correlated feature masking ဖြစ်သည် — copy တစ်ခု ပျက်သော်လည်း model သည် ကျန် copy မှ ဆက်သင်ယူနိုင်သဖြင့် performance မကျ။ Correlation filter ဖြင့် duplicate ကို အရင်ဖယ်ပြီးမှ importance တိုင်းလျှင် signal ၏ အမှန်တကယ် တန်ဖိုး ပေါ်လာသည် (lab exercise 4 ၏ နည်းလမ်း)။