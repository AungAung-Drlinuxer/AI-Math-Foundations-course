"""Complex arithmetic, polar form, Euler နှင့် DFT — run: python3 drills/08_waves_graphs_random/01_complex_and_dft.py"""

# ဤ drill သည် complex number ၏ multiplication, conjugate, modulus, polar form ကို လေ့ကျင့်သည်။
# Euler identity e^{iπ} = -1 ကို စစ်ပြီး N = 8 DFT ဖြင့် pure cosine တစ်ခု၏ spectrum ကို ရှာသည်။
# နောက်ဆုံးတွင် Parseval energy equality နှင့် inverse DFT round trip ကို အတည်ပြုသည်။
# မျှော်လင့်ရလဒ်တိုင်းကို `# →` comment ဖြင့် မှတ်ထားသည်။

import cmath
import math


def dft(x):
    """Discrete Fourier Transform — X[k] = Σ x[n] e^{-2πi kn/N}။"""
    n = len(x)
    return [sum(x[j] * cmath.exp(-2j * math.pi * k * j / n) for j in range(n)) for k in range(n)]


def idft(X):
    """Inverse DFT — round trip စစ်ရန် သုံးသည်။"""
    n = len(X)
    return [sum(X[k] * cmath.exp(2j * math.pi * k * j / n) for k in range(n)) / n for j in range(n)]


def exercise_1() -> bool:
    """Multiplication, conjugate နှင့် modulus ကို တွက်သည်။"""
    z, w = 3 + 4j, 1 - 2j
    prod = z * w                                        # → (11-2j)
    print(f"(3+4j)*(1-2j) = {prod}; conjugate(3+4j) = {z.conjugate()}; |3+4j| = {abs(z)}; z/w = {z / w}")
    return abs(prod - (11 - 2j)) < 1e-12 and z.conjugate() == 3 - 4j and abs(abs(z) - 5.0) < 1e-12 and abs(z / w - (-1 + 2j)) < 1e-12


def exercise_2() -> bool:
    """Polar form — modulus မြှောက်၍ argument ပေါင်းသည်; Euler identity။"""
    z, w = 3 + 4j, 1 - 2j
    mz, mw = abs(z), abs(w)
    polar = abs(z * w)                                  # → 11.180339887498949
    euler = cmath.exp(1j * math.pi) + 1                 # → ~0
    print(f"|z||w| = {mz * mw:.6f} = |z*w| = {polar:.6f}; arg(z)+arg(w) = {cmath.phase(z) + cmath.phase(w):.6f} = arg(z*w) = {cmath.phase(z * w):.6f}; e^{{iπ}} + 1 = {euler}")
    return abs(polar - mz * mw) < 1e-12 and abs(cmath.phase(z * w) - (cmath.phase(z) + cmath.phase(w))) < 1e-12 and abs(euler) < 1e-12


def exercise_3() -> bool:
    """Pure cosine ၏ DFT — spectrum တွင် peak နှစ်ခု (conjugate pair)။"""
    n = 8
    x = [math.cos(2 * math.pi * 2 * j / n) for j in range(n)]   # → [1, 0, -1, 0, 1, 0, -1, 0]
    mags = [abs(v) for v in dft(x)]                             # → [0, 0, 4, 0, 0, 0, 4, 0]
    peak = abs(mags[2] - 4.0) < 1e-9 and abs(mags[6] - 4.0) < 1e-9
    rest = all(mags[k] < 1e-9 for k in (0, 1, 3, 4, 5, 7))
    print(f"x = {[round(v) for v in x]}; |X[k]| = {[round(m, 6) for m in mags]}")
    return peak and rest


def exercise_4() -> bool:
    """Parseval energy equality နှင့် inverse DFT round trip ကို စစ်သည်။"""
    n = 8
    x = [math.cos(2 * math.pi * 2 * j / n) for j in range(n)]
    X = dft(x)
    energy_t = sum(v * v for v in x)                        # → 4.0
    energy_f = sum(abs(v) ** 2 for v in X) / n              # → 4.0
    back = idft(X)
    roundtrip = all(abs(back[j] - x[j]) < 1e-12 for j in range(n))
    print(f"Parseval: Σ|x|² = {energy_t} = (1/N) Σ|X|² = {energy_f}; inverse DFT round trip = {roundtrip}")
    return abs(energy_t - 4.0) < 1e-12 and abs(energy_f - 4.0) < 1e-12 and roundtrip


if __name__ == "__main__":
    ok = 0
    names = [
        "complex_arithmetic",
        "polar_form_and_euler",
        "dft_peak",
        "parseval_and_inverse",
    ]
    for i, fn in enumerate([exercise_1, exercise_2, exercise_3, exercise_4], start=1):
        try:
            good = fn()
        except Exception as exc:  # exercise တစ်ခု ကျဆုံးလျှင် ကျန်ကို မရပ်ရ
            print(f"[FAIL] exercise_{i} — {type(exc).__name__}: {exc}")
            continue
        if good:
            print(f"[OK] exercise_{i} — {names[i - 1]}")
            ok += 1
    print(f"[OK] {ok}/4 exercises passed.")
