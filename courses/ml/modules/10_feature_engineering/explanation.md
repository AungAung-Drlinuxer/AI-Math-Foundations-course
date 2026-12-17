# Module 10 — Feature Engineering & Selection

## ဇာတ်လမ်းအစ

အိမ်ခြံမြေ ဈေးကွက်ကို ခန့်မှန်းသည့် startup တစ်ခု၏ ML engineer တစ်ဦးသည် ရက်သတ္တပတ် တစ်ခုလုံး hyperparameter tuning လုပ်ခဲ့သည်။ Gradient-boosted ensemble ကို အမျိုးမျိုး ပြင်ဆင်သော်လည်း validation error သည် အနည်းငယ်သာ ကျဆင်းသည်။ ထိုအခါ အတွေ့အကြုံရှိသော colleague တစ်ဦးက raw data ကို ကြည့်ပြီး အကြံပြုသည် — "address ကို string အတိုင်း မထည့်ပါနှင့်။ Neighborhood အလိုက် ခွဲပါ၊ square footage ကို log ပြောင်းပါ၊ အိမ်သက်တမ်းကို အုပ်စုခွဲပါ။" Engineer သည် ထို transform များလုပ်ပြီး ရိုးရှင်းသော logistic regression ကို run လိုက်သောအခါ tuned ensemble ထက် ပိုကောင်းသော ရလဒ် ရသည်။ ဤအဖြစ်အပျက်သည် classical ML တွင် အမြဲဖြစ်ပေါ်နေသည် — algorithm ရွေးချယ်မှုထက် data ၏ representation က ပို၍ အရေးကြီးသည်။ Square footage နှင့် bedroom count ပါသော model သည် address string ပါသော model ကို learner မည်မျှပင် ဆန်းပြားပါစေ အနိုင်ရသည်။ Algorithm သည် မိမိအား ပေးထားသည့်အရာဖြင့်သာ အလုပ်လုပ်နိုင်သည်။

Feature engineering သည် raw data ကို pattern များ ပိုမိုထင်ရှားစေသော representation အဖြစ် ပြောင်းလဲခြင်း ဖြစ်သည်။ Feature selection သည် signal မထည့်ဘဲ noise သာ ထည့်ပေးသော feature များကို စွန့်ပစ်ခြင်း ဖြစ်သည်။ နှစ်ခုပေါင်းသည် classical ML ၏ leverage အမြင့်ဆုံး လုပ်ငန်း ဖြစ်သည်။

## သမိုင်းနောက်ခံ

Feature engineering သည် statistics ၏ ရှေးကျသော အလေ့အထမှ ဆင်းသက်လာသည် — 19 ရာစုမှစ၍ census နှင့် insurance တွင် အသက်အုပ်စုခွဲခြင်း (binning)၊ log transform သုံးခြင်းတို့ ရှိခဲ့သည်။ TF-IDF ၏ အခြေခံ inverse document frequency အယူအဆကို Karen Spärck Jones က 1972 ခုနှစ် စာတမ်းတွင် ချပြခဲ့ပြီး ခေတ်သစ် search engine များ၏ အုတ်မြစ် ဖြစ်လာခဲ့သည်။ Target encoding ၏ smoothing ပုံစံကို Daniele Micci-Barreca က 2001 ခုနှစ် SIGKDD Explorations စာတမ်း "A Preprocessing Scheme for High-Cardinality Categorical Attributes in Classification and Prediction Problems" တွင် တင်ပြခဲ့သည် — SOURCE.md ၏ Further Reading တွင် ကိုးကားထားသော စာတမ်း ဖြစ်သည်။ Max Kuhn နှင့် Kjell Johnson ၏ "Feature Engineering and Selection" (2019) သည် ဤနယ်ပယ်တစ်ခုလုံးကို စနစ်တကျ စုစည်းပေးသော ကျမ်း ဖြစ်သည်။ ယနေ့ feature store များသည် ဤ transform များကို version တပ်၍ training နှင့် serving နှစ်ဖက်လုံးတွင် တစ်ပြေးညီ ဖြစ်အောင် ထိန်းသိမ်းပေးသည်။

## အခြေခံသဘောတရား

### The Feature Pipeline — လုပ်ငန်းစဉ် အစဉ်

