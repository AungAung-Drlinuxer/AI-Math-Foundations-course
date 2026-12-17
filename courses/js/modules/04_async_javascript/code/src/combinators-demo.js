// combinators-demo.js — Promise.all / allSettled / race / any
// Run: node src/combinators-demo.js
import assert from "node:assert/strict";
import { makeTask } from "./tasks.js";

const ok1 = makeTask("fast-ok", 10)();
const ok2 = makeTask("slow-ok", 25)();
const bad = makeTask("always-fail", 15, 99)();
bad.catch(() => {}); // rejection ကို ကြို handle ထားသည်

// 1) Promise.all — အားလုံးအောင်မှ ရလဒ်စာရင်း၊ တစ်ခုပျက်လျှင် ချက်ချင်း reject
const allOk = await Promise.all([makeTask("u", 10)(), makeTask("v", 15)()]);
console.log("ALL ok ->", JSON.stringify(allOk.map((r) => r.name)));
try {
  await Promise.all([makeTask("w", 5)(), makeTask("x", 8, 99)()]);
} catch (err) {
  console.log("ALL fail-fast ->", err.message);
}

// 2) Promise.allSettled — မည်သည့်အခါမျှ reject မလုပ်၊ status ဖြင့် ခွဲပြသည်
const settled = await Promise.allSettled([ok1, bad, ok2]);
for (const s of settled) {
  if (s.status === "fulfilled") {
    console.log(`SETTLED fulfilled ${s.value.name} attempts=${s.value.attempts}`);
  } else {
    console.log(`SETTLED rejected  ${s.reason.message}`);
  }
}
assert.equal(settled.filter((s) => s.status === "fulfilled").length, 2);
assert.equal(settled.filter((s) => s.status === "rejected").length, 1);

// 3) Promise.race — ပထမဆုံး settle သည့်တန်ဖိုး (အောင်/ပျက် မရွေး)
const raceWinner = await Promise.race([makeTask("race-fast", 5)(), makeTask("race-slow", 30)()]);
console.log("RACE winner ->", raceWinner.name);

// 4) Promise.any — ပထမဆုံး အောင်မြင်သည့်တန်ဖိုး၊ အားလုံးပျက်မှ AggregateError
const anyWinner = await Promise.any([makeTask("any-fail", 5, 99)(), makeTask("any-ok", 20)()]);
console.log("ANY first success ->", anyWinner.name);
try {
  await Promise.any([makeTask("f1", 5, 99)(), makeTask("f2", 8, 99)()]);
} catch (err) {
  console.log("ANY all failed ->", err.constructor.name, `(${err.errors.length} errors)`);
}
console.log("COMBINATORS-DEMO-OK");
