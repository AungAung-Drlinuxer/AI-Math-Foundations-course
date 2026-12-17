// Module 03 — Data pipeline project
// Raw records -> validate -> filter -> map -> reduce, using the ES module library
import assert from "node:assert/strict";
import { sum, mean, round2 } from "./lib/math-utils.js";

// Raw input — shaped like an API payload: mixed types, missing fields
const rawRecords = [
  { id: 1, name: "keyboard", price: 45.5, qty: 2 },
  { id: 2, name: "mouse", price: "25", qty: 1 }, // price arrived as string
  { id: 3, name: "monitor", price: 180, qty: 1 },
  { id: 4, name: "cable", price: 5.25, qty: 0 }, // zero quantity
  { id: 5, name: "stand", qty: 3 }, // price missing
];

// Step 1 — validate: keep only records with a finite numeric price and qty > 0
function isValid(record) {
  return (
    typeof record.price === "number" &&
    Number.isFinite(record.price) &&
    typeof record.qty === "number" &&
    record.qty > 0
  );
}
const valid = rawRecords.filter(isValid);

// Step 2 — map: transform each record into a line item with a computed total
const lineItems = valid.map(({ id, name, price, qty }) => ({
  id,
  name,
  total: round2(price * qty),
}));

// Step 3 — reduce: aggregate the pipeline into one summary object
const summary = lineItems.reduce(
  (acc, item) => {
    acc.count += 1;
    acc.revenue = round2(acc.revenue + item.total);
    acc.totals.push(item.total);
    return acc;
  },
  { count: 0, revenue: 0, totals: [] },
);
summary.average = round2(mean(summary.totals));

console.log(`raw records      -> ${rawRecords.length}`);
console.log(`valid records    -> ${valid.length} (ids ${valid.map((r) => r.id).join(",")})`);
console.log(`rejected ids     -> ${rawRecords.filter((r) => !isValid(r)).map((r) => r.id).join(",")}`);
console.log(`line items       -> ${JSON.stringify(lineItems)}`);
console.log(`revenue          -> ${summary.revenue}`);
console.log(`average order    -> ${summary.average}`);
console.log(`sum check        -> ${sum(summary.totals)}`);

assert.equal(valid.length, 2);
assert.deepEqual(lineItems, [
  { id: 1, name: "keyboard", total: 91 },
  { id: 3, name: "monitor", total: 180 },
]);
assert.equal(summary.revenue, 271);
assert.equal(summary.average, 135.5);
assert.equal(sum(summary.totals), 271);

// The source array was never mutated — non-mutating pipeline
assert.equal(rawRecords.length, 5);
assert.equal(rawRecords[1].price, "25");
console.log("PIPELINE-OK");
