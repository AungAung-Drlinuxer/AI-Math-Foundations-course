// errors-demo.js — unhandled rejection, custom Error, cause chain, retry with backoff
// Run: node src/errors-demo.js
import assert from "node:assert/strict";
import { delay, makeTask, retryWithBackoff } from "./tasks.js";

// 1) Unhandled rejection — process listener ဖြင့် ဖမ်းပြသည် (demo အတွက်သာ)
process.on("unhandledRejection", (reason) => {
  console.log("UNHANDLED captured:", reason.message);
});
Promise.reject(new Error("nobody awaited me")); // catch မတပ်ထားပါ
await delay(10); // rejection event ပေါ်လာရန် အချိန်ပေးသည်

// 2) Custom Error class — typed failure
class ValidationError extends Error {
  constructor(field, message) {
    super(message);
    this.name = "ValidationError";
    this.field = field;
  }
}
try {
  throw new ValidationError("email", "email is not valid");
} catch (err) {
  console.log(`CUSTOM ${err.name} field=${err.field} instanceof Error=${err instanceof Error}`);
  assert.ok(err instanceof ValidationError);
}

// 3) Wrapping and rethrowing — cause ဖြင့် context ထိန်းသိမ်းခြင်း
async function loadConfig() {
  try {
    await makeTask("config-read", 5, 99)();
  } catch (err) {
    throw new Error("loadConfig failed", { cause: err });
  }
}
try {
  await loadConfig();
} catch (err) {
  console.log("CAUSE outer:", err.message);
  console.log("CAUSE inner:", err.cause.message);
}

// 4) Retry with backoff — transient failure ၂ ကြိမ်ပျက်ပြီး တတိယကြိမ် အောင်မြင်
const flaky = makeTask("flaky-api", 5, 2);
const result = await retryWithBackoff(flaky, {
  retries: 3,
  baseMs: 10,
  onRetry: ({ attempt, waitMs }) => console.log(`RETRY attempt ${attempt} failed -> wait ${waitMs}ms`),
});
console.log(`RETRY success attempts=${result.attempts}`);
assert.equal(result.attempts, 3);

// retries ကုန်လျှင် error ကို ပြန်ပစ်ရမည်
try {
  await retryWithBackoff(makeTask("doomed", 2, 99), { retries: 1, baseMs: 5 });
} catch (err) {
  console.log("RETRY exhausted ->", err.message);
}
console.log("ERRORS-DEMO-OK");