Raw data သည် model-ready မဟုတ်ပါ။ ပုံမှန် လုပ်ငန်းစဉ်မှာ — missing value ဖြည့်ခြင်းမှ စတင်ပြီး numerical transform၊ categorical encoding၊ text feature ထုတ်ခြင်းတို့ လုပ်ကာ feature interaction ပေါင်းထည့်ပြီး feature selection ဖြင့် စစ်ထုတ်သည်။

**Figure 1 — Feature pipeline ၏ အဆင့်များ**

```mermaid
flowchart LR
    A[Raw Data] --> B[Handle Missing Values]
    B --> C[Numerical Transforms]
    B --> D[Categorical Encoding]
    B --> E[Text Features]
    C --> F[Feature Interactions]
    D --> F
    E --> F
    F --> G[Feature Selection]
    G --> H[Model-Ready Data]
```

**ပုံရှင်းလင်းချက် (Figure 1):** Missing value ကို အရင်ဖြည့်ရသည် — မဖြည့်ဘဲ scaling လုပ်လျှင် mean/std တွက်ချက်မှု ပျက်သည်။ Numerical၊ categorical၊ text သုံးလမ်းကြောင်းသည် parallel ဖြစ်ပြီး interaction အဆင့်တွင် ပြန်ဆုံသည်။ Selection ကို နောက်ဆုံးထားခြင်းဖြင့် interaction feature အသစ်များလည်း စစ်ထုတ်ခံရသည်။ ဤအစဉ်ကို pipeline အဖြစ် code ထဲတွင် သိမ်းထားရမည်။

### Numerical Features

**Scaling** — Distance-based algorithm (K-Means, KNN, SVM) များသည် feature အားလုံးကို တန်းတူ ဆက်ဆံစေရန် scale ညှိရသည်။ Min-max scaling သည် [0, 1] သို့ ပြောင်းသည် —

```math
x' = \frac{x - x_{\min}}{x_{\max} - x_{\min}}
```

ဤတွင် `x` သည် မူရင်းတန်ဖိုး၊ `x_min`/`x_max` သည် feature ၏ အနည်းဆုံး/အများဆုံး ဖြစ်သည်။ Standardization (z-score) သည် mean = 0, std = 1 ဖြစ်အောင် ပြောင်းသည် —

```math
z = \frac{x - \mu}{\sigma}
```

`μ` သည် mean၊ `σ` သည် standard deviation ဖြစ်သည်။

**Log transform** — Income, population, word count ကဲ့သို့ right-skewed distribution ကို ဖိသိပ်သည်။ Multiplicative relationship ကို additive ဖြစ်အောင် ပြောင်းပေးသည်။ Zero ဖြစ်နိုင်သော data အတွက် `log(v + 1)` သုံးသည်။

**Binning** — Continuous တန်ဖိုးကို category အဖြစ် ပြောင်းသည်။ Feature နှင့် target ဆက်နွယ်မှုသည် step-wise ဖြစ်လျှင် (ဥပမာ အသက်အုပ်စု) အသုံးဝင်သည်။ Equal-width bin သည် အကွာအဝေးညီ ခွဲပြီး quantile bin သည် point အရေအတွက်ညီ ခွဲသည်။

**Polynomial features** — `x²`, `x³`, `x₁x₂` term များ ဖန်တီး၍ linear model က non-linear relationship ဖမ်းနိုင်စေသည်။ အဖိုးအခမှာ feature အရေအတွက် တိုးလာခြင်း ဖြစ်သည်။

![Feature scaling မလုပ်မီနှင့် လုပ်ပြီး နှိုင်းယှဉ်ချက်](../../images/ch10_feature_scaling.svg)

*Figure — Scale မတူသော feature နှစ်ခုကို standardization လုပ်ပြီးနောက် တန်းတူ အလေးချိန် ရပုံ။*

### Categorical Features

Model သည် ကိန်းဂဏန်းသာ လက်ခံသဖြင့် category များကို encode လုပ်ရသည်။

**One-hot encoding** — Category တစ်ခုချင်းအတွက် binary column တစ်ခု ဖန်တီးသည်။ "color = red/blue/green" သည် is_red, is_blue, is_green column သုံးခု ဖြစ်လာသည်။ Low-cardinality feature အတွက် ကောင်းသော်လည်း category များလျှင် dimension ပေါက်ကွဲသည်။

