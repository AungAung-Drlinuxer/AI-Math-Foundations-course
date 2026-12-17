# Module 05 — Quiz

မေးခွန်း ၆ ခု။ ရွေးချယ်စရာ ၄ ခုစီ။ အဖြေမှန်နှင့် ရှင်းလင်းချက်ကို အောက်တွင် ဖော်ပြထားသည်။

**မေးခွန်း 1။** Spam class တွင် "free" 80 ကြိမ်၊ စုစုပေါင်း word 150 လုံး၊ vocabulary 3 လုံးရှိသည်။ Laplace smoothing (alpha=1) ဖြင့် P(free | spam) သည် မည်မျှနည်း။

- A. 80/150 = 0.533
- B. 81/153 = 0.529
- C. 81/150 = 0.540
- D. 80/153 = 0.523

**အဖြေ — B။** Numerator တွင် count + alpha = 81၊ denominator တွင် total + alpha × vocab_size = 150 + 3 = 153 ဖြစ်ရမည်။ နှစ်ဖက်လုံး ညီညာစွာ ပေါင်းထည့်မှ probability များ၏ ပေါင်းလဒ် 1 ဖြစ်နေမည် ဖြစ်သည်။

**မေးခွန်း 2။** Bayes' theorem တွင် evidence term P(features) ကို class နှိုင်းယှဉ်ရာ၌ လျစ်လျူရှုနိုင်သည်မှာ အဘယ်ကြောင့်နည်း။

- A. ၎င်းသည် အမြဲ 1 ဖြစ်သောကြောင့်
- B. ၎င်းသည် class အားလုံးအတွက် တူညီသော constant ဖြစ်သောကြောင့်
- C. ၎င်းသည် တွက်ရန် ခက်ခဲလွန်းသောကြောင့်
- D. ၎င်းသည် prior ထက် ငယ်သောကြောင့်

**အဖြေ — B။** P(features) သည် class ပေါ် မမူတည်သဖြင့် class တိုင်း၏ posterior ကို တူညီစွာ scale လုပ်သည်။ Ranking (argmax) ကို မပြောင်းလဲစေသောကြောင့် ဖြုတ်ထားနိုင်သည်။

**မေးခွန်း 3။** Training တွင် လုံးဝမပါဖူးသော word တစ်လုံး test email တွင် ပေါ်လာလျှင် smoothing မပါသော Multinomial NB တွင် မည်သို့ဖြစ်သနည်း။

- A. ထို word ကို ကျော်သွားပြီး ကျန် word များဖြင့် ဆုံးဖြတ်သည်
- B. ထို class ၏ posterior သုညဖြစ်ပြီး အခြား evidence အားလုံး ပျက်စီးသွားသည်
- C. Prior သာ ကျန်ပြီး ဆုံးဖြတ်သည်
- D. Model သည် error တက်ပြီး ရပ်သွားသည်

**အဖြေ — B။** P(word | class) = 0 ဖြစ်သွားပြီး likelihood product တစ်ခုလုံးကို သုညဖြစ်စေသည်။ ထို့ကြောင့် Laplace smoothing ဖြင့် count တိုင်းကို alpha ပေါင်းထည့်ကာ ကာကွယ်ရသည်။

**မေးခွန်း 4။** Probability ရာချီကို တိုက်ရိုက်မြှောက်ခြင်းအစား log ပေါင်းခြင်းကို သုံးရသည့် အဓိကအကြောင်းရင်းမှာ အဘယ်နည်း။

- A. တွက်ချက်မှု ပိုတိကျသောကြောင့်
- B. Floating-point underflow ကြောင့် product သုညဖြစ်သွားနိုင်သောကြောင့်
- C. Log သည် probability ထက် ကြီးသောကြောင့်
- D. Prior ကို ဖယ်ထုတ်နိုင်သောကြောင့်

**အဖြေ — B။** 1 ထက်ငယ်သော ကိန်းများစွာ မြှောက်လျှင် floating point ၏ အောက်ဆုံးကန့်သတ်ချက်အောက် ရောက်ပြီး သုညဖြစ်သွားသည်။ log(a·b) = log a + log b ဖြစ်ပြီး log သည် monotonic ဖြစ်သဖြင့် argmax ရလဒ် မပြောင်းလဲပေ။

**မေးခွန်း 5။** အရွယ်အရည်အတွက် (ပန်းပွင့်အလျား၊ အလေးချိန်ကဲ့သို့) continuous feature များအတွက် အသင့်တော်ဆုံး Naive Bayes variant မှာ အဘယ်နည်း။

- A. MultinomialNB
- B. BernoulliNB
- C. GaussianNB
- D. LogisticRegression

**အဖြေ — C။** GaussianNB သည် feature တစ်ခုချင်းကို class အလိုက် mean/variance ရှိ normal distribution အဖြစ် model လုပ်သဖြင့် continuous value များအတွက် သဘာဝကျသည်။ Multinomial သည် count၊ Bernoulli သည် binary အတွက် ဖြစ်သည်။ LogisticRegression မှာ Naive Bayes variant မဟုတ်ပေ။

**မေးခွန်း 6။** Naive Bayes သည် အောက်ပါအခြေအနေများအနက် မည်သည့်အခါတွင် လုံးဝ လွဲမှားသွားနိုင်သနည်း။

- A. Vocabulary အလွန်ကြီးသည့်အခါ
- B. Class သည် feature နှစ်ခု၏ combination (XOR ကဲ့သို့) ပေါ်တွင်သာ မူတည်သည့်အခါ
- C. Training data နည်းသည့်အခါ
- D. Word များစွာ ထပ်ခါထပ်ခါ ပါသည့်အခါ

**အဖြေ — B။** XOR pattern တွင် feature တစ်ခုချင်းစီသည် class အကြောင်း evidence မပေးနိုင်ပေ။ Independence ယူဆချက်အရ feature များကို သီးခြားစီသာ မြှောက်သော NB သည် nonlinear interaction ကို ကိုယ်စားပြုနိုင်ခြင်း မရှိသဖြင့် လုံးဝ လွဲသွားသည်။ ကျန်အခြေအနေများမှာ NB ၏ အားသာချက် ဖြစ်နိုင်သော အခြေအနေများ ဖြစ်သည်။