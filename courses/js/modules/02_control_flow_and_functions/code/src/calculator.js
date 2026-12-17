// Module 02 — Console calculator
// Function declarations, switch dispatch, guard clauses, ternary, early return
import assert from "node:assert/strict";

// Function declaration — hoisted, so it is callable before its definition
assert.equal(calculate("add", 2, 3).value, 5);

function isNumber(value) {
  return typeof value === "number" && Number.isFinite(value);
}

function calculate(op, a, b) {
  // Guard clause — validate first, exit early
  if (!isNumber(a) || !isNumber(b)) {
    return { ok: false, error: "operands must be finite numbers" };
  }
  switch (op) {
    case "add":
      return { ok: true, value: a + b };
    case "subtract":
      return { ok: true, value: a - b };
    case "multiply":
      return { ok: true, value: a * b };
    case "divide":
      if (b === 0) {
        return { ok: false, error: "division by zero" };
      }
      return { ok: true, value: a / b };
    default:
      return { ok: false, error: `unknown operator: ${op}` };
  }
}

const cases = [
  ["add", 7, 5],
  ["subtract", 9, 4],
  ["multiply", 6, 7],
  ["divide", 10, 4],
  ["divide", 5, 0],
  ["add", "3", 4],
  ["power", 2, 8],
];

for (const [op, a, b] of cases) {
  const result = calculate(op, a, b);
  // Ternary — an expression, usable inside a template string
  const text = result.ok ? `${result.value}` : `ERROR ${result.error}`;
  console.log(`${op}(${JSON.stringify(a)}, ${JSON.stringify(b)}) = ${text}`);
}

assert.deepEqual(calculate("add", 7, 5), { ok: true, value: 12 });
assert.deepEqual(calculate("subtract", 9, 4), { ok: true, value: 5 });
assert.deepEqual(calculate("multiply", 6, 7), { ok: true, value: 42 });
assert.deepEqual(calculate("divide", 10, 4), { ok: true, value: 2.5 });
assert.deepEqual(calculate("divide", 5, 0), { ok: false, error: "division by zero" });
assert.deepEqual(calculate("add", "3", 4), { ok: false, error: "operands must be finite numbers" });
assert.deepEqual(calculate("power", 2, 8), { ok: false, error: "unknown operator: power" });
console.log("CALCULATOR-OK");