**Label encoding** — Category တိုင်းကို integer တစ်ခုသို့ map လုပ်သည် (red=0, blue=1, green=2)။ False ordering ပေါ်စေသည် — model က green > blue > red ဟု ထင်နိုင်သည်။ Individual value ပေါ်တွင် split လုပ်သော tree-based model အတွက်သာ သင့်တော်သည်။

**Target encoding** — Category တိုင်းကို ထို category ၏ target mean ဖြင့် အစားထိုးသည်။ အစွမ်းထက်သော်လည်း data leakage (ခန့်မှန်းချိန်တွင် မရနိုင်သော သတင်းအချက်အလက်ကို training တွင် သုံးမိခြင်း) အန္တရာယ် မြင့်သည်။ Training data ပေါ်တွင်သာ တွက်ပြီး test data သို့ apply လုပ်ရမည်။ Smoothing ပုံစံ —

```math
\text{enc}(c) = w_c \cdot \bar{y}_c + (1 - w_c) \cdot \bar{y}, \qquad w_c = \frac{n_c}{n_c + s}
```

`ȳ_c` သည် category c ၏ target mean၊ `ȳ` သည် global mean၊ `n_c` သည် category c ၏ row အရေအတွက်၊ `s` သည် smoothing parameter (SOURCE တွင် default 10) ဖြစ်သည်။ Row နည်းသော category သည် global mean ဘက်သို့ ဆွဲယူခံရသည်။

### Text Features

**Count vectorizer** — Document တစ်ခုတွင် စကားလုံးတစ်ခု မည်မျှပါသည်ကို ရေတွက်သည်။ "the cat sat on the mat" သည် {the: 2, cat: 1, sat: 1, on: 1, mat: 1} ဖြစ်လာသည်။

**TF-IDF** — Term Frequency-Inverse Document Frequency။ စကားလုံးတစ်ခုသည် document အချင်းချင်းကြား မည်မျှ ထူးခြားသည်ကို အလေးချိန် ပေးသည်။ "the" ကဲ့သို့ အသုံးများသော စကားလုံး weight နိမ့်ပြီး ရှားပါးထူးခြားသော စကားလုံး weight မြင့်သည်။

```math
\begin{aligned}
\text{TF}(\text{word}, \text{doc}) &= \frac{\text{count(word in doc)}}{\text{total words in doc}} \\
\text{IDF}(\text{word}) &= \log \frac{\text{total docs}}{\text{docs containing word}} \\
\text{TF-IDF} &= \text{TF} \cdot \text{IDF}
\end{aligned}
```

TF သည် document အတွင်း ပေါ်ထွက်နှုန်း၊ IDF သည် corpus တစ်ခုလုံးတွင် ရှားပါးမှု၊ TF-IDF သည် နှစ်ခု၏ မြှောက်လဒ် ဖြစ်သည်။

### Missing Values

လက်တွေ့ data တွင် အပေါက်များ ရှိသည်။ မဟာဗျူဟာများ —

- **Drop rows** — Missing သည် ရှားပါးပြီး random ဖြစ်မှသာ သုံးရမည်
- **Mean/median imputation** — ရိုးရှင်းပြီး feature ၏ ဗဟိုကို ထိန်းသည် (median သည် outlier ကို ပိုခံနိုင်သည်)။ သို့သော် variance ကို ကျုံ့စေပြီး ဖြည့်တန်ဖိုးအားလုံး spike တစ်ခုပေါ် စုပုံသဖြင့် distribution ပုံသဏ္ဌာန် ပြောင်းသည်
- **Mode imputation** — Categorical feature အတွက်
- **Indicator column** — Impute မလုပ်မီ "was_this_missing" binary column ထည့်သည်။ Data ပျောက်ဆုံးခြင်း ကိုယ်တိုင်က သတင်းအချက်အလက် ဖြစ်နိုင်သည်
- **Forward/backward fill** — Time series data အတွက်

### Feature Interaction

ဆက်နွယ်မှုသည် feature ပေါင်းစပ်မှုထဲတွင် ရှိတတ်သည်။ Height နှင့် weight သီးခြားစီထက် BMI = weight / height² က ပို၍ predictive ဖြစ်သည်။ Feature interaction သည် feature space ကို အဆမတန် တိုးစေသဖြင့် domain knowledge ဖြင့် မှန်ကန်သော combination ကိုသာ ရွေးရမည်။ Feature cross (categorical နှစ်ခု ပေါင်းခြင်း) သည်လည်း interaction ၏ ပုံစံတစ်ခု ဖြစ်သည်။

