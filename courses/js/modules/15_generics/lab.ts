/**
 * Module 15 lab — generics fundamentals: type parameters that link input and
 * output types, reusable interfaces, constraints and `keyof`.
 *
 * Every exercise is a plain function so it can be imported and tested.
 * Run as a script to self-check all six exercises:
 *     node modules/15_generics/lab.ts
 *
 * Node runs this file directly through its type-stripping support; the types
 * are erased before execution. No randomness, no clock, no network.
 */
import assert from "node:assert/strict";

/** A generic interface: the envelope is shared, the payload type varies. */
interface ApiResponse<T> {
  status: number;
  data: T;
}

/** A generic list envelope: items keep their element type through the page. */
interface Paginated<T> {
  items: T[];
  page: number;
  pageSize: number;
}

/** A default type parameter: `Box` without an argument means `Box<string>`. */
interface Box<T = string> {
  value: T;
  label: string;
}

export function exercise_1<T>(value: T): T {
  // EX_1 — identity: input type and output type are the same T.
  return value;
}

export function exercise_2<A, B>(first: A, second: B): [A, B] {
  // EX_2 — two type parameters preserve both positions of the pair.
  return [first, second];
}

export function exercise_3<T>(response: ApiResponse<Paginated<T>>): T[] {
  // EX_3 — nested generics: only a 200 response carries usable items.
  if (response.status !== 200) {
    return [];
  }
  return response.data.items;
}

export function exercise_4<T, K extends keyof T>(target: T, key: K): T[K] {
  // EX_4 — keyof T constrains the key, and T[K] is the exact property type.
  return target[key];
}

export function exercise_5<T extends { length: number }>(first: T, second: T): T {
  // EX_5 — the constraint guarantees that `.length` exists inside the body.
  return first.length >= second.length ? first : second;
}

export function exercise_6(value?: string): Box {
  // EX_6 — Box uses its default type argument; the value is always a string.
  return { value: value ?? "(empty)", label: "box" };
}

function main(): void {
  const checks: Array<[string, () => void]> = [
    ["Exercise 1", () => {
      assert.equal(exercise_1("text"), "text");
      assert.equal(exercise_1(42), 42);
      assert.equal(exercise_1(true), true);
      assert.deepEqual(exercise_1([1, 2]), [1, 2]);
      assert.equal(exercise_1<string | null>(null), null);
    }],
    ["Exercise 2", () => {
      assert.deepEqual(exercise_2("pen", 500), ["pen", 500]);
      assert.deepEqual(exercise_2(1, true), [1, true]);
      assert.deepEqual(exercise_2([1], { id: "p1" }), [[1], { id: "p1" }]);
    }],
    ["Exercise 3", () => {
      const page: ApiResponse<Paginated<string>> = {
        status: 200,
        data: { items: ["Pen", "Book"], page: 1, pageSize: 20 },
      };
      assert.deepEqual(exercise_3(page), ["Pen", "Book"]);
      assert.deepEqual(exercise_3({ status: 500, data: { items: ["x"], page: 1, pageSize: 20 } }), []);
      assert.deepEqual(
        exercise_3({ status: 200, data: { items: [1, 2, 3], page: 2, pageSize: 3 } }),
        [1, 2, 3],
      );
    }],
    ["Exercise 4", () => {
      const product = { id: "p1", price: 1200, active: true };
      const price: number = exercise_4(product, "price");
      const id: string = exercise_4(product, "id");
      const active: boolean = exercise_4(product, "active");
      assert.equal(price, 1200);
      assert.equal(id, "p1");
      assert.equal(active, true);
      assert.deepEqual(exercise_4({ tags: ["a", "b"] }, "tags"), ["a", "b"]);
    }],
    ["Exercise 5", () => {
      assert.equal(exercise_5("short", "longer"), "longer");
      assert.equal(exercise_5("same", "size"), "same");
      assert.deepEqual(exercise_5([1, 2], [1, 2, 3]), [1, 2, 3]);
      assert.deepEqual(exercise_5([1], [2]), [1]);
      assert.deepEqual(exercise_5({ length: 2 }, { length: 9 }), { length: 9 });
    }],
    ["Exercise 6", () => {
      const filled: Box = exercise_6("Pen");
      const fallback: Box = exercise_6();
      assert.equal(filled.value, "Pen");
      assert.equal(filled.label, "box");
      assert.equal(fallback.value, "(empty)");
      assert.equal(fallback.label, "box");
    }],
  ];

  for (const [label, run] of checks) {
    run();
    console.log(`[PASS] ${label}`);
  }
  console.log(`[PASS] All ${checks.length}/${checks.length} exercises passed successfully.`);
}

main();
