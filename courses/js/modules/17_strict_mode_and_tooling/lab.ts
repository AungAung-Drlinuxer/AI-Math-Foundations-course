import assert from "node:assert/strict";

/**
 * Module 17 lab — strict-mode discipline and the tooling gate, as plain data.
 *
 * The exercises are strict-safe helpers: nothing is read before it is checked,
 * optional properties are handled explicitly, and dictionary lookups go through
 * `Object.hasOwn` so the `| null` return type stays honest. Exercise 6 also
 * carries a `@ts-expect-error` demonstration that `tsc --noEmit` validates.
 *
 * Run as a script to self-check all six:
 *     node modules/17_strict_mode_and_tooling/lab.ts
 *
 * No randomness, no clock, no filesystem, no network — the output is stable.
 */

export type StrictFlagName =
  | "alwaysStrict"
  | "strictNullChecks"
  | "strictBindCallApply"
  | "strictBuiltinIteratorReturn"
  | "strictFunctionTypes"
  | "strictPropertyInitialization"
  | "noImplicitAny"
  | "noImplicitThis"
  | "useUnknownInCatchVariables";

export type StrictConfig = {
  strict?: boolean;
  alwaysStrict?: boolean;
  strictNullChecks?: boolean;
  strictBindCallApply?: boolean;
  strictBuiltinIteratorReturn?: boolean;
  strictFunctionTypes?: boolean;
  strictPropertyInitialization?: boolean;
  noImplicitAny?: boolean;
  noImplicitThis?: boolean;
  useUnknownInCatchVariables?: boolean;
};

/** The strict-mode family in the order the official tsconfig reference lists it. */
const STRICT_FAMILY: readonly StrictFlagName[] = [
  "alwaysStrict",
  "strictNullChecks",
  "strictBindCallApply",
  "strictBuiltinIteratorReturn",
  "strictFunctionTypes",
  "strictPropertyInitialization",
  "noImplicitAny",
  "noImplicitThis",
  "useUnknownInCatchVariables",
];

export function exercise_1(name: string | null | undefined): string {
  // EX_1 — strictNullChecks: null and undefined are checked before any use.
  const trimmed = name?.trim() ?? "";
  return trimmed === "" ? "anonymous" : trimmed;
}

export function exercise_2(user: { name: string; nickname?: string | null; email?: string }): string {
  // EX_2 — optional and nullable properties: every read is guarded.
  const nickname = user.nickname?.trim() ?? "";
  if (nickname !== "") return nickname;
  const email = user.email?.trim() ?? "";
  if (email !== "") return email;
  return user.name;
}

export function exercise_3(
  table: Record<string, { title: string; views: number }>,
  key: string,
): { title: string; views: number } | null {
  // EX_3 — a dictionary lookup that admits it can miss: guard, then read.
  if (!Object.hasOwn(table, key)) return null;
  return table[key];
}

export function exercise_4(value: string | number | null, fallback: number): number {
  // EX_4 — narrow the union one branch at a time; never read before the check.
  if (value === null) return fallback;
  if (typeof value === "number") return Number.isFinite(value) ? value : fallback;
  const trimmed = value.trim();
  if (trimmed === "") return fallback;
  const parsed = Number(trimmed);
  return Number.isFinite(parsed) ? parsed : fallback;
}

export function exercise_5(config: StrictConfig): string[] {
  // EX_5 — strict: true enables the whole family; an explicit flag overrides it.
  const base = config.strict ?? true;
  const enabled: string[] = [];
  for (const flag of STRICT_FAMILY) {
    const explicit = config[flag];
    if ((explicit ?? base) === true) enabled.push(flag);
  }
  return enabled;
}

export function exercise_6(error: unknown): string {
  // EX_6 — unknown values (including catch variables) must be narrowed first.
  // The arrow below is never called: it only records the error tsc reports.
  const _rejected = (value: unknown): string => {
    // @ts-expect-error — value is unknown: .message needs an instanceof guard
    return value.message;
  };
  void _rejected;
  if (error instanceof Error) return `Error: ${error.message}`;
  if (typeof error === "string") return `Thrown: ${error}`;
  if (typeof error === "number" || typeof error === "boolean") return `Thrown: ${String(error)}`;
  return "Thrown: unknown value";
}

