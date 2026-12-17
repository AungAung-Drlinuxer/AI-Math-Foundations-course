import assert from "node:assert/strict";

/**
 * Module 12 lab — type narrowing and type guards.
 *
 * Every exercise is a plain function so it can be imported and tested.
 * Run as a script to self-check all six exercises:
 *     node modules/12_narrowing_and_guards/lab.ts
 *
 * Node runs this file directly through its type-stripping support; the types
 * are erased before execution. No randomness, no clock, no network.
 */

type User = { name: string; email: string };

class ValidationError extends Error {
  readonly field: string;
  constructor(field: string, message: string) {
    super(message);
    this.name = "ValidationError";
    this.field = field;
  }
}

export function exercise_1(value: string | number): string {
  // EX_1 — typeof narrows a primitive union before member-specific use.
  if (typeof value === "string") return `string(${value.length})`;
  return `number(${value.toFixed(1)})`;
}

export function exercise_2(value: string | null | undefined): string {
  // EX_2 — truthiness removes null, undefined and "" together.
  return value ? value : "(empty)";
}

export function exercise_3(shape: { radius: number } | { side: number }): number {
  // EX_3 — the `in` operator tells the two object shapes apart.
  if ("radius" in shape) {
    return Math.round(Math.PI * shape.radius ** 2 * 100) / 100;
  }
  return shape.side ** 2;
}

export function exercise_4(value: unknown): string {
  // EX_4 — a custom type predicate does the runtime check once.
  if (_exercise_4_isUser(value)) {
    return `${value.name} <${value.email}>`;
  }
  return "invalid user";
}

function _exercise_4_isUser(value: unknown): value is User {
  if (typeof value !== "object" || value === null) return false;
  const record = value as Record<string, unknown>;
  return typeof record.name === "string" && typeof record.email === "string";
}

export function exercise_5(error: unknown): string {
  // EX_5 — instanceof narrows class instances, including a custom Error subclass.
  if (error instanceof ValidationError) {
    return `validation: ${error.field}: ${error.message}`;
  }
  if (error instanceof Error) {
    return `error: ${error.message}`;
  }
  return "unknown error";
}

export function exercise_6(value: string | number | null): string {
  // EX_6 — early return plus assignment narrows the remaining branch.
  if (value === null) return "empty";
  let text: string | number = value;
  if (typeof text === "number") {
    text = text.toFixed(2);
  } else {
    text = text.trim();
  }
  return text === "" ? "empty" : text;
}

function main(): void {
  const checks: Array<[string, () => void]> = [
    ["Exercise 1", () => {
      assert.equal(exercise_1("hello"), "string(5)");
      assert.equal(exercise_1(3.14159), "number(3.1)");
      assert.equal(exercise_1(""), "string(0)");
      assert.equal(exercise_1(0), "number(0.0)");
    }],
    ["Exercise 2", () => {
      assert.equal(exercise_2("Ada"), "Ada");
      assert.equal(exercise_2(""), "(empty)");
      assert.equal(exercise_2(null), "(empty)");
      assert.equal(exercise_2(undefined), "(empty)");
    }],
    ["Exercise 3", () => {
      assert.equal(exercise_3({ radius: 2 }), 12.57);
      assert.equal(exercise_3({ side: 3 }), 9);
      assert.equal(exercise_3({ radius: 1 }), 3.14);
      assert.equal(exercise_3({ side: 0.5 }), 0.25);
    }],
    ["Exercise 4", () => {
      assert.equal(
        exercise_4({ name: "Ada", email: "ada@example.com" }),
        "Ada <ada@example.com>",
      );
      assert.equal(exercise_4({ name: "Ada" }), "invalid user");
      assert.equal(exercise_4(null), "invalid user");
      assert.equal(exercise_4("Ada"), "invalid user");
    }],
    ["Exercise 5", () => {
      assert.equal(
        exercise_5(new ValidationError("email", "invalid email")),
        "validation: email: invalid email",
      );
      assert.equal(exercise_5(new Error("timeout")), "error: timeout");
      assert.equal(exercise_5("boom"), "unknown error");
      assert.equal(exercise_5(null), "unknown error");
    }],
    ["Exercise 6", () => {
      assert.equal(exercise_6(null), "empty");
      assert.equal(exercise_6(3.5), "3.50");
      assert.equal(exercise_6("  Ada "), "Ada");
      assert.equal(exercise_6("  "), "empty");
    }],
  ];

  for (const [label, run] of checks) {
    run();
    console.log(`[PASS] ${label}`);
  }
  console.log(`[PASS] All ${checks.length}/${checks.length} exercises passed successfully.`);
}

main();
