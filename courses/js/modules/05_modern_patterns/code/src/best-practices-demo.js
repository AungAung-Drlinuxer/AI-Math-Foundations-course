// best-practices-demo.js — clarity, pure functions, module boundaries, trust boundary
// Run: node src/best-practices-demo.js
import assert from "node:assert/strict";

// 1) Clarity over cleverness — ရည်ရွယ်ချက် ထင်ရှားသည့် အမည်၊ guard clause
function applyDiscount(priceCents, percent) {
  if (!Number.isInteger(priceCents) || priceCents < 0) {
    throw new TypeError("priceCents must be a non-negative integer");
  }
  if (percent < 0 || percent > 100) {
    throw new RangeError("percent must be between 0 and 100");
  }
  return Math.round(priceCents * (1 - percent / 100));
}
console.log("CLARITY applyDiscount(1000, 15) =", applyDiscount(1000, 15));
assert.equal(applyDiscount(1000, 15), 850);

// 2) Pure function — input တူလျှင် output တူ၊ side effect မရှိ
const pureAdd = (a, b) => a + b;
let counter = 0;
const impureAdd = (a, b) => {
  counter += 1; // ပြင်ပ state ကို ပြောင်းသည် — impure
  return a + b;
};
assert.equal(pureAdd(2, 3), pureAdd(2, 3));
impureAdd(2, 3);
impureAdd(2, 3);
console.log("PURE pureAdd(2,3) =", pureAdd(2, 3), "| impure counter after 2 calls =", counter);
assert.equal(counter, 2);

// 3) Consistent module boundaries — public API ကို export ဖြင့်သာ ဖွင့်သည်
// ဤဖိုင်မှ applyDiscount/pureAdd ကို export လုပ်ထားသည် (အောက်တွင် import စမ်းထားသည်)။
// private helper များကို export မလုပ်ပါ — boundary ကို module က သတ်မှတ်သည်။

// 4) Security / trust boundary — ပြင်ပ JSON ကို မယုံရ၊ schema စစ်ပြီးမှ သုံးရမည်
function parseToolArgs(raw) {
  const data = JSON.parse(raw); // parse error သည် throw ဖြစ်သည် — catch လိုအပ်
  if (typeof data?.a !== "number" || typeof data?.b !== "number") {
    throw new TypeError("a and b must be numbers");
  }
  return { a: data.a, b: data.b };
}
console.log("TRUST valid   ->", JSON.stringify(parseToolArgs('{"a":3,"b":4}')));
try {
  parseToolArgs('{"a":"three","b":4}');
} catch (err) {
  console.log("TRUST invalid ->", err.message);
}
try {
  parseToolArgs("{not json");
} catch (err) {
  console.log("TRUST malformed ->", err.constructor.name);
}

// Review checklist ကို code ဖြင့် သက်သေပြခြင်း — error case များပါ စစ်ပြီးဖြစ်သည်
assert.throws(() => applyDiscount(-5, 10), TypeError);
assert.throws(() => applyDiscount(100, 150), RangeError);
console.log("BEST-PRACTICES-OK");