### Feature Selection

Feature များလေ ကောင်းလေ မဟုတ်ပါ။ Irrelevant feature သည် noise ထည့်သည်၊ training time တိုးစေသည်၊ overfitting (training pattern ကို လွန်ကဲစွာ မှတ်သားပြီး generalize မဖြစ်ခြင်း) ဖြစ်စေနိုင်သည်။

**Filter methods (model မတိုင်မီ)** — Correlation: အချင်းချင်း highly correlated feature များကို ဖယ်သည် (redundant)။ Mutual information: feature သိလိုက်ရခြင်းက target ၏ uncertainty ကို မည်မျှ လျှော့ချသည်ကို တိုင်းသည်။ Variance threshold: မပြောင်းလဲသလောက်ရှိသော feature ကို ဖယ်သည်။

**Wrapper methods (model-based)** — L1 regularization (Lasso) သည် irrelevant feature ၏ Weight (အလေးချိန်တန်ဖိုး) ကို zero အတိအကျ ဖြစ်စေသည်။ Recursive feature elimination သည် train လုပ်၊ အရေးပါမှု အနည်းဆုံး feature ဖယ်၊ ထပ်လုပ် ဟူသော သံသရာ ဖြစ်သည်။ Feature selection အသေးစိတ်ကို [Module 11](../11_feature_selection/explanation.md) တွင် ဆက်လေ့လာရမည်။

**အဘယ်ကြောင့် အရေးကြီးသနည်း** — Good feature 10 ခုပါသော model သည် good feature 10 ခုနှင့် noisy feature 90 ခုပါသော model ထက် ပိုကောင်းလေ့ရှိသည်။ Noisy feature များသည် generalize မဖြစ်သော training pattern များကို overfit လုပ်ရန် အခွင့်အရေး ပေးသည်။

### Build It — သုညမှ တည်ဆောက်ခြင်း

SOURCE.md ၏ Build It အပိုင်းသည် အဆင့် ၆ ဆင့် ဖြစ်သည် — Step 1 numerical transforms (min_max_scale, standardize, log_transform, bin_values, polynomial_features)၊ Step 2 categorical encoding (one_hot_encode, label_encode, target_encode with smoothing)၊ Step 3 text (count_vectorize, tfidf)၊ Step 4 imputation (impute_mean/median/mode, add_missing_indicator)၊ Step 5 selection (correlation, mutual_information, variance_threshold, remove_correlated)၊ Step 6 housing dataset pipeline အပြည့်။ ဤ module ၏ lab.py သည် ထိုထဲမှ encoding/scaling၊ target encoding leakage၊ binning/interaction၊ imputation လေးခုကို `random.Random(42)` ဖြင့် deterministic အောင် ရွေးထုတ် implement လုပ်ထားသည်။

### Use It နှင့် Ship It

scikit-learn တွင် `StandardScaler`, `OneHotEncoder`, `SimpleImputer`, `TfidfVectorizer`, `ColumnTransformer`, `Pipeline` တို့ဖြင့် transform များကို composable pipeline အဖြစ် ဖွဲ့နိုင်သည်။ Library version များသည် edge-case handling၊ sparse matrix support၊ pipeline composition ထပ်ပေးသော်လည်း သင်္ချာမှာ အတူတူ ဖြစ်သည်။ Ship It အနေဖြင့် SOURCE သည် systematic feature engineering prompt တစ်ခု ထုတ်ပေးသည်။ SOURCE ၏ Exercises က robust scaling (median + IQR)၊ leave-one-out target encoding၊ automated selection pipeline သုံးခုကို အကြံပြုထားသည်။ Further Reading — Kuhn & Johnson ၏ free online book၊ scikit-learn preprocessing guide၊ Micci-Barreca (2001)။

## နည်းလမ်း နှိုင်းယှဉ်ချက်

