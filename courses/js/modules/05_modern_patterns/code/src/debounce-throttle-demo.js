// debounce-throttle-demo.js — closure + setTimeout ဖြင့် timing utilities
// Run: node src/debounce-throttle-demo.js
import assert from "node:assert/strict";

export function debounce(fn, waitMs) {
  let timer = null;
  let lastArgs = null;
  function debounced(...args) {
    lastArgs = args;
    if (timer !== null) clearTimeout(timer); // activity ဆက်ရှိနေလျှင် နောက်ရွှေ့သည်
    timer = setTimeout(() => {
      timer = null;
      fn(...lastArgs);
    }, waitMs);
  }
  debounced.cancel = () => {
    if (timer !== null) clearTimeout(timer);
    timer = null;
  };
  debounced.flush = () => {
    if (timer !== null) {
      clearTimeout(timer);
      timer = null;
      fn(...lastArgs);
    }
  };
  return debounced;
}

export function throttle(fn, intervalMs) {
  let lastRun = -Infinity;
  function throttled(...args) {
    const now = Date.now();
    if (now - lastRun >= intervalMs) {
      lastRun = now;
      fn(...args);
    }
  }
  return throttled;
}

const sleep = (ms) => new Promise((r) => setTimeout(r, ms));

// Debounce — keystroke ၅ ခု၊ နောက်ဆုံးမှသာ search တစ်ကြိမ် run ရမည်
const calls = [];
const search = debounce((q) => calls.push(q), 40);
for (const q of ["j", "ja", "jav", "java", "javascript"]) {
  search(q);
  await sleep(10); // 10ms < 40ms — timer အမြဲ ပြန်ရွှေ့ခံရသည်
}
await sleep(60); // activity ရပ်ပြီးနောက် waitMs ကျော်မှ run သည်
console.log("DEBOUNCE calls =", JSON.stringify(calls));
assert.deepEqual(calls, ["javascript"]);

// Cancel — unmount တွင် pending call ကို ဖျက်ခြင်း
const cancelled = [];
const save = debounce((v) => cancelled.push(v), 30);
save("draft");
save.cancel();
await sleep(50);
console.log("DEBOUNCE cancel -> calls =", JSON.stringify(cancelled));
assert.deepEqual(cancelled, []);

// Flush — စောင့်နေသည့် call ကို ချက်ချင်း run ခြင်း
const flushed = [];
const log = debounce((v) => flushed.push(v), 1000);
log("important");
log.flush();
console.log("DEBOUNCE flush -> calls =", JSON.stringify(flushed));
assert.deepEqual(flushed, ["important"]);

// Throttle — 10ms ကြာ event များကို 50ms interval ဖြင့် ကန့်သတ်ခြင်း
const ticks = [];
const onScroll = throttle((t) => ticks.push(t), 50);
const start = Date.now();
for (let i = 0; i < 12; i += 1) {
  onScroll(i);
  await sleep(10);
}
console.log(`THROTTLE ${ticks.length} runs from 12 events:`, JSON.stringify(ticks));
assert.ok(ticks.length >= 2 && ticks.length <= 4, `unexpected throttle count ${ticks.length}`);
assert.equal(ticks[0], 0); // leading edge — ပထမ event ချက်ချင်း run သည်
console.log("DEBOUNCE-THROTTLE-OK");
