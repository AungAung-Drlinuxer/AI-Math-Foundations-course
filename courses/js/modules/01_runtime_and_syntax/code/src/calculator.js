// Module 01 — Chapter 1 checkpoint: console calculator (addition).
// Run: node src/calculator.js
import { validateNumber } from "./validate.js";

function add(a, b) {
  return validateNumber(a, "a") + validateNumber(b, "b");
}

console.log("ADD:", add(3, 4));

try {
  add("3", 4); // a string must be rejected, not silently coerced
} catch (err) {
  console.log("REJECTED:", err.message);
}

try {
  add(true, 4); // a boolean is not a number either
} catch (err) {
  console.log("REJECTED:", err.message);
}

// A JSON payload may carry numbers as strings — convert explicitly.
const payload = JSON.parse('{"a": "3", "b": 4}');
console.log("JSON-TYPES:", typeof payload.a, typeof payload.b);
console.log("CONVERTED:", add(Number(payload.a), payload.b));

console.log("CALCULATOR-OK");
