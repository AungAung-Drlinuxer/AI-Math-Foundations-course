# Module 01 — What Is Machine Learning

## ဇာတ်လမ်းအစ

Email ဝန်ဆောင်မှု ကုမ္ပဏီတစ်ခုတွင် အင်ဂျင်နီယာတစ်ဦးသည် spam filter တစ်ခု တည်ဆောက်ရန် တာဝန်ရသည်။ ရိုးရာနည်းလမ်းအရ သူသည် rule များကို တစ်ကြောင်းချင်း ရေးရသည် — email ထဲတွင် "FREE MONEY" ပါလျှင် spam ဟု သတ်မှတ်ရမည်၊ exclamation mark ၃ ခုထက် ပိုပါလျှင် spam ဟု သတ်မှတ်ရမည်။ ရက်သတ္တပတ်များစွာ ကုန်ဆုံးပြီး rule ရာပေါင်းများစွာ ရေးပြီးသည့်အခါ spam ပို့သူများက စာသုံးစာနှုန်းကို ပြောင်းလဲလိုက်သည်။ Rule များ အလုပ်မလုပ်တော့ပါ။ Rule အသစ် ထပ်ရေးရသည်။ ဤသံသရာသည် ဘယ်တော့မှ မဆုံးပါ။

Machine Learning (စက်သင်ယူမှု — data ထဲမှ pattern များကို computer ကိုယ်တိုင် ရှာဖွေသင်ယူစေခြင်း) က ဤပြဿနာကို ပြောင်းပြန်လှန်ပစ်သည်။ Rule ရေးမည့်အစား "spam" နှင့် "not spam" ဟု label တပ်ထားသော email ထောင်ပေါင်းများစွာကို computer ထံ ပေးအပ်ပြီး rule များကို ကိုယ်တိုင် ရှာဖွေစေသည်။ Computer သည် လူ မတွေးမိနိုင်သော pattern များကိုပင် တွေ့ရှိနိုင်သည်။ Spam ပို့သူများ နည်းဗျူဟာ ပြောင်းလဲသည့်အခါ code ပြန်ရေးမည့်အစား data အသစ်ဖြင့် ပြန်လည် train လုပ်ရုံသာ ဖြစ်သည်။ Recommendation engine၊ voice assistant၊ self-driving car နှင့် language model အားလုံးသည် ဤနည်းအတိုင်း အလုပ်လုပ်သည်။

## သမိုင်းနောက်ခံ

"Machine Learning" ဟူသော ဝေါဟာရကို IBM ၏ Arthur Samuel က ၁၉၅၉ ခုနှစ်တွင် စတင် လူသိများစေခဲ့သည်။ သူ၏ checkers ကစားသည့် program သည် ကိုယ်တိုင် ကစားပြီး ရလဒ်များမှ သင်ယူကာ လူ့ကစားသမားထက် ပိုကောင်းလာခဲ့သည်။ ဤအလုပ်က "rule များကို လူရေးမည့်အစား စက်က data မှ သင်ယူနိုင်သည်" ဟူသော အယူအဆကို လက်တွေ့ ပြသခဲ့သည်။ ၁၉၅၈ ခုနှစ်တွင် Frank Rosenblatt ၏ perceptron သည် ဥပမာများမှ Weight (အလေးချိန်တန်ဖိုး — model ၏ သင်ယူနိုင်သော ကိန်းသေများ) များကို ချိန်ညှိသည့် ပထမဆုံး algorithm များထဲမှ တစ်ခု ဖြစ်လာသည်။

Tom Mitchell က ၁၉၉၇ ခုနှစ်တွင် ပုံမှန်အဓိပ္ပာယ်ဖွင့်ဆိုချက်တစ်ခု ပေးခဲ့သည် — program တစ်ခုသည် task T၊ performance measure P၊ experience E အတွက် E မှ ရရှိသော အတွေ့အကြုံကြောင့် T တွင် P ဖြင့် တိုင်းတာသော စွမ်းဆောင်ရည် တိုးတက်လာလျှင် ၎င်းသည် သင်ယူသည်ဟု ဆိုနိုင်သည်။ ဤအဓိပ္ပာယ်ဖွင့်ဆိုချက်သည် ယနေ့တိုင် သင်ရိုးညွှန်းတမ်းများ၏ အခြေခံ ဖြစ်သည်။ No Free Lunch theorem ကို David Wolpert နှင့် William Macready တို့က ၁၉၉၇ ခုနှစ်တွင် တင်ပြခဲ့သည်။ ဤ module တွင် implement လုပ်မည့် nearest centroid နည်းလမ်း၏ အမြစ်သည် ၁၉၇၁ ခုနှစ်တွင် Joseph Rocchio တင်ပြခဲ့သော relevance feedback classifier (Rocchio algorithm) ဖြစ်သည်။ ယနေ့ ဉာဏ်ရည်တု (Artificial Intelligence) system များ — အထူးသဖြင့် large language model များ — သည် ဤအခြေခံ အယူအဆများ၏ အတိုင်းအတာ ကြီးမားသော ဆက်ခံသူများ ဖြစ်သည်။

## အခြေခံသဘောတရား

### Learning From Data, Not Rules

ရိုးရာ programming တွင် လူသည် rules နှင့် data ကို ပေးသွင်းပြီး program က output ထုတ်ပေးသည်။ Machine Learning တွင် data နှင့် မျှော်မှန်းရလဒ် (expected output) ကို ပေးသွင်းပြီး learning algorithm က rules ကိုယ်တိုင် ရှာဖွေသည်။ ထွက်လာသော "model" သည် rules ပင် ဖြစ်သည် — weights နှင့် parameters ဟူသော ကိန်းဂဏန်းများအဖြစ် ကိုယ်စားပြုထားသည်။ Model သည် မြင်ဖူးသော ဥပမာများမှ ယေဘုယျပြု (generalize) ပြီး မမြင်ဖူးသော data အသစ်အတွက် prediction ပြုလုပ်သည်။

