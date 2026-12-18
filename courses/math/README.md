# AI Math Foundations — ကိန်းများမှ ဉာဏ်ရည်တုသို့

![cover](images/cover.svg)

Machine learning သင်တန်းတွင် `derivative`, `gradient`, `entropy`, `eigenvalue`, `softmax` စသည့် စကားလုံးများ
တစ်ပြိုင်နက် ရောက်လာပြီး နောက်ခံ သင်္ချာကို ရှင်းပြချိန် မရှိသလောက် ဖြစ်တတ်သည်။ ထိုအခါ သင်ခန်းစာတိုင်းသည်
ရေကြည်ရေသန့် မဟုတ်ဘဲ ရေမြင့်သော နေရာမှ စတင်သကဲ့သို့ ခံစားရသည်။ ဤ course သည် ထို အတွေ့အကြုံအတွက်
ရေးထားသည် — **သုညမှ စ၍**၊ ဇာတ်လမ်းနှင့် သမိုင်းနောက်ခံဖြင့်၊ ပုံများနှင့် ကိုယ်တိုင် run နိုင်သည့် lab များဖြင့်
သင်္ချာကို AI ၏ ဘာသာစကားအဖြစ် ပြန်လည် တည်ဆောက်ပေးသည်။

ဤ course သည် [`rohitg00/ai-engineering-from-scratch`](https://github.com/rohitg00/ai-engineering-from-scratch)
(MIT) ၏ **Phase 01: Math Foundations** (lesson ၂၂ ခု) ကို အခြေခံပြီး မြန်မာဘာသာဖြင့် အသစ်ရေးထားသည့်
လေ့လာရေး material ဖြစ်သည်။ Module ၉ ခု၊ exercise ၃၆ ခု၊ lab ၉ ခု ပါဝင်သည်။

## ဘယ်သူအတွက် ဖြစ်သလဲ

- Machine learning သင်တန်း တက်ရောက်နေပြီး သင်္ချာနောက်ခံ မလုံလောက်သဖြင့် လိုက်မမီဖြစ်နေသူ
- အထက်တန်းကျောင်း သင်္ချာကို နှစ်အတော်ကြာ မထိတွေ့ထားသူ၊ `Σ` သို့မဟုတ် `∂` ကို မြင်လျှင် ရပ်တန့်တတ်သူ
- Python အခြေခံ (variable၊ list၊ loop၊ function) ကို အနည်းငယ် ဖတ်နိုင်သူ — မဖတ်နိုင်သေးပါက Module 00 တွင် လိုအပ်သည့် အပိုင်းကို ပြန်လည်သင်ပေးထားသည်
- "ဘာကြောင့် ဤသင်္ချာကို လေ့လာရသနည်း" ဟူသော မေးခွန်းအတွက် အဖြေကို လိုချင်သူ

## လိုအပ်ချက် (Prerequisites)

- Python 3.10+ (lab များတွင် standard library သာ သုံးသဖြင့် `pip install` မလိုပါ)
- Terminal တွင် `python3 modules/01_space_and_matrices/lab.py` ကို run နိုင်ရုံ
- ဂဏန်းပေါင်းခြင်း၊ မြှောက်ခြင်း၊ ပါဝါ (power) နှင့် ရိုးရှင်းသော အက္ခရာသင်္ချာ (algebra) ကို သိရုံ
- GPU၊ dataset သို့မဟုတ် internet မလိုပါ

## Module စာရင်း

| # | Module | Source lessons | Lab exercises |
|---|---|---|---|
| 00 | [Start Here — သင်္ချာ၏ ဘာသာစကား](modules/00_start_here/README.md) | အခြေခံ အပိုင်း (source မပါ) | 4 |
| 01 | [Space & Matrices — Vector Space နှင့် Matrix များ](modules/01_space_and_matrices/README.md) | 01, 02, 03, 17 | 4 |
| 02 | [Change & Learning — ပြောင်းလဲမှုနှင့် သင်ယူမှု](modules/02_change_and_learning/README.md) | 04, 05, 08 | 4 |
| 03 | [Uncertainty & Evidence — မသေချာမှုနှင့် သက်သေခံချက်](modules/03_uncertainty_and_evidence/README.md) | 06, 07, 16 | 4 |
| 04 | [Information & Loss — သတင်းအချက်အလက်နှင့် Loss (ဆုံးရှုံးမှု)](modules/04_information_and_loss/README.md) | 09 | 4 |
| 05 | [Structure: PCA & SVD — ပုံသဏ္ဍာန်ကို ရှာဖွေခြင်း](modules/05_structure_pca_svd/README.md) | 10, 11 | 4 |
| 06 | [Numbers in the Machine — စက်ထဲက ကိန်းများ](modules/06_numbers_in_the_machine/README.md) | 12, 13 | 4 |
| 07 | [Measuring & Judging — တိုင်းတာခြင်းနှင့် အကဲဖြတ်ခြင်း](modules/07_measuring_and_judging/README.md) | 14, 15, 18 | 4 |
| 08 | [Waves, Graphs & Randomness — လှိုင်းများ၊ ဂရပ်များ၊ ကျပန်းဖြစ်မှု](modules/08_waves_graphs_random/README.md) | 19, 20, 21, 22 | 4 |

အသေးစိတ် အစီအစဉ်နှင့် lesson link များသည် [`COURSE_OUTLINE.md`](COURSE_OUTLINE.md) တွင် ရှိသည်။

## Web app

ဤ course ကို browser မှတစ်ဆင့် ဖတ်ရန်၊ lab များကို တိုက်ရိုက် run ရန်နှင့် တိုးတက်မှုကို မှတ်ရန်
`web/` တွင် Next.js + TypeScript + Pyodide + CodeMirror app တစ်ခု ပါဝင်သည်။

```bash
cd web && npm install && npm run dev   # http://localhost:3100
```

အသေးစိတ်ကို [`web/README.md`](web/README.md) တွင် ကြည့်ပါ။ Kubernetes deployment အတွက် Helm chart နှင့် ညွှန်ကြားချက်များကို [`deploy/README.md`](deploy/README.md) တွင် ကြည့်ပါ။

### လေ့လာရေး အလွှာ ၃ ခု (interactivity layer)

| တည်နေရာ | ဖိုင် | လုပ်ဆောင်ချက် |
|---|---|---|
| `/interactive/` | `web/src/components/MathInteractive.tsx` | slider ဖြင့် စမ်းနိုင်သည့် demo ၉ ခု — vector/dot product၊ matrix transformation၊ derivative၊ gradient descent၊ Bayes update၊ softmax + temperature + entropy၊ PCA projection၊ floating point error၊ Fourier |
| `/symbols/` | `SYMBOLS.md` + `web/src/components/SymbolReader.tsx` | သင်္ကေတ ၁၇၂ ခု၏ English ဖတ်ပုံ၊ မြန်မာ အသံထွက်၊ ဥပမာ ဖတ်ပုံ; 🔊 browser အသံထွက် နှင့် drill ၁၀ မေး |
| module page တိုင်း | `modules/*/TLDR.md` | ၃၀ စက္ကန့် အနှစ်ချုပ်၊ အဓိက formula၊ သော့ချက် ၃ ချက်၊ သင်္ကေတ ဖတ်ပုံ၊ မေးခွန်း ၃ ခု (အထက်တွင် ဖွင့်/ပိတ် နိုင်သည့် အကွက်) |
| `/math/<module>/lab/` | `drills/<module>/*.py` | drill ၃ ခုစီ (စုစုပေါင်း ၂၇) — တစ်ခုချင်း Run နှိပ်၍ browser ထဲတွင် ချက်ချင်း run |
| `/labs/` | `labs/<module>/*.py`, `labs/99_review/*.py` | **lab ၂၀** — lab တစ်ခုစီတွင် လေ့ကျင့်ခန်း ၃ ခု → အဖြေ ၃ ခု (အဆင့်လိုက်) → quiz ၃ မေး (အဖြေ အလိုအလျောက် စစ်ဆေးသည်)၊ စစ်ဆေးချက် ၉ ခုစီ (စုစုပေါင်း ၁၈၀) |

စစ်ဆေးခြင်း — `python3 scripts/verify_interactive_layer.py` (TLDR ၉၊ drill ၂၇၊ SYMBOLS row ≥ 90) နှင့်
`python3 scripts/verify_labs.py` (lab ၂၀၊ lab တိုင်း `[OK] 9/9 checks passed.` ထွက်ရမည်)။

## ဖိုင်တည်ဆောက်ပုံ

```
AI-Math-Foundations-course/
├── README.md                 # ဤဖိုင်
├── COURSE_OUTLINE.md         # module ၉ ခု၏ အစီအစဉ်၊ lesson link၊ ရည်ရွယ်ချက်
├── MODULE_SPEC.md            # module တိုင်း၏ မဖြစ်မနေ ပါရမည့် အကြောင်းအရာ နှင့် lab ၄ ခု
├── WRITING_RULES.md          # အရေးအသား စည်းမျဉ်း နှင့် register
├── GLOSSARY.md               # course တစ်ခုလုံး၏ ဝေါဟာရပေါင်းချုပ် (web app /glossary/)
├── verify_course.py          # စာမူ စည်းမျဉ်း စစ်ဆေးသူ
├── run_all_labs.py           # lab ၉ ခုလုံးကို run စစ်သူ
├── scripts/make_figures.py   # SVG plate ပုံများ ဖန်တီးသူ
├── images/                   # cover + plate ပုံ ၁၁ ပုံ, public-domain ပုံတူများ, CREDITS.md
├── web/                      # Next.js interactive web app (Pyodide + CodeMirror)
└── modules/
    ├── 00_start_here/
    │   ├── README.md         # ရည်ရွယ်ချက်၊ လိုအပ်ချက်၊ အကြောင်းအရာ၊ exercise စာရင်း
    │   ├── explanation.md    # ဇာတ်လမ်း → သမိုင်း → သဘောတရား → ဥပမာ → သတိပြုချက် → self-check
    │   ├── exercise.md       # exercise ၄ ခု
    │   ├── solution.md       # အဖြေ ၄ ခု (တကယ် run ရလဒ်နှင့်တကွ)
    │   ├── vocabulary.md     # module ၏ technical term များ — မြန်မာ ရှင်းလင်းချက်နှင့်တကွ
    │   ├── quiz.md           # ရွေးချယ်ဖြေ မေးခွန်းများ (web app တွင် interactive)
    │   ├── TLDR.md           # အနှစ်ချုပ်၊ formula၊ သင်္ကေတ ဖတ်ပုံ၊ မေးခွန်း ၃ ခု (web app အကွက်)
    │   └── lab.py            # exercise ၄ ခုကို assert ဖြင့် စစ်သည့် ကုဒ်
    ├── ... 08
    ├── drills/               # module အလိုက် drill ၃ ခု (တစ်ခုချင်း run နိုင်)
    └── labs/                 # လေ့ကျင့်ခန်း + အဖြေ + quiz lab ၂၀ (module အလိုက် ၂ ခု + 99_review ၂ ခု)
```

## လေ့ကျင့်နည်း

၁။ **ဇာတ်လမ်းကို အရင်ဖတ်ပါ** — `explanation.md` ၏ `## ဇာတ်လမ်းအစ` နှင့် `## သမိုင်းနောက်ခံ` ကို ဖတ်ပါ။
   ဤအပိုင်းသည် သင်္ချာသမိုင်း စိတ်ဝင်စားဖွယ် သာမက နောက်ပိုင်း ဖော်မြူလာများ ဘာကြောင့် ရှိသည်ကို နားလည်စေသည်။
၂။ **ပုံကို ကြည့်ပါ** — SVG plate နှင့် Mermaid figure များကို ကြည့်၍ caption နှင့် `ပုံရှင်းလင်းချက်` ကို ဖတ်ပါ။
၃။ **Lab ကို run ပါ** — `python3 modules/<folder>/lab.py` ကို run ပါ။ Exercise ၄ ခု အောင်မြင်သည်ကို `[OK]` လိုင်းများဖြင့် တွေ့ရမည်။
၄။ **Exercise ကို ကိုယ်တိုင်လုပ်ပါ** — `exercise.md` ကို ဖတ်၍ ကိုယ်တိုင် ရေးပါ။ ပြီးမှ `solution.md` နှင့် နှိုင်းယှဉ်ပါ။
၅။ **Self-check ကို ဖြေပါ** — အဖြေမကြည့်မီ မေးခွန်း ၄ ခုကို ကိုယ်တိုင်ဖြေပါ။

```bash
# lab အားလုံး တစ်ခါတည်း စစ်ခြင်း
python3 run_all_labs.py

# တစ်ခုချင်း
python3 modules/00_start_here/lab.py
python3 modules/01_space_and_matrices/lab.py

# စာမူ စည်းမျဉ်း စစ်ခြင်း
python3 verify_course.py
```

## ဤ course ၏ ထူးခြားချက်

- **ဇာတ်လမ်းနှင့် သမိုင်းနောက်ခံ** — module တိုင်းသည် လူတစ်ဦး၊ မေးခွန်းတစ်ခု သို့မဟုတ် အဖြစ်အပျက်တစ်ခုမှ စသည်။
  ဥပမာ — ရှေးတရုတ်နိုင်ငံ၏ `Nine Chapters` မှ ခေတ်သစ် neural network layer `y = Wx + b` အထိ။
- **ကိုယ်တိုင်ရေးထားသည့် ပုံများ** — SVG plate ၁၁ ပုံ (cover, ch00–ch08, ch01 det-area) ကို `scripts/make_figures.py` ဖြင့် သင်္ချာမှ တိုက်ရိုက် ဖန်တီးထားသည်။
  သမိုင်းနောက်ခံအတွက် public domain ပုံတူများကို credit ဖြင့် ထည့်ထားသည်။
- **Offline lab များ** — exercise ၄ ခုစီကို standard library ဖြင့် စစ်သည်။ GPU၊ internet၊ dataset မလိုပါ။
- **"မလိုက်မီ" ဖတ်သူအတွက်** — Module 00 သည် သင်္ချာ သင်္ကေတများ (`Σ`, `∂`, `∈`, `log`), function နှင့် graph၊ Python list ကို သုညမှ စသည်။

## Source နှင့် ဆက်စပ်မှု

| အချက် | တန်ဖိုး |
|---|---|
| Source repository | https://github.com/rohitg00/ai-engineering-from-scratch |
| Phase folder | `phases/01-math-foundations/` |
| Course site | https://aiengineeringfromscratch.com/phase/math-foundations |
| License | MIT |
| Source lessons | ၂၂ (01–22) |
| ဤ course ၏ module | ၉ (00–08) |
| Exercises | ၃၆ |
| Labs | ၉ |

| ဤ course module | Source lessons |
|---|---|
| 01 Space & Matrices | 01 Linear Algebra Intuition · 02 Vectors, Matrices & Operations · 03 Matrix Transformations · 17 Linear Systems |
| 02 Change & Learning | 04 Calculus for ML · 05 Chain Rule & Autodiff · 08 Optimization |
| 03 Uncertainty & Evidence | 06 Probability and Distributions · 07 Bayes' Theorem · 16 Sampling Methods |
| 04 Information & Loss | 09 Information Theory |
| 05 Structure: PCA & SVD | 10 Dimensionality Reduction · 11 Singular Value Decomposition |
| 06 Numbers in the Machine | 12 Tensor Operations · 13 Numerical Stability |
| 07 Measuring & Judging | 14 Norms and Distances · 15 Statistics for ML · 18 Convex Optimization |
| 08 Waves, Graphs & Randomness | 19 Complex Numbers · 20 Fourier Transform · 21 Graph Theory · 22 Stochastic Processes |

## အရေးကြီးသော သတိပြုချက်များ

ဤ course ၏ သမိုင်းအချက်များနှင့် သင်္ချာဖော်ပြချက်များကို စစ်ဆေးထားသည်။ သို့သော် library version နှင့် API များသည်
ပြောင်းလဲနိုင်သဖြင့် run မီ မိမိ version ၏ official documentation ကို စစ်ပါ။

- Lab များတွင် `float` ကိန်းများကို နှိုင်းယှဉ်သည့်အခါ tolerance (`abs(a - b) < 1e-9`) ကို သုံးထားသည်။
  တိကျသည့် `==` နှိုင်းယှဉ်ခြင်းသည် floating-point error ကြောင့် မအောင်မြင်နိုင်ပါ။
- သမိုင်းအချက်များကို အတိုချုပ်ဖော်ပြထားသည်။ သုတေသနစာတမ်း အပြည့်အစုံကို မူရင်းရင်းမြစ်တွင် ဖတ်ရန် အကြံပြုသည်။
- Code များသည် သင်ယူရန် ရေးထားသည့် ရိုးရှင်းသော implementation များဖြစ်သည်။ ထုတ်လုပ်မှုတွင်
  `NumPy`၊ `PyTorch` စသည့် library များကို သုံးသည်။