| နည်းလမ်း | အသုံးချမှု | အားသာချက် | အားနည်းချက် |
|---|---|---|---|
| Min-max scaling | Range သတ်မှတ်ချက်ရှိသော feature (image pixel, score) | [0,1] အတွင်း အာမခံ၊ ရိုးရှင်း | Outlier တစ်ခုက range တစ်ခုလုံးကို ဖိသိပ် |
| Standardization (z-score) | Gaussian-ဆန်သော feature, distance-based model | Mean 0/std 1၊ outlier ခံနိုင်ရည် ပိုကောင်း | Range အာမမခံ၊ skewed data တွင် မလုံလောက် |
| One-hot encoding | Low-cardinality category | False ordering မရှိ၊ linear model နှင့် သင့် | High cardinality တွင် dimension ပေါက်ကွဲ |
| Label encoding | Tree-based model | Column တစ်ခုတည်း၊ သေးငယ် | Linear/distance model တွင် false ordering |
| Target encoding | High-cardinality category | Dimension မတိုး၊ signal ပြင်း | Leakage risk မြင့် — smoothing/leave-fold လိုသည် |
| Mean imputation | Missing နည်း၊ symmetric data | Mean မပြောင်း၊ မြန် | Variance ကျုံ့၊ spike ဖန်တီး |
| Median imputation | Outlier ပါသော skewed data | Outlier ခံနိုင် | Downstream mean ပြောင်း၊ variance ကျုံ့ |

## AI နှင့် ဆက်စပ်မှု (AI Connection)

ယနေ့ production ML system များတွင် feature engineering သည် feature store အဖြစ် စနစ်တကျ တည်ဆောက်ထားသည်။ Transform တစ်ခုချင်း၏ statistics (mean, std, category map) ကို training data ပေါ်တွင်သာ fit လုပ်ပြီး version တပ်ကာ သိမ်းထားရသည် — serving time တွင် ထို statistics အတိအကျကို ပြန်သုံးမှ training-serving skew မဖြစ်ပါ။ LLM system များတွင်လည်း TF-IDF သည် BM25 ကဲ့သို့ sparse retrieval ၏ အခြေခံ ဖြစ်ပြီး RAG pipeline ၏ hybrid search တွင် dense embedding နှင့် တွဲသုံးသည်။ Agent tool calling တွင် tool description များကို vectorize လုပ်ရာ၌ ဤ text feature နည်းလမ်းများက အသုံးဝင်သည်။ Model monitoring တွင် feature distribution ၏ mean/std ပြောင်းလဲမှုသည် data drift ၏ ပထမဆုံး လက္ခဏာ ဖြစ်သဖြင့် ဤ module ၏ statistics တွက်နည်းများသည် monitoring dashboard များ၏ အုတ်မြစ် ဖြစ်သည်။

**Figure 2 — Target encoding ၏ leakage ကာကွယ်မှု**

```mermaid
flowchart TD
    A[Training rows with category + target] --> B{Encoding scheme}
    B -- Naive --> C[Category mean includes own target]
    C --> D[Leakage: model memorizes answer]
    B -- Leave-fold --> E[Category stats from OTHER folds only]
    E --> F[Safe encoding + smoothing toward global mean]
    F --> G[Apply frozen map to test data]
```

**ပုံရှင်းလင်းချက် (Figure 2):** Naive target encoding တွင် row ၏ target ကိုယ်တိုင်က category mean ထဲ ပါဝင်နေသဖြင့် model သည် အဖြေကို မှတ်သားမိသည်။ Leave-fold scheme တွင် row ၏ fold အပြင်ဘက်ရှိ row များမှသာ statistics တွက်သဖြင့် own target မပါဝင်ပါ။ Test data သို့မူ training မှ ရလာသော frozen map ကိုသာ apply လုပ်ရမည်။ Lab ၏ exercise_2 တွင် ဤကွာခြားချက်ကို ကိန်းဂဏန်းဖြင့် သက်သေပြထားသည်။

## လက်တွေ့ဥပမာ

အောက်ပါ snippet သည် standardization၊ one-hot encoding၊ TF-IDF သုံးခုကို တကယ် run ပြသည်။

