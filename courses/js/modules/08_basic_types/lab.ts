import assert from "node:assert/strict";
/**
 * Module 08 lab — basic types and annotations.
 *
 * Every exercise is a plain function so it can be imported and tested.
 * Run as a script to self-check all six exercises:
 *     node modules/08_basic_types/lab.ts
 *
 * The exercises work on tuples, readonly arrays, object shapes and unknown
 * input. No randomness, no clock, no network; every helper is pure.
 */

export type OrderLine = {
  price: number;
  qty?: number;
};

export type Order = {
  items: readonly OrderLine[];
  discount?: number;
};

export function exercise_1(values: readonly number[]): [number, number] {
  // EX_1 — a fixed-length pair: [min, max]. The tuple type is the return contract.
  if (values.length === 0) return [0, 0];
  let min = values[0];
  let max = values[0];
  for (const value of values) {
    if (value < min) min = value;
    if (value > max) max = value;
  }
  return [min, max];
}

export function exercise_2(items: readonly string[], next: string): readonly string[] {
  // EX_2 — readonly parameters are never mutated; a new array carries the value.
  if (items.includes(next)) return items;
  return [...items, next];
}

export function exercise_3(value: unknown): boolean {
  // EX_3 — unknown input is checked field by field before the shape is accepted.
  if (typeof value !== "object" || value === null || Array.isArray(value)) return false;
  const candidate = value as Record<string, unknown>;
  if (typeof candidate.id !== "string" || candidate.id.length === 0) return false;
  if (typeof candidate.name !== "string" || candidate.name.length === 0) return false;
  if (typeof candidate.price !== "number") return false;
  if (!Number.isFinite(candidate.price) || candidate.price < 0) return false;
  if (candidate.tags === undefined) return true;
  if (!Array.isArray(candidate.tags)) return false;
  return candidate.tags.every((tag) => typeof tag === "string");
}

export function exercise_4(value: unknown): number | null {
  // EX_4 — safe parse of unknown input into a finite number, or null.
  if (typeof value === "number") return Number.isFinite(value) ? value : null;
  if (typeof value === "string") {
    const trimmed = value.trim();
    if (!/^[+-]?(\d+\.?\d*|\.\d+)([eE][+-]?\d+)?$/.test(trimmed)) return null;
    const parsed = Number(trimmed);
    return Number.isFinite(parsed) ? parsed : null;
  }
  return null;
}

export function exercise_5(order: Order): number {
  // EX_5 — optional properties: qty defaults to 1, discount defaults to 0.
  let total = 0;
  for (const line of order.items) {
    total += line.price * (line.qty ?? 1);
  }
  const discount = order.discount ?? 0;
  const afterDiscount = total * (1 - discount / 100);
  return Math.round(afterDiscount * 100) / 100;
}

export function exercise_6(names: readonly string[], write: (line: string) => void): void {
  // EX_6 — `void` return: the function acts through the callback and returns nothing.
  let index = 0;
  for (const name of names) {
    index += 1;
    write(`${index}. ${name}`);
  }
}

function main(): void {
  const checks: Array<[string, () => void]> = [
    ["Exercise 1", () => {
      assert.deepEqual(exercise_1([3, 1, 4, 1, 5]), [1, 5]);
      assert.deepEqual(exercise_1([7]), [7, 7]);
      assert.deepEqual(exercise_1([-2.5, -9]), [-9, -2.5]);
      assert.deepEqual(exercise_1([]), [0, 0]);
    }],
    ["Exercise 2", () => {
      const original: readonly string[] = ["a", "b"];
      const added = exercise_2(original, "c");
      assert.deepEqual(added, ["a", "b", "c"]);
      assert.deepEqual(original, ["a", "b"]);
      assert.equal(added === original, false);
      const same = exercise_2(original, "b");
      assert.equal(same, original);
      assert.deepEqual(exercise_2([], "first"), ["first"]);
    }],
    ["Exercise 3", () => {
      assert.equal(exercise_3({ id: "p1", name: "Pen", price: 1.5 }), true);
      assert.equal(exercise_3({ id: "p1", name: "Pen", price: 1.5, tags: ["office"] }), true);
      assert.equal(exercise_3({ id: "p1", name: "Pen", price: 1.5, tags: ["office", 2] }), false);
      assert.equal(exercise_3({ id: "", name: "Pen", price: 1.5 }), false);
      assert.equal(exercise_3({ id: "p1", name: "Pen" }), false);
      assert.equal(exercise_3({ id: "p1", name: "Pen", price: -1 }), false);
      assert.equal(exercise_3({ id: "p1", name: "Pen", price: Number.NaN }), false);
      assert.equal(exercise_3(null), false);
      assert.equal(exercise_3([]), false);
      assert.equal(exercise_3("p1"), false);
    }],
    ["Exercise 4", () => {
      assert.equal(exercise_4(42), 42);
      assert.equal(exercise_4(" 42 "), 42);
      assert.equal(exercise_4("3.5"), 3.5);
      assert.equal(exercise_4("1e3"), 1000);
      assert.equal(exercise_4("-0.25"), -0.25);
      assert.equal(exercise_4("abc"), null);
      assert.equal(exercise_4(""), null);
      assert.equal(exercise_4("  "), null);
      assert.equal(exercise_4("12px"), null);
      assert.equal(exercise_4("0x10"), null);
      assert.equal(exercise_4(true), null);
      assert.equal(exercise_4(null), null);
      assert.equal(exercise_4(undefined), null);
      assert.equal(exercise_4(Number.NaN), null);
      assert.equal(exercise_4(Number.POSITIVE_INFINITY), null);
    }],
    ["Exercise 5", () => {
      assert.equal(exercise_5({ items: [] }), 0);
      assert.equal(exercise_5({ items: [{ price: 10, qty: 2 }, { price: 5 }] }), 25);
      assert.equal(exercise_5({ items: [{ price: 10, qty: 2 }, { price: 5 }], discount: 10 }), 22.5);
      assert.equal(exercise_5({ items: [{ price: 0.1, qty: 3 }] }), 0.3);
      assert.equal(exercise_5({ items: [{ price: 9.99, qty: 0 }], discount: 50 }), 0);
    }],
    ["Exercise 6", () => {
      const lines: string[] = [];
      assert.equal(exercise_6(["Ada", "Bo"], (line) => { lines.push(line); }), undefined);
      assert.deepEqual(lines, ["1. Ada", "2. Bo"]);
      const none: string[] = [];
      exercise_6([], (line) => { none.push(line); });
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