function main(): void {
  const checks: Array<[string, () => void]> = [
    ["Exercise 1", () => {
      assert.equal(exercise_1(null), "anonymous");
      assert.equal(exercise_1(undefined), "anonymous");
      assert.equal(exercise_1(""), "anonymous");
      assert.equal(exercise_1("   "), "anonymous");
      assert.equal(exercise_1("  Ada  "), "Ada");
      assert.equal(exercise_1("Bo"), "Bo");
    }],
    ["Exercise 2", () => {
      assert.equal(exercise_2({ name: "Ada" }), "Ada");
      assert.equal(exercise_2({ name: "Ada", nickname: "Addy" }), "Addy");
      assert.equal(exercise_2({ name: "Ada", nickname: "  Addy " }), "Addy");
      assert.equal(exercise_2({ name: "Ada", nickname: "  ", email: "ada@example.com" }), "ada@example.com");
      assert.equal(exercise_2({ name: "Ada", nickname: null, email: "ada@example.com" }), "ada@example.com");
      assert.equal(exercise_2({ name: "Ada", nickname: null }), "Ada");
      assert.equal(exercise_2({ name: "Ada", email: "   " }), "Ada");
    }],
    ["Exercise 3", () => {
      const table: Record<string, { title: string; views: number }> = {
        home: { title: "Home", views: 5 },
        about: { title: "About", views: 2 },
      };
      assert.deepEqual(exercise_3(table, "home"), { title: "Home", views: 5 });
      assert.deepEqual(exercise_3(table, "about"), { title: "About", views: 2 });
      assert.equal(exercise_3(table, "missing"), null);
      assert.equal(exercise_3(table, "toString"), null);
      assert.equal(exercise_3(table, ""), null);
    }],
    ["Exercise 4", () => {
      assert.equal(exercise_4(null, 10), 10);
      assert.equal(exercise_4(42, 10), 42);
      assert.equal(exercise_4("42", 10), 42);
      assert.equal(exercise_4(" 3.5 ", 10), 3.5);
      assert.equal(exercise_4("abc", 10), 10);
      assert.equal(exercise_4("", 10), 10);
      assert.equal(exercise_4(Number.NaN, 10), 10);
      assert.equal(exercise_4(Number.POSITIVE_INFINITY, 10), 10);
    }],
    ["Exercise 5", () => {
      assert.deepEqual(exercise_5({}), [
        "alwaysStrict",
        "strictNullChecks",
        "strictBindCallApply",
        "strictBuiltinIteratorReturn",
        "strictFunctionTypes",
        "strictPropertyInitialization",
        "noImplicitAny",
        "noImplicitThis",
        "useUnknownInCatchVariables",
      ]);
      assert.deepEqual(exercise_5({ strict: true }), exercise_5({}));
      assert.deepEqual(exercise_5({ strict: false }), []);
      assert.deepEqual(exercise_5({ strict: true, strictNullChecks: false }), [
        "alwaysStrict",
        "strictBindCallApply",
        "strictBuiltinIteratorReturn",
        "strictFunctionTypes",
        "strictPropertyInitialization",
        "noImplicitAny",
        "noImplicitThis",
        "useUnknownInCatchVariables",
      ]);
      assert.deepEqual(exercise_5({ strict: false, noImplicitAny: true }), ["noImplicitAny"]);
      assert.deepEqual(exercise_5({ strict: false, strictNullChecks: true, strictFunctionTypes: true }), [
        "strictNullChecks",
        "strictFunctionTypes",
      ]);
      assert.deepEqual(exercise_5({ strict: true, alwaysStrict: false, useUnknownInCatchVariables: false }), [
        "strictNullChecks",
        "strictBindCallApply",
        "strictBuiltinIteratorReturn",
        "strictFunctionTypes",
        "strictPropertyInitialization",
        "noImplicitAny",
        "noImplicitThis",
      ]);
    }],
    ["Exercise 6", () => {
      assert.equal(exercise_6(new Error("boom")), "Error: boom");
      assert.equal(exercise_6("boom"), "Thrown: boom");
      assert.equal(exercise_6(404), "Thrown: 404");
      assert.equal(exercise_6(true), "Thrown: true");
      assert.equal(exercise_6({ code: 1 }), "Thrown: unknown value");
      assert.equal(exercise_6(null), "Thrown: unknown value");
      assert.equal(exercise_6(new TypeError("bad type")), "Error: bad type");
    }],
  ];

  for (const [label, run] of checks) {
    run();
    console.log(`[PASS] ${label}`);
  }
  console.log(`[PASS] All ${checks.length}/${checks.length} exercises passed successfully.`);
}

main();
