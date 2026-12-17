import { spawn } from "node:child_process";

// Wire-level demo — SDK client မသုံးဘဲ JSON-RPC 2.0 message များကို
// ကိုယ်တိုင် ရေးပြီး server ၏ stdin ထဲသို့ ပို့သည်။ အဖြေများကို stdout မှ ဖတ်သည်။
const child = spawn(process.execPath, ["--import", "tsx", "src/server.ts"], {
  cwd: import.meta.dirname + "/..",
  stdio: ["pipe", "pipe", "inherit"],
});

const pending = new Map<number, (value: unknown) => void>();
let buffer = "";

child.stdout.on("data", (chunk: Buffer) => {
  buffer += chunk.toString();
  let idx: number;
  while ((idx = buffer.indexOf("\n")) >= 0) {
    const line = buffer.slice(0, idx).trim();
    buffer = buffer.slice(idx + 1);
    if (!line) continue;
    const msg = JSON.parse(line) as { id?: number; result?: unknown; error?: unknown };
    console.log("<<", JSON.stringify(msg));
    if (msg.id !== undefined && pending.has(msg.id)) {
      pending.get(msg.id)!(msg);
      pending.delete(msg.id);
    }
  }
});

let nextId = 1;
function send(method: string, params: Record<string, unknown>): Promise<unknown> {
  const id = nextId++;
  const message = { jsonrpc: "2.0", id, method, params };
  console.log(">>", JSON.stringify(message));
  child.stdin.write(JSON.stringify(message) + "\n");
  return new Promise((resolve) => pending.set(id, resolve));
}

function notify(method: string, params: Record<string, unknown>): void {
  const message = { jsonrpc: "2.0", method, params };
  console.log(">>", JSON.stringify(message));
  child.stdin.write(JSON.stringify(message) + "\n");
}

// အဆင့် ၁ — initialize handshake
await send("initialize", {
  protocolVersion: "2025-06-18",
  capabilities: {},
  clientInfo: { name: "wire-client", version: "1.0.0" },
});

// အဆင့် ၂ — initialized notification (id မပါ — အဖြေ မမျှော်လင့်ရ)
notify("notifications/initialized", {});

// အဆင့် ၃ — tool discovery
await send("tools/list", {});

// အဆင့် ၄ — tool execution
await send("tools/call", { name: "add_numbers", arguments: { a: 3, b: 4 } });

// အဆင့် ၅ — schema validation — b ကို string ပေးလျှင် isError ဖြင့် ပြန်လာသည်
await send("tools/call", { name: "add_numbers", arguments: { a: 3, b: "four" } });

child.stdin.end();
await new Promise((resolve) => child.on("close", resolve));
console.log("WIRE-DEMO-OK");