**Figure 1 — ရိုးရာ programming နှင့် Machine Learning ၏ ဦးတည်ချက်**

```mermaid
flowchart LR
    subgraph Traditional["Traditional Programming"]
        direction LR
        R[Rules] --> P1[Program]
        D1[Data] --> P1
        P1 --> O1[Output]
    end
    subgraph ML["Machine Learning"]
        direction LR
        D2[Data] --> P2[Learning Algorithm]
        O2[Expected Output] --> P2
        P2 --> M[Model / Rules]
    end
```

**ပုံရှင်းလင်းချက် (Figure 1):** အပေါ်လမ်းကြောင်းတွင် rules သည် input ဖြစ်ပြီး output သည် ရလဒ် ဖြစ်သည်။
အောက်လမ်းကြောင်းတွင် data နှင့် expected output သည် input ဖြစ်ပြီး model (rules) သည် ရလဒ် ဖြစ်သည်။
ဦးတည်ချက် ပြောင်းပြန်ဖြစ်သွားခြင်းသည် Machine Learning ၏ အနှစ်သာရ ဖြစ်သည်။
Model ထွက်လာပြီးနောက် ၎င်းကို data အသစ်ပေါ်တွင် အသုံးချ၍ prediction ရယူသည်။

### The Three Types of Machine Learning

**Supervised Learning** — input-output pair များ ရှိသည်။ Model သည် input မှ output သို့ mapping ကို သင်ယူသည်။ ဥပမာ — cat/dog label ပါသော ဓာတ်ပုံ ၁၀,၀၀၀၊ အိမ်၏ feature များနှင့် ဈေးနှုန်းများ။

**Unsupervised Learning** — input သာ ရှိပြီး label မရှိပါ။ Model သည် structure ကို ကိုယ်တိုင် ရှာဖွေသည်။ ဥပမာ — customer ဝယ်ယူမှု မှတ်တမ်း ၁၀,၀၀၀ မှ သဘာဝ အုပ်စုများ ခွဲခြင်း၊ dimension ၁,၀၀၀ ရှိသော data ကို structure မပျက်စေဘဲ dimension ၂ သို့ လျှော့ချခြင်း။

**Reinforcement Learning** — agent တစ်ခုသည် environment ထဲတွင် action များ လုပ်ဆောင်ပြီး reward သို့မဟုတ် penalty ရရှိသည်။ စုစုပေါင်း reward အများဆုံးရစေမည့် strategy (policy) ကို သင်ယူသည်။ ဥပမာ — ဂိမ်းကစားရာတွင် နိုင်လျှင် +1၊ ရှုံးလျှင် −1၊ robot arm ထိန်းချုပ်ရာတွင် ပစ္စည်းကောက်ယူနိုင်လျှင် +1၊ အချိန်ဖြုန်းတိုင်း −0.01။

လက်တွေ့တွင် တည်ဆောက်သည့် အများစုမှာ supervised learning ဖြစ်သည်။ Unsupervised learning ကို preprocessing နှင့် exploration အတွက် သုံးလေ့ရှိသည်။ Reinforcement learning သည် game AI, robotics နှင့် language model များ၏ RLHF တွင် အသုံးဝင်သည်။

![Machine Learning paradigm သုံးခု](../../images/ch01_ml_paradigms.svg)

*Figure — supervised, unsupervised, reinforcement learning paradigm သုံးခု၏ ကွာခြားချက်။*

### Beyond the Big Three

အထက်ပါ သုံးမျိုးသည် သန့်ရှင်းသော ခွဲခြားမှု ဖြစ်သော်လည်း လက်တွေ့တွင် နယ်နိမိတ်များ ရောထွေးလေ့ရှိသည်။

**Semi-supervised learning** — labeled data အနည်းငယ်နှင့် unlabeled data အများအပြားကို ပေါင်းသုံးသည်။ Label တပ်ထားသော ဆေးဘက်ဆိုင်ရာ ဓာတ်ပုံ ၁၀၀ နှင့် label မပါသော ဓာတ်ပုံ ၁၀၀,၀၀၀ ရှိနိုင်သည်။ နည်းလမ်းများမှာ — label propagation (ဆင်တူသော data point များကို graph ဖြင့် ဆက်ပြီး label များ ပျံ့နှံ့စေခြင်း)၊ pseudo-labeling (labeled data ဖြင့် train လုပ်ပြီး unlabeled data ကို label ခန့်မှန်းကာ အားလုံးဖြင့် ပြန် train လုပ်ခြင်း)၊ consistency regularization (input တစ်ခုနှင့် ၎င်းကို အနည်းငယ် ပြောင်းထားသော version တွင် prediction တူညီရမည်ဟု ကန့်သတ်ခြင်း)။

