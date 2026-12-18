# Module 05 — Structure: PCA & SVD (ပုံသဏ္ဍာန်ကို ရှာဖွေခြင်း)

> Source lessons recaps — 10 Dimensionality Reduction · 11 Singular Value Decomposition။
> Type — Build။ Lab — ၄ exercise။

![pca axes](../../images/ch05_pca_axes.svg)

*Figure — data cloud တစ်ခု၏ principal axes နှစ်ခု။ PC1 သည် variance အများဆုံးလမ်းကြောင်း ဖြစ်သည်။*

## ရည်ရွယ်ချက်

Covariance matrix ကို ဖတ်တတ်စေရန် နှင့် eigenvector/eigenvalue သည် data ဘယ်ဘက်သို့ အများဆုံး ဆွဲဆန့်နေသည်ကို
ပြသည့် ဦးတည်ချက်ဖြစ်ကြောင်း နားလည်စေရန် ဖြစ်သည်။ Mean centering မှစ၍ covariance၊ eigendecomposition၊
projection၊ explained variance ratio ကို ကိုယ်တိုင် တည်ဆောက်ပြီး SVD $A = U \Sigma V^{T}$ နှင့်
rank-1 approximation ကို စစ်ဆေးနိုင်ရမည်။

## လိုအပ်ချက် (Prerequisites)

- Module 01 — matrix၊ matrix multiply၊ transpose
- Module 03 — mean၊ variance၊ correlation
- Module 04 — information (variance ၏ အချက်အလက် အဓိပ္ပာယ်)

## အကြောင်းအရာ စာရင်း

| အစဉ် | အကြောင်းအရာ | အကျဉ်းချုပ် |
|---|---|---|
| 1 | Mean centering နှင့် covariance matrix | $C = Xc^{T}Xc / (n - 1)$၊ symmetric၊ diagonal = variance |
| 2 | Eigenvector နှင့် eigenvalue | $A v = \lambda v$ — ဦးတည်ချက် မပြောင်းသော vector |
| 3 | Power iteration | အကြီးဆုံး eigenpair ကို ရှာသည့် နည်း |
| 4 | PCA | center → covariance → eigendecompose → sort → project |
| 5 | SVD | $A = U \Sigma V^{T}$၊ $\sigma = \sqrt{\operatorname{eig}(A^{T}A)}$၊ low-rank approximation |
| 6 | Explained variance ratio | component တစ်ခုက ထိန်းထားသည့် variance အချိုး |

## Exercise ၄ ခု

| # | Exercise | တစ်လိုင်း ရည်ရွယ်ချက် |
|---|---|---|
| 1 | `center_and_covariance` | 4 မှတ်မှ mean (4, 5.25) နှင့် covariance matrix ကို တွက်ခြင်း |
| 2 | `power_iteration` | `[[4,1],[1,3]]` ၏ top eigenvalue $(7+\sqrt{5})/2$ ကို ရှာခြင်း |
| 3 | `pca_projection` | 1st PC ပေါ်တွင် variance 80% ထက်ပို ရကြောင်း စစ်ခြင်း |
| 4 | `svd_rank_one` | $A = u v^{T}$ တွင် singular value တစ်ခုသာ ရှိကြောင်း စစ်ခြင်း |

## ဖိုင်စာရင်း

| ဖိုင် | အလုပ်တာဝန် |
|---|---|
| `README.md` | ဤဖိုင် |
| `explanation.md` | အဓိက သင်ခန်းစာ |
| `exercise.md` | Exercise ၄ ခု |
| `solution.md` | အဖြေ ၄ ခု (တကယ် run ရလဒ်နှင့်တကွ) |
| `lab.py` | Offline lab |

## Lab ကို run ခြင်း

```bash
python3 modules/05_structure_pca_svd/lab.py
python3 run_all_labs.py --module 05 --verbose
```

## အရေးကြီး

ဤ course ၏ သမိုင်းအချက်များနှင့် သင်္ချာဖော်ပြချက်များကို စစ်ဆေးထားသည်။ သို့သော် library version နှင့် API များသည်
ပြောင်းလဲနိုင်သဖြင့် run မီ မိမိ version ၏ official documentation ကို စစ်ပါ။
