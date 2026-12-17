# Module 06 — Quiz

မေးခွန်း ၆ ခု။ ရွေးချယ်စရာ ၄ ခုစီ။ အဖြေမှန်နှင့် ရှင်းလင်းချက်ကို အောက်တွင် ဖော်ပြထားသည်။

**မေးခွန်း 1။** Cat 6 ကောင်၊ dog 4 ကောင် ပါသော node ၏ Gini impurity သည် မည်မျှနည်း။

- A. 0.24
- B. 0.48
- C. 0.50
- D. 0.97

**အဖြေ — B။** Gini = 1 − (0.6² + 0.4²) = 1 − (0.36 + 0.16) = 1 − 0.52 = 0.48 ဖြစ်သည်။ 0.97 မှာ entropy (bits) ဖြစ်ပြီး 0.50 မှာ 50/50 အခြေအနေ၏ Gini ဖြစ်သည်။

**မေးခွန်း 2။** Binary classification တွင် class နှစ်ခု 50/50 တူညီနေသော node ၏ entropy သည် မည်မျှနည်း။

- A. 0.0 bits
- B. 0.5 bits
- C. 1.0 bit
- D. 2.0 bits

**အဖြေ — C။** Entropy = −(0.5·log2(0.5) + 0.5·log2(0.5)) = −(0.5·(−1) + 0.5·(−1)) = 1.0 bit ဖြစ်သည်။ Binary အခြေအနေတွင် ဤတန်ဖိုးသည် အမြင့်ဆုံး မရေရာမှု ဖြစ်သည်။

**မေးခွန်း 3။** X = 1..6, y = [0,0,0,1,1,1] အတွက် Gini criterion ဖြင့် အကောင်းဆုံး threshold မှာ အဘယ်နည်း။

- A. 2.5
- B. 3.0
- C. 3.5
- D. 4.5

**အဖြေ — C။** Threshold 3.5 သည် left တွင် class 0 သုံးခု၊ right တွင် class 1 သုံးခု ဟူ၍ pure child နှစ်ခု ဖြစ်စေသည်။ Gain = parent Gini 0.5 − 0 = 0.5 ဖြစ်ပြီး အခြား threshold များထက် မြင့်သည်။ Threshold ကို distinct value နှစ်ခုကြား midpoint တွင် ထားရမည် ဖြစ်သဖြင့် 3.0 မဟုတ်ပေ။

**မေးခွန်း 4။** Random forest တွင် split တိုင်း၌ random feature subset ကိုသာ စဉ်းစားရသည့် အဓိကအကြောင်းရင်းမှာ အဘယ်နည်း။

- A. Training ကို မြန်စေရန်
- B. Tree များကို decorrelate လုပ်ပြီး averaging ၏ variance လျှော့ချမှုကို အားကောင်းစေရန်
- C. Feature အားလုံး၏ importance တူညီစေရန်
- D. Overfitting ကို လုံးဝဖယ်ရှားရန်

**အဖြေ — B။** Feature randomization မရှိလျှင် dominant feature တစ်ခုပေါ်တွင် tree အားလုံး တူညီစွာ split လုပ်ပြီး correlated ဖြစ်သွားသည်။ Correlated model များကို average လုပ်ခြင်းသည် variance လျှော့ချမှု နည်းပါးသည်။ Randomness က ကွဲပြားမှုကို ဖန်တီးပေးသည်။

**မေးခွန်း 5။** Noisy label 20% ပါသော data တွင် unlimited depth tree ၏ train accuracy သည် 1.0 ဖြစ်သော်လည်း test accuracy ကျဆင်းသည်။ ဤဖြစ်စဉ်ကို မည်သို့ခေါ်သနည်း။

- A. Underfitting
- B. Overfitting
- C. Data drift
- D. Calibration error

**အဖြေ — B။** Tree သည် noise ကိုပါ မှတ်သားသွားခြင်း ဖြစ်သည် — training data နှင့် အလွန်အကျွံ ကိုက်ညီပြီး data အသစ်တွင် မှားယွင်းခြင်း ဖြစ်သည်။ Max depth ကဲ့သို့ pre-pruning ဖြင့် ထိန်းချုပ်နိုင်သည်။

**မေးခွန်း 6။** ID column ကဲ့သို့ high-cardinality feature တစ်ခုသည် MDI importance တွင် အဆင့်မြင့်နေသော်လည်း အမှန်တကယ် အရေးမကြီးပေ။ ဤ bias ကို စစ်ဆေးရန် အကောင်းဆုံးနည်းလမ်းမှာ အဘယ်နည်း။

- A. Tree ၏ depth တိုးကြည့်ခြင်း
- B. Permutation importance တွက်ခြင်း
- C. Entropy အစား Gini ပြောင်းသုံးခြင်း
- D. Bootstrap sample အရေအတွက် လျှော့ခြင်း

**အဖြေ — B။** Permutation importance သည် ထို feature ၏ value များကို shuffle လုပ်ပြီး accuracy ကျဆင်းမှုကို တိုင်းတာသည်။ Noise feature သည် shuffle လုပ်သော်လည်း accuracy မကျဆင်းသဖြင့် importance နိမ့်ကြောင်း ဖော်ထုတ်နိုင်သည်။ MDI မှာ split point များသော feature ဘက်သို့ biased ဖြစ်နေခြင်း ဖြစ်သည်။