```python
import math


def standardize(values):
    n = len(values)
    mean = sum(values) / n
    variance = sum((v - mean) ** 2 for v in values) / n
    std = math.sqrt(variance) if variance > 0 else 1.0
    return [(v - mean) / std for v in values]


def one_hot_encode(values):
    categories = sorted(set(values))
    idx = {c: i for i, c in enumerate(categories)}
    rows = []
    for v in values:
        row = [0] * len(categories)
        row[idx[v]] = 1
        rows.append(row)
    return rows, categories


def tfidf(documents):
    vocab = {}
    for doc in documents:
        for word in doc.lower().split():
            if word not in vocab:
                vocab[word] = len(vocab)
    doc_freq = {}
    for doc in documents:
        for word in set(doc.lower().split()):
            doc_freq[word] = doc_freq.get(word, 0) + 1
    n_docs = len(documents)
    vectors = []
    for doc in documents:
        words = doc.lower().split()
        counts = {}
        for w in words:
            counts[w] = counts.get(w, 0) + 1
        vec = [0.0] * len(vocab)
        for w, c in counts.items():
            tf = c / len(words)
            idf = math.log(n_docs / doc_freq[w])
            vec[vocab[w]] = tf * idf
        vectors.append(vec)
    return vectors, vocab


sqft = [1200.0, 1800.0, 2400.0, 3000.0, 3600.0]
z = standardize(sqft)
print("sqft z-scores:", [round(v, 4) for v in z])

neighborhoods = ["downtown", "suburbs", "rural", "downtown"]
rows, cats = one_hot_encode(neighborhoods)
print("One-hot categories:", cats)
print("downtown ->", rows[0])

docs = [
    "large modern house with pool",
    "small cozy cottage near downtown",
    "modern apartment downtown with view",
]
vectors, vocab = tfidf(docs)
top = sorted(vocab, key=lambda w: vectors[0][vocab[w]], reverse=True)[:3]
print("Doc 0 top TF-IDF words:", top)
print("TF-IDF of 'the'-like common word 'with':",
      round(vectors[0][vocab["with"]], 4))
print("TF-IDF of distinctive word 'pool':",
      round(vectors[0][vocab["pool"]], 4))
```

တကယ် run ရလဒ် —

```text
sqft z-scores: [-1.4142, -0.7071, 0.0, 0.7071, 1.4142]
One-hot categories: ['downtown', 'rural', 'suburbs']
downtown -> [1, 0, 0]
Doc 0 top TF-IDF words: ['large', 'house', 'pool']
TF-IDF of 'the'-like common word 'with': 0.0811
TF-IDF of distinctive word 'pool': 0.2197
```

ဈေးညီညီ တိုးသော sqft ၏ z-score များသည် symmetric ဖြစ်သည်။ "with" သည် document သုံးခုလုံးတွင် ပါသဖြင့် IDF = log(3/3) မဟုတ်ဘဲ log(3/2) ≈ 0.405 ဖြစ်ပြီး TF 1/5 နှင့် မြှောက်ရာ 0.0811 ရသည်။ "pool" သည် doc တစ်ခုတည်းတွင်သာ ပါသဖြင့် IDF = log(3/1) ≈ 1.0986 ဖြစ်ကာ weight 0.2197 — ပိုမြင့်သည်။

## သတိထားရမည့်အချက်များ

- **Target encoding leakage** — Row ၏ own target ပါဝင်သော category mean သည် အဖြေကို မှတ်သားစေသည်။ Leave-fold/leave-one-out scheme သို့မဟုတ် smoothing သုံးရမည်။ Test data သို့ training map ကိုသာ apply လုပ်ရမည်။
- **Scaler ကို full data ပေါ် fit လုပ်ခြင်း** — Test data ၏ mean/std ကို training တွင် သုံးမိလျှင် leakage ဖြစ်သည်။ Train ပေါ်တွင်သာ fit လုပ်ပြီး transform ကို test သို့ သုံးရမည်။
- **Label encoding ကို linear model တွင် သုံးခြင်း** — False ordering ကြောင့် မှားယွင်းသော slope သင်ယူနိုင်သည်။ Tree model အတွက်သာ သင့်တော်သည်။
- **Imputation က distribution ပြောင်းစေခြင်း** — Mean/median fill သည် variance ကျုံ့စေပြီး spike ဖန်တီးသည်။ Indicator column ထည့်ခြင်းဖြင့် missing ဖြစ်ခဲ့ကြောင်း သတင်းအချက်အလက်ကို ထိန်းသိမ်းနိုင်သည်။
- **High-cardinality one-hot** — Category ထောင်ချီလျှင် column ထောင်ချီ ဖြစ်လာပြီး overfitting နှင့် memory ပြဿနာ ဖြစ်သည်။ Target encoding သို့မဟုတ် hashing ကို စဉ်းစားရမည်။
- **Selection ကို full data ပေါ် လုပ်ခြင်း** — Mutual information/correlation ကို test data ပါအောင် တွက်လျှင် selection ကိုယ်တိုင်က leak ဖြစ်သည်။ Cross-validation fold အတွင်း၌သာ selection လုပ်ရမည်။

