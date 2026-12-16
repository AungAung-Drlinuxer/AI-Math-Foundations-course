# Module 01 — Exercises

Exercise တိုင်းကို ကိုယ်တိုင်ရေးပြီး `python3 modules/01_space_and_matrices/lab.py` ဖြင့် စစ်ပါ။

## Exercise 1 — vector_ops

**လိုအပ်ချက်** — Vector add၊ dot product၊ norm နှင့် projection ကို function များအဖြစ် ရေးပါ။

**အဆင့်များ**
1. `add(a, b)` — element-wise ပေါင်းပါ။ `[1, 2, 3] + [4, 5, 6] == [5, 7, 9]` စစ်ပါ။
2. `dot(a, b)` — `Σ a_i b_i`။ `[1, 2, 3] · [4, 5, 6] == 32` စစ်ပါ။
3. `norm([3, 4])` — `math.hypot(3, 4) == 5.0` စစ်ပါ။
4. `project(a, b)` — `(a · b / b · b) b`။ `a = [3, 4]`, `b = [1, 0]` အတွက် projection နှင့် residual ကို တွက်ပြီး
   `residual · b == 0` (tolerance `1e-12`) စစ်ပါ။

**အောင်မြင်မှု စစ်နည်း** — လေးခုလုံး `assert` ဖြတ်ပြီး `[OK] exercise_1` ထွက်သည်။

## Exercise 2 — matrix_multiply

**လိုအပ်ချက်** — Row-by-column matrix multiplication နှင့် transpose ကို ကိုယ်တိုင်ရေးပါ။

**အဆင့်များ**
1. `matmul(A, B)` — `C[i][j] = Σ_t A[i][t] B[t][j]`။ `A` သည် 2×3၊ `B` သည် 3×2 ဖြစ်ပါ။
2. `[[1, 2, 3], [4, 5, 6]] × [[7, 8], [9, 10], [11, 12]] == [[58, 64], [139, 154]]` စစ်ပါ။
3. `transpose(A)` ၏ shape သည် `(3, 2)` ဖြစ်ကြောင်း စစ်ပါ။
4. 2×2 matrix `Sq` အတွက် `Sq × I == Sq` နှင့် `I × Sq == Sq` စစ်ပါ။

**အောင်မြင်မှု စစ်နည်း** — output တွင် `[[58, 64], [139, 154]]` နှင့် `transpose(A) shape = (3, 2)` ပါသည်။

## Exercise 3 — rotate_point

**လိုအပ်ချက်** — 90° rotation matrix ကို တည်ဆောက်၍ point များကို ရွှေ့ပါ။

**အဆင့်များ**
1. `R(θ) = [[cos θ, −sin θ], [sin θ, cos θ]]` ကို `θ = math.pi / 2` အတွက် တည်ဆောက်ပါ။
2. `R` ကို `[1, 0]` နှင့် မြှောက်ပြီး `[0, 1]` ဖြစ်ကြောင်း tolerance `1e-12` ဖြင့် စစ်ပါ။
3. `R` ကို `[3, 4]` နှင့် မြှောက်ပြီး norm သည် 5.0 မှ မပြောင်းကြောင်း စစ်ပါ။
4. `det = R[0][0]·R[1][1] − R[0][1]·R[1][0] == 1` ဖြစ်ကြောင်း စစ်ပါ။

**အောင်မြင်မှု စစ်နည်း** — `[OK] exercise_3` ထွက်ပြီး det = 1.000000 ဖြစ်သည်။

## Exercise 4 — solve_linear_system

**လိုအပ်ချက်** — 3×3 linear system ကို Gaussian elimination with partial pivoting ဖြင့် ဖြေပါ။

**အဆင့်များ**
1. `solve(A, b)` — augment matrix တည်ဆောက်ပါ။ Column တိုင်းအတွက် absolute value အကြီးဆုံး row ကို pivot အဖြစ် ရွေးပြီး လဲပါ။
2. အောက်ရှိ row များကို `factor = M[r][col] / M[col][col]` ဖြင့် ဖယ်ပါ။
3. Back substitution ဖြင့် `x` ကို အောက်ခြေမှ အပေါ်သို့ တွက်ပါ။
4. `A = [[2, 1, −1], [−3, −1, 2], [−2, 1, 2]]`, `b = [8, −11, −3]` အတွက် `x = [2, 3, −1]` ဖြစ်ကြောင်း နှင့်
   residual `A x − b` သည် သုညနှင့် tolerance `1e-9` အတွင်း တူကြောင်း စစ်ပါ။

**အောင်မြင်မှု စစ်နည်း** — output တွင် `x = [2.0, 3.0, -1.0]` နှင့် residual သုညများ ပါသည်။