**Self-supervised learning** — data ၏ structure ကိုယ်တိုင်မှ supervision ဖန်တီးသည်။ လူ့ label လုံးဝ မလိုပါ။ Masked language modeling (BERT) တွင် စာကြောင်းထဲမှ စကားလုံး ၁၅% ကို ဖုံးကွယ်ပြီး ပျောက်နေသော စကားလုံးများကို ခန့်မှန်းစေသည် — label သည် မူရင်းစာသားမှ လာသည်။ Contrastive learning (SimCLR) တွင် ပုံတစ်ပုံမှ augmented version နှစ်ခု ဖန်တီးပြီး ၎င်းတို့သည် မူရင်းတစ်ခုတည်းမှ လာကြောင်း သိရှိအောင် သင်သည်။ Next-token prediction (GPT) တွင် ယခင်စကားလုံးများအားလုံးပေးပြီး နောက်စကားလုံးကို ခန့်မှန်းစေသည် — စာရွက်စာတမ်းတိုင်းသည် training example ဖြစ်လာသည်။ ဤနည်းများသည် paradigm အသစ်များ မဟုတ်ဘဲ supervised နှင့် unsupervised အယူအဆများကို ပေါင်းစပ်ထားသော strategy များ ဖြစ်သည်။ Self-supervised learning သည် နည်းပညာအရ supervised ဖြစ်သည် (model က တစ်ခုခုကို ခန့်မှန်းရသည်) — သို့သော် label များကို လူမဟုတ်ဘဲ အလိုအလျောက် ထုတ်ယူခြင်း ဖြစ်သည်။

### Classification vs Regression

Supervised learning ၏ အဓိက task နှစ်ခု ဖြစ်သည်။

| Aspect | Classification | Regression |
|--------|---------------|------------|
| Output | Discrete categories | Continuous numbers |
| Example | Email သည် spam ဟုတ်မဟုတ် ခွဲခြားခြင်း | အိမ်ဈေးနှုန်း ခန့်မှန်းခြင်း |
| Output space | {cat, dog, bird} | Any real number |
| Loss function | Cross-entropy, accuracy | Mean squared error, MAE |
| Decision | Classes ကြား boundary | Data နှင့် ကိုက်ညီသော curve |

Classification သည် "မည်သည့် category နည်း" ကို ဖြေပြီး regression သည် "မည်မျှနည်း" ကို ဖြေသည်။ ပြဿနာတစ်ခုတည်းကို နည်းနှစ်မျိုးဖြင့် framing လုပ်နိုင်သည် — stock ဈေး တက်မလား ကျမလား ခန့်မှန်းခြင်းသည် classification ဖြစ်ပြီး တိကျသော ဈေးနှုန်း ခန့်မှန်းခြင်းသည် regression ဖြစ်သည်။

### The ML Workflow

Algorithm မည်သည်ဖြစ်စေ ML project တိုင်းသည် တူညီသော pipeline ကို လိုက်နာသည်။

**Figure 2 — ML project ၏ workflow အဆင့်ဆင့်**

```mermaid
flowchart LR
    A[Collect Data] --> B[Clean & Explore]
    B --> C[Feature Engineering]
    C --> D[Split Data]
    D --> E[Train Model]
    E --> F[Evaluate]
    F -->|Not good enough| C
    F -->|Good enough| G[Deploy]
    G --> H[Monitor]
    H -->|Performance drops| A
```

**ပုံရှင်းလင်းချက် (Figure 2):** Data စုဆောင်းခြင်းမှ စတင်ပြီး သန့်ရှင်းရေး၊ feature engineering၊ split၊ training၊ evaluation အဆင့်များကို ဖြတ်သန်းသည်။
ရလဒ် မလုံလောက်လျှင် feature engineering သို့ ပြန်သွားပြီး လုံလောက်လျှင် deploy လုပ်သည်။
Deploy ပြီးနောက် monitor လုပ်ရသည် — data drift ကြောင့် စွမ်းဆောင်ရည် ကျဆင်းလျှင် data အသစ်ဖြင့် ပြန်လည် စတင်ရသည်။
ဤ loop သည် တစ်ကြိမ်တည်း အလုပ်မဟုတ်ဘဲ သံသရာလည်သော လုပ်ငန်းစဉ် ဖြစ်သည်။

အဆင့်တစ်ခုချင်း၏ အနှစ်သာရ — Collect Data တွင် data များများ ရနိုင်လေ ကောင်းလေ ဖြစ်သော်လည်း quality သည် quantity ထက် ပိုအရေးကြီးသည်။ Clean & Explore (missing value ဖြည့်ခြင်း၊ duplicate ဖယ်ခြင်း၊ distribution ကြည့်ခြင်း) သည် project အချိန်၏ ၆၀–၈၀% ကို ယူလေ့ရှိသည်။ Feature Engineering တွင် raw data ကို model သုံးနိုင်သော feature အဖြစ် ပြောင်းသည် — ရက်စွဲမှ day-of-week ထုတ်ခြင်း၊ numerical column normalize လုပ်ခြင်း၊ categorical variable encode လုပ်ခြင်း။ ကောင်းသော feature သည် ခမ်းနားသော algorithm ထက် ပိုအရေးကြီးသည်။ Train Model တွင် algorithm သည် Loss (ဆုံးရှုံးမှု — prediction နှင့် အမှန်တကယ်တန်ဖိုး ကွာဟချက်ကို တိုင်းတာသော function) ကို အနည်းဆုံးဖြစ်အောင် parameter များကို ချိန်ညှိသည်။

### Training, Validation, and Test Splits

စတင်လေ့လာသူများ အများဆုံး မှားလေ့ရှိသော အယူအဆ ဖြစ်သည်။ Model ကို training အတွင်း မမြင်ဖူးသော data ပေါ်တွင်သာ evaluate လုပ်ရမည်။ သို့မဟုတ်လျှင် သင်ယူမှုကို မတိုင်းတာဘဲ အလွတ်ကျက်မှုကို တိုင်းတာနေခြင်း ဖြစ်သည်။

