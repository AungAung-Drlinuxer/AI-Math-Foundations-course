// Module 01 — Runtime validation with typeof (a small preview of zod's job).
export function validateNumber(value, name) {
  if (typeof value !== "number") {
    throw new TypeError(`${name} must be a number, got ${typeof value}`);
  }
  if (Number.isNaN(value)) {
    throw new TypeError(`${name} must not be NaN`);
  }
  return value;
}
