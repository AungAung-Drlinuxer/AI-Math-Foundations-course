/**
 * Module 06 lab — why TypeScript: the type layer over ordinary JavaScript.
 *
 * Every exercise is a plain function so it can be imported and tested.
 * Run as a script to self-check all six exercises:
 *     node modules/06_why_typescript/lab.ts
 *
 * Node runs this file directly through its type-stripping support; the types
 * are erased before execution, exactly like the tsc output this course
 * describes. No randomness, no clock, no network.
 */
import assert from "node:assert/strict";

export function exercise_1(name: string, age?: number): string {
  // EX_1 — optional argument: the compiler forces a check before reading it.
  return age === undefined ? `Hello, ${name}!` : `Hello, ${name}! (${age})`;
}

export function exercise_2(width: number, height: number): number {
  // EX_2 — two numbers in, one number out; a string argument is a compile error.
  return Math.round(width * height * 100) / 100;
}

export function exercise_3(prices: number[]): number {
  // EX_3 — a typed array, summed to two decimals.
  const total = prices.reduce((sum, price) => sum + price, 0);
  return Math.round(total * 100) / 100;
}

export function exercise_4(user: { name: string; joined?: string }): string {
  // EX_4 — an object shape is part of the contract; a missing `name` fails tsc.
  return user.joined === undefined ? user.name : `${user.name} (${user.joined})`;
}

export function exercise_5(value: unknown): string {
  // EX_5 — `unknown` accepts anything but must be narrowed before use.
  if (value === null) return "null";
  if (Array.isArray(value)) return "array";
  return typeof value;
}

export function exercise_6(input: { profile?: { name?: string } }): string {
  // EX_6 — optional nesting: TypeScript refuses to read the property without a check.
  return input.profile?.name ?? "anonymous";
}

function main(): void {
  const checks: Array<[string, () => void]> = [
    ["Exercise 1", () => {
      assert.equal(exercise_1("Ada"), "Hello, Ada!");
      assert.equal(exercise_1("Ada", 30), "Hello, Ada! (30)");
      assert.equal(exercise_1("Bo", 0), "Hello, Bo! (0)");
    }],
    ["Exercise 2", () => {
      assert.equal(exercise_2(3, 4), 12);
      assert.equal(exercise_2(2.5, 1.6), 4);
      assert.equal(exercise_2(0, 9), 0);
    }],
    ["Exercise 3", () => {
      assert.equal(exercise_3([]), 0);
      assert.equal(exercise_3([1.1, 2.2, 3.3]), 6.6);
      assert.equal(exercise_3([0.1, 0.2]), 0.3);
    }],
    ["Exercise 4", () => {
      assert.equal(exercise_4({ name: "Ada", joined: "2024-01-05" }), "Ada (2024-01-05)");
      assert.equal(exercise_4({ name: "Bo" }), "Bo");
    }],
    ["Exercise 5", () => {
      assert.equal(exercise_5("hi"), "string");
      assert.equal(exercise_5(42), "number");
      assert.equal(exercise_5(true), "boolean");
      assert.equal(exercise_5(null), "null");
      assert.equal(exercise_5(undefined), "undefined");
      assert.equal(exercise_5([1, 2]), "array");
      assert.equal(exercise_5({ a: 1 }), "object");
    }],
    ["Exercise 6", () => {
      assert.equal(exercise_6({}), "anonymous");
      assert.equal(exercise_6({ profile: {} }), "anonymous");
      assert.equal(exercise_6({ profile: { name: "Ada" } }), "Ada");
    }],
  ];

  for (const [label, run] of checks) {
    run();
    console.log(`[PASS] ${label}`);
  }
  console.log(`[PASS] All ${checks.length}/${checks.length} exercises passed successfully.`);
}

main();