| Split | Purpose | When used | Typical size |
|-------|---------|-----------|-------------|
| Training | Model သည် ဤ data မှ သင်ယူသည် | Training အတွင်း | 60–80% |
| Validation | Hyperparameter ချိန်ညှိ၊ model နှိုင်းယှဉ် | Training run တိုင်းပြီးနောက် | 10–20% |
| Test | နောက်ဆုံး ဘက်လိုက်မှုကင်းသော estimate | အဆုံးတွင် တစ်ကြိမ်သာ | 10–20% |

Test set သည် မွန်မြတ်သည် — တစ်ကြိမ်တည်းသာ ကြည့်ရမည်။ Test performance ကို အခြေခံ၍ model ကို ထပ်ခါထပ်ခါ ချိန်ညှိလျှင် test set ပေါ်တွင် train လုပ်နေခြင်းနှင့် အတူတူ ဖြစ်ပြီး ရလဒ်ဂဏန်းများသည် အဓိပ္ပာယ်မရှိတော့ပါ။ Dataset သေးငယ်လျှင် k-fold cross-validation သုံးရမည် — data ကို $k$ ပိုင်းခွဲ၊ $k-1$ ပိုင်းဖြင့် train လုပ်၊ ကျန်တစ်ပိုင်းဖြင့် validate လုပ်၊ လှည့်ပြီး ရလဒ်များကို average ယူသည်။

### Overfitting vs Underfitting

**Underfitting** — model သည် data ၏ pattern များကို ဖမ်းယူနိုင်လောက်အောင် မရင့်ကျက်ပါ။ ကွေးနေသော ဆက်ဆံရေးကို မျဉ်းဖြောင့်ဖြင့် fit လုပ်ခြင်းကဲ့သို့ ဖြစ်သည်။ Training error မြင့်၊ test error လည်း မြင့်သည်။

**Overfitting** (training data ၏ noise အပါအဝင် အလွတ်ကျက်သကဲ့သို့ မှတ်သားပြီး data အသစ်တွင် ကျရှုံးခြင်း) — model သည် ရှုပ်ထွေးလွန်းပြီး training data ကို noise အပါအဝင် မှတ်သားထားသည်။ Training point တိုင်းကို ဖြတ်သွားသော်လည်း data အသစ်တွင် ကျရှုံးသော ကွေးလိမ်ကွေးလိမ် curve ကဲ့သို့ ဖြစ်သည်။ Training error နိမ့်၊ test error မြင့်သည်။

**Good fit** — noise ကို မမှတ်ဘဲ pattern အစစ်ကို ဖမ်းယူသည်။ Training error နှင့် test error နှစ်ခုလုံး သင့်တင့်စွာ နိမ့်သည်။

Overfitting ၏ လက္ခဏာများ — training accuracy သည် validation accuracy ထက် များစွာ မြင့်နေခြင်း၊ training data တွင် ကောင်းပြီး data အသစ်တွင် ညံ့ခြင်း၊ training data ထပ်ထည့်လျှင် စွမ်းဆောင်ရည် တိုးတက်ခြင်း။ ဖြေရှင်းနည်းများ — data ပိုယူခြင်း၊ model complexity လျှော့ခြင်း၊ regularization (Weight ကြီးမားမှုကို penalty ပေးခြင်း)၊ dropout (training အတွင်း neuron များကို random ဖယ်ထုတ်ခြင်း)၊ early stopping (validation error စတက်လျှင် training ရပ်ခြင်း)။ Underfitting အတွက်မူ ပိုရှုပ်ထွေးသော model သုံးခြင်း၊ feature ထပ်ထည့်ခြင်း၊ regularization လျှော့ခြင်း၊ ပိုကြာအောင် train လုပ်ခြင်းတို့ ဖြစ်သည်။

### The Bias-Variance Tradeoff

Overfitting နှင့် underfitting ၏ နောက်ကွယ်ရှိ သင်္ချာ framework ဖြစ်သည်။ **Bias** သည် model ၏ မှားယွင်းသော ယူဆချက်မှ လာသော error ဖြစ်သည် — ဆက်ဆံရေးသည် nonlinear ဖြစ်နေချိန်တွင် linear model သုံးလျှင် bias မြင့်ပြီး underfitting ဖြစ်စေသည်။ **Variance** သည် training data ၏ အသေးအဖွဲ အတက်အကျများအပေါ် အာရုံခံလွယ်မှုမှ လာသော error ဖြစ်သည် — data subset မတူလျှင် prediction များစွာ ကွဲပြားသော model သည် variance မြင့်ပြီး overfitting ဖြစ်စေသည်။

| Model complexity | Bias | Variance | Result |
|-----------------|------|----------|--------|
| Too low (curved data ကို linear model) | High | Low | Underfitting |
| Just right | Medium | Medium | Good generalization |
| Too high (point ၁၀ ခုအတွက် degree-20 polynomial) | Low | High | Overfitting |

$\text{Total error} = \text{Bias}^2 + \text{Variance} + \text{Irreducible noise}$

ဤဖော်မြူလာတွင် Bias သည် model ၏ ယူဆချက်မှားမှ လာသော error၊ Variance သည် training data အပြောင်းအလဲကြောင့် prediction ပြောင်းလဲမှု၊ Irreducible noise သည် data ကိုယ်တိုင်ထဲရှိ randomness ဖြစ်သည်။ Irreducible noise ကို လျှော့၍ မရပါ — $\text{bias}^2 + \text{variance}$ အနည်းဆုံးဖြစ်မည့် sweet spot ကို ရှာရမည်။

### No Free Lunch Theorem