## မိမိကိုယ်ကို စစ်ဆေးခြင်း

1. Standardization နှင့် min-max scaling ၏ ကွာခြားချက်ကို ဖော်ပြပါ။ — အဖြေ: Standardization သည် mean 0, std 1 ဖြစ်စေပြီး range အာမမခံပါ။ Min-max သည် [0, 1] အတွင်း အာမခံသော်လည်း outlier တစ်ခုက range ကို ဖိသိပ်နိုင်သည်။
2. Target encoding တွင် smoothing parameter s ၏ အလုပ်ကို ရှင်းပြပါ။ — အဖြေ: w = n/(n+s) ဖြင့် row နည်းသော category ၏ encoding ကို global mean ဘက် ဆွဲယူသည်။ Category mean ၏ noise ကြောင့် overfit ဖြစ်မှုကို လျှော့ချသည်။
3. TF-IDF တွင် "the" ကဲ့သို့ စကားလုံး weight နိမ့်ရခြင်း၏ အကြောင်းရင်းကို ဖြေပါ။ — အဖြေ: Document အားလုံးနီးပါးတွင် ပါသဖြင့် docs containing word ≈ total docs ဖြစ်ကာ IDF ≈ log(1) = 0 ဖြစ်သည်။ ခွဲခြားနိုင်စွမ်း မရှိသောကြောင့် ဖြစ်သည်။
4. Median imputation ပြီးနောက် downstream mean ပြောင်းလဲနိုင်သည်ကို lab ၏ မည်သည့်ကိန်းဖြင့် ပြထားသနည်း ဟူသည်ကို ဖြေပါ။ — အဖြေ: Observed mean 30.40 ဖြစ်သော်လည်း median 14.00 ဖြင့် ဖြည့်ပြီးနောက် mean သည် 24.25 သို့ ကျဆင်းသည် (exercise_4)။ Skewed data တွင် median ≠ mean ဖြစ်သောကြောင့် ဖြစ်သည်။

## Technical review notes

- Min-max/z-score formula၊ TF/IDF/TF-IDF formula သုံးကြောင်း၊ target encoding smoothing weight `n/(n+s)` (default smoothing=10) တို့ကို SOURCE.md ၏ code နှင့် တိုက်ဆိုင်စစ်ဆေးထားပြီး မူရင်းအတိုင်း ထိန်းထားသည်။
- SOURCE ၏ `standardize` သည် population variance (n ဖြင့် စား) သုံးသည် — lab နှင့် snippet တွင်လည်း အတူတူ သုံးထားသည်။ Sample variance (n−1) နှင့် မရောရ။
- Snippet ၏ TF-IDF output (with = 0.0811, pool = 0.2197) ကို တကယ် run ၍ ကူးထည့်ထားသည်။ IDF တွက်ချက်မှု log(3/2)·(1/5) = 0.0811၊ log(3)·(1/5) = 0.2197 ဖြင့် လက်တွက်နှင့် ကိုက်ညီသည်။
- သမိုင်းအချက်များ — Spärck Jones (1972)၊ Micci-Barreca (2001)၊ Kuhn & Johnson (2019) တို့သည် well-established ဖြစ်သည်။ SOURCE တွင် Micci-Barreca နှင့် Kuhn & Johnson ကိုသာ ကိုးကားထားသဖြင့် Spärck Jones အချက်ကို ထပ်ဖြည့်ထားခြင်း ဖြစ်သည်။
- Lab plan သည် brief အတိုင်း one-hot/scaling, target encoding leakage, binning/interaction, imputation ဖြစ်သည်။ Quantile bin ကို rank-based equal-frequency အဖြစ် implement လုပ်ထားသည် — SOURCE ၏ equal-width bin_values နှင့် မတူသော်လည်း binning သဘောတရားကို ဖုံးအုပ်ပြီး brief ၏ "quantile bins" လိုအပ်ချက်နှင့် ကိုက်ညီသည်။
- Leave-fold encoding တွင် out-of-fold category data မရှိလျှင် global mean fallback သုံးသည် — ၎င်းတွင် own target အနည်းငယ် ပါဝင်နေသေးသည်ကို သတိပြုရမည်။ Production တွင် global mean ကိုလည်း out-of-fold သီးခြားတွက်သင့်သည်။
