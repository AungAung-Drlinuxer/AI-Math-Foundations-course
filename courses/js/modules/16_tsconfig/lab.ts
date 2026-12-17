import assert from "node:assert/strict";

/**
 * Module 16 lab — tsconfig and compiler options, modelled as plain data.
 *
 * The exercises treat a tsconfig as an ordinary object: an `extends` chain is an
 * array ordered base → child, compiler options merge shallowly, and `include` /
 * `exclude` / `files` are glob arrays. Run as a script to self-check all six:
 *     node modules/16_tsconfig/lab.ts
 *
 * No randomness, no clock, no filesystem, no network — the output is stable.
 */

export type CompilerOptions = {
  target?: string;
  module?: string;
  moduleResolution?: string;
  strict?: boolean;
  noEmit?: boolean;
  declaration?: boolean;
  emitDeclarationOnly?: boolean;
  skipLibCheck?: boolean;
  allowImportingTsExtensions?: boolean;
  outDir?: string;
  rootDir?: string;
  baseUrl?: string;
  paths?: Record<string, string[]>;
};

export type TsConfig = {
  extends?: string;
  compilerOptions?: CompilerOptions;
  include?: string[];
  exclude?: string[];
  files?: string[];
};

export type FileSelection = {
  include: string[];
  exclude: string[];
  files: string[];
};

/** tsc's default `exclude` list when the config does not specify one. */
const DEFAULT_EXCLUDE: readonly string[] = ["node_modules", "bower_components", "jspm_packages"];

function _exercise_1_defined(options: CompilerOptions): CompilerOptions {
  const result: CompilerOptions = {};
  for (const [key, value] of Object.entries(options)) {
    if (value !== undefined) {
      Object.assign(result, { [key]: value });
    }
  }
  return result;
}

export function exercise_1(configs: TsConfig[]): CompilerOptions {
  // EX_1 — shallow merge of compilerOptions along the extends chain; later wins.
  const merged: CompilerOptions = {};
  for (const config of configs) {
    if (config.compilerOptions === undefined) continue;
    Object.assign(merged, _exercise_1_defined(config.compilerOptions));
  }
  return merged;
}

function _exercise_2_cleanPath(value: string): string {
  let clean = value.trim().replace(/\/+/g, "/");
  while (clean.startsWith("./")) clean = clean.slice(2);
  while (clean.endsWith("/")) clean = clean.slice(0, -1);
  return clean;
}

export function exercise_2(configs: TsConfig[]): FileSelection {
  // EX_2 — top-level arrays replace (not concat), then defaults fill the gaps.
  let include: string[] | undefined;
  let exclude: string[] | undefined;
  let files: string[] | undefined;
  for (const config of configs) {
    if (config.include !== undefined) include = [...config.include];
    if (config.exclude !== undefined) exclude = [...config.exclude];
    if (config.files !== undefined) files = [...config.files];
  }

  const effectiveFiles = files ?? [];
  const effectiveInclude = include ?? (files !== undefined ? [] : ["**/*"]);

  let effectiveExclude: string[];
  if (exclude !== undefined) {
    effectiveExclude = exclude;
  } else {
    effectiveExclude = [...DEFAULT_EXCLUDE];
    const outDir = exercise_1(configs).outDir;
    if (outDir !== undefined) {
      const cleaned = _exercise_2_cleanPath(outDir);
      if (cleaned !== "") effectiveExclude.push(cleaned);
    }
  }

  return { include: effectiveInclude, exclude: effectiveExclude, files: effectiveFiles };
}

const _GLOB_SPECIAL = /[.+^${}()|[\]\\]/g;

function _exercise_3_toRegExp(pattern: string): RegExp {
  let source = "^";
  for (let i = 0; i < pattern.length; i++) {
    const ch = pattern[i];
    if (ch === "*") {
      if (pattern[i + 1] === "*") {
        i++;
        if (pattern[i + 1] === "/") {
          // `**/` matches zero or more whole path segments.
          i++;
          source += "(?:[^/]+/)*";
        } else {
          source += ".*";
        }
      } else {
        source += "[^/]*";
      }
    } else if (ch === "?") {
      source += "[^/]";
    } else {
      source += ch.replace(_GLOB_SPECIAL, "\\$&");
    }
  }
  return new RegExp(source + "$");
}