ပြဿနာတိုင်းအတွက် အကောင်းဆုံးဖြစ်သော algorithm တစ်ခုတည်း မရှိပါ။ ပြဿနာ အတန်းအစားတစ်ခုတွင် ကောင်းသော algorithm သည် အခြားတစ်ခုတွင် ညံ့ဖျင်းမည်။ ထို့ကြောင့် data scientist များသည် algorithm များစွာကို စမ်းသပ်ပြီး ရလဒ် နှိုင်းယှဉ်ကြသည်။ လက်တွေ့ရွေးချယ်ရာတွင် data ပမာဏ၊ feature အရေအတွက်၊ ဆက်ဆံရေး linear/nonlinear ဖြစ်မှု၊ interpretability လိုအပ်မှု၊ compute budget တို့အပေါ် မူတည်သည်။

### When NOT to Use Machine Learning

ML သည် အစွမ်းထက်သော်လည်း အမြဲမှန်ကန်သော ရွေးချယ်မှု မဟုတ်ပါ။ အောက်ပါအခြေအနေများတွင် ML မသုံးသင့်ပါ —

- **Rules ရိုးရှင်းပြီး တိကျစွာ သတ်မှတ်နိုင်လျှင်** — အခွန်တွက်ချက်ခြင်း၊ sorting၊ unit conversion။ If-statement အနည်းငယ်ဖြင့် ရေးနိုင်လျှင် model သည် အကျိုးမရှိဘဲ ရှုပ်ထွေးမှုသာ ထပ်တိုးစေသည်။
- **Data မရှိလျှင် သို့မဟုတ် အလွန်နည်းလျှင်** — data point ၁၀ ခုဖြင့် အဓိပ္ပာယ်ရှိသော မည်သည့်အရာကိုမျှ train လုပ်၍ မရပါ။ Data အရင် စုဆောင်းရမည်။
- **မှားယွင်းမှု၏ ကုန်ကျစရိတ် ကြီးမားပြီး အာမခံချက်ရှိသော မှန်ကန်မှု လိုအပ်လျှင်** — ဆေးပမာဏ တွက်ချက်ခြင်း၊ nuclear reactor ထိန်းချုပ်ခြင်း၊ cryptographic verification။ ML model များသည် probabilistic ဖြစ်ပြီး တစ်ခါတစ်ရံ မှားမည်။ "တစ်ခါတစ်ရံ မှားခြင်း" လက်မခံနိုင်လျှင် deterministic နည်းလမ်း သုံးရမည်။
- **Lookup table သို့မဟုတ် heuristic ဖြင့် ဖြေရှင်းနိုင်လျှင်** — threshold ရိုးရိုးတစ်ခုက case ၉၉% ကို ဖုံးအုပ်နိုင်လျှင် ML ထပ်ထည့်ခြင်းသည် maintenance cost သာ တိုးစေသည်။
- **ဆုံးဖြတ်ချက်ကို ရှင်းပြရန် လိုအပ်ပြီး explainability မဖြစ်မနေလိုလျှင်** — lending, insurance, criminal justice ကဲ့သို့ regulated industry များတွင် ဆုံးဖြတ်ချက်တိုင်းကို အပြည့်အဝ ရှင်းပြနိုင်ရမည်။ Linear regression နှင့် decision tree အသေးစားကဲ့သို့ interpretable model များ ရှိသော်လည်း အများစုမှာ မဟုတ်ပါ။
- **ပြဿနာသည် retrain လုပ်နိုင်သည့်နှုန်းထက် မြန်မြန် ပြောင်းလဲလျှင်** — rule များ နေ့စဉ်ပြောင်းပြီး retraining က တစ်ပတ်ကြာလျှင် model သည် အမြဲ နောက်ကျနေမည်။

### Build It — Nearest Centroid Classifier

အရိုးရှင်းဆုံး ML algorithm ဖြစ်သော nearest centroid classifier ကို သုညမှ တည်ဆောက်ခြင်းဖြင့် "data မှ သင်ယူပြီး data အသစ်ပေါ်တွင် predict လုပ်သည်" ဟူသော အနှစ်သာရကို ပြသသည်။

**Step 1 — Algorithm** class တစ်ခုချင်း၏ centroid (ထို class ၏ training point များ၏ mean vector) ကို တွက်သည်။ Predict လုပ်ရာတွင် point အသစ်ကို centroid အနီးဆုံး class သို့ assign လုပ်သည်။ Distance အတွက် Euclidean distance $d(a, b) = \sqrt{\sum_i (a_i - b_i)^2}$ ကို သုံးသည် — ဤတွင် $a_i$ နှင့် $b_i$ သည် point နှစ်ခု၏ dimension $i$ ရှိ coordinate များ ဖြစ်သည်။ Fit သည် mean နှစ်ခု တွက်ရုံ၊ predict သည် distance တွက်ရုံ — gradient descent မလို၊ iteration မလို၊ hyperparameter မလိုပါ။

**Step 2 — Synthetic data** 2D classification dataset ကို class နှစ်ခု အနည်းငယ် overlap ဖြစ်အောင် ဖန်တီးသည်။ Centroid classifier သည် class center နှစ်ခုကြား linear decision boundary ဆွဲပေးသည်။

**Step 3 — Baseline** ML model တိုင်းကို trivial baseline တစ်ခုနှင့် နှိုင်းယှဉ်ရမည်။ Random class ခန့်မှန်းသည့် baseline ကို model က မကျော်လျှင် တစ်ခုခု မှားနေသည်။ သန့်ရှင်းသော ဤ dataset တွင် centroid classifier သည် ၉၀%+ accuracy ရသင့်ပြီး random baseline သည် ၅၀% ဝန်းကျင် ရသည်။

