// Module 03 — ES module library: math utilities (named exports)
export function sum(values) {
  return values.reduce((acc, v) => acc + v, 0);
}

export function mean(values) {
  if (values.length === 0) {
    return null;
  }
  return sum(values) / values.length;
}

export function round2(value) {
  return Math.round(value * 100) / 100;
}

export function clamp(value, min, max) {
  return Math.min(Math.max(value, min), max);
}
