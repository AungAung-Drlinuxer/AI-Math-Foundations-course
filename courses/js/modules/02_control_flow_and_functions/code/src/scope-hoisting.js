// Module 02 — Hoisting, TDZ, scope chain, var vs let loop bug
import assert from "node:assert/strict";

// 1. Function declarations are hoisted — callable before the definition
console.log(`hoisted() before definition -> ${hoisted()}`);
function hoisted() {
  return "function declaration";
}

// 2. var is hoisted and initialized with undefined
console.log(`typeof x before var x       -> ${typeof x}`);
var x = 1;
assert.equal(x, 1);

// 3. let stays in the Temporal Dead Zone until its declaration runs
let tdzName = "";
try {
  console.log(y);
  let y = 2;
} catch (err) {
  tdzName = err.constructor.name;
}
console.log(`let access in TDZ           -> ${tdzName}`);
assert.equal(tdzName, "ReferenceError");

// 4. A const function expression is also in the TDZ before its line
let exprName = "";
try {
  expr();
  const expr = () => "never reached";
} catch (err) {
  exprName = err.constructor.name;
}
console.log(`const expression in TDZ     -> ${exprName}`);
assert.equal(exprName, "ReferenceError");

// 5. Scope chain lookup — the nearest binding wins
const scopeName = "global";
function outer() {
  const scopeName = "outer";
  function inner() {
    return scopeName;
  }
  return inner();
}
console.log(`scope chain lookup          -> ${outer()}`);
assert.equal(outer(), "outer");

// 6. The classic loop bug — var shares one binding, let creates one per turn
const varCallbacks = [];
for (var i = 0; i < 3; i += 1) {
  varCallbacks.push(() => i);
}
const letCallbacks = [];
for (let j = 0; j < 3; j += 1) {
  letCallbacks.push(() => j);
}
const varResults = varCallbacks.map((fn) => fn());
const letResults = letCallbacks.map((fn) => fn());
console.log(`var loop callbacks          -> ${JSON.stringify(varResults)}`);
console.log(`let loop callbacks          -> ${JSON.stringify(letResults)}`);
assert.deepEqual(varResults, [3, 3, 3]);
assert.deepEqual(letResults, [0, 1, 2]);

console.log("SCOPE-OK");
