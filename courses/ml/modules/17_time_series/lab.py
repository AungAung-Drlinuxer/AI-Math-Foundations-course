#!/usr/bin/env python3
"""Lab 17 — Time Series Fundamentals.

Naive baselines, smoothing, chronological splits and seasonal decomposition —
standard library only, deterministic (random.Random(42)).
"""
import random
import statistics


def mae(true_vals, pred_vals):
    """Mean Absolute Error — |error| များ၏ ပျမ်းမျှ။"""
    return sum(abs(a - b) for a, b in zip(true_vals, pred_vals)) / len(true_vals)


def exercise_1():
    # Weekly pattern, second week repeats the first exactly (pure seasonality).
    series = [10, 12, 11, 13, 12, 14, 13, 10, 12, 11, 13, 12, 14, 13]
    period = 7
    test_idx = list(range(period, len(series)))
    y_true = [series[t] for t in test_idx]
    persistence = [series[t - 1] for t in test_idx]      # last-value baseline
    seasonal_naive = [series[t - period] for t in test_idx]  # same day last week
    mae_persist = mae(y_true, persistence)
    mae_season = mae(y_true, seasonal_naive)
    assert mae_season == 0.0, "seasonal naive must be exact on a perfectly seasonal series"
    assert abs(mae_persist - 12.0 / 7.0) < 1e-12, "persistence MAE must equal 12/7"
    print(f"clean weekly series: persistence MAE = {mae_persist:.6f}, seasonal-naive MAE = {mae_season:.6f}")

    # Noisy version: 6 weeks, same weekly shape, Gaussian noise sigma = 0.5.
    rng = random.Random(42)
    base = [10, 12, 11, 13, 12, 14, 13]
    noisy = [base[t % 7] + rng.gauss(0.0, 0.5) for t in range(42)]
    test_idx = list(range(28, 42))  # last two full weeks
    y_true = [noisy[t] for t in test_idx]
    mae_persist = mae(y_true, [noisy[t - 1] for t in test_idx])
    mae_season = mae(y_true, [noisy[t - 7] for t in test_idx])
    assert mae_season < mae_persist, "seasonal naive must beat persistence when weekly seasonality dominates"
    print(f"noisy weekly series: persistence MAE = {mae_persist:.6f}, seasonal-naive MAE = {mae_season:.6f}")
    print("[OK] exercise_1 — naive_forecast_baselines: last-value and seasonal-naive MAE verified")


def ses(series, alpha):
    """Simple Exponential Smoothing: s_t = alpha*y_t + (1-alpha)*s_{t-1}."""
    out = [series[0]]
    for y in series[1:]:
        out.append(alpha * y + (1.0 - alpha) * out[-1])
    return out


def exercise_2():
    rng = random.Random(42)
    raw = [50.0 + rng.gauss(0.0, 3.0) for _ in range(120)]
    raw_std = statistics.pstdev(raw)

    # Moving average, window 5.
    ma5 = [sum(raw[i - 4:i + 1]) / 5.0 for i in range(4, len(raw))]
    ma_std = statistics.pstdev(ma5)
    assert ma_std < raw_std, "moving average must reduce noise"

    # SES alpha sweep — smaller alpha means stronger smoothing.
    alphas = [0.1, 0.3, 0.6, 0.9]
    stds = [statistics.pstdev(ses(raw, a)) for a in alphas]
    for a, s in zip(alphas, stds):
        assert s < raw_std, f"SES alpha={a} must reduce noise"
    assert stds[0] < stds[1] < stds[2] < stds[3], "smaller alpha must smooth more"

    # One-step forecast error on a stationary noisy series.
    y_true = raw[1:]
    mae_naive = mae(y_true, raw[:-1])
    smoothed = ses(raw, 0.3)
    mae_ses = mae(y_true, smoothed[:-1])
    assert mae_ses < mae_naive, "SES forecast must beat naive on stationary noise"
    print(f"raw std = {raw_std:.4f}; moving-average(5) std = {ma_std:.4f}")
    for a, s in zip(alphas, stds):
        print(f"SES alpha={a}: smoothed std = {s:.4f}")
    print(f"one-step MAE: naive = {mae_naive:.4f}, SES(0.3) = {mae_ses:.4f}")
    print("[OK] exercise_2 — moving_average_and_exp_smoothing: noise reduced, alpha ordering verified")