**Why This Matters** — nearest centroid သည် အလွန်ရိုးရှင်းသော်လည်း ML ၏ အခြေခံ pattern သုံးဆင့်ကို ဖမ်းယူထားသည် — (၁) training data မှ representation တစ်ခု **Learn** လုပ်ခြင်း (centroids)၊ (၂) ထို representation ဖြင့် data အသစ်ကို **Predict** လုပ်ခြင်း (nearest distance)၊ (၃) baseline နှင့် **Evaluate** နှိုင်းယှဉ်ခြင်း။ Logistic regression မှ transformer အထိ algorithm တိုင်းသည် ဤ pattern အတိုင်း ဖြစ်သည် — representation ပိုရှုပ်ထွေးလာသော်လည်း workflow မပြောင်းပါ။

**Step 4 — ကန့်သတ်ချက်များ** nearest centroid သည် class တစ်ခုချင်းကို blob တစ်ခုတည်းဟု ယူဆပြီး linear boundary ဆွဲသည်။ အောက်ပါအခြေအနေများတွင် ကျရှုံးသည် — class တစ်ခုတွင် cluster များစွာ ရှိလျှင် (ဂဏန်း "1" ကို ပုံစံမျိုးစုံ ရေးနိုင်သည်)၊ boundary သည် nonlinear ဖြစ်လျှင် (class တစ်ခုက အခြားတစ်ခုကို ဝန်းရံနေလျှင်)၊ feature scale များစွာ ကွာလျှင် (scale အကြီးဆုံး feature က distance ကို လွှမ်းမိုးသွားသည်)။ ဤကန့်သတ်ချက်များက နောက် module များကို တွန်းအားပေးသည် — K-nearest neighbors ([Module 04](../04_knn_and_distances/explanation.md)) က cluster များစွာကို ကိုင်တွယ်သည်၊ decision tree က nonlinear boundary ကို ကိုင်တွယ်သည်၊ feature scaling ([Module 10](../10_feature_engineering/explanation.md)) က scale ပြဿနာကို ဖြေရှင်းသည်။

### Use It နှင့် Ship It

Production တွင် sklearn ၏ `NearestCentroid`၊ `make_classification`၊ `train_test_split` ကို သုံးနိုင်သည် (SOURCE.md တွင် code အပြည့် ပါသည်)။ From-scratch version သည် နားလည်ရန် ဖြစ်ပြီး library version သည် edge case၊ numerical stability၊ performance optimization များကို ကိုင်တွယ်ပေးသည်။ Ship It အဆင့်တွင် ဤ lesson သည် `outputs/prompt-ml-problem-framer.md` prompt ကို ထုတ်ပေးသည် — ဝေဝါးသော business problem ("we want to reduce churn") ကို concrete ML task အဖြစ် ပြောင်းပေးပြီး learning type၊ prediction target၊ candidate features၊ success metric၊ baseline၊ data leakage နှင့် class imbalance ကဲ့သို့ pitfalls များကို သတ်မှတ်ပေးသည်။ ML project တိုင်း၏ အစတွင် သုံးသင့်သော prompt ဖြစ်သည်။ Key Terms အပြည့်အစုံကို [vocabulary.md](vocabulary.md) တွင်၊ လေ့ကျင့်ခန်းများကို [exercise.md](exercise.md) တွင် ကြည့်ရမည်။ Further reading အတွက် An Introduction to Statistical Learning (statlearning.com)၊ Google's Machine Learning Crash Course နှင့် scikit-learn User Guide တို့ကို အကြံပြုသည်။

## နည်းလမ်း နှိုင်းယှဉ်ချက်

| နည်းလမ်း | အသုံးချမှု | အားသာချက် | အားနည်းချက် |
|---|---|---|---|
| Rule-based programming | အခွန်တွက်ချက်ခြင်း၊ unit conversion၊ တိကျသော logic | အာမခံချက်ရှိသော မှန်ကန်မှု၊ ရှင်းပြရလွယ်၊ data မလို | Pattern ရှုပ်ထွေးလျှင် ရေး၍မဆုံး၊ ပြောင်းလဲမှုကို မလိုက်နိုင် |
| Nearest centroid | Class တစ်ခုချင်း blob တစ်ခုဖြစ်သော သန့်ရှင်းသည့် classification | အလွန်ရိုးရှင်း၊ hyperparameter မလို၊ training မြန် | Nonlinear boundary နှင့် multi-cluster class တွင် ကျရှုံး၊ scale-sensitive |
| 1-Nearest Neighbor | ပုံစံမျိုးစုံရှိသော class များ၊ boundary ရှုပ်ထွေးမှု | Nonlinear boundary ဖမ်းယူနိုင်၊ training ဆိုသည်မှာ data သိမ်းရုံ | Noise ကို မှတ်သားလွယ် (overfitting)၊ prediction နှေး၊ scale-sensitive |
| Random baseline | Model တိုင်း၏ အနည်းဆုံး စံနှုန်း | တွက်ရလွယ်၊ အဓိပ္ပာယ်ရှိသော နှိုင်းယှဉ်ချက် ပေးသည် | Pattern လုံးဝ မသင်ယူ၊ accuracy ~ chance level |

## AI နှင့် ဆက်စပ်မှု (AI Connection)

