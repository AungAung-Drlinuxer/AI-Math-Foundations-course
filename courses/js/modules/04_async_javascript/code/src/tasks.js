// tasks.js — fake async task library (setTimeout-based, deterministic, no I/O)
// ဤ module ၏ demo အားလုံးသည် ဤဖိုင်မှ delay/makeTask/retryWithBackoff ကို သုံးသည်။

export function delay(ms) {
  return new Promise((resolve) => setTimeout(resolve, ms));
}

// makeTask(name, ms, failTimes) — ပထမ failTimes ကြိမ် ပျက်ပြီး နောက်ကြိမ်များ အောင်မြင်သည့် fake task။
// attempt counter သည် closure ထဲတွင် ရှိသဖြင့် retry တိုင်း မှတ်မိသည်။
export function makeTask(name, ms, failTimes = 0) {
  let attempts = 0;
  return async function run() {
    attempts += 1;
    await delay(ms);
    if (attempts <= failTimes) {
      throw new Error(`${name}: transient failure (attempt ${attempts})`);
    }
    return { name, attempts, ms };
  };
}

// retryWithBackoff — exponential backoff: baseMs * 2^(attempt-1)
// retries = ထပ်ကြိုးစားခွင့် အကြိမ်ရေ (ပထမကြိမ် မပါ)။
export async function retryWithBackoff(fn, { retries = 3, baseMs = 10, onRetry } = {}) {
  let attempt = 0;
  for (;;) {
    attempt += 1;
    try {
      return await fn();
    } catch (err) {
      if (attempt > retries) {
        throw err;
      }
      const waitMs = baseMs * 2 ** (attempt - 1);
      if (onRetry) {
        onRetry({ attempt, waitMs, message: err.message });
      }
      await delay(waitMs);
    }
  }
}
