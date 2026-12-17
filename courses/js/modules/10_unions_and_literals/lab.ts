import assert from "node:assert/strict";

/**
 * Module 10 lab — union types, literal unions, result unions, and exhaustiveness.
 *
 * Every exercise is a plain function so it can be imported and tested.
 * Run as a script to self-check all six exercises:
 *     node modules/10_unions_and_literals/lab.ts
 *
 * Node runs this file directly through its type-stripping support; the types
 * are erased before execution. No randomness, no clock, no network.
 */

type Status = "pending" | "success" | "error";
type LoadResult = { ok: true; data: string[] } | { ok: false; error: string };

export function exercise_1(value: string | number): string {
  // EX_1 — a primitive union: narrow with typeof before member-specific use.
  if (typeof value === "string") {
    return `text:${value.trim()}`;
  }
  return `number:${value.toFixed(2)}`;
}

export function exercise_2(status: Status): string {
  // EX_2 — a literal union: every member is covered, so no default is needed.
  switch (status) {
    case "pending":
      return "queued";
    case "success":
      return "completed";
    case "error":
      return "failed";
  }
}

export function exercise_3(rows: string[] | null): LoadResult {
  // EX_3 — a result union returned from a function.
  if (rows === null) {
    return { ok: false, error: "no rows" };
  }
  return { ok: true, data: rows };
}

export function exercise_4(result: LoadResult): string {
  // EX_4 — the ok discriminant tells which branch is safe to read.
  if (result.ok) {
    return `ok: ${result.data.length} row(s)`;
  }
  return `error: ${result.error}`;
}

export function exercise_5(level: "debug" | "info" | "warn"): number {
  // EX_5 — default + assertNever turns a new union member into a compile error.
  switch (level) {
    case "debug":
      return 10;
    case "info":
      return 20;
    case "warn":
      return 30;
    default:
      return _exercise_5_assertNever(level);
  }
}

function _exercise_5_assertNever(value: never): never {
  throw new Error(`Unexpected level: ${JSON.stringify(value)}`);
}

export function exercise_6(values: Array<string | number>): string {
  // EX_6 — an array of union members; typeof splits the counts.
  let strings = 0;
  let numbers = 0;
  for (const value of values) {
    if (typeof value === "string") {
      strings += 1;
    } else {
      numbers += 1;
    }
  }
  return `strings=${strings} numbers=${numbers}`;
}

function main(): void {
  const checks: Array<[string, () => void]> = [
    ["Exercise 1", () => {
      assert.equal(exercise_1("  hello "), "text:hello");
      assert.equal(exercise_1(7), "number:7.00");
      assert.equal(exercise_1(-1.5), "number:-1.50");
    }],
    ["Exercise 2", () => {
      assert.equal(exercise_2("pending"), "queued");
      assert.equal(exercise_2("success"), "completed");
      assert.equal(exercise_2("error"), "failed");
    }],
    ["Exercise 3", () => {
      assert.deepEqual(exercise_3(["ada"]), { ok: true, data: ["ada"] });
      assert.deepEqual(exercise_3(null), { ok: false, error: "no rows" });
      assert.deepEqual(exercise_3([]), { ok: true, data: [] });
    }],
    ["Exercise 4", () => {
      assert.equal(exercise_4({ ok: true, data: ["a", "b"] }), "ok: 2 row(s)");
      assert.equal(exercise_4(exercise_3(null)), "error: no rows");
      assert.equal(exercise_4({ ok: false, error: "x" }), "error: x");
    }],
    ["Exercise 5", () => {
      assert.equal(exercise_5("debug"), 10);
      assert.equal(exercise_5("info"), 20);
      assert.equal(exercise_5("warn"), 30);
    }],
    ["Exercise 6", () => {
      assert.equal(exercise_6(["a", 1, "b", 2, 3]), "strings=2 numbers=3");
      assert.equal(exercise_6([]), "strings=0 numbers=0");
      assert.equal(exercise_6(["x"]), "strings=1 numbers=0");
    }],
  ];

  for (const [label, run] of checks) {
    run();
    console.log(`[PASS] ${label}`);
  }
  console.log(`[PASS] All ${checks.length}/${checks.length} exercises passed successfully.`);
}

main();