ဤ module ၏ workflow သည် ယနေ့ production ML system များ၏ အရိုးအစု ဖြစ်သည်။ Feature engineering အဆင့်သည် feature store များအဖြစ် ရင့်ကျက်လာပြီး train/test split ၏ စည်းမျဉ်းသည် point-in-time correctness (အတိတ်ကာလ prediction အတွက် အနာဂတ် data မသုံးရ) အဖြစ် တင်းကျပ်စွာ အကောင်အထည်ဖော်သည်။ Monitor အဆင့်သည် model monitoring — data drift နှင့် concept drift detection ([Module 21](../21_monitoring_and_drift/explanation.md)) — ဖြစ်လာသည်။ Self-supervised next-token prediction သည် GPT ကဲ့သို့ LLM များ၏ pretraining နည်းလမ်း ဖြစ်ပြီး RLHF သည် reinforcement learning ၏ တိုက်ရိုက်အသုံးချမှု ဖြစ်သည်။ LLM evaluation တွင်လည်း held-out test set ကို တစ်ကြိမ်သာ သုံးရသည့် စည်းမျဉ်းသည် အတူတူပင် ဖြစ်သည် — benchmark ကို ထပ်ခါထပ်ခါ ကြည့်ပြီး prompt ချိန်ညှိလျှင် test set ပေါ်တွင် train လုပ်နေခြင်း ဖြစ်သည်။ Agent tool calling တွင်လည်း "problem ကို task အဖြစ် framing လုပ်ပြီး baseline နှင့် နှိုင်းယှဉ်သည်" ဟူသော Ship It prompt ၏ အတွေးအခေါ်သည် agent ၏ planning အဆင့်နှင့် တိုက်ရိုက် ဆက်စပ်သည်။

## လက်တွေ့ဥပမာ

အောက်ပါ snippet သည် nearest centroid classifier ကို standard library ဖြင့် သုညမှ implement လုပ်ထားခြင်း ဖြစ်သည် (lab.py ၏ exercise_1 နှင့် အခြေခံတူသည်) —

```python
import math
import random


def euclidean(a, b):
    return math.sqrt(sum((ai - bi) ** 2 for ai, bi in zip(a, b)))


def fit_centroids(X, y):
    centroids = {}
    for c in sorted(set(y)):
        pts = [X[i] for i in range(len(X)) if y[i] == c]
        centroids[c] = (sum(p[0] for p in pts) / len(pts),
                        sum(p[1] for p in pts) / len(pts))
    return centroids


def predict(centroids, point):
    return min(centroids, key=lambda c: euclidean(centroids[c], point))


rng = random.Random(42)
X, y = [], []
for label, center in enumerate([(1.0, 1.0), (-1.0, -1.0)]):
    for _ in range(50):
        X.append((rng.gauss(center[0], 0.8), rng.gauss(center[1], 0.8)))
        y.append(label)

centroids = fit_centroids(X, y)
for c, (cx, cy) in centroids.items():
    print(f"class {c} centroid = ({cx:.3f}, {cy:.3f})")

new_points = [(0.9, 1.2), (-1.1, -0.8), (0.2, -0.1)]
for p in new_points:
    print(f"point {p} -> class {predict(centroids, p)}")

correct = sum(predict(centroids, p) == t for p, t in zip(X, y))
print(f"train accuracy = {correct / len(y):.3f}")
```

တကယ် run ရလဒ် —

```text
class 0 centroid = (1.118, 0.976)
class 1 centroid = (-0.886, -0.835)
point (0.9, 1.2) -> class 0
point (-1.1, -0.8) -> class 1
point (0.2, -0.1) -> class 1
train accuracy = 0.980
```

Centroid နှစ်ခုသည် သက်ဆိုင်ရာ center (1, 1) နှင့် (−1, −1) အနီးတွင် ရှိနေသည်ကို တွေ့ရသည်။ Point (0.2, −0.1) သည် origin အနီးရှိ overlap ဧရိယာထဲတွင် ရှိသော်လည်း class 1 ၏ centroid က အနည်းငယ် ပိုနီးသဖြင့် class 1 ဟု ခွဲခြားခံရသည် — linear boundary ၏ သဘောသဘာဝ ဖြစ်သည်။

## သတိထားရမည့်အချက်များ

- **Data leakage** — test data ၏ အချက်အလက် training အတွင်း ဝင်ရောက်သွားလျှင် (ဥပမာ split မလုပ်မီ scaling လုပ်ခြင်း) ရလဒ်ဂဏန်းများသည် လိမ်လည်နေသော ဂဏန်းများ ဖြစ်သည်။ Split ကို အရင်လုပ်ရမည်။
- **Test set ကို ထပ်ခါထပ်ခါ ကြည့်ခြင်း** — test performance အပေါ်မူတည်၍ model ချိန်ညှိလျှင် test set သည် validation set ဖြစ်သွားပြီး ဘက်လိုက်မှုကင်းသော estimate မရှိတော့ပါ။
- **Metric ရွေးမှားခြင်း** — Imbalanced Data (class အချိုးအစား မညီမျှခြင်း — ဥပမာ ၉၉:၁) တွင် accuracy သည် လှည့်စားနိုင်သည်။ အားလုံးကို negative ဟု ခန့်မှန်းရုံဖြင့် accuracy ၉၉% ရနိုင်သည်။ Precision နှင့် recall ကိုပါ ကြည့်ရမည် ([Module 15](../15_imbalanced_data/explanation.md))။
- **Baseline မနှိုင်းယှဉ်ခြင်း** — random baseline ကို မကျော်သော model သည် တန်ဖိုးမရှိပါ။ Model တိုင်းကို baseline နှင့် နှိုင်းယှဉ်ရမည်။
- **Data drift** — deploy ပြီးနောက် incoming data ၏ distribution ပြောင်းလဲလာလျှင် model သည် တဖြည်းဖြည်း ယိုယွင်းသည်။ Monitor လုပ်ပြီး ပြန်လည် train လုပ်ရမည်။
- **Scale mismatch** — distance-based algorithm များတွင် feature scale ကွာလျှင် scale ကြီးသော feature က လွှမ်းမိုးသွားသည်။ Standardization လိုအပ်သည်။
- **Train accuracy ကိုသာ ကြည့်ခြင်း** — 1-NN ၏ train accuracy သည် အမြဲ 1.0 ဖြစ်သည် (lab ၏ exercise_4 တွင် ကိုယ်တိုင် တွေ့ရမည်)။ ဤဂဏန်းသည် သင်ယူမှု၏ သက်သေ မဟုတ်ပါ။

