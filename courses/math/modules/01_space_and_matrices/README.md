# Module 01 — Space & Matrices: Vector Space နှင့် Matrix များ

> Source lessons recaps — 01 Linear Algebra Intuition · 02 Vectors, Matrices & Operations · 03 Matrix Transformations · 17 Linear Systems။
> Type — Build (4 lessons ကို ပေါင်းစပ်)။ Lab — ၄ exercise။

![matrix grid](../../images/ch01_space_grid.svg)

*Figure — matrix တစ်ခုသည် grid ကို ရွှေ့ပြောင်းပုံ။*

## ရည်ရွယ်ချက်

Vector နှင့် matrix ကို ဂဏန်းဇယားအဖြစ် မဟုတ်ဘဲ **Vector Space ကို ရွှေ့သည့် စက်** အဖြစ် နားလည်စေရန် ဖြစ်သည်။
Matrix မြှောက်ခြင်းသည် ဘာကြောင့် row-by-column ဖြစ်သည်ကို နားလည်ပြီး၊ 2D rotation ကဲ့သို့သော transformation များကို
ကိုယ်တိုင် ရေးစေသည်။ နောက်ဆုံးတွင် $Ax = b$ System of Linear Equations ကို Gaussian elimination with partial pivoting ဖြင့်
ဖြေရှင်းနိုင်ရမည်။ ထို့အပြင် ထို သင်္ချာသဘောတရားများသည် Neural Network၊ Deep Learning နှင့် Transformer တွင်
မည်သို့ အသုံးဝင်သည်ကို ချိတ်ဆက်နားလည်စေရန် ဖြစ်သည်။

## လိုအပ်ချက် (Prerequisites)

- Module 00 — $\sum$, vector ကို list အဖြစ်ရေးခြင်း၊ Python function နှင့် list comprehension
- ရိုးရှင်းသော equation ဖြေရှင်းခြင်း (ဥပမာ $2x + 1 = 7$)

## သင်ခန်းစာ ဖတ်ပုံ (8 parts)

`explanation.md` ကို အောက်ပါအစဉ်အတိုင်း ဖတ်ရမည် —

1. **Introduction** — ဇာတ်လမ်းနှင့် ရည်ရွယ်ချက် (`## ဇာတ်လမ်းအစ`, `## သမိုင်းနောက်ခံ`)
2. **Intuitive Explanation** — နေ့စဉ်ဘဝ ဥပမာ (`### Intuitive Explanation`)
3. **Visual Explanation** — plate ပုံများ၊ Mermaid figure များ (`### Visual Explanation`)
4. **Mathematical Foundation** — vector၊ dot product၊ projection၊ determinant၊ Gaussian elimination (`### Mathematical Foundation`)
5. **Step-by-Step Examples** — ဥပမာ ၅ ခုကို အဆင့်ဆင့် တွက်ချက်ခြင်း (`### Step-by-Step Examples`)
6. **AI Connection** — $y = Wx + b$၊ embedding၊ attention (`## AI နှင့် ဆက်စပ်မှု (AI Connection)`)
7. **Python Implementation** — run နိုင်သော code နှင့် ရလဒ် (`## လက်တွေ့ဥပမာ — Python Implementation`)
8. **Knowledge Check** — မေးခွန်း ၄ ခု (`## မိမိကိုယ်ကို စစ်ဆေးခြင်း — Knowledge Check`)

ထို့အပြင် နည်းလမ်း နှိုင်းယှဉ်ချက်၊ သတိထားရမည့်အချက်များနှင့် Technical review notes တို့ ပါဝင်သည်။

## အကြောင်းအရာ စာရင်း

| အစဉ် | အကြောင်းအရာ | အကျဉ်းချုပ် |
|---|---|---|
| 1 | Vector နှင့် vector operations | addition၊ scalar multiplication၊ norm၊ dot product၊ ဦးတည်ချက် |
| 2 | Projection နှင့် residual | vector တစ်ခုကို အခြား vector ပေါ်သို့ ထောင့်မှန်အရိပ်ချခြင်း၊ residual နှင့် ထောင့်မှန်ကျမှု |
| 3 | Matrix နှင့် operations | element-wise၊ matrix multiply row × column၊ transpose၊ identity |
| 4 | Matrix as a transformation | column များသည် basis vector များ ရောက်သည့်နေရာ၊ determinant နှင့် ဧရိယာ၊ singular matrix |
| 5 | Composition နှင့် neural layer | $y = Wx + b$၊ layer နှစ်ခု ဆက်ခြင်း |
| 6 | System of Linear Equations | $Ax = b$၊ Gaussian elimination with partial pivoting |
| 7 | AI Connection | neuron၊ embedding similarity၊ Transformer attention $Q K^{T} V$ |
| 8 | Python Implementation | norm၊ linear layer၊ Gaussian elimination ကို run ခြင်း |

## Exercise ၄ ခု

| # | Exercise | တစ်လိုင်း ရည်ရွယ်ချက် |
|---|---|---|
| 1 | `vector_ops` | add၊ dot၊ norm၊ projection နှင့် residual စစ်ခြင်း |
| 2 | `matrix_multiply` | 2×3 နှင့် 3×2 မြှောက်ခြင်း၊ transpose၊ identity စစ်ခြင်း |
| 3 | `rotate_point` | 90° rotation matrix ဖြင့် point ရွှေ့ခြင်း၊ length နှင့် det စစ်ခြင်း |
| 4 | `solve_linear_system` | 3×3 system ကို pivoted elimination ဖြင့် ဖြေ၍ residual စစ်ခြင်း |

## ဖိုင်စာရင်း

| ဖိုင် | အလုပ်တာဝန် |
|---|---|
| `README.md` | ဤဖိုင် |
| `explanation.md` | အဓိက သင်ခန်းစာ — 8-part အစဉ်အလိုက် ဇာတ်လမ်း၊ သမိုင်း၊ vector/matrix၊ transformation၊ elimination၊ AI connection |
| `exercise.md` | Exercise ၄ ခု |
| `solution.md` | အဖြေ ၄ ခု (တကယ် run ရလဒ်နှင့်တကွ) |
| `lab.py` | Offline lab |

## ပုံများ

- `images/ch01_space_grid.svg` — identity grid မှ matrix `A` ဖြင့် ရွှေ့ထားသော grid
- `images/ch01_det_area.svg` — determinant နှင့် ဧရိယာ၊ singular matrix ကို line segment အဖြစ် ကျုံ့ခြင်း

## Lab ကို run ခြင်း

```bash
python3 modules/01_space_and_matrices/lab.py
python3 run_all_labs.py --module 01 --verbose
```

## အရေးကြီး

ဤ course ၏ သမိုင်းအချက်များနှင့် သင်္ချာဖော်ပြချက်များကို စစ်ဆေးထားသည်။ သို့သော် library version နှင့် API များသည်
ပြောင်းလဲနိုင်သဖြင့် run မီ မိမိ version ၏ official documentation ကို စစ်ပါ။
