// Module 03 — Destructuring, Spread, Rest
import assert from "node:assert/strict";

// Array destructuring — position matters, holes skip entries
const [first, , third] = ["a", "b", "c"];
console.log(`array destructure    -> first=${first}, third=${third}`);
assert.equal(first, "a");
assert.equal(third, "c");

// Object destructuring — key names matter, order does not
const { name, role = "guest" } = { name: "Aung" };
console.log(`object destructure   -> name=${name}, role=${role}`);
assert.equal(name, "Aung");
assert.equal(role, "guest");

// Renaming while destructuring
const { name: displayName } = { name: "Aung" };
console.log(`rename               -> displayName=${displayName}`);
assert.equal(displayName, "Aung");

// Rest in destructuring — collect the remainder
const [head, ...tail] = [1, 2, 3, 4];
const { id, ...rest } = { id: 7, name: "Aung", role: "mentor" };
console.log(`array rest           -> head=${head}, tail=${JSON.stringify(tail)}`);
console.log(`object rest          -> id=${id}, rest=${JSON.stringify(rest)}`);
assert.deepEqual(tail, [2, 3, 4]);
assert.deepEqual(rest, { name: "Aung", role: "mentor" });

// Spread — copy and merge (shallow, one level)
const base = { theme: "dark", fontSize: 14 };
const merged = { ...base, fontSize: 16, lang: "my" };
console.log(`spread merge         -> ${JSON.stringify(merged)}`);
assert.deepEqual(merged, { theme: "dark", fontSize: 16, lang: "my" });
assert.equal(base.fontSize, 14);

const nums = [2, 3];
const expanded = [1, ...nums, 4];
console.log(`array spread         -> ${JSON.stringify(expanded)}`);
assert.deepEqual(expanded, [1, 2, 3, 4]);

// Nested destructuring with defaults
const config = { server: { port: 3000 } };
const { server: { port, host = "localhost" }, debug = false } = config;
console.log(`nested defaults      -> port=${port}, host=${host}, debug=${debug}`);
assert.equal(port, 3000);
assert.equal(host, "localhost");
assert.equal(debug, false);

// Immutable update — the pattern behind React state and MCP result shaping
const state = { count: 1, items: ["x"] };
const next = { ...state, count: state.count + 1 };
console.log(`immutable update     -> state.count=${state.count}, next.count=${next.count}`);
assert.equal(state.count, 1);
assert.equal(next.count, 2);

// Shallow copy caveat — nested objects are still shared
const shallow = { ...state };
shallow.items.push("y");
console.log(`shallow share        -> state.items=${JSON.stringify(state.items)}`);
assert.deepEqual(state.items, ["x", "y"]);

// structuredClone — built-in deep clone for structured data
const deep = structuredClone({ count: 1, items: ["x"] });
deep.items.push("z");
console.log(`structuredClone      -> deep.items=${JSON.stringify(deep.items)}`);
assert.deepEqual(deep.items, ["x", "z"]);

console.log("DESTRUCTURE-OK");
