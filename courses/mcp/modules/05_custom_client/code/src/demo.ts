import { Client } from "@modelcontextprotocol/sdk/client/index.js";
import { StdioClientTransport } from "@modelcontextprotocol/sdk/client/stdio.js";
import { StreamableHTTPClientTransport } from "@modelcontextprotocol/sdk/client/streamableHttp.js";
import { signToken, startNotesServer } from "./notes-server.js";

const PORT = 3905;

function textOf(result: unknown): string {
  const content = (result as { content?: Array<{ type: string; text?: string }> }).content;
  return content?.map((c) => c.text ?? "").join("") ?? "";
}

// ---------- Part 1: STDIO client + calculator-style server ----------
console.log("== Part 1: STDIO client (calc server spawned by our own code) ==");
const stdioClient = new Client({ name: "custom-stdio-client", version: "1.0.0" });
const stdioTransport = new StdioClientTransport({
  command: process.execPath,
  args: ["--import", "tsx", "src/calc-server.ts"],
  cwd: import.meta.dirname + "/..",
});
await stdioClient.connect(stdioTransport);
console.log("[stdio] server:", stdioClient.getServerVersion()?.name, "| capabilities:", JSON.stringify(stdioClient.getServerCapabilities()));

const tools = await stdioClient.listTools();
console.log("[stdio] tools:", tools.tools.map((t) => t.name).join(","));
const sum = await stdioClient.callTool({ name: "add_numbers", arguments: { a: 12, b: 30 } });
console.log("[stdio] add_numbers(12,30):", textOf(sum));
const bad = await stdioClient.callTool({ name: "divide", arguments: { a: 5, b: 0 } });
console.log("[stdio] divide(5,0) isError:", bad.isError, "| message:", textOf(bad));

const resources = await stdioClient.listResources();
console.log("[stdio] resources:", resources.resources.map((r) => r.uri).join(","));
const read = await stdioClient.readResource({ uri: "calc://help" });
console.log("[stdio] readResource:", JSON.stringify(read.contents));

const prompts = await stdioClient.listPrompts();
console.log("[stdio] prompts:", prompts.prompts.map((p) => p.name).join(","));
const got = await stdioClient.getPrompt({ name: "explain_result", arguments: { expression: "12 + 30" } });
console.log("[stdio] getPrompt:", JSON.stringify(got.messages));
await stdioClient.close();

// ---------- Part 2: authenticated HTTP client + in-process notes server ----------
console.log("== Part 2: authenticated HTTP client (notes server on :3905) ==");
const server = await startNotesServer(PORT);
console.log(`[http] notes server listening on ${server.url}`);

const token = signToken("custom-client", "notes:read notes:write");
const httpClient = new Client({ name: "custom-http-client", version: "1.0.0" });
const httpTransport = new StreamableHTTPClientTransport(new URL(server.url), {
  requestInit: { headers: { Authorization: `Bearer ${token}` } },
});
await httpClient.connect(httpTransport);
console.log("[http] server:", httpClient.getServerVersion()?.name);

const httpTools = await httpClient.listTools();
console.log("[http] tools:", httpTools.tools.map((t) => t.name).join(","));
const added = await httpClient.callTool({ name: "add_note", arguments: { text: "ဒုတိယ မှတ်စု — custom client မှ ရေးသည်။" } });
console.log("[http] add_note:", textOf(added));
const listed = await httpClient.callTool({ name: "list_notes", arguments: {} });
console.log("[http] list_notes:", textOf(listed));

const httpResources = await httpClient.listResources();
console.log("[http] resources:", httpResources.resources.map((r) => r.uri).join(","));
const httpRead = await httpClient.readResource({ uri: "notes://list" });
console.log("[http] readResource bytes:", JSON.stringify(httpRead.contents).length);

const httpPrompts = await httpClient.listPrompts();
console.log("[http] prompts:", httpPrompts.prompts.map((p) => p.name).join(","));
const httpPrompt = await httpClient.getPrompt({ name: "review_notes", arguments: { focus: "security" } });
console.log("[http] getPrompt role:", httpPrompt.messages[0].role);

// Error path: read-only token calling a write tool -> HTTP 403 surfaces as an error.
const readToken = signToken("reader", "notes:read");
const readClient = new Client({ name: "read-only-client", version: "1.0.0" });
await readClient.connect(
  new StreamableHTTPClientTransport(new URL(server.url), { requestInit: { headers: { Authorization: `Bearer ${readToken}` } } }),
);
try {
  await readClient.callTool({ name: "add_note", arguments: { text: "မရနိုင်သော ကြိုးစားမှု" } });
  console.log("[http] read-only add_note: unexpectedly allowed");
} catch (err) {
  console.log("[http] read-only add_note rejected:", (err as Error).message);
}
await readClient.close();
await httpClient.close();
await server.close();
console.log("CLIENT-DEMO-OK");