def exercise_3():
    rng = random.Random(42)
    # Regime change: mean jumps from 10 to 30 after t = 80.
    series = [10.0 + rng.gauss(0.0, 1.0) for _ in range(80)]
    series += [30.0 + rng.gauss(0.0, 1.0) for _ in range(20)]
    n = len(series)

    def mean_model_mae(train_idx, test_idx):
        mu = sum(series[i] for i in train_idx) / len(train_idx)
        return mae([series[i] for i in test_idx], [mu] * len(test_idx))

    # Chronological split — train strictly before test.
    train_chrono = list(range(80))
    test_chrono = list(range(80, n))
    assert max(train_chrono) < min(test_chrono), "chronological train must precede test"
    mae_chrono = mean_model_mae(train_chrono, test_chrono)

    # Random split — future points leak into training.
    rng2 = random.Random(42)
    idx = list(range(n))
    rng2.shuffle(idx)
    train_rand, test_rand = idx[:80], idx[80:]
    assert max(train_rand) > min(test_rand), "random split mixes past and future"
    mae_rand = mean_model_mae(train_rand, test_rand)

    assert mae_chrono > 2.0 * mae_rand, "random split must badly underestimate the true error"
    print(f"chronological split MAE = {mae_chrono:.4f} (honest: model never saw the new regime)")
    print(f"random split MAE        = {mae_rand:.4f} (optimistic: future leaked into training)")
    print(f"optimism factor = {mae_chrono / mae_rand:.2f}x")
    print("[OK] exercise_3 — train_test_time_split: no future leakage in chronological split")


def exercise_4():
    rng = random.Random(42)
    n, period = 56, 7
    pattern = [3.0, -2.0, -1.0, 0.0, 1.0, 2.0, -3.0]  # sums to 0
    series = [100.0 + 0.5 * t + pattern[t % period] + rng.gauss(0.0, 0.3) for t in range(n)]

    # Trend: centered moving average, window = period (odd).
    half = period // 2
    trend = {}
    for i in range(half, n - half):
        trend[i] = sum(series[i - half:i + half + 1]) / period

    # Seasonal: average detrended value per position in the cycle, then center.
    detrended = {i: series[i] - trend[i] for i in trend}
    seasonal = []
    for pos in range(period):
        vals = [detrended[i] for i in sorted(detrended) if i % period == pos]
        seasonal.append(sum(vals) / len(vals))
    shift = sum(seasonal) / period
    seasonal = [s - shift for s in seasonal]

    residual = {i: series[i] - trend[i] - seasonal[i % period] for i in trend}

    # Reconstruction must be exact where trend is defined.
    max_err = max(abs(series[i] - (trend[i] + seasonal[i % period] + residual[i])) for i in trend)
    assert max_err < 1e-9, "trend + seasonal + residual must reconstruct the series"
    res_mean = sum(residual.values()) / len(residual)
    assert abs(res_mean) < 0.2, "residual mean must be near zero"
    assert abs(sum(seasonal)) < 1e-9, "seasonal component must be centered"
    max_pat_err = max(abs(seasonal[p] - pattern[p]) for p in range(period))
    assert max_pat_err < 0.6, "estimated seasonal pattern must be close to the true pattern"
    print(f"reconstruction max error = {max_err:.2e}; residual mean = {res_mean:.4f}")
    print("estimated seasonal pattern = [" + ", ".join(f"{s:.3f}" for s in seasonal) + "]")
    print(f"true pattern max deviation = {max_pat_err:.4f}")
    print("[OK] exercise_4 — seasonal_decomposition: trend + seasonal + residual reconstruct the series")


def main():
    exercise_1()
    exercise_2()
    exercise_3()
    exercise_4()
    print("[PASS] All 4/4 exercises passed successfully.")


if __name__ == "__main__":
    main()
