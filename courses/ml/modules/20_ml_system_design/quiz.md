# Module 20 — Quiz

မေးခွန်း ၆ ခု။ ရွေးချယ်စရာ ၄ ခုစီ။ အဖြေမှန်နှင့် ရှင်းလင်းချက်ကို အောက်တွင် ဖော်ပြထားသည်။

**မေးခွန်း 1။** Churn model တစ်ခု၏ job သည် user top 5% ကိုသာ save offer ပို့သည်။ Offline metric အဖြစ် မည်သည့်အရာကို အဓိက တိုင်းသင့်သနည်း။

- A. AUC — threshold အားလုံးပေါ်တွင် ပျမ်းမျှ
- B. Top 5% threshold ရှိ precision
- C. Training set ၏ accuracy
- D. Model ၏ parameter အရေအတွက်

**အဖြေ — B။** Decision သည် top 5% ကိုသာ ထိတွေ့သဖြင့် ထို threshold ရှိ precision က decision နှင့် ကိုက်ညီသည်။ AUC သည် မသုံးမည့် threshold များကိုပါ အမှတ်ပေးနေသောကြောင့် ဤ job အတွက် မကိုက်ညီပါ။

**မေးခွန်း 2။** Online serving တွင် peak QPS 400, replica တစ်ခုက 200 QPS ကိုင်နိုင်ပြီး replica ဈေး $0.50/နာရီ ဖြစ်သည်။ အနည်းဆုံး replica 2 ခု လိုအပ်သည်။ တစ်နေ့ ကုန်ကျစရိတ် မည်မျှနည်း။

- A. $12.00
- B. $24.00
- C. $48.00
- D. $96.00

**အဖြေ — B။** `replicas = max(2, ceil(400 / 200)) = 2` ဖြစ်သည်။ `2 × $0.50 × 24 = $24.00` ဖြစ်သည်။ Lab ၏ online cost ဖော်မြူလာအတိုင်း တွက်ထားခြင်း ဖြစ်သည်။

**မေးခွန်း 3။** Entity 5M နှင့် lookup 2M/day ပုံသေ workload တွင် batch နှင့် online ၏ cost crossover သည် 12 runs/day ဖြစ်သည်။ 11 runs/day တွင် batch ဈေး $22.50 ဖြစ်လျှင် 12 runs/day တွင် batch ဈေး မည်မျှနည်း။

- A. $22.50
- B. $24.00
- C. $24.50
- D. $26.00

**အဖြေ — C။** Run တစ်ကြိမ်တိုးလျှင် prediction 5M တိုးသဖြင့် `5 × $0.40 = $2.00` တိုးသည်။ `$22.50 + $2.00 = $24.50` ဖြစ်သည်။ ဤတန်ဖိုးသည် online ၏ $24.00 ကို ကျော်သွားသဖြင့် 12 runs/day သည် crossover ဖြစ်သည်။

**မေးခွန်း 4။** 400 requests/second နှင့် latency 50 ms ရှိသော service တွင် Little's law အရ တစ်ပြိုင်နက် လုပ်ဆောင်ဆဲ request မည်မျှရှိသနည်း။

- A. 8 ခု
- B. 20 ခု
- C. 50 ခု
- D. 200 ခု

**အဖြေ — B။** `L = λ × W = 400 × 0.050 = 20` ခု ဖြစ်သည်။ Latency ကို second ဖြင့် ပြောင်းရမည် — 50 ms = 0.050 s။ Millisecond အတိုင်း ထည့်တွက်လျှင် 20,000 ဟု မှားမည်။

**မေးခွန်း 5။** Shadow deployment အဆင့်တွင် model အသစ်သည် မည်သည့်အရာကို လုပ်ဆောင်သနည်း။

- A. Traffic 1–5% အတွက် အမှန်တကယ် decision ချသည်
- B. Live traffic ၏ မိတ္တူကို ရပြီး prediction များကို log မှတ်ရုံသာ ဖြစ်သည်
- C. User များကို random ခွဲပြီး business metric တိုင်းသည်
- D. Model အဟောင်းကို အပြီးအပိုင် အစားထိုးသည်

**အဖြေ — B။** Shadow အဆင့်တွင် system က model အသစ်၏ prediction ကို ဘယ်တော့မှ မသုံးပါ။ Latency, error rate, prediction distribution ကိုသာ current model နှင့် နှိုင်းယှဉ်သည်။ A သည် canary၊ C သည် A/B test ဖြစ်သည်။

**မေးခွန်း 6။** Circuit breaker ၏ cooldown ကျော်ပြီး half-open state တွင် စမ်းသပ်ခေါ်ဆိုမှု တစ်ခု ပျက်သွားလျှင် ဘာဖြစ်သနည်း။

- A. Closed ဖြစ်ပြီး failure counter သုည ချသည်
- B. ချက်ချင်း open ပြန်ဖြစ်ပြီး cooldown အသစ် စတင်သည်
- C. Half-open အတိုင်း ဆက်နေပြီး နောက်ထပ် စမ်းသပ်ခွင့် ပေးသည်
- D. Fallback ကို အပြီးအပိုင် ရပ်တန့်သည်

**အဖြေ — B။** Half-open တွင် ပျက်လျှင် service သည် ပြန်မကောင်းသေးကြောင်း သက်သေ ဖြစ်သဖြင့် ချက်ချင်း open ပြန်ဖြစ်သည်။ အောင်မြင်မှသာ closed ဖြစ်ပြီး counter သုည ချသည်။ Lab တွင် t=12 ၌ ဤအဖြစ်အပျက် တိတိကျကျ ဖြစ်ပွားခဲ့သည်။