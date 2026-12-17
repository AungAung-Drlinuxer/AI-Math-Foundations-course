// Module 02 — Function forms: declaration, expression, arrow, rest, return
import assert from "node:assert/strict";

// Declaration — hoisted name, usable before the definition line
console.log(`declaration      -> ${describe("declaration")}`);
function describe(kind) {
  return `function ${kind}`;
}

// Expression — a function value assigned to a const (not hoisted)
const square = function (x) {
  return x * x;
};
console.log(`expression       -> square(6) = ${square(6)}`);
assert.equal(square(6), 36);

// Arrow — concise syntax; no own `this`, no `arguments` object
const double = (x) => x * 2;
const add = (a, b) => a + b;
console.log(`arrow            -> double(7) = ${double(7)}, add(2, 3) = ${add(2, 3)}`);
assert.equal(double(7), 14);
assert.equal(add(2, 3), 5);

// Rest parameters — flexible arity, collects extras into a real array
function sumAll(...numbers) {
  return numbers.reduce((acc, v) => acc + v, 0);
}
console.log(`rest params      -> sumAll(1, 2, 3, 4) = ${sumAll(1, 2, 3, 4)}`);
assert.equal(sumAll(1, 2, 3, 4), 10);

// Default parameters
function greet(name = "guest") {
  return `hello ${name}`;
}
console.log(`default param    -> ${greet()}, ${greet("Aung")}`);
assert.equal(greet(), "hello guest");
assert.equal(greet("Aung"), "hello Aung");

// Return values and early exit — a function without return gives undefined
function firstPositive(values) {
  for (const v of values) {
    if (v > 0) {
      return v; // early exit
    }
  }
  // falls through — implicit undefined
}
console.log(`early return     -> ${firstPositive([-2, 0, 5, 9])}`);
console.log(`no return        -> ${firstPositive([-2, 0])}`);
assert.equal(firstPositive([-2, 0, 5, 9]), 5);
assert.equal(firstPositive([-2, 0]), undefined);

// Functions are values — pass them as callbacks
const applied = [1, 2, 3].map(double);
console.log(`callback         -> ${JSON.stringify(applied)}`);
assert.deepEqual(applied, [2, 4, 6]);

console.log("FUNCTIONS-OK");
