# Course Writing Rules — AI Math Foundations

ဤဖိုင်သည် ဤ course ၏ အရေးအသား စည်းမျဉ်း ဖြစ်သည်။ module တိုင်း မရေးမီ ဤဖိုင်ကို ဖတ်ရမည်။

## ၁. ဘာသာစကား နှင့် register

- စာသည် **မြန်မာဘာသာ** ဖြစ်သည်။ Code၊ command၊ file path၊ identifier၊ version၊ သင်္ချာအမည် (vector, matrix, gradient, entropy, eigenvalue, softmax, Fourier transform) အားလုံးကို English အတိုင်း ထားရမည်။
- Technical term များကို မြန်မာလို တိုက်ရိုက် ဘာသာပြန်၍ အဓိပ္ပာယ် မပျက်စေရ။ လိုအပ်သည့်နေရာတွင် အတိုချုပ် မြန်မာရှင်းလင်းချက် ထည့်ရမည်။
- **မြန်မာလို အသစ်တီထွင်သော term မဖန်တီးရ** (ဥပမာ eigenvector ကို "ကိုယ်ပိုင်ဗက်တာ"၊ gradient ကို "လျှောစီး"၊
  determinant ကို "အဆုံးအဖြတ်ကိန်း"၊ variance ကို "ကွဲလွင့်မှု" ဟု မရေးရ)။ ထို term များကို English အတိုင်း ရေးပြီး
  မြန်မာလို **ဘာကို ဆိုလိုသည်** ကိုသာ ရှင်းပြရမည်။ အဓိပ္ပာယ် တိကျမှုသည် မြန်မာစကားလုံး လှပမှုထက် ဦးစားပေးရမည်။
- English အတိုင်း ထားရမည့် စာရင်း (ဤစာရင်းတွင် မပါသည့် term များအတွက်လည်း အလားတူ စည်းမျဉ်း သက်ရောက်သည်) —
  vector, matrix, tensor, scalar, determinant, transpose, inverse, rank, basis, span, null space, eigenvector,
  eigenvalue, projection, dot product, norm, distance, derivative, partial derivative, gradient, gradient descent,
  learning rate, convex, chain rule, integral, limit, summation, probability, conditional probability, Bayes theorem,
  prior, posterior, likelihood, distribution, normal distribution, mean, median, variance, standard deviation,
  covariance, correlation, expected value, sampling, entropy, cross-entropy, KL divergence, mutual information,
  softmax, sigmoid, logit, log-likelihood, maximum likelihood, regularization, Fourier transform, frequency, spectrum,
  convolution, principal component, singular value decomposition, floating point, precision, rounding, catastrophic
  cancellation, overfitting, bias, variance trade-off။
- မြန်မာစာကြောင်းထဲတွင် English term ကို အလိုအလျောက် ရောနှော၍ ရေးနိုင်သည် (ဤ course သည် ထိုအလေ့အထကို သုံးသည်)။
  ကွင်းစကွင်းပိတ် ဖြင့် မြန်မာ အဓိပ္ပာယ် ထည့်လျှင် ထို အဓိပ္ပာယ်သည် တိကျရမည် — မတိကျလျှင် ကွင်းပိတ် မထည့်ဘဲ
  ရှင်းလင်းချက် စာကြောင်းအဖြစ် ရေးရမည်။
- **Formal written register** — `သည်` / `ပါသည်` / `ရမည်` / `ဖြစ်သည်`။ Genitive တွင် `၏` ကို သုံးရမည်။
- မသုံးရ — `ပါတယ်`၊ `ပါဘူး`၊ `ရမယ်`၊ `ဖြစ်တယ်`၊ `တဲ့`၊ `နဲ့`၊ `ဖို့`၊ `ရဲ့`၊ `နော်`၊ `ပေါ့`၊ `လို့`၊ `ဆိုတာ`၊ `ဒီ` (ဤနေရာတွင် ပြသည့်အနေဖြင့်)။
  လိုအပ်သည့်နေရာတွင် `ဤ` / `ထို` / `ယင်း` ကို သုံးရမည်။
