# Module 05 — Lab Exercises

Lab ဖိုင် — [lab.py](lab.py)။ Course root (`courses/ml`) မှ `python3 modules/05_naive_bayes/lab.py` ဖြင့် run ရမည်။ Standard library သာ အသုံးပြုသည်။ Exercise တစ်ခုချင်းသည် `assert` ဖြင့် စစ်ဆေးပြီး `[OK]` လိုင်း print သည်။ အားလုံးအောင်မြင်လျှင် `[PASS] All 4/4 exercises passed successfully.` print သည်။

## Exercise 1 — gaussian_pdf_and_prior

**ရည်ရွယ်ချက်** — Gaussian likelihood နှင့် class prior ကို လက်တွက်တန်ဖိုးဖြင့် စစ်ဆေးခြင်း။

**ပေးထားသည့် data** — mean = 0, variance = 1 ရှိသော Gaussian distribution၊ x = 1။ Email 100 စောင်တွင် spam 40 စောင်၊ not-spam 60 စောင်။

**implement လုပ်ရမည့်အရာ**

1. Gaussian PDF function `gaussian_pdf(x, mean, var)` — $\frac{1}{\sqrt{2\pi \cdot \text{var}}} \exp\left(-\frac{(x-\text{mean})^2}{2 \cdot \text{var}}\right)$။
2. x = 1 တွင် PDF တန်ဖိုးသည် analytic တန်ဖိုး $e^{-0.5}/\sqrt{2\pi} = 0.24197072…$ နှင့် 1e-12 အတွင်း တူကြောင်း စစ်ရမည်။
3. Mean တွင် PDF သည် အမြင့်ဆုံး ($1/\sqrt{2\pi \cdot \text{var}}$) ဖြစ်ကြောင်း စစ်ရမည်။
4. Prior — P(spam) = 0.4, P(not-spam) = 0.6 နှင့် log P(spam) ≈ -0.916291 ကို စစ်ရမည်။

**အောင်မြင်မှုကို စစ်သည့် နည်းလမ်း** — `assert` လေးခု (PDF တန်ဖိုး၊ peak၊ prior နှစ်ခု၊ log prior) အားလုံး pass ဖြစ်ပြီး `[OK] exercise_1` print ခြင်း။

## Exercise 2 — naive_bayes_fit_predict

**ရည်ရွယ်ချက်** — Gaussian Naive Bayes ကို 2-feature tiny data ပေါ်တွင် fit လုပ်ပြီး posterior argmax မှန်ကန်ကြောင်း စစ်ခြင်း။

**ပေးထားသည့် data** — Sample 8 ခု၊ feature 2 ခု။ Class 0 သည် [1, 1] ဝန်းကျင် cluster 4 ခု၊ class 1 သည် [5, 5] ဝန်းကျင် cluster 4 ခု။

**implement လုပ်ရမည့်အရာ**

1. `GaussianNB.fit(X, y)` — class တစ်ခုချင်း၊ feature တစ်ခုချင်း၏ mean၊ population variance (+1e-9 smoothing)၊ log prior တွက်သိမ်းခြင်း။
2. `predict(x)` — class တိုင်းအတွက် log prior + Gaussian log PDF ပေါင်းလဒ်တွက်ပြီး argmax ယူခြင်း။
3. Test point [1.0, 1.0] သည် class 0၊ [5.0, 5.0] သည် class 1 ဖြစ်ကြောင်း စစ်ရမည်။
4. Class sample အရေအတွက် တူညီသဖြင့် log prior နှစ်ခု တူညီကြောင်း စစ်ရမည်။

**အောင်မြင်မှုကို စစ်သည့် နည်းလမ်း** — Prediction နှစ်ခုနှင့် log score နှိုင်းယှဉ်ချက်များ၏ `assert` များ pass ဖြစ်ပြီး `[OK] exercise_2` print ခြင်း။

## Exercise 3 — laplace_smoothing

**ရည်ရွယ်ချက်** — Training တွင် မတွေ့ဖူးသော token ကြောင့် zero probability ဖြစ်မှုကို Laplace smoothing ဖြင့် ကာကွယ်ကြောင်း ပြသခြင်း။

**ပေးထားသည့် data** — Vocabulary 5 လုံး (free, win, meeting, report, unicorn)။ Spam count — free 5, win 3။ Ham count — meeting 4, report 3။ "unicorn" သည် မည်သည့် class တွင်မဆို count 0။ Test document — ["free", "unicorn"]။

**implement လုပ်ရမည့်အရာ**

1. Smoothing မပါဘဲ joint probability တွက်ခြင်း — နှစ် class လုံး သုညဖြစ်ကြောင်း စစ်ရမည်။
2. Alpha = 1 ဖြင့် $P(w \mid c) = (\text{count} + 1)/(\text{total} + 5)$ တွက်ခြင်း။
3. P(unicorn | spam) = 1/13 > 0 နှင့် P(unicorn | ham) = 1/12 > 0 ဖြစ်ကြောင်း စစ်ရမည်။
4. Equal prior ဖြင့် log score တွက်ပြီး "free" evidence ကြောင့် spam အနိုင်ရကြောင်း စစ်ရမည်။

**အောင်မြင်မှုကို စစ်သည့် နည်းလမ်း** — Zero product၊ smoothed probability တန်ဖိုး၊ prediction ၏ `assert` များ pass ဖြစ်ပြီး `[OK] exercise_3` print ခြင်း။

## Exercise 4 — spam_filter_tiny

**ရည်ရွယ်ချက်** — Word-count Multinomial Naive Bayes spam filter ကို toy message 6 ခုပေါ်တွင် တည်ဆောက်ခြင်း။

**ပေးထားသည့် data** — Spam message 3 ခု ("free cash prize win", "win free prize now", "free money win cash")၊ ham message 3 ခု ("meeting report project", "project schedule meeting", "report meeting schedule")။

**implement လုပ်ရမည့်အရာ**

1. `MultinomialNB(alpha=1.0).fit(docs, labels)` — vocabulary တည်ဆောက်ခြင်း၊ class တစ်ခုချင်း၏ word count ရေတွက်ခြင်း၊ Laplace smoothing ဖြင့် log probability တွက်ခြင်း၊ log prior သိမ်းခြင်း။
2. `predict(doc)` — log prior + token တိုင်း၏ log probability ပေါင်းပြီး argmax ယူခြင်း။
3. Message 6 ခုလုံး predict လုပ်ပြီး အနည်းဆုံး 5/6 မှန်ကန်ကြောင်း စစ်ရမည်။

**အောင်မြင်မှုကို စစ်သည့် နည်းလမ်း** — `assert correct >= 5` pass ဖြစ်ပြီး message တစ်ခုချင်း၏ prediction လိုင်းများနှင့် `[OK] exercise_4` print ခြင်း။ နောက်ဆုံးတွင် `[PASS] All 4/4 exercises passed successfully.` ဖြစ်ရမည်။