// Module 02 — Strict Equality and Comparison
// ===, Object.is, reference equality, relational operators
import assert from "node:assert/strict";

function line(label, value) {
  console.log(`${label.padEnd(30)} -> ${value}`);
}

// 1. Strict equality — type must match, no coercion
line('1 === "1"', 1 === "1");
line("0 === false", 0 === false);
line("null === undefined", null === undefined);
line('"" === 0', "" === 0);
assert.equal(1 === "1", false);
assert.equal(0 === false, false);
assert.equal(null === undefined, false);
assert.equal("" === 0, false);

// 2. Loose equality — coerces before comparing (legacy, avoid)
line('1 == "1"', 1 == "1");
line("null == undefined", null == undefined);
assert.equal(1 == "1", true);
assert.equal(null == undefined, true);

// 3. Object.is — SameValue: NaN equals NaN, -0 differs from 0
line("Object.is(NaN, NaN)", Object.is(NaN, NaN));
line("NaN === NaN", NaN === NaN);
line("Object.is(0, -0)", Object.is(0, -0));
line("0 === -0", 0 === -0);
assert.equal(Object.is(NaN, NaN), true);
assert.equal(NaN === NaN, false);
assert.equal(Object.is(0, -0), false);
assert.equal(0 === -0, true);

// 4. Reference equality — objects compare by identity, not contents
const a = { id: 1 };
const b = { id: 1 };
const c = a;
line("{id:1} === {id:1}", a === b);
line("a === c (same reference)", a === c);
assert.equal(a === b, false);
assert.equal(a === c, true);

// 5. Relational operators — strings compare lexicographically
line('"10" < "9" (strings)', "10" < "9");
line("10 < 9 (numbers)", 10 < 9);
line('"2" > 1 (coerced)', "2" > 1);
assert.equal("10" < "9", true);
assert.equal(10 < 9, false);
assert.equal("2" > 1, true);

// Safe comparison checklist:
// === by default; Object.is for NaN/-0; Number() before relational
// checks on mixed input; compare ids or fields, never whole objects.
console.log("COMPARISON-OK");
