// Module 02 — Loops and Iteration
// for, while, do...while, for...of, for...in, break, continue
import assert from "node:assert/strict";

// Classic for — the index is under your control
const squares = [];
for (let i = 1; i <= 4; i += 1) {
  squares.push(i * i);
}
console.log(`for squares      -> ${JSON.stringify(squares)}`);
assert.deepEqual(squares, [1, 4, 9, 16]);

// while — condition checked before each turn
let n = 3;
let countdown = [];
while (n > 0) {
  countdown.push(n);
  n -= 1;
}
console.log(`while countdown  -> ${JSON.stringify(countdown)}`);
assert.deepEqual(countdown, [3, 2, 1]);

// do...while — body runs at least once
let tries = 0;
do {
  tries += 1;
} while (tries < 2);
console.log(`do...while tries -> ${tries}`);
assert.equal(tries, 2);

// for...of — iterate values of any iterable (preferred for arrays)
const names = ["Aung", "Mya", "Ko"];
const greeted = [];
for (const name of names) {
  greeted.push(`hello ${name}`);
}
console.log(`for...of         -> ${JSON.stringify(greeted)}`);
assert.deepEqual(greeted, ["hello Aung", "hello Mya", "hello Ko"]);

// for...in — enumerate object keys (use carefully: keys are strings)
const config = { host: "localhost", port: 3000 };
const keys = [];
for (const key in config) {
  keys.push(key);
}
console.log(`for...in keys    -> ${JSON.stringify(keys)}`);
assert.deepEqual(keys, ["host", "port"]);

// break exits the loop; continue skips to the next turn
const kept = [];
for (const value of [1, 2, 3, 4, 5, 6]) {
  if (value % 2 === 0) {
    continue; // skip evens
  }
  if (value > 5) {
    break; // stop entirely
  }
  kept.push(value);
}
console.log(`break/continue   -> ${JSON.stringify(kept)}`);
assert.deepEqual(kept, [1, 3, 5]);

// When array methods read better than a loop:
const evens = [1, 2, 3, 4, 5, 6].filter((v) => v % 2 === 0);
console.log(`filter evens     -> ${JSON.stringify(evens)}`);
assert.deepEqual(evens, [2, 4, 6]);

console.log("LOOPS-OK");
