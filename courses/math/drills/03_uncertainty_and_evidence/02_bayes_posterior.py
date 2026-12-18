"""Bayes theorem: prior, likelihood, evidence, posterior — run: python3 drills/03_uncertainty_and_evidence/02_bayes_posterior.py"""

# ဤ drill တွင် Bayes theorem P(H | E) = P(E | H) P(H) / P(E) ကို ကိန်းများဖြင့် တွက်သည်။
# ရောဂါစမ်းသပ်မှု ဥပမာတွင် prior ငယ်ခြင်း (base rate) က posterior ကို မည်သို့ ထိန်းထားသည်ကို မြင်ရမည်။
# နောက်ဆုံး exercise တွင် လူ ၁၀၀၀၀ ကို တစ်ဦးချင်း ရေတွက်၍ formula ၏ အဖြေနှင့် တိုက်ဆိုင် စစ်ဆေးသည်။


def exercise_1() -> bool:
    """Rare disease — prior 0.01, sensitivity 0.95, specificity 0.95 ၏ posterior ကို တွက်သည်။"""
    prior = 0.01
    sensitivity = 0.95
    specificity = 0.95
    fpr = 1 - specificity                                     # → 0.05
    p_pos = sensitivity * prior + fpr * (1 - prior)           # → 0.0095 + 0.0495 = 0.0590
    posterior = sensitivity * prior / p_pos                   # → 0.161017
    print(f"P(+) = {p_pos:.4f}, P(disease | +) = {posterior:.6f}")
    return abs(p_pos - 0.059) < 1e-9 and abs(posterior - 0.161017) < 1e-6


def exercise_2() -> bool:
    """တူညီသည့် စမ်းသပ်မှုဖြင့် prior 0.5 ဖြစ်လျှင် posterior မည်မျှဖြစ်သည်ကို စစ်သည် (base rate ရှင်းလင်းချက်)။"""
    sensitivity = 0.95
    specificity = 0.95
    prior = 0.5
    fpr = 1 - specificity                                     # → 0.05
    p_pos = sensitivity * prior + fpr * (1 - prior)           # → 0.475 + 0.025 = 0.5
    posterior = sensitivity * prior / p_pos                   # → 0.95
    print(f"prior = 0.5 → P(+) = {p_pos:.4f}, posterior = {posterior:.4f}")
    return abs(p_pos - 0.5) < 1e-12 and abs(posterior - 0.95) < 1e-12


def exercise_3() -> bool:
    """မိုးရွာခြင်းနှင့် မြက်စိုခြင်း ဥပမာဖြင့် P(wet) နှင့် P(rain | wet) ကို တွက်သည်။"""
    p_rain = 0.3
    p_wet_given_rain = 0.9
    p_wet_given_dry = 0.1
    p_wet = p_wet_given_rain * p_rain + p_wet_given_dry * (1 - p_rain)   # → 0.27 + 0.07 = 0.34
    p_rain_given_wet = p_wet_given_rain * p_rain / p_wet                # → 0.794118
    print(f"P(wet) = {p_wet:.4f}, P(rain | wet) = {p_rain_given_wet:.6f}")
    return abs(p_wet - 0.34) < 1e-12 and abs(p_rain_given_wet - 0.794118) < 1e-6


def exercise_4() -> bool:
    """လူ ၁၀၀၀၀ ကို ရေတွက်၍ positive အထဲမှ ရောဂါအမှန်ရှိသူ အချိုးကို formula နှင့် နှိုင်းယှဉ်သည်။"""
    population = 10000
    prior = 0.01
    sensitivity = 0.95
    specificity = 0.95
    sick = int(population * prior)                            # → 100
    true_pos = int(sick * sensitivity)                        # → 95
    false_pos = int((population - sick) * (1 - specificity))  # → 495
    positives = true_pos + false_pos                          # → 590
    counted = true_pos / positives                            # → 0.161017
    formula = sensitivity * prior / (sensitivity * prior + (1 - specificity) * (1 - prior))
    print(f"true positive = {true_pos}, false positive = {false_pos}, positives = {positives}")
    print(f"counted = {counted:.6f}, formula = {formula:.6f}")
    return abs(counted - formula) < 1e-12 and positives == 590


if __name__ == "__main__":
    exercises = [
        (exercise_1, "bayes_rare_disease_posterior"),
        (exercise_2, "base_rate_prior_half"),
        (exercise_3, "conditional_and_evidence"),
        (exercise_4, "population_enumeration_matches_formula"),
    ]
    ok = 0
    for i, (fn, name) in enumerate(exercises, start=1):
        try:
            good = fn()
        except Exception as exc:  # exercise တစ်ခု ကျရှုံးလျှင် ကျန် exercise များ ဆက်လုပ်သည်
            print(f"[FAIL] exercise_{i} — {type(exc).__name__}: {exc}")
            continue
        if good:
            print(f"[OK] exercise_{i} — {name}")
            ok += 1
    print(f"[OK] {ok}/{len(exercises)} exercises passed.")
