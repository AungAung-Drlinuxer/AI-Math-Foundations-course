# Module 02 — Solutions

အောက်ပါ အဖြေ code များသည် [lab.py](lab.py) ၏ logic ကို ထင်ဟပ်သည်။ Run ရလဒ်များသည် `python3 modules/02_linear_regression/lab.py` ကို course root မှ run စဉ် တကယ် တွေ့ရှိခဲ့သော output များ ဖြစ်သည်။

## Exercise 1 — mse_and_gradients

```python
def mse(X, y, w, b):
    n = len(y)
    return sum((w * x + b - yi) ** 2 for x, yi in zip(X, y)) / n


def gradients(X, y, w, b):
    n = len(y)
    dw = (2 / n) * sum((w * x + b - yi) * x for x, yi in zip(X, y))
    db = (2 / n) * sum(w * x + b - yi for x, yi in zip(X, y))
    return dw, db


# Numerical central-difference verification.
h = 1e-6
num_dw = (mse(X, y, w + h, b) - mse(X, y, w - h, b)) / (2 * h)
num_db = (mse(X, y, w, b + h) - mse(X, y, w, b - h)) / (2 * h)
```

**အဘယ်ကြောင့် ဤနည်းအလုပ်လုပ်သနည်း** — MSE သည် squared error ၏ ပျမ်းမျှ ဖြစ်သဖြင့် chain rule အရ derivative တွင် error ကို 2 ဆ ပြန်မြှောက်ရပြီး prediction ၏ parameter အလိုက် derivative (`x` နှင့် 1) ကို ထပ်မြှောက်ရသည်။ ထို့ကြောင့် `dw` တွင် error × x၊ `db` တွင် error သာ ပါဝင်သည်။ Central difference သည် derivative ၏ အဓိပ္ပာယ်ဖွင့်ဆိုချက်ကို တိုက်ရိုက် အသုံးချထားသဖြင့် analytic formula မှားလျှင် ချက်ချင်း ဖော်ထုတ်နိုင်သည်။ Data သည် `y = 2x + 1` အတိအကျ ဖြစ်သဖြင့် true parameter တွင် error အားလုံး သုညဖြစ်ပြီး gradient လည်း သုည ဖြစ်ရမည် — optimum ၏ လက္ခဏာ ဖြစ်သည်။

```text
--- Exercise 1: mse_and_gradients ---
MSE(w=1.5, b=0.5) = 3.375000
analytic gradients: dw = -10.000000, db = -3.500000
numeric gradients:  dw = -10.000000, db = -3.500000
[OK] exercise_1 — mse_and_gradients: analytic vs numeric central difference agree within 1e-6
```

## Exercise 2 — gradient_descent_line

```python
def gd_fit(X, y, lr, epochs, w0=0.0, b0=0.0, clip=1e6):
    w, b = w0, b0
    history = [mse(X, y, w, b)]
    diverged = False
    for _ in range(epochs):
        dw, db = gradients(X, y, w, b)
        w -= lr * dw
        b -= lr * db
        cost = mse(X, y, w, b)
        if not math.isfinite(cost) or abs(w) > clip or abs(b) > clip or cost > clip:
            diverged = True
            break
        history.append(cost)
    return w, b, history, diverged


X, y = make_line_data(seed=42, n=100, true_w=2.0, true_b=1.0, noise_std=0.5)
w, b, history, diverged = gd_fit(X, y, lr=0.01, epochs=3000)
```

**အဘယ်ကြောင့် ဤနည်းအလုပ်လုပ်သနည်း** — MSE surface သည် convex ဖြစ်သဖြင့် gradient ၏ ဆန့်ကျင်ဘက်သို့ အဆင့်ဆင့် လှမ်းလျှင် global minimum သို့ ဦးတည်သည်။ Update တိုင်းတွင် cost တွက်ပြီး history ထဲ သိမ်းခြင်းက loss curve ကို စောင့်ကြည့်နိုင်စေသည်။ Divergence guard သည် learning rate ကြီးလွန်းသည့် run များတွင် runaway တန်ဖိုးများကြောင့် lab မရပ်သွားစေဘဲ flag ဖြင့် အစီရင်ခံနိုင်စေသည်။ Noise std 0.5 ကြောင့် learned parameter သည် true တန်ဖိုးနှင့် အနည်းငယ် ကွာနိုင်သော်လည်း 0.15 tolerance အတွင်း ရှိနေသည် — noise floor (~0.25) အထိ loss ကျဆင်းခြင်းက သင်ယူမှု ပြီးစီးကြောင်း သက်သေ ဖြစ်သည်။

```text
--- Exercise 2: gradient_descent_line ---
start cost = 30.2471, final cost = 0.2278
learned line: y = 2.0473x + 0.9963   (true: y = 2x + 1)
[OK] exercise_2 — gradient_descent_line: w and b recovered within 0.15, loss fell monotonically
```

## Exercise 3 — learning_rate_experiment

