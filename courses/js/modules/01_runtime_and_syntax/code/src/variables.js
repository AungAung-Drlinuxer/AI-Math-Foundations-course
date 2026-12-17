// Module 01 — Variables: let, const, var (node src/variables.js)

const courseName = "JavaScript Foundations";
// courseName = "other"; // TypeError: Assignment to constant variable.
console.log("CONST:", courseName);

const config = { retries: 3 };
config.retries = 5; // const protects the binding, not the object contents
console.log("CONST-OBJECT:", config.retries);

let score = 0;
score = score + 10;
{
  let score = 99; // block scope: a different binding with the same name
  console.log("LET-BLOCK:", score);
}
console.log("LET-OUTER:", score);

function varScope() {
  if (true) {
    var leaked = "visible in the whole function";
  }
  return leaked; // var is function-scoped, not block-scoped
}
console.log("VAR-FUNCTION-SCOPE:", varScope());

// The classic var loop bug: every callback shares ONE binding.
const varCallbacks = [];
for (var i = 0; i < 3; i += 1) {
  varCallbacks.push(() => i);
}
console.log("VAR-LOOP:", varCallbacks.map((fn) => fn()));

// let creates a fresh binding for each iteration.
const letCallbacks = [];
for (let j = 0; j < 3; j += 1) {
  letCallbacks.push(() => j);
}
console.log("LET-LOOP:", letCallbacks.map((fn) => fn()));

// Hoisting preview: var declarations are hoisted and initialized to undefined.
console.log("HOIST-VAR:", hoistedVar);
var hoistedVar = 7;
console.log("HOIST-VAR-AFTER:", hoistedVar);

// let/const are hoisted too, but stay in the Temporal Dead Zone until declared.
try {
  console.log(tdzLet);
} catch (err) {
  console.log("TDZ:", err.constructor.name);
}
let tdzLet = 1;

console.log("VARIABLES-OK");
