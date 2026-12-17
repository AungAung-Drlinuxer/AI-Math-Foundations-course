// event-loop-demo.js — call stack, microtask queue, task queue ၏ အစဉ်ကို ပြသည်။
// Run: node src/event-loop-demo.js
import assert from "node:assert/strict";

const order = [];
const log = (label) => {
  order.push(label);
  console.log(label);
};

log("1 sync start");

setTimeout(() => log("5 task (setTimeout 0)"), 0);

Promise.resolve().then(() => log("3 microtask (Promise.then)"));
queueMicrotask(() => log("4 microtask (queueMicrotask)"));

log("2 sync end");

// task A အတွင်းမှ microtask ထပ်ထည့်ခြင်း — task B မတိုင်မီ ထို microtask run ရမည်။
setTimeout(() => {
  log("6 task A");
  Promise.resolve().then(() => log("7 microtask inside task A"));
}, 0);
setTimeout(() => log("8 task B"), 0);

setTimeout(() => {
  const expected = [
    "1 sync start",
    "2 sync end",
    "3 microtask (Promise.then)",
    "4 microtask (queueMicrotask)",
    "5 task (setTimeout 0)",
    "6 task A",
    "7 microtask inside task A",
    "8 task B",
  ];
  assert.deepEqual(order, expected);
  console.log("EVENT-LOOP-ORDER-OK");
}, 20);
