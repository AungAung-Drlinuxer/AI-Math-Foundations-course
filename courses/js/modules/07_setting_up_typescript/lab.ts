import assert from "node:assert/strict";
/**
 * Module 07 lab — setting up TypeScript: reading a tsconfig-like project config.
 *
 * Every exercise is a plain function so it can be imported and tested.
 * Run as a script to self-check all six exercises:
 *     node modules/07_setting_up_typescript/lab.ts
 *
 * The lab models the parts of a tsconfig.json that decide which files take part
 * and where emitted JavaScript lands. Paths are POSIX-style strings, so the
 * output is identical on every platform. No randomness, no clock, no network.
 */

export type CompilerOptions = {
  target?: string;
  module?: string;
  strict?: boolean;
  noEmit?: boolean;
  sourceMap?: boolean;
  outDir?: string;
  rootDir?: string;
};

export type ProjectConfig = {
  include: string[];
  exclude?: string[];
  compilerOptions?: CompilerOptions;
};

export const NOT_EMITTED = "(not emitted)";

export function exercise_1(path: string, pattern: string): boolean {
  // EX_1 — `include` entries are globs: `**` spans folders, `*` stays in one.
  return _exercise_1_match(path.split("/"), pattern.split("/"));
}

function _exercise_1_match(parts: readonly string[], pattern: readonly string[]): boolean {
  if (pattern.length === 0) return parts.length === 0;
  const head = pattern[0];
  const rest = pattern.slice(1);
  if (head === "**") {
    if (_exercise_1_match(parts, rest)) return true;
    if (parts.length === 0) return false;
    return _exercise_1_match(parts.slice(1), pattern);
  }
  if (parts.length === 0) return false;
  if (!_exercise_1_segment(parts[0], head)) return false;
  return _exercise_1_match(parts.slice(1), rest);
}

function _exercise_1_segment(name: string, pattern: string): boolean {
  if (!pattern.includes("*")) return name === pattern;
  const pieces = pattern.split("*").map((piece) => piece.replace(/[.*+?^${}()|[\]\\]/g, "\\$&"));
  return new RegExp(`^${pieces.join("[^/]*")}$`).test(name);
}

export function exercise_2(config: ProjectConfig, files: readonly string[]): string[] {
  // EX_2 — include first, then exclude; the result is sorted and never mutated.
  const include = config.include;
  const exclude = config.exclude ?? [];
  return files
    .filter((file) => include.some((pattern) => exercise_1(file, pattern)))
    .filter((file) => !exclude.some((pattern) => exercise_1(file, pattern)))
    .slice()
    .sort();
}

export function exercise_3(config: ProjectConfig, file: string): string {
  // EX_3 — tsc mirrors the source tree under outDir and swaps .ts for .js.
  const options = config.compilerOptions ?? {};
  if (options.noEmit === true) return NOT_EMITTED;
  const rootDir = options.rootDir ?? ".";
  const outDir = (options.outDir ?? "dist").replace(/\/+$/, "");
  const relative =
    rootDir === "." || rootDir === "" || !file.startsWith(`${rootDir}/`)
      ? file
      : file.slice(rootDir.length + 1);
  return `${outDir}/${relative.replace(/\.ts$/, ".js")}`;
}

export function exercise_4(config: ProjectConfig, file: string): string | null {
  // EX_4 — with sourceMap on, tsc writes a .js.map next to every emitted .js.
  const options = config.compilerOptions ?? {};
  if (options.sourceMap !== true) return null;
  if (options.noEmit === true) return null;
  return `${exercise_3(config, file)}.map`;
}

export function exercise_5(base: ProjectConfig, child: ProjectConfig): ProjectConfig {
  // EX_5 — `extends`: compilerOptions merge key by key, top-level fields replace.
  const merged: CompilerOptions = {
    ...(base.compilerOptions ?? {}),
    ...(child.compilerOptions ?? {}),
  };
  const exclude = child.exclude ?? base.exclude;
  return {
    include: child.include.length > 0 ? [...child.include] : [...base.include],
    ...(exclude === undefined ? {} : { exclude: [...exclude] }),
    compilerOptions: merged,
  };
}

export function exercise_6(config: ProjectConfig): string[] {
  // EX_6 — a small lint pass over the config; the order of codes is fixed.
  const problems: string[] = [];
  const options = config.compilerOptions ?? {};
  if (config.include.length === 0) problems.push("missing-include");
  if (options.outDir !== undefined && options.outDir === options.rootDir) {
    problems.push("outDir-equals-rootDir");
  }
  if (options.sourceMap === true && options.noEmit === true) {
    problems.push("sourceMap-with-noEmit");
  }
  if (options.strict !== true) problems.push("strict-disabled");
  return problems;
}

