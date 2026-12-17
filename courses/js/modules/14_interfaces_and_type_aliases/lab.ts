/**
 * Module 14 lab — interfaces and type aliases: naming shapes, composing them,
 * and letting a class promise a shape with `implements`.
 *
 * Every exercise is a plain function so it can be imported and tested.
 * Run as a script to self-check all six exercises:
 *     node modules/14_interfaces_and_type_aliases/lab.ts
 *
 * Node runs this file directly through its type-stripping support; the types
 * are erased before execution. No randomness, no clock, no network.
 */
import assert from "node:assert/strict";

interface Product {
  id: string;
  name: string;
  price: number;
}

interface Timestamps {
  createdAt: string;
  updatedAt: string;
}

/** interface extends layers two shapes without copying their fields. */
interface AuditedProduct extends Product, Timestamps {
  auditNote: string;
}

/** The same composition written as an intersection type alias. */
type ProductWithTimestamps = Product & Timestamps;

/** A function type alias documents a callback signature. */
type Comparator = (a: number, b: number) => number;

/** A union type alias: only `type` can name a union. */
type OrderStatus = "pending" | "paid" | "shipped" | "cancelled";

/** A class contract checked at the class declaration by `implements`. */
interface Store {
  add(item: Product): void;
  find(id: string): Product | undefined;
  count(): number;
}

class _exercise_6_ProductStore implements Store {
  private items: Product[] = [];

  add(item: Product): void {
    this.items.push(item);
  }

  find(id: string): Product | undefined {
    return this.items.find((item) => item.id === id);
  }

  count(): number {
    return this.items.length;
  }
}

export function exercise_1(item: AuditedProduct): string {
  // EX_1 — an interface that extends two others carries every field.
  return `${item.id}|${item.name}|${item.price}|${item.createdAt}|${item.auditNote}`;
}

export function exercise_2(product: Product, timestamps: Timestamps): ProductWithTimestamps {
  // EX_2 — an intersection type alias composes two shapes into one.
  return { ...product, ...timestamps };
}

export function exercise_3(rates: Record<string, number>, code: string): string {
  // EX_3 — Record lookup; the key may be absent even though the type says number.
  if (!(code in rates)) {
    return `${code}: unknown`;
  }
  return `${code}: ${rates[code]}`;
}

export function exercise_4(compare: Comparator, values: number[]): number[] {
  // EX_4 — a function type alias as a parameter, applied to a copy of the array.
  return [...values].sort(compare);
}

export function exercise_5(status: OrderStatus): string {
  // EX_5 — a union type alias used as the key set of a Record.
  const labels: Record<OrderStatus, string> = {
    pending: "awaiting payment",
    paid: "ready to pack",
    shipped: "in transit",
    cancelled: "closed",
  };
  return labels[status];
}

export function exercise_6(products: Product[]): string[] {
  // EX_6 — a class implements Store; the caller only sees the interface.
  const store: Store = new _exercise_6_ProductStore();
  for (const product of products) {
    store.add(product);
  }
  const found = store.find("p2");
  return [
    `count=${store.count()}`,
    `p2=${found === undefined ? "missing" : found.name}`,
    `p9=${store.find("p9") === undefined ? "missing" : "found"}`,
  ];
}

function main(): void {
  const pen: AuditedProduct = {
    id: "p1",
    name: "Pen",
    price: 500,
    createdAt: "2024-01-05",
    updatedAt: "2024-01-06",
    auditNote: "checked",
  };
  const book: Product = { id: "p2", name: "Book", price: 1200 };

  const checks: Array<[string, () => void]> = [
    ["Exercise 1", () => {
      assert.equal(exercise_1(pen), "p1|Pen|500|2024-01-05|checked");
    }],
    ["Exercise 2", () => {
      const composed = exercise_2(book, { createdAt: "2024-02-01", updatedAt: "2024-02-02" });
      assert.deepEqual(composed, {
        id: "p2",
        name: "Book",
        price: 1200,
        createdAt: "2024-02-01",
        updatedAt: "2024-02-02",
      });
      assert.notEqual(composed, book);
    }],
    ["Exercise 3", () => {
      const rates = { USD: 2100, THB: 60 };
      assert.equal(exercise_3(rates, "USD"), "USD: 2100");
      assert.equal(exercise_3(rates, "THB"), "THB: 60");
      assert.equal(exercise_3(rates, "EUR"), "EUR: unknown");
      assert.equal(exercise_3({}, "MMK"), "MMK: unknown");
    }],
    ["Exercise 4", () => {
      const input = [3, 1, 2];
      assert.deepEqual(exercise_4((a, b) => a - b, input), [1, 2, 3]);
      assert.deepEqual(exercise_4((a, b) => b - a, input), [3, 2, 1]);
      assert.deepEqual(input, [3, 1, 2]);
      assert.deepEqual(exercise_4((a, b) => a - b, []), []);
    }],
    ["Exercise 5", () => {
      assert.equal(exercise_5("pending"), "awaiting payment");
      assert.equal(exercise_5("paid"), "ready to pack");
      assert.equal(exercise_5("shipped"), "in transit");
      assert.equal(exercise_5("cancelled"), "closed");
    }],
    ["Exercise 6", () => {
      assert.deepEqual(exercise_6([pen, book]), ["count=2", "p2=Book", "p9=missing"]);
      assert.deepEqual(exercise_6([pen]), ["count=1", "p2=missing", "p9=missing"]);
      assert.deepEqual(exercise_6([]), ["count=0", "p2=missing", "p9=missing"]);
    }],
  ];

  for (const [label, run] of checks) {
    run();
    console.log(`[PASS] ${label}`);
  }
  console.log(`[PASS] All ${checks.length}/${checks.length} exercises passed successfully.`);
}

main();
