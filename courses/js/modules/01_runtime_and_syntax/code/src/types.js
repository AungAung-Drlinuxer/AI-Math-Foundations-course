// Module 01 — Data types and typeof (node src/types.js)

const primitives = ["text", 42, true, null, undefined, Symbol("id"), 10n];
for (const value of primitives) {
  const shown = typeof value === "bigint" ? `${value}n` : String(value);
  console.log(`TYPEOF: ${shown} -> ${typeof value}`);
}
console.log("TYPEOF-OBJECT:", typeof {});
console.log("TYPEOF-ARRAY:", typeof []);
console.log("TYPEOF-FUNCTION:", typeof function () {});
console.log("NULL-QUIRK:", typeof null === "object");
console.log("NULL-VS-UNDEFINED:", null === undefined, null == undefined);

// Primitives are immutable: methods return NEW values.
const original = "immutable";
const upper = original.toUpperCase();
console.log("PRIMITIVE:", original, upper);

// Objects use reference semantics: two names can point to one object.
const a = { count: 1 };
const b = a;
b.count = 2;
console.log("REFERENCE:", a.count, b.count, a === b);
const c = { count: 2 };
console.log("REFERENCE-DISTINCT:", a === c);

// Number gotchas: every number is an IEEE 754 double.
console.log("FLOAT:", 0.1 + 0.2);
console.log("FLOAT-EQ:", 0.1 + 0.2 === 0.3);
console.log("MAX-SAFE:", Number.MAX_SAFE_INTEGER);
console.log("BIGINT:", 9007199254740992n + 1n);

console.log("TYPES-OK");