- Emoji၊ အခြားဘာသာစကား အက္ခရာ (တရုတ်၊ ဂျပန်၊ ကိုရီးယား၊ ထိုင်း၊ Devanagari)၊ ideographic/fullwidth punctuation ကို လုံးဝ မသုံးရ။ မြန်မာ ပုဒ်ကြောင်း `။` နှင့် `၊` ကို သုံးရမည်။
- မေးခွန်းတိုများနှင့် ပြောဟန် စကားလုံးများ (`ဟုတ်လား?`၊ `ကြည့်ရအောင်`) ကို စာသားထဲ မထည့်ရ။ သင်္ချာနှင့် အင်ဂျင်နီယာ ရှင်းလင်းချင်း အသွင်ကိုသာ သုံးရမည်။

## ၂. Module တစ်ခု၏ တည်ဆောက်ပုံ

`README.md` → `explanation.md` → `exercise.md` → `solution.md` → `lab.py`။ ထို့ပြင် module တိုင်းတွင်
`vocabulary.md` (ဝေါဟာရဇယား) နှင့် `quiz.md` (ရွေးချယ်ဖြေ မေးခွန်းများ) ပါရမည်။

`explanation.md` ၏ အစဉ်သည် အောက်ပါအတိုင်း ဖြစ်ရမည်။

1. **`## ဇာတ်လမ်းအစ`** — အခန်း၏ ပြဿနာ သို့မဟုတ် လူ့အဖွဲ့အစည်း၏ လိုအပ်ချက်ကို ဇာတ်ကြောင်းဖြင့် ဖွင့်ရမည် (လူတစ်ဦး၊ အဖြစ်အပျက်တစ်ခု သို့မဟုတ် မေးခွန်းတစ်ခု)။
2. **`## သမိုင်းနောက်ခံ`** — အတွေးအခေါ် ဘယ်သူက ဘယ်အချိန်တွင် ဘယ်လိုစတင်ခဲ့သည်၊ မည်သည့် ပြဿနာကို ဖြေရှင်းရန် ပေါ်လာသည်၊ ယနေ့ AI တွင် ဘယ်နေရာတွင် ရှိနေသည်ကို ခိုင်မာသည့် သမိုင်းအချက်များဖြင့် ရေးရမည်။
3. **`## အခြေခံသဘောတရား`** — အဓိပ္ပာယ်၊ သင်္ကေတ၊ ပုံမှန် သင်္ချာဖော်ပြချက်၊ ရိုးရှင်းသည့် ဥပမာ။ ဖတ်သူသည် ဤစာမူကို ပထမဆုံးဖတ်သူဟု ယူဆရမည်။
4. **နည်းလမ်း နှိုင်းယှဉ်ချက် (table)** — နည်းလမ်း နှစ်ခု သို့မဟုတ် ပိုသော နည်းလမ်းများ၏ အသုံးချမှု၊ အားသာချက်၊ အားနည်းချက်။
5. **`## လက်တွေ့ဥပမာ`** — run နိုင်သည့် Python snippet နှင့် ၎င်း၏ တကယ် run ရလဒ်။ Snippet တိုင်းကို ကိုယ်တိုင် run ၍ ရလဒ်ကို ကူးထည့်ရမည်။
6. **`## သတိထားရမည့်အချက်များ`** — လက်တွေ့တွင် လွဲမှားလွယ်သည့်အချက်၊ numerical အန္တရာယ်၊ အသုံးမလွဲရန် ကန့်သတ်ချက်။
7. **`## မိမိကိုယ်ကို စစ်ဆေးခြင်း`** — မေးခွန်း ၄ ခု နှင့် အတိုချုပ် အဖြေ ၄ ခု။
8. **`## Technical review notes`** — စစ်ဆေးခဲ့သည့် အချက်၊ သမိုင်းအချက် အတိအကျ မစစ်နိုင်သေးသည့် နေရာ၊ ပြင်ထားသည့် နေရာ။

