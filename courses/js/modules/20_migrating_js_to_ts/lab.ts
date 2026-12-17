import assert from "node:assert/strict";
/**
 * Module 20 lab — migrating JavaScript to TypeScript.
 *
 * Every exercise is a plain function so it can be imported and tested.
 * Run as a script to self-check all six exercises:
 *     node modules/20_migrating_js_to_ts/lab.ts
 *
 * Each function models one step of the migration: wrap untyped data at a typed
 * boundary, replace JSDoc comments with real types plus runtime guards, order
 * file renames by dependency, replace `any` with `unknown` plus narrowing, and
 * classify the tsconfig stage. No randomness, no clock, no network.
 */

export function exercise_1(row: Record<string, unknown>): string {
  // EX_1 — the typed boundary: an unknown field is narrowed before it is shown.
  const name = row["name"];
  return typeof name === "string" && name.length > 0 ? `User: ${name}` : "User: unknown";
}

export type LegacyItem = { id: unknown; tags?: unknown };
export type Item = { id: number; tags: string[] };

function _exercise_2_normalize(input: LegacyItem): Item {
  const id = typeof input.id === "number" ? input.id : 0;
  const tags = Array.isArray(input.tags)
    ? input.tags.filter((tag): tag is string => typeof tag === "string")
    : [];
  return { id, tags };
}

export function exercise_2(input: { id: unknown; tags?: unknown }): string {
  // EX_2 — the JSDoc shape becomes a real type, and the guard runs once here.
  const item = _exercise_2_normalize(input);
  const base = `#${item.id} tags=${item.tags.length}`;
  return item.tags.length > 0 ? `${base} ${item.tags.join("+")}` : base;
}

export function exercise_3(deps: Record<string, string[]>): string[] {
  // EX_3 — rename dependencies before the modules that import them.
  const names = Object.keys(deps).sort();
  const done: string[] = [];
  while (done.length < names.length) {
    let progressed = false;
    for (const name of names) {
      if (done.includes(name)) continue;
      const needs = deps[name] ?? [];
      if (needs.every((need) => done.includes(need))) {
        done.push(name);
        progressed = true;
      }
    }
    if (!progressed) break;
  }
  return done;
}

export function exercise_4(value: unknown): number {
  // EX_4 — the legacy `any` parameter becomes `unknown` plus explicit checks.
  if (typeof value === "number") return value;
  if (typeof value === "string") {
    const parsed = Number(value.trim());
    return Number.isFinite(parsed) ? parsed : 0;
  }
  return 0;
}

export function exercise_5(rows: unknown[]): string {
  // EX_5 — legacy rows arrive as unknown; only narrow records survive.
  const names: string[] = [];
  for (const row of rows) {
    if (typeof row !== "object" || row === null) continue;
    const value = (row as Record<string, unknown>)["name"];
    if (typeof value === "string" && value.length > 0) names.push(value);
  }
  return `${names.join(", ")} (${names.length}/${rows.length})`.trim();
}

export type CompilerFlags = { allowJs?: boolean; checkJs?: boolean; strict?: boolean };

export function exercise_6(flags: { allowJs?: boolean; checkJs?: boolean; strict?: boolean }): string {
  // EX_6 — classify the migration stage from the tsconfig flags.
  if (flags.allowJs !== true) return "stage 0: js excluded";
  if (flags.checkJs !== true) return "stage 1: allowJs";
  if (flags.strict !== true) return "stage 2: checkJs";
  return "stage 3: strict";
}

function main(): void {
  const checks: Array<[string, () => void]> = [
    ["Exercise 1", () => {
      assert.equal(exercise_1({ id: 1, name: "Ada" }), "User: Ada");
      assert.equal(exercise_1({ id: 1, name: "" }), "User: unknown");
      assert.equal(exercise_1({ id: 1, name: 42 }), "User: unknown");
      assert.equal(exercise_1({}), "User: unknown");
    }],
    ["Exercise 2", () => {
      assert.equal(exercise_2({ id: 7, tags: ["ts", 5, "zod"] }), "#7 tags=2 ts+zod");
      assert.equal(exercise_2({ id: "7" }), "#0 tags=0");
      assert.equal(exercise_2({ id: 3, tags: "ts" }), "#3 tags=0");
      assert.equal(exercise_2({ id: 5, tags: [] }), "#5 tags=0");
    }],
    ["Exercise 3", () => {
      const graph = {
        "ui/app": ["ui/button"],
        "ui/button": ["shared/format"],
        "shared/format": [],
        "api/client": ["shared/format"],
      };
      assert.deepEqual(exercise_3(graph), ["shared/format", "ui/button", "api/client", "ui/app"]);
      assert.deepEqual(exercise_3({ b: ["a"], a: [] }), ["a", "b"]);
      assert.deepEqual(exercise_3({ a: ["b"], b: ["a"] }), []);
      assert.deepEqual(exercise_3({}), []);
    }],
    ["Exercise 4", () => {
      assert.equal(exercise_4(42), 42);
      assert.equal(exercise_4(" 17 "), 17);
      assert.equal(exercise_4("abc"), 0);
      assert.equal(exercise_4(null), 0);
      assert.equal(exercise_4(["3"]), 0);
      assert.equal(exercise_4(true), 0);
      assert.equal(exercise_4(""), 0);
    }],
    ["Exercise 5", () => {
      assert.equal(exercise_5([{ name: "Ada" }, { name: "Bo" }, { name: "" }, null, { id: 3 }]), "Ada, Bo (2/5)");
      assert.equal(exercise_5([]), "(0/0)");
      assert.equal(exercise_5([{ name: 1 }, "Ada"]), "(0/2)");
    }],
    ["Exercise 6", () => {
      assert.equal(exercise_6({}), "stage 0: js excluded");
      assert.equal(exercise_6({ allowJs: true }), "stage 1: allowJs");
      assert.equal(exercise_6({ allowJs: true, strict: true }), "stage 1: allowJs");
      assert.equal(exercise_6({ allowJs: true, checkJs: true }), "stage 2: checkJs");
      assert.equal(exercise_6({ allowJs: true, checkJs: true, strict: true }), "stage 3: strict");
      assert.equal(exercise_6({ checkJs: true }), "stage 0: js excluded");
    }],
  ];

  for (const [label, run] of checks) {
    run();
    console.log(`[PASS] ${label}`);
  }
  console.log(`[PASS] All ${checks.length}/${checks.length} exercises passed successfully.`);
}

main();
