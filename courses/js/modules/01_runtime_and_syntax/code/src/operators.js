// Module 01 — Operators and type coercion (node src/operators.js)

console.log("PLUS-TRAP:", "3" + 4);
console.log("MINUS:", "3" - 4);
console.log("MULTIPLY:", "3" * "4");
console.log("DIVIDE:", "10" / 2);
console.log("EXPLICIT:", Number("3") + 4);

console.log("LOOSE:", 1 == "1");
console.log("STRICT:", 1 === "1");
console.log("NULL-LOOSE:", null == undefined);
console.log("NULL-STRICT:", null === undefined);
console.log("NAN-EQ:", NaN === NaN, NaN == NaN);
console.log("OBJECT-IS-NAN:", Object.is(NaN, NaN));

const falsy = [false, 0, -0, 0n, "", null, undefined, NaN];
console.log("FALSY:", falsy.map((v) => Boolean(v)).join(", "));
console.log("TRUTHY:", Boolean("0"), Boolean("false"), Boolean([]), Boolean({}));

// Logical operators return one of the operands (short-circuiting).
console.log("AND:", 0 && "never");
console.log("OR:", "" || "fallback");
console.log("NULLISH:", 0 ?? "fallback");
console.log("OR-ZERO:", 0 || "fallback");

let n = 5;
n += 3;
n += 1;
console.log("COMPOUND:", n);

console.log("OPERATORS-OK");
