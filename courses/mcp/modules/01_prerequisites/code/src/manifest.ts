// Module 01 — package.json / tsconfig.json ကို ဖတ်၍ dependency နှင့် compiler option စစ်ခြင်း
// Run: npx tsx src/manifest.ts
import { readFileSync } from "node:fs";
import { fileURLToPath } from "node:url";
import { dirname, join } from "node:path";

const codeDir = dirname(dirname(fileURLToPath(import.meta.url))); // .../code

interface PackageJson {
  name: string;
  type: string;
  scripts: Record<string, string>;
  dependencies: Record<string, string>;
  devDependencies: Record<string, string>;
}

interface TsConfig {
  compilerOptions: Record<string, unknown>;
  include: string[];
}

const pkg = JSON.parse(readFileSync(join(codeDir, "package.json"), "utf8")) as PackageJson;
const tsc = JSON.parse(readFileSync(join(codeDir, "tsconfig.json"), "utf8")) as TsConfig;

console.log(`PKG: ${pkg.name} (type=${pkg.type})`);
for (const [name, version] of Object.entries(pkg.dependencies)) {
  console.log(`DEP: ${name}@${version}`);
}
console.log(`SCRIPTS: ${Object.keys(pkg.scripts).join(", ")}`);
console.log(`TSCONFIG: module=${tsc.compilerOptions.module}, strict=${tsc.compilerOptions.strict}, noEmit=${tsc.compilerOptions.noEmit}`);
console.log(`INCLUDE: ${tsc.include.join(", ")}`);

// TypeScript ၏ type system — interface + union + generic နမူနာ
interface ToolResult {
  ok: boolean;
  value: number | string; // union type
}

function firstItem<T>(items: T[]): T | undefined {
  return items[0];
}

const result: ToolResult = { ok: true, value: 7 };
console.log(`TS-TYPES: ok=${result.ok}, value=${result.value}, first=${firstItem(["a", "b"])}`);
console.log("MANIFEST-OK");