function main(): void {
  const emitConfig: ProjectConfig = {
    include: ["src/**/*.ts"],
    exclude: ["**/*.test.ts"],
    compilerOptions: { rootDir: "src", outDir: "dist", strict: true, sourceMap: true },
  };
  const quietConfig: ProjectConfig = {
    include: ["src/**/*.ts"],
    compilerOptions: { rootDir: "src", outDir: "dist", strict: true, noEmit: true },
  };

  const checks: Array<[string, () => void]> = [
    ["Exercise 1", () => {
      assert.equal(exercise_1("src/index.ts", "src/**/*.ts"), true);
      assert.equal(exercise_1("src/lib/parse.ts", "src/**/*.ts"), true);
      assert.equal(exercise_1("src/index.js", "src/**/*.ts"), false);
      assert.equal(exercise_1("test/index.ts", "src/**/*.ts"), false);
      assert.equal(exercise_1("index.ts", "*.ts"), true);
      assert.equal(exercise_1("src/index.ts", "*.ts"), false);
      assert.equal(exercise_1("src/index.ts", "src/*.ts"), true);
      assert.equal(exercise_1("src/lib/parse.ts", "src/*.ts"), false);
      assert.equal(exercise_1("src/index.ts", "src/index.ts"), true);
    }],
    ["Exercise 2", () => {
      const files = [
        "src/index.ts",
        "src/main.ts",
        "src/util.test.ts",
        "src/lib/parse.ts",
        "src/lib/parse.test.ts",
        "dist/index.js",
        "README.md",
      ];
      assert.deepEqual(exercise_2(emitConfig, files), [
        "src/index.ts",
        "src/lib/parse.ts",
        "src/main.ts",
      ]);
      assert.deepEqual(exercise_2({ include: ["src/**/*.ts"] }, files), [
        "src/index.ts",
        "src/lib/parse.test.ts",
        "src/lib/parse.ts",
        "src/main.ts",
        "src/util.test.ts",
      ]);
      assert.deepEqual(exercise_2(emitConfig, []), []);
    }],
    ["Exercise 3", () => {
      assert.equal(exercise_3(emitConfig, "src/index.ts"), "dist/index.js");
      assert.equal(exercise_3(emitConfig, "src/lib/parse.ts"), "dist/lib/parse.js");
      assert.equal(exercise_3(quietConfig, "src/index.ts"), NOT_EMITTED);
      assert.equal(
        exercise_3({ include: ["**/*.ts"], compilerOptions: { outDir: "build/" } }, "index.ts"),
        "build/index.js",
      );
    }],
    ["Exercise 4", () => {
      assert.equal(exercise_4(emitConfig, "src/index.ts"), "dist/index.js.map");
      assert.equal(
        exercise_4(
          { include: ["src/**/*.ts"], compilerOptions: { rootDir: "src", outDir: "dist" } },
          "src/index.ts",
        ),
        null,
      );
      const quietWithMap: ProjectConfig = {
        include: ["src/**/*.ts"],
        compilerOptions: { rootDir: "src", outDir: "dist", sourceMap: true, noEmit: true },
      };
      assert.equal(exercise_4(quietWithMap, "src/index.ts"), null);
    }],
    ["Exercise 5", () => {
      const base: ProjectConfig = {
        include: ["src/**/*.ts"],
        exclude: ["**/*.test.ts"],
        compilerOptions: { strict: true, target: "ES2022", noEmit: true },
      };
      const child: ProjectConfig = {
        include: ["app/**/*.ts"],
        compilerOptions: { noEmit: false, outDir: "dist" },
      };
      assert.deepEqual(exercise_5(base, child), {
        include: ["app/**/*.ts"],
        exclude: ["**/*.test.ts"],
        compilerOptions: { strict: true, target: "ES2022", noEmit: false, outDir: "dist" },
      });
      assert.deepEqual(exercise_5(base, { include: [] }), base);
    }],
    ["Exercise 6", () => {
      assert.deepEqual(exercise_6(emitConfig), []);
      assert.deepEqual(exercise_6({ include: [] }), ["missing-include", "strict-disabled"]);
      assert.deepEqual(
        exercise_6({
          include: ["src/**/*.ts"],
          compilerOptions: {
            rootDir: "src",
            outDir: "src",
            strict: true,
            sourceMap: true,
            noEmit: true,
          },
        }),
        ["outDir-equals-rootDir", "sourceMap-with-noEmit"],
      );
    }],
  ];

  for (const [label, run] of checks) {
    run();
    console.log(`[PASS] ${label}`);
  }
  console.log(`[PASS] All ${checks.length}/${checks.length} exercises passed successfully.`);
}

main();