- အခန်းတိုင်း အရှည် — အနည်းဆုံး **၅၀၀၀ လုံး (characters)**။
- Heading များကို အခန်းတိုင်း တစ်ပုံစံတည်း မဖြစ်စေရ — အဓိကအပိုင်း ၈ ပိုင်း၏ အမည်ကို ထိန်းရမည်၊ သို့သော် subsection များကို အကြောင်းအရာအလိုက် ကွဲပြားစွာ ရေးရမည်။

## ၃. Figure နှင့် ပုံများ

- Module တိုင်းတွင် **Mermaid** figure ၂ ခုမှ ၃ ခုအထိ (`flowchart TD/LR`) ထည့်ရမည်။
- Figure တိုင်းကို ယင်း၏ အပေါ်တွင် `**Figure N — <ခေါင်းစဉ်>**` ဟူသော caption တပ်ရမည်။ figure ပြီးတိုင်း `**ပုံရှင်းလင်းချက် (Figure N):**` ဟူသော စာလုံးဖြင့် စတင်သည့် ရှင်းလင်းချက် စာပိုဒ် (၃–၅ လိုင်း) ပါရမည်။ နံပါတ်များသည် ၁ မှ စ၍ အစဉ်လိုက် ဖြစ်ရမည်။
- Module တိုင်းတွင် course ကိုယ်တိုင် ရေးထားသည့် SVG plate ပုံတစ်ပုံ (`../images/chXX_*.svg`) ကို ထည့်ရမည်။ Caption ကို ပုံအောက်တွင် `*Figure — <caption>*` အနေဖြင့် ရေးရမည်။
- သမိုင်းနောက်ခံအတွက် public domain ပုံတူ (Wikimedia Commons) ကို သုံးနိုင်သည်။ ပုံတိုင်း၏ အောက်တွင် `*ပုံ — <အမည်>, public domain, Wikimedia Commons*` ဟူသော credit စာကြောင်း ပါရမည်။ ပုံ အားလုံး၏ ရင်းမြစ်ကို `images/CREDITS.md` တွင် စုစည်းရမည်။

## ၄. File တစ်ခုစီ၏ တာဝန်

- `README.md` — module ၏ ရည်ရွယ်ချက်၊ လိုအပ်ချက် (prerequisite)၊ အကြောင်းအရာ စာရင်း၊ exercise ၄ ခု၏ တစ်လိုင်း ရည်ရွယ်ချက်၊ ဖိုင်စာရင်း၊ lab run နည်း။
- `explanation.md` — အဓိက သင်ခန်းစာ။ အထက်ပါ စည်းမျဉ်း အားလုံးကို လိုက်နာရမည်။
- `exercise.md` — exercise ၄ ခု၊ `## Exercise N — <ခေါင်းစဉ်>` format။ တစ်ခုစီတွင် လိုအပ်ချက်၊ အဆင့်များ၊ အောင်မြင်မှုကို စစ်သည့် နည်းလမ်း ပါရမည်။
- `solution.md` — exercise ၄ ခုစီ၏ အဖြေ။ Code ကို တကယ် run ၍ ရလဒ်ကို ကူးထည့်ရမည်။ လက်နှင့် တွက်ထားသည့် ကိန်းများကိုသာ အဖြေအဖြစ် မရေးရ။
- `lab.py` — exercise ၄ ခုကို `def exercise_1()` မှ `def exercise_4()` အထိ implement လုပ်ပြီး `assert` ဖြင့် စစ်သည်။ Standard library သာ။

## ၅. Technical accuracy

