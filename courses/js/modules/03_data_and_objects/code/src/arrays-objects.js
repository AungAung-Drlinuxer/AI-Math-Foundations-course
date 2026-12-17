// Module 03 — Arrays and Objects
// Mutating vs non-mutating methods, map/filter/reduce, Object statics
import assert from "node:assert/strict";

// --- Arrays ---
const scores = [72, 88, 95, 61, 88];
console.log(`scores.length        -> ${scores.length}`);

// Mutating methods change the array in place
const stack = [1, 2];
stack.push(3);
const popped = stack.pop();
console.log(`push/pop             -> ${JSON.stringify(stack)}, popped ${popped}`);
assert.deepEqual(stack, [1, 2]);
assert.equal(popped, 3);

// Non-mutating methods return new data — the source stays intact
const sliced = scores.slice(1, 3);
const doubled = scores.map((s) => s * 2);
console.log(`slice(1, 3)          -> ${JSON.stringify(sliced)}`);
console.log(`map(s * 2)           -> ${JSON.stringify(doubled)}`);
console.log(`scores unchanged     -> ${JSON.stringify(scores)}`);
assert.deepEqual(sliced, [88, 95]);
assert.deepEqual(scores, [72, 88, 95, 61, 88]);

// Transformation trio — filter then map then reduce
const passed = scores.filter((s) => s >= 70);
const total = passed.reduce((acc, s) => acc + s, 0);
const average = total / passed.length;
console.log(`filter(>= 70)        -> ${JSON.stringify(passed)}`);
console.log(`reduce(sum)          -> ${total}`);
console.log(`average              -> ${average}`);
assert.deepEqual(passed, [72, 88, 95, 88]);
assert.equal(total, 343);
assert.equal(average, 85.75);

// Search and test — find, some, every
console.log(`find(s > 90)         -> ${scores.find((s) => s > 90)}`);
console.log(`some(s < 65)         -> ${scores.some((s) => s < 65)}`);
console.log(`every(s >= 60)       -> ${scores.every((s) => s >= 60)}`);
assert.equal(scores.find((s) => s > 90), 95);
assert.equal(scores.some((s) => s < 65), true);
assert.equal(scores.every((s) => s >= 60), true);

// --- Objects ---
const user = { name: "Aung", role: "student" };
console.log(`user.name            -> ${user.name}`);
console.log(`user["role"]         -> ${user["role"]}`);

// Adding, updating, removing properties
user.level = 2;
user.role = "mentor";
delete user.level;
console.log(`after mutate         -> ${JSON.stringify(user)}`);
assert.deepEqual(user, { name: "Aung", role: "mentor" });

// Methods — functions as properties
const counter = {
  count: 0,
  increment() {
    this.count += 1;
    return this.count;
  },
};
console.log(`counter.increment()  -> ${counter.increment()}`);
assert.equal(counter.count, 1);

// Object static methods — keys, values, entries
console.log(`Object.keys(user)    -> ${JSON.stringify(Object.keys(user))}`);
console.log(`Object.values(user)  -> ${JSON.stringify(Object.values(user))}`);
console.log(`Object.entries(user) -> ${JSON.stringify(Object.entries(user))}`);
assert.deepEqual(Object.keys(user), ["name", "role"]);
assert.deepEqual(Object.entries(user), [["name", "Aung"], ["role", "mentor"]]);

// Computed property names — the key comes from a variable
const field = "score";
const record = { [field]: 95, [`${field}Max`]: 100 };
console.log(`computed keys        -> ${JSON.stringify(record)}`);
assert.deepEqual(record, { score: 95, scoreMax: 100 });

console.log("ARRAYS-OBJECTS-OK");
