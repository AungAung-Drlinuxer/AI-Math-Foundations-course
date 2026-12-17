import assert from "node:assert/strict";
import { z } from "zod";
/**
 * Module 19 lab — runtime validation with Zod.
 *
 * Every exercise is a plain function so it can be imported and tested.
 * Run as a script to self-check all six exercises:
 *     node modules/19_runtime_validation_zod/lab.ts
 *
 * Zod 4 lives in shared/node_modules, symlinked into this module. The schemas below are the single
 * source of truth: the static types come from z.infer, the runtime checks come
 * from safeParse. No randomness, no clock, no network.
 */

export const UserSchema = z.object({
  id: z.number().int().positive(),
  name: z.string().min(1),
  role: z.enum(["admin", "member", "guest"]),
  nickname: z.string().optional(),
});

export type User = z.infer<typeof UserSchema>;

export function exercise_1(input: unknown): string {
  // EX_1 — safeParse never throws; branch on result.success.
  const result = UserSchema.safeParse(input);
  if (result.success) return `valid: ${result.data.name}`;
  const issue = result.error.issues[0];
  if (issue === undefined) return "invalid: shape";
  const path = issue.path.length > 0 ? issue.path.join(".") : "shape";
  return `invalid: ${path}.${issue.code}`;
}

export function exercise_2(input: unknown): string[] {
  // EX_2 — every issue carries a path; collect them all instead of the first one.
  const result = UserSchema.safeParse(input);
  if (result.success) return [];
  return result.error.issues.map((issue) =>
    issue.path.length > 0 ? issue.path.join(".") : "shape",
  );
}

const ProfileSchema = z.object({
  profile: z.object({ name: z.string().min(1) }).optional(),
});

export function exercise_3(input: unknown): string {
  // EX_3 — nested optional field: absent is valid, present-but-empty is not.
  const result = ProfileSchema.safeParse(input);
  if (!result.success) return "invalid";
  return result.data.profile?.name ?? "anonymous";
}

const RoleSchema = z.enum(["admin", "member", "guest"]);

export function exercise_4(input: unknown): string {
  // EX_4 — z.enum rejects any value outside the literal union.
  const result = RoleSchema.safeParse(input);
  return result.success ? `role: ${result.data}` : "role: invalid";
}

const QuerySchema = z.object({
  page: z.coerce.number().int().min(1).default(1),
  q: z.string().trim().default(""),
});

export function exercise_5(input: unknown): string {
  // EX_5 — defaults fill missing keys, trim cleans the string, coerce reads "2" as 2.
  const result = QuerySchema.safeParse(input);
  if (!result.success) return "invalid query";
  return `q=${result.data.q}&page=${result.data.page}`;
}

const OrderSchema = z.strictObject({
  sku: z.string().min(3),
  qty: z.number().int().positive(),
  discount: z.number().min(0).max(1).optional(),
});

export function exercise_6(input: unknown): string {
  // EX_6 — strictObject rejects unknown keys instead of stripping them.
  const result = OrderSchema.safeParse(input);
  if (result.success) {
    const discount = result.data.discount ?? 0;
    return `${result.data.sku} x${result.data.qty} (discount ${discount})`;
  }
  const issue = result.error.issues[0];
  if (issue === undefined) return "invalid: shape.unknown";
  const path = issue.path.length > 0 ? issue.path.join(".") : "shape";
  return `invalid: ${path}.${issue.code}`;
}

function main(): void {
  const checks: Array<[string, () => void]> = [
    ["Exercise 1", () => {
      assert.equal(exercise_1({ id: 1, name: "Ada", role: "admin" }), "valid: Ada");
      assert.equal(exercise_1({ id: 0, name: "", role: "boss" }), "invalid: id.too_small");
      assert.equal(exercise_1({ id: "1", name: "Ada", role: "admin" }), "invalid: id.invalid_type");
      assert.equal(exercise_1({ id: 1, name: "Ada", role: "boss" }), "invalid: role.invalid_value");
    }],
    ["Exercise 2", () => {
      assert.deepEqual(exercise_2({ id: 1, name: "Ada", role: "member" }), []);
      assert.deepEqual(exercise_2({}), ["id", "name", "role"]);
      assert.deepEqual(exercise_2({ id: 1, name: "", role: "boss" }), ["name", "role"]);
    }],
    ["Exercise 3", () => {
      assert.equal(exercise_3({}), "anonymous");
      assert.equal(exercise_3({ profile: { name: "Ada" } }), "Ada");
      assert.equal(exercise_3({ profile: { name: "" } }), "invalid");
      assert.equal(exercise_3({ profile: {} }), "invalid");
      assert.equal(exercise_3({ profile: null }), "invalid");
    }],
    ["Exercise 4", () => {
      assert.equal(exercise_4("admin"), "role: admin");
      assert.equal(exercise_4("guest"), "role: guest");
      assert.equal(exercise_4("boss"), "role: invalid");
      assert.equal(exercise_4(1), "role: invalid");
      assert.equal(exercise_4(undefined), "role: invalid");
    }],
    ["Exercise 5", () => {
      assert.equal(exercise_5({}), "q=&page=1");
      assert.equal(exercise_5({ page: "2", q: "  ada  " }), "q=ada&page=2");
      assert.equal(exercise_5({ page: "0" }), "invalid query");
      assert.equal(exercise_5({ page: "abc" }), "invalid query");
      assert.equal(exercise_5({ q: 5 }), "invalid query");
    }],
    ["Exercise 6", () => {
      assert.equal(exercise_6({ sku: "ABC-1", qty: 2 }), "ABC-1 x2 (discount 0)");
      assert.equal(exercise_6({ sku: "ABC-1", qty: 2, discount: 0.1 }), "ABC-1 x2 (discount 0.1)");
      assert.equal(exercise_6({ sku: "ABC-1", qty: 2, extra: true }), "invalid: shape.unrecognized_keys");
      assert.equal(exercise_6({ sku: "AB", qty: 2 }), "invalid: sku.too_small");
      assert.equal(exercise_6({ sku: "ABC-1", qty: 0 }), "invalid: qty.too_small");
    }],
  ];

  for (const [label, run] of checks) {
    run();
    console.log(`[PASS] ${label}`);
  }
  console.log(`[PASS] All ${checks.length}/${checks.length} exercises passed successfully.`);
}

main();