- သမိုင်းအချက် (အမည်၊ နှစ်၊ စာအုပ်/စာတမ်း) တိုင်းကို သိပ္ပံပညာရပ်တွင် အသိအမှတ်ပြုထားသည့် အချက်အလက်ဖြင့်သာ ရေးရမည်။ မသေချာပါက `Technical review notes` တွင် မှတ်ရမည်။
- Source (aiengineeringfromscratch.com Phase 01) ၏ lesson ၂၂ ခုကို ဤ course ၏ module များနှင့် ချိတ်ဆက်ထားသည်။ lesson တစ်ခုချင်း၏ ရည်ရွယ်ချက်နှင့် ကိုက်ညီရမည်။
- Formula တိုင်းတွင် variable တိုင်း၏ အဓိပ္ပာယ်ကို ဖော်ပြရမည်။
- `README.md` တွင် ဤစာသား ပါရမည် — "ဤ course ၏ သမိုင်းအချက်များနှင့် သင်္ချာဖော်ပြချက်များကို စစ်ဆေးထားသည်။ သို့သော် library version နှင့် API များသည် ပြောင်းလဲနိုင်သဖြင့် run မီ မိမိ version ၏ official documentation ကို စစ်ပါ။"
- Code output တိုင်းသည် တကယ် run ရလဒ် ဖြစ်ရမည်။ ခန့်မှန်းထားသည့် output ကို မရေးရ။

## ၆. Lab စည်းမျဉ်း

- Standard library သာ — third-party import မရ။ Network နှင့် dataset download မလိုရ။
- Deterministic — `random` ကို seed မပါဘဲ မသုံးရ။ `random.Random(seed)` ကို ခွင့်ပြုသည်။
- `python3 modules/<folder>/lab.py` → exit 0။ exercise တိုင်း ပြီးစီးသည့်အခါ `[OK] exercise_N — <အတိုချုပ်>` ဟူသော လိုင်းကို print ရမည်။ နောက်ဆုံးလိုင်းတွင် `[PASS] All 4/4 exercises passed successfully.`
- Exercise တိုင်း၏ ရလဒ်ကို လူဖတ်နိုင်သော လိုင်းများဖြင့် ပြရမည် — `assert` သာ မဟုတ်ရ။

## ၇. သင်ခန်းစာ အစဉ် (Pedagogy order)

`explanation.md` သည် အောက်ပါအစဉ်အတိုင်း အကြောင်းအရာကို ဖွဲ့ရမည်။ အခန်းအမည် ခွဲထားသော ပုံစံကို ထိန်းရမည် —

1. **Introduction** — ဇာတ်လမ်းနှင့် ရည်ရွယ်ချက်။
2. **Intuitive Explanation** — နေ့စဉ်ဘဝ ဥပမာဖြင့် အရင် နားလည်စေရမည်။
3. **Visual Explanation** — ပုံ၊ plate နှင့် Mermaid figure ဖြင့် မြင်စေရမည်။
4. **Mathematical Foundation** — formula၊ variable တိုင်း၏ အဓိပ္ပာယ်နှင့် သင်္ချာအခြေခံ။
5. **Step-by-Step Examples** — တွက်ချက်ပုံကို အဆင့်ဆင့် ပြရမည်။
6. **AI Connection** — Neural Network၊ Deep Learning နှင့် Transformer တွင် မည်သို့ အသုံးဝင်သည်ကို ရှင်းပြရမည်။
7. **Python Implementation** — run နိုင်သည့် code နှင့် တကယ် run ရလဒ်။
8. **Knowledge Check** — မေးခွန်း ၄ ခုနှင့် အဖြေ ၄ ခု။

- Formula၊ variable၊ code နှင့် ကိန်းဂဏန်းများကို မူရင်းအတိုင်း ထိန်းရမည်။
- အင်္ဂလိပ်စာကြောင်းများကို တိုက်ရိုက် ဘာသာပြန်ဟန် မဖြစ်စေရ။ အဓိပ္ပာယ်ကို မြန်မာလို သဘာဝကျစွာ ပြန်ရေးရမည်။
- Technical term များကို English လိုထားပြီး ပထမအကြိမ်တွင် အတိုချုပ် မြန်မာ အဓိပ္ပာယ် ပေးရမည်။

## ၈. ဝေါဟာရ စံ (Terminology)