## မိမိကိုယ်ကို စစ်ဆေးခြင်း

1. **မေးခွန်း — Model တစ်ခု၏ training accuracy ၉၉%၊ test accuracy ၆၀% ဖြစ်လျှင် မည်သည့်ပြဿနာနည်း၊ မည်သို့ဖြေရှင်းမည်နည်း။**
   အဖြေ — Overfitting ဖြစ်သည်။ Model သည် training data ၏ noise ကို မှတ်သားထားသည်။ Training data ပိုယူခြင်း၊ model complexity လျှော့ခြင်း၊ regularization ထည့်ခြင်းတို့ဖြင့် ဖြေရှင်းနိုင်သည်။
2. **မေးခွန်း — Customer ဝယ်ယူမှု မှတ်တမ်းများမှ label မပါဘဲ အုပ်စုခွဲခြင်းသည် မည်သည့် paradigm နည်း။**
   အဖြေ — Unsupervised learning (clustering) ဖြစ်သည်။ Label မရှိဘဲ structure ကို ရှာဖွေခြင်း ဖြစ်သည်။
3. **မေးခွန်း — Test set ကို hyperparameter ချိန်ညှိရာတွင် မသုံးသင့်သည့် အကြောင်းရင်းမှာ အဘယ်နည်း။**
   အဖြေ — Test performance အပေါ်မူတည်၍ ချိန်ညှိလျှင် test set ပေါ်တွင် သွယ်ဝိုက် train လုပ်နေခြင်း ဖြစ်ပြီး ဘက်လိုက်မှုကင်းသော နောက်ဆုံး estimate ပျက်စီးသွားသောကြောင့် ဖြစ်သည်။
4. **မေးခွန်း — အခွန်တွက်ချက်ခြင်းအတွက် ML သုံးသင့်သလော။**
   အဖြေ — မသုံးသင့်ပါ။ Rule များ ရိုးရှင်းပြီး တိကျစွာ သတ်မှတ်နိုင်သဖြင့် deterministic code သည် ပိုမှန်ကန်၊ ပိုရိုးရှင်း၊ ပိုရှင်းပြရလွယ်သည်။

## Technical review notes

- SOURCE.md တွင် သမိုင်းအပိုင်း မပါရှိပါ။ သမိုင်းနောက်ခံကို သီးခြား အတည်ပြုနိုင်သည့် အချက်များဖြင့်သာ ရေးထားသည် — Arthur Samuel (1959, checkers)၊ Frank Rosenblatt (1958, perceptron)၊ Tom Mitchell (1997, definition)၊ Wolpert & Macready (1997, No Free Lunch)၊ Rocchio (1971)။ နှစ်များသည် ကျယ်ပြန့်စွာ လက်ခံထားသည့် အချက်များ ဖြစ်သည်။
- SOURCE ၏ Build It code သည် numpy (`np.random.RandomState(42)`, `randn`) သုံးသည်။ Lab စည်းမျဉ်းအရ standard library သာ သုံးရသဖြင့် `random.Random(42)` ဖြင့် ပြန်ရေးထားသည် — RNG မတူသဖြင့် ကိန်းဂဏန်း အတိအကျ မတူနိုင်ပါ။ Algorithm ၏ semantics (centroid mean, Euclidean assignment, random baseline) ကို မူရင်းအတိုင်း ထိန်းထားသည်။
- SOURCE က centroid classifier အတွက် "90%+ accuracy"၊ baseline အတွက် "~50%" ဟု ခန့်မှန်းထားသည်။ Lab ၏ seeded run တွင် test accuracy 1.000၊ random baseline 0.625 ရရှိသည် — sample ၂၄ ခုသာ ရှိသဖြင့် baseline ၏ variance မြင့်ခြင်း ဖြစ်သည်။ မျှော်မှန်းချက် (model > baseline) မှာ မှန်ကန်ကြောင်း assert ဖြင့် စစ်ထားသည်။
- Bias-variance ဖော်မြူလာ $\text{Total error} = \text{Bias}^2 + \text{Variance} + \text{Irreducible noise}$ ကို SOURCE အတိုင်း ထိန်းထားသည်။ ဤသည်မှာ squared loss အတွက် ဖြစ်ပြီး decomposition အပြည့်အစုံကို Module 13 တွင် တွက်ပြမည်။
- SOURCE ၏ mermaid diagram များကို figure ၂ ခုအဖြစ် ပြန်လည် စီစဉ်ထားပြီး ကျန် diagram များ၏ အကြောင်းအရာကို စာဖြင့် ဖုံးအုပ်ထားသည်။
- "Clean & Explore takes 60–80% of project time" သည် SOURCE ၏ ခန့်မှန်းချက် ဖြစ်ပြီး တိကျသော သုတေသန ကိုးကားချက် မပါရှိပါ — လက်တွေ့ အတွေ့အကြုံဆိုင်ရာ ခန့်မှန်းချက်အဖြစ်သာ ဖတ်သင့်သည်။