export function exercise_3(pattern: string, filePath: string): boolean {
  // EX_3 — `**`, `*`, `?` glob matching; a bare directory name covers its subtree.
  const cleanPattern = _exercise_2_cleanPath(pattern);
  const cleanPath = _exercise_2_cleanPath(filePath);
  if (!/[*?]/.test(cleanPattern)) {
    return cleanPath === cleanPattern || cleanPath.startsWith(cleanPattern + "/");
  }
  return _exercise_3_toRegExp(cleanPattern).test(cleanPath);
}

export function exercise_4(config: TsConfig, filePath: string): boolean {
  // EX_4 — `files` wins, then include must match and no exclude may match.
  const path = _exercise_2_cleanPath(filePath);
  const selection = exercise_2([config]);
  const explicit = selection.files.some((entry) => _exercise_2_cleanPath(entry) === path);
  if (explicit) return true;
  if (selection.include.length === 0) return false;
  const included = selection.include.some((pattern) => exercise_3(pattern, path));
  if (!included) return false;
  return !selection.exclude.some((pattern) => exercise_3(pattern, path));
}

function _exercise_5_acceptsBundler(moduleName: string): boolean {
  if (moduleName === "preserve" || moduleName === "commonjs" || moduleName === "es6") return true;
  return /^es(201[5-9]|202\d|next)$/.test(moduleName);
}

function _exercise_5_hasNonRelativeTarget(paths: Record<string, string[]>): boolean {
  for (const targets of Object.values(paths)) {
    for (const target of targets) {
      if (!target.startsWith("./") && !target.startsWith("../")) return true;
    }
  }
  return false;
}

export function exercise_5(options: CompilerOptions): string[] {
  // EX_5 — the option conflicts tsc reports, in a fixed order.
  const issues: string[] = [];
  const target = options.target?.toLowerCase();
  const moduleName = options.module?.toLowerCase();
  const resolution = options.moduleResolution?.toLowerCase();

  if (target === "es5") {
    issues.push("target-removed");
  }
  if (options.baseUrl !== undefined) {
    issues.push("base-url-removed");
  }
  if (options.paths !== undefined && _exercise_5_hasNonRelativeTarget(options.paths)) {
    issues.push("paths-target-not-relative");
  }
  if (options.emitDeclarationOnly === true && options.declaration !== true) {
    issues.push("emit-declaration-only-requires-declaration");
  }
  if (
    options.allowImportingTsExtensions === true &&
    options.noEmit !== true &&
    options.emitDeclarationOnly !== true
  ) {
    issues.push("allow-importing-ts-extensions-requires-noemit");
  }
  if (resolution === "bundler" && moduleName !== undefined && !_exercise_5_acceptsBundler(moduleName)) {
    issues.push("bundler-requires-compatible-module");
  }
  if (moduleName === "nodenext" && resolution !== undefined && resolution !== "nodenext") {
    issues.push("nodenext-module-requires-nodenext-resolution");
  }
  if (resolution === "nodenext" && moduleName !== undefined && moduleName !== "nodenext") {
    issues.push("nodenext-resolution-requires-nodenext-module");
  }
  return issues;
}

function _exercise_6_match(pattern: string, specifier: string): string | null {
  const star = pattern.indexOf("*");
  if (star === -1) return specifier === pattern ? "" : null;
  const prefix = pattern.slice(0, star);
  const suffix = pattern.slice(star + 1);
  if (!specifier.startsWith(prefix) || !specifier.endsWith(suffix)) return null;
  if (specifier.length < prefix.length + suffix.length) return null;
  return specifier.slice(prefix.length, specifier.length - suffix.length);
}

