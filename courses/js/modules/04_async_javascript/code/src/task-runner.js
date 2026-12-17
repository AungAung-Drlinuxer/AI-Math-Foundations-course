// task-runner.js — module 04 ၏ project: async task runner
// Promise.all / Promise.allSettled fan-out + retry with backoff (fake tasks, no network)
// Run: node src/task-runner.js
import assert from "node:assert/strict";
import { makeTask, retryWithBackoff } from "./tasks.js";

async function runBatch(label, tasks) {
  const t0 = Date.now();
  const results = await Promise.allSettled(tasks.map((t) => t()));
  const ok = results.filter((r) => r.status === "fulfilled");
  const failed = results.filter((r) => r.status === "rejected");
  console.log(`${label}: ${ok.length} ok, ${failed.length} failed (${Date.now() - t0}ms)`);
  for (const r of results) {
    if (r.status === "fulfilled") {
      console.log(`  OK   ${r.value.name} attempts=${r.value.attempts}`);
    } else {
      console.log(`  FAIL ${r.reason.message}`);
    }
  }
  return { ok: ok.length, failed: failed.length };
}

console.log("== Batch 1: Promise.all — fail-fast policy ==");
try {
  const rs = await Promise.all([makeTask("resize", 20)(), makeTask("thumb", 30)()]);
  console.log("ALL done:", rs.map((r) => r.name).join(", "));
} catch (err) {
  console.log("ALL aborted:", err.message);
}

console.log("== Batch 2: Promise.allSettled — wait-for-all policy ==");
const batch = await runBatch("SETTLED", [
  makeTask("fetch-user", 15),
  makeTask("fetch-settings", 25),
  makeTask("fetch-notifications", 20, 99), // အမြဲပျက်သည့် task
]);
assert.deepEqual(batch, { ok: 2, failed: 1 });

console.log("== Batch 3: retry with backoff — transient failure ပြင်ဆင်ခြင်း ==");
const report = [];
const resilient = await retryWithBackoff(makeTask("flaky-report", 5, 2), {
  retries: 3,
  baseMs: 10,
  onRetry: ({ attempt, waitMs }) => report.push(`attempt ${attempt} -> backoff ${waitMs}ms`),
});
console.log(report.join(" | "));
console.log(`RESILIENT done attempts=${resilient.attempts}`);
assert.equal(resilient.attempts, 3);
console.log("TASK-RUNNER-OK");