```python
results = {}
for lr in (0.001, 0.05, 0.5):
    w, b, history, diverged = gd_fit(X, y, lr=lr, epochs=300)
    results[lr] = (history, diverged)
    status = "DIVERGED" if diverged else f"final cost = {history[-1]:.4f}"
    print(f"lr = {lr:<6} | steps = {len(history) - 1:3d} | {status}")

h_slow, div_slow = results[0.001]
h_mid, div_mid = results[0.05]
h_big, div_big = results[0.5]
assert not div_slow and not div_mid
assert div_big
assert h_slow[-1] > h_mid[-1] + 0.01
assert h_mid[-1] < 0.3
```

**အဘယ်ကြောင့် ဤနည်းအလုပ်လုပ်သနည်း** — Learning rate သည် step size ဖြစ်သည်။ lr 0.001 သည် လှမ်းချက် သေးလွန်းသဖြင့် epoch 300 အတွင်း minimum အနီးသို့ ရောက်သော်လည်း lr 0.05 ထက် နောက်ကျနေသည်။ lr 0.05 သည် ခွက်၏ အောက်ဆုံးသို့ လျင်မြန်စွာ ဆင်းသက်ပြီး noise floor အနီး ရောက်သည်။ lr 0.5 သည် minimum ကို ကျော်လွန်သော လှမ်းချက် ဖြစ်သဖြင့် error ကြီးလာလေ gradient ကြီးလာလေ ဖြစ်ကာ step ၃ ဆင့်အတွင်း diverge ဖြစ်သည်။ ဤစမ်းသပ်ချက်က learning rate သည် data ၏ scale အပေါ် မူတည်ကြောင်း လက်တွေ့ ပြသသည် — x range ကျဉ်းလျှင် safe range ကျယ်သည်။

```text
--- Exercise 3: learning_rate_experiment ---
lr = 0.001  | steps = 300 | final cost = 0.2595
lr = 0.05   | steps = 300 | final cost = 0.2278
lr = 0.5    | steps =   3 | DIVERGED
[OK] exercise_3 — learning_rate_experiment: slow vs fast convergence and divergence detected
```

## Exercise 4 — normal_equation_tiny

```python
def solve_linear(A, b):
    """Gaussian elimination with partial pivoting, written from scratch."""
    n = len(A)
    M = [row[:] + [b[i]] for i, row in enumerate(A)]
    for col in range(n):
        pivot = max(range(col, n), key=lambda r: abs(M[r][col]))
        if abs(M[pivot][col]) < 1e-12:
            raise ValueError("singular system")
        M[col], M[pivot] = M[pivot], M[col]
        for r in range(col + 1, n):
            factor = M[r][col] / M[col][col]
            for c in range(col, n + 1):
                M[r][c] -= factor * M[col][c]
    x = [0.0] * n
    for r in range(n - 1, -1, -1):
        x[r] = (M[r][n] - sum(M[r][c] * x[c] for c in range(r + 1, n))) / M[r][r]
    return x


def normal_equation(X, y):
    D = [[1.0] + list(row) for row in X]  # ones column for the bias
    p = len(D[0])
    XtX = [[sum(D[i][a] * D[i][b] for i in range(len(D))) for b in range(p)] for a in range(p)]
    Xty = [sum(D[i][a] * y[i] for i in range(len(D))) for a in range(p)]
    return solve_linear(XtX, Xty)  # [b, w1, ..., wn]
```

**အဘယ်ကြောင့် ဤနည်းအလုပ်လုပ်သနည်း** — MSE ကို parameter အလိုက် differentiate လုပ်ပြီး သုညနှင့် ညီမျှခြင်း ချလိုက်လျှင် `X^T X θ = X^T y` ဟူသော linear system ရသည်။ ၎င်းကို ဖြေရှင်းခြင်းသည် gradient descent ၏ iteration များစွာ လုပ်ဆောင်မည့် ခရီးဆုံးကို တစ်ဆင့်တည်း ရောက်စေသည်။ Matrix inverse တိုက်ရိုက် မတွက်ဘဲ Gaussian elimination (partial pivoting ဖြင့်) ဖြေရှင်းခြင်းသည် သင်္ချာအရ တူညီပြီး numerical stability ပိုကောင်းသည်။ Data သည် noise မပါဘဲ `y = 3*x1 + 2*x2 + 1` မှ ထုတ်ထားသဖြင့် closed form သည် parameter အတိအကျ ပြန်ရပြီး gradient descent သည်လည်း epoch 20000 အတွင်း ထိုအဖြေနှင့် 1e-3 အတွင်း တူညီလာသည်။

```text
--- Exercise 4: normal_equation_tiny ---
normal equation: b = 1.000000, w1 = 3.000000, w2 = 2.000000
gradient descent: b = 1.000000, w1 = 3.000000, w2 = 2.000000
[OK] exercise_4 — normal_equation_tiny: own Gaussian elimination matches GD within 1e-3
[PASS] All 4/4 exercises passed successfully.
```