export function exercise_6(options: CompilerOptions, specifier: string): string | null {
  // EX_6 — resolve a specifier through `paths`; targets are relative to the tsconfig.
  if (options.paths === undefined) return null;
  for (const [pattern, targets] of Object.entries(options.paths)) {
    const captured = _exercise_6_match(pattern, specifier);
    if (captured === null) continue;
    const target = targets[0];
    if (target === undefined) continue;
    const replaced = target.includes("*") ? target.replace("*", captured) : target;
    return _exercise_2_cleanPath(replaced);
  }
  return null;
}

function main(): void {
  const checks: Array<[string, () => void]> = [
    ["Exercise 1", () => {
      const base: TsConfig = { compilerOptions: { strict: false, skipLibCheck: true, target: "ES2022" } };
      const child: TsConfig = { compilerOptions: { strict: true } };
      assert.deepEqual(exercise_1([base, child]), { strict: true, skipLibCheck: true, target: "ES2022" });
      assert.deepEqual(exercise_1([base, { compilerOptions: { strict: undefined } }]), {
        strict: false,
        skipLibCheck: true,
        target: "ES2022",
      });
      assert.deepEqual(exercise_1([{ compilerOptions: { paths: { "@/*": ["src/*"], "@lib/*": ["lib/*"] } } },
        { compilerOptions: { paths: { "@/*": ["app/*"] } } }]), { paths: { "@/*": ["app/*"] } });
      assert.deepEqual(exercise_1([{ include: ["a.ts"] }]), {});
    }],
    ["Exercise 2", () => {
      assert.deepEqual(exercise_2([{ compilerOptions: { outDir: "dist" } }]), {
        include: ["**/*"],
        exclude: ["node_modules", "bower_components", "jspm_packages", "dist"],
        files: [],
      });
      assert.deepEqual(exercise_2([
        { include: ["src/**/*.ts"], exclude: ["node_modules", "dist"] },
        { include: ["app/**/*.ts"] },
      ]), {
        include: ["app/**/*.ts"],
        exclude: ["node_modules", "dist"],
        files: [],
      });
      assert.deepEqual(exercise_2([{ files: ["main.ts"] }, {}]), {
        include: [],
        exclude: ["node_modules", "bower_components", "jspm_packages"],
        files: ["main.ts"],
      });
      assert.deepEqual(exercise_2([{ exclude: ["node_modules"] }, { exclude: [] }]), {
        include: ["**/*"],
        exclude: [],
        files: [],
      });
      assert.deepEqual(exercise_2([{ compilerOptions: { outDir: "./build/" } }]).exclude, [
        "node_modules",
        "bower_components",
        "jspm_packages",
        "build",
      ]);
    }],
    ["Exercise 3", () => {
      assert.equal(exercise_3("modules/**/*.ts", "modules/16_tsconfig/lab.ts"), true);
      assert.equal(exercise_3("modules/**/*.ts", "modules/lab.ts"), true);
      assert.equal(exercise_3("modules/**/*.ts", "modules/16_tsconfig/lab.js"), false);
      assert.equal(exercise_3("src/*.ts", "src/a.ts"), true);
      assert.equal(exercise_3("src/*.ts", "src/sub/a.ts"), false);
      assert.equal(exercise_3("src/?.ts", "src/a.ts"), true);
      assert.equal(exercise_3("src/?.ts", "src/ab.ts"), false);
      assert.equal(exercise_3("dist", "dist/a.ts"), true);
      assert.equal(exercise_3("dist", "distance/a.ts"), false);
      assert.equal(exercise_3("**/*", "a.ts"), true);
      assert.equal(exercise_3("./src/a.ts", "src/a.ts"), true);
    }],
    ["Exercise 4", () => {
      assert.equal(exercise_4({}, "src/a.ts"), true);
      assert.equal(exercise_4({}, "node_modules/pkg/a.ts"), false);
      assert.equal(exercise_4({ compilerOptions: { outDir: "dist" } }, "dist/a.ts"), false);
      const srcOnly: TsConfig = { include: ["src/**/*.ts"], exclude: ["src/**/*.test.ts"] };
      assert.equal(exercise_4(srcOnly, "src/a.ts"), true);
      assert.equal(exercise_4(srcOnly, "src/a.test.ts"), false);
      assert.equal(exercise_4(srcOnly, "lib/a.ts"), false);
      assert.equal(exercise_4({ files: ["main.ts"], exclude: ["main.ts"] }, "main.ts"), true);
      assert.equal(exercise_4({ files: ["main.ts"] }, "other.ts"), false);
      assert.equal(exercise_4({ include: ["src/**/*.ts"], exclude: ["src/fixtures"] }, "src/fixtures/x.ts"), false);
      assert.equal(exercise_4({ include: ["src/**/*.ts"], exclude: ["src/fixtures"] }, "src/x.ts"), true);
    }],
    ["Exercise 5", () => {
      assert.deepEqual(exercise_5({}), []);
      assert.deepEqual(exercise_5({ target: "ES2022", module: "NodeNext", moduleResolution: "NodeNext", strict: true, noEmit: true }), []);
      assert.deepEqual(exercise_5({ target: "ES5" }), ["target-removed"]);
      assert.deepEqual(exercise_5({ baseUrl: "src" }), ["base-url-removed"]);
      assert.deepEqual(exercise_5({ paths: { "@/*": ["src/*"] } }), ["paths-target-not-relative"]);
      assert.deepEqual(exercise_5({ paths: { "@/*": ["./src/*"] } }), []);
      assert.deepEqual(exercise_5({ target: "ES5", baseUrl: "src", paths: { "@/*": ["src/*"] } }), [
        "target-removed",
        "base-url-removed",
        "paths-target-not-relative",
      ]);
      assert.deepEqual(exercise_5({ emitDeclarationOnly: true }), ["emit-declaration-only-requires-declaration"]);
      assert.deepEqual(exercise_5({ declaration: true, emitDeclarationOnly: true, skipLibCheck: false }), []);
      assert.deepEqual(exercise_5({ allowImportingTsExtensions: true }), ["allow-importing-ts-extensions-requires-noemit"]);
      assert.deepEqual(exercise_5({ allowImportingTsExtensions: true, noEmit: true }), []);
      assert.deepEqual(exercise_5({ module: "NodeNext", moduleResolution: "bundler" }), [
        "bundler-requires-compatible-module",
        "nodenext-module-requires-nodenext-resolution",
      ]);
      assert.deepEqual(exercise_5({ module: "CommonJS", moduleResolution: "NodeNext" }), [
        "nodenext-resolution-requires-nodenext-module",
      ]);
      assert.deepEqual(exercise_5({ module: "CommonJS", moduleResolution: "Bundler" }), []);
    }],
    ["Exercise 6", () => {
      assert.equal(exercise_6({ paths: { "@/*": ["./src/*"] } }, "@/components/Button"), "src/components/Button");
      assert.equal(exercise_6({ paths: { "@/*": ["./src/*"] } }, "@components/Button"), null);
      assert.equal(exercise_6({ paths: { "@lib/*": ["./lib/*"] } }, "@lib/math"), "lib/math");
      assert.equal(exercise_6({ paths: { "config": ["./src/config.ts"] } }, "config"), "src/config.ts");
      assert.equal(exercise_6({ paths: { "config": ["./src/config.ts"] } }, "config2"), null);
      assert.equal(exercise_6({ paths: { "*": ["./src/lib/*"] } }, "math"), "src/lib/math");
      assert.equal(exercise_6({ paths: { "@shared/*": ["../shared/*"] } }, "@shared/math"), "../shared/math");
      assert.equal(exercise_6({ baseUrl: "src" }, "utils/date"), null);
      assert.equal(exercise_6({}, "node:fs"), null);
    }],
  ];

  for (const [label, run] of checks) {
    run();
    console.log(`[PASS] ${label}`);
  }
  console.log(`[PASS] All ${checks.length}/${checks.length} exercises passed successfully.`);
}

main();
