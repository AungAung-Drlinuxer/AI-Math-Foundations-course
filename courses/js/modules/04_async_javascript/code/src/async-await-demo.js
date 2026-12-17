// async-await-demo.js — async return value, await flow, try/catch, sequential vs parallel
// Run: node src/async-await-demo.js
import assert from "node:assert/strict";
import { delay, makeTask } from "./tasks.js";

// 1) async function သည် အမြဲ Promise ပြန်သည်
async function answer() {
  return 42;
}
const p = answer();
assert.equal(p instanceof Promise, true);
console.log("ASYNC return is Promise:", p instanceof Promise, "-> value", await p);

// 2) await — function ကိုသာ ခဏရပ်သည်၊ thread ကို မပိတ်ပါ
const marks = [];
async function pauseDemo() {
  marks.push("before await");
  await delay(10);
  marks.push("after await");
}
const running = pauseDemo();
marks.push("caller continues"); // await ကြားတွင် caller ဆက် run နေသည်
await running;
assert.deepEqual(marks, ["before await", "caller continues", "after await"]);
console.log("AWAIT-FLOW", marks.join(" | "));

// 3) try/catch with await
async function loadOrFail(failTimes) {
  const task = makeTask("load", 5, failTimes);
  try {
    const r = await task();
    return `ok attempts=${r.attempts}`;
  } catch (err) {
    return `caught: ${err.message}`;
  }
}
console.log("TRY/CATCH success ->", await loadOrFail(0));
console.log("TRY/CATCH failure ->", await loadOrFail(1));

// 4) Sequential vs parallel await — timing ကို Date.now() ဖြင့် တိုင်းသည်
const a = makeTask("alpha", 30);
const b = makeTask("beta", 30);
let t0 = Date.now();
await a();
await b();
const sequentialMs = Date.now() - t0;

const c = makeTask("gamma", 30);
const d = makeTask("delta", 30);
t0 = Date.now();
await Promise.all([c(), d()]);
const parallelMs = Date.now() - t0;

console.log(`SEQUENTIAL ~${sequentialMs}ms (30+30)`);
console.log(`PARALLEL   ~${parallelMs}ms (max 30)`);
assert.ok(sequentialMs >= 55, `sequential too fast: ${sequentialMs}`);
assert.ok(parallelMs < sequentialMs, "parallel should be faster");
console.log("ASYNC-AWAIT-DEMO-OK");
