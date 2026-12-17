import assert from "node:assert/strict";

/**
 * Module 11 lab — typing functions: parameters, returns, callbacks, overloads.
 *
 * Every exercise is a plain function so it can be imported and tested.
 * Run as a script to self-check all six exercises:
 *     node modules/11_typing_functions/lab.ts
 *
 * Node runs this file directly through its type-stripping support; the types
 * are erased before execution. No randomness, no clock, no network.
 */

export function exercise_1(name: string, role: string = "guest"): string {
  // EX_1 — a default parameter: a missing argument or `undefined` uses "guest".
  return `Hello, ${name} (${role})`;
}

export function exercise_2(base: number, ...extras: number[]): number {
  // EX_2 — rest parameters arrive as a typed array; `extras` may be empty.
  const total = extras.reduce((sum, value) => sum + value, base);
  return Math.round(total * 100) / 100;
}

export function exercise_3(price: number, discount?: number): number {
  // EX_3 — an optional parameter: check `undefined`, not truthiness, because 0 is valid.
  if (discount === undefined) return price;
  return Math.round((price - discount) * 100) / 100;
}

export function exercise_4(values: number[], format: (value: number) => string): string {
  // EX_4 — a callback parameter typed with a function type expression.
  return values.map((value) => format(value)).join(", ");
}

function _exercise_5_normalize(value: string): string;
function _exercise_5_normalize(value: number): number;
function _exercise_5_normalize(value: string | number): string | number {
  // Helper overloads: the argument type picks the return type.
  return typeof value === "string" ? value.trim().toUpperCase() : Math.round(value * 100) / 100;
}

export function exercise_5(value: string | number): string | number {
  // EX_5 — typeof narrows the union so each call matches one overload signature.
  if (typeof value === "string") {
    return _exercise_5_normalize(value);
  }
  return _exercise_5_normalize(value);
}

export function exercise_6(messages: string[], visit: (line: string) => void): number {
  // EX_6 — higher-order function with a void callback; returns the visited count.
  let count = 0;
  for (const message of messages) {
    const trimmed = message.trim();
    if (trimmed === "") continue;
    count += 1;
    visit(`${count}. ${trimmed}`);
  }
  return count;
}

function main(): void {
  const checks: Array<[string, () => void]> = [
    ["Exercise 1", () => {
      assert.equal(exercise_1("Ada"), "Hello, Ada (guest)");
      assert.equal(exercise_1("Ada", "admin"), "Hello, Ada (admin)");
      assert.equal(exercise_1("Ada", undefined), "Hello, Ada (guest)");
    }],
    ["Exercise 2", () => {
      assert.equal(exercise_2(10), 10);
      assert.equal(exercise_2(10, 1, 2, 3), 16);
      assert.equal(exercise_2(0.1, 0.2), 0.3);
      assert.equal(exercise_2(0), 0);
    }],
    ["Exercise 3", () => {
      assert.equal(exercise_3(100), 100);
      assert.equal(exercise_3(100, 15), 85);
      assert.equal(exercise_3(100, 0), 100);
      assert.equal(exercise_3(99.99, 10.005), 89.99);
    }],
    ["Exercise 4", () => {
      assert.equal(exercise_4([1, 2], (value) => `#${value}`), "#1, #2");
      assert.equal(exercise_4([87.5], (value) => `${value.toFixed(1)}%`), "87.5%");
      assert.equal(exercise_4([], (value) => String(value)), "");
    }],
    ["Exercise 5", () => {
      assert.equal(exercise_5("  ada "), "ADA");
      assert.equal(exercise_5(2.345), 2.35);
      assert.equal(exercise_5("bo"), "BO");
      assert.equal(exercise_5(2), 2);
    }],
    ["Exercise 6", () => {
      const seen: string[] = [];
      assert.equal(exercise_6(["  first ", "", "second"], (line) => seen.push(line)), 2);
      assert.deepEqual(seen, ["1. first", "2. second"]);
      const none: string[] = [];
      assert.equal(exercise_6([], (line) => none.push(line)), 0);
      assert.equal(exercise_6(["   "], (line) => none.push(line)), 0);
      assert.deepEqual(none, []);
    }],
  ];

  for (const [label, run] of checks) {
    run();
    console.log(`[PASS] ${label}`);
  }
  console.log(`[PASS] All ${checks.length}/${checks.length} exercises passed successfully.`);
}

main();
