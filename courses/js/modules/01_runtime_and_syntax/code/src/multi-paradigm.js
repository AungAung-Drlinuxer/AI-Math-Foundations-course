// Module 01 — JavaScript is multi-paradigm: procedural, functional, OOP.
// Run: node src/multi-paradigm.js

// Procedural: step-by-step functions.
function greet(name) {
  return "Hello, " + name;
}
console.log("PROCEDURAL:", greet("MCP"));

// Functional: values transformed through pure functions.
const numbers = [1, 2, 3, 4];
console.log(
  "FUNCTIONAL:",
  numbers.filter((n) => n % 2 === 0).map((n) => n * 10)
);

// Object-oriented: state and behavior bundled in a class.
class Counter {
  #count = 0;
  increment() {
    this.#count += 1;
    return this.#count;
  }
}
const counter = new Counter();
counter.increment();
console.log("OOP:", counter.increment());

console.log("MULTI-PARADIGM-OK");
