// Module 02 — Conditionals: truthy checks vs explicit comparisons,
// guard clauses, optional chaining in conditions
import assert from "node:assert/strict";

// Truthy check vs explicit comparison — they are NOT interchangeable
const count = 0;
console.log(`if (count)            -> ${count ? "ran" : "skipped"}`);
console.log(`if (count !== undefined) -> ${count !== undefined ? "ran" : "skipped"}`);
assert.equal(count ? "ran" : "skipped", "skipped");
assert.equal(count !== undefined ? "ran" : "skipped", "ran");

// Falsy values — the complete list
const falsy = [false, 0, -0, 0n, "", null, undefined, NaN];
const truthySurprises = ["0", "false", [], {}];
console.log(`falsy count truthy?   -> ${falsy.filter(Boolean).length}`);
console.log(`"0"/[] truthy?        -> ${truthySurprises.every(Boolean)}`);
assert.equal(falsy.filter(Boolean).length, 0);
assert.equal(truthySurprises.every(Boolean), true);

// Guard clause — reject bad input at the top, keep the happy path flat
function parsePort(value) {
  if (typeof value !== "number") {
    return { ok: false, error: "port must be a number" };
  }
  if (!Number.isInteger(value) || value < 1 || value > 65535) {
    return { ok: false, error: "port out of range" };
  }
  return { ok: true, port: value };
}
console.log(`parsePort(8080)       -> ${JSON.stringify(parsePort(8080))}`);
console.log(`parsePort("8080")     -> ${JSON.stringify(parsePort("8080"))}`);
console.log(`parsePort(70000)      -> ${JSON.stringify(parsePort(70000))}`);
assert.deepEqual(parsePort(8080), { ok: true, port: 8080 });
assert.equal(parsePort("8080").ok, false);
assert.equal(parsePort(70000).ok, false);

// Optional chaining in conditions — safe access to maybe-missing fields
const response = { data: { user: { name: "Aung" } } };
const empty = {};
console.log(`response?.data?.user?.name -> ${response?.data?.user?.name}`);
console.log(`empty?.data?.user?.name    -> ${empty?.data?.user?.name}`);
if (response?.data?.user?.name) {
  console.log("condition: user name present");
}
assert.equal(response?.data?.user?.name, "Aung");
assert.equal(empty?.data?.user?.name, undefined);

console.log("CONDITIONALS-OK");
