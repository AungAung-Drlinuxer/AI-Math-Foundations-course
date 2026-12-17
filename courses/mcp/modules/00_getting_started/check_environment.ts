// Module 00 — environment version check + module dependency order + project mapping
// Run: npx tsx src/check_environment.ts
// (Node v26 has process.versions.node built in; no external dependency needed.)

const REQUIRED_NODE_MAJOR = 26;

interface ToolPin {
  name: string;
  version: string;
  role: string;
}

// Course ၏ version pin များ (MODULE_SPEC.md တွင် probe ဖြင့် အတည်ပြုပြီး)
const TOOL_PINS: ToolPin[] = [
  { name: "@modelcontextprotocol/sdk", version: "1.32.2", role: "MCP server/client SDK" },
  { name: "express", version: "5.3.0", role: "HTTP framework" },
  { name: "zod", version: "3.25.76", role: "schema validation" },
  { name: "tsx", version: "4.23.16", role: "TypeScript runner" },
  { name: "typescript", version: "5.9.3", role: "type checker/compiler" },
];

function checkNodeVersion(): boolean {
  const actual = process.versions.node; // e.g. "26.10.0"
  const major = Number(actual.split(".")[0]);
  const ok = major >= REQUIRED_NODE_MAJOR;
  console.log(`NODE: v${actual} (required major >= ${REQUIRED_NODE_MAJOR}) -> ${ok ? "OK" : "FAIL"}`);
  return ok;
}

// Module dependency DAG — key = module, value = prerequisite modules
const DEPENDENCIES: Record<string, string[]> = {
  "00": [],
  "01": ["00"],
  "02": ["01"],
  "03": ["02"],
  "04": ["03"],
  "05": ["04"],
  "06": ["03"],
  "07": ["05"],
  "08": ["06", "07"],
};

function topoOrder(deps: Record<string, string[]>): string[] {
  const done = new Set<string>();
  const order: string[] = [];
  const visit = (id: string, stack: Set<string>) => {
    if (done.has(id)) return;
    if (stack.has(id)) throw new Error(`cycle at module ${id}`);
    stack.add(id);
    for (const pre of deps[id] ?? []) visit(pre, stack);
    stack.delete(id);
    done.add(id);
    order.push(id);
  };
  for (const id of Object.keys(deps).sort()) visit(id, new Set());
  return order;
}

// Project mapping — course တစ်လျှောက် တည်ဆောက်မည့် project ၃ ခု
const PROJECTS: Record<string, string[]> = {
  Calculator: ["03"],
  "Secure Notes": ["04", "05"],
  Bookfinder: ["06", "07", "08"],
};

const nodeOk = checkNodeVersion();
for (const t of TOOL_PINS) console.log(`PIN: ${t.name}@${t.version} — ${t.role}`);
const order = topoOrder(DEPENDENCIES);
console.log(`ORDER: ${order.join(" -> ")}`);
for (const [project, mods] of Object.entries(PROJECTS)) {
  console.log(`PROJECT: ${project} <- modules ${mods.join(",")}`);
}
console.log(nodeOk && order[0] === "00" && order.at(-1) === "08" ? "ENV-CHECK-OK" : "ENV-CHECK-FAIL");