| မသုံးရ / ရှောင်ရမည့် စကားလုံး | သုံးရမည့် စကားလုံး |
|---|---|
| အာကာသ | Vector Space (သင်္ချာဆိုင်ရာ Space) |
| ကိန်းဂဏန်းများ | ကိန်းများ |
| ဉာဏ်ရည် (AI အဓိပ္ပာယ်ဖြင့်) | ဉာဏ်ရည်တု (Artificial Intelligence) |
| နစ်နာမှု | Loss (ဆုံးရှုံးမှု) |
| ကျပန်းလမ်းများ | Randomness (ကျပန်းဖြစ်မှု) |
| အလေး (Weight အဓိပ္ပာယ်ဖြင့်) | Weight (အလေးချိန်တန်ဖိုး) |
| ပြောင်းပြန်ယူခြင်း | Inverse ရှာဖွေခြင်း |
| ညီမျှခြင်း စနစ် | System of Linear Equations |
| အချက်အလက်ကို ဖျက်ပစ်သည် | အချက်အလက်ကို ပြန်လည်ရယူ၍မရအောင် ဆုံးရှုံးစေသည် |
| ထောင့်မှန်ကျ ချခြင်း | Projection (ထောင့်မှန်အရိပ်ချခြင်း) |

- ရုပ်ပိုင်းဆိုင်ရာ အလေးချိန် (ဥပမာ အိုး၏ အလေးချိန်) ကို "အလေးချိန်" ဟု သုံးနိုင်သည်။ Neural network ၏ weight ကို "Weight" ဟု သုံးရမည်။
- "ထောင့်မှန်ကျသည်" ကို orthogonal အဓိပ္ပာယ်ဖြင့် သုံးနိုင်သည်။ Projection အဓိပ္ပာယ်ဖြင့် "Projection (ထောင့်မှန်အရိပ်ချခြင်း)" ကို သုံးရမည်။

## ၉. Vocabulary၊ Quiz နှင့် Glossary

- `vocabulary.md` — ဤ module တွင် သုံးထားသည့် technical term များကို ဇယားဖြင့် စုစည်းရမည်။
  ကော်လံ သုံးခု — **Term** (English)၊ **မြန်မာ ရှင်းလင်းချက်** (၁–၂ ကြောင်း၊ သဘာဝကျသော မြန်မာဟန်)၊ **တွေ့ရသည့်နေရာ**။
  Term အနည်းဆုံး ၁၀ ခု ပါရမည်။ ရှင်းလင်းချက်သည် တိုက်ရိုက်ဘာသာပြန်ဟန် မဖြစ်ရ။ သင်္ချာသဘောတရား မပျောက်ရ။
- `quiz.md` — ရွေးချယ်ဖြေ မေးခွန်း အနည်းဆုံး ၅ ခု။ `**မေးခွန်း N။**` ဖြင့်စပြီး ရွေးချယ်စရာ ၄ ခုကို `- A.` … `- D.` ဖြင့်ရေးရမည်။
  အဖြေကို `**အဖြေ — X။**` ဖြင့်ရေးပြီး ရှင်းလင်းချက် ထည့်ရမည်။ မေးခွန်းတိုင်းသည် explanation ၏ အကြောင်းအရာမှ ဆင်းသက်ရမည်။
  ကိန်းပါသော မေးခွန်းများ၏ အဖြေကို တကယ်တွက်စစ်ရမည်။
- `GLOSSARY.md` (repo root) — module အားလုံး၏ vocabulary ဇယားများကို စုစည်းထားရမည်။ Web app ၏ `/glossary/` စာမျက်နှာသည်
  ဤဖိုင်မှ term များကို ထုတ်ယူပြသသည်။
- Quiz ၏ မေးခွန်း/ရွေးချယ်စရာ/အဖြေ/ရှင်းလင်းချက်များကို web app တွင် interactive အဖြစ် သုံးသဖြင့် format ကို တိကျစွာ လိုက်နာရမည်။
