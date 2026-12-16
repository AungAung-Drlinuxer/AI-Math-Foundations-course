# Module 01 — Space & Matrices: အာကာသနှင့် ကိန်းဂဏန်းများ

> Source lessons recaps — 01 Linear Algebra Intuition · 02 Vectors, Matrices & Operations · 03 Matrix Transformations · 17 Linear Systems။
> Type — Build (4 lessons ကို ပေါင်းစပ်)။ Lab — ၄ exercise။

![matrix grid](../../images/ch01_space_grid.svg)

*Figure — matrix တစ်ခုသည် grid ကို ရွှေ့ပြောင်းပုံ။*

## ရည်ရွယ်ချက်

Vector နှင့် matrix ကို ဂဏန်းဇယားအဖြစ် မဟုတ်ဘဲ **အာကာသကို ရွှေ့သည့် စက်** အဖြစ် နားလည်စေရန် ဖြစ်သည်။
Matrix မြှောက်ခြင်းသည် ဘာကြောင့် row-by-column ဖြစ်သည်ကို နားလည်ပြီး၊ 2D rotation ကဲ့သို့သော transformation များကို
ကိုယ်တိုင် ရေးစေသည်။ နောက်ဆုံးတွင် `Ax = b` linear system ကို Gaussian elimination with partial pivoting ဖြင့်
ဖြေရှင်းနိုင်ရမည်။

## လိုအပ်ချက် (Prerequisites)

- Module 00 — `Σ`, vector ကို list အဖြစ်ရေးခြင်း၊ Python function နှင့် list comprehension
- ရိုးရှင်းသော equation ဖြေရှင်းခြင်း (ဥပမာ `2x + 1 = 7`)

## အကြောင်းအရာ စာရင်း

| အစဉ် | အကြောင်းအရာ | အကျဉ်းချုပ် |
|---|---|---|
| 1 | Vector နှင့် vector operations | addition၊ scalar multiplication၊ norm၊ dot product |
| 2 | Projection | vector တစ်ခုကို အခြား vector ပေါ်သို့ ထောင့်မှန်ကျ projection |
| 3 | Matrix နှင့် operations | element-wise၊ matrix multiply၊ transpose၊ identity |
| 4 | Matrix as a transformation | column များသည် basis vector များ ရောက်သည့်နေရာ၊ determinant |
| 5 | Composition နှင့် neural layer | `y = Wx + b`၊ layer နှစ်ခု ဆက်ခြင်း |
| 6 | Linear systems | `Ax = b`၊ Gaussian elimination with partial pivoting |
| 7 | Singular matrix | determinant 0 ဖြစ်ခြင်းနှင့် ဖြေရှင်းချက် မရှိခြင်း |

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
| `explanation.md` | အဓိက သင်ခန်းစာ — ဇာတ်လမ်း၊ သမိုင်း၊ vector/matrix၊ transformation၊ elimination |
| `exercise.md` | Exercise ၄ ခု |
| `solution.md` | အဖြေ ၄ ခု (တကယ် run ရလဒ်နှင့်တကွ) |
| `lab.py` | Offline lab |

## Lab ကို run ခြင်း

```bash
python3 modules/01_space_and_matrices/lab.py
python3 run_all_labs.py --module 01 --verbose
```

## အရေးကြီး

ဤ course ၏ သမိုင်းအချက်များနှင့် သင်္ချာဖော်ပြချက်များကို စစ်ဆေးထားသည်။ သို့သော် library version နှင့် API များသည်
ပြောင်းလဲနိုင်သဖြင့် run မီ မိမိ version ၏ official documentation ကို စစ်ပါ။
