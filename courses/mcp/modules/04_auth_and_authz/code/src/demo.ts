import { Client } from "@modelcontextprotocol/sdk/client/index.js";
import { StreamableHTTPClientTransport } from "@modelcontextprotocol/sdk/client/streamableHttp.js";
import { signToken } from "./auth.js";
import { startNotesServer } from "./notes-server.js";

const PORT = 3904;
const server = await startNotesServer(PORT);
console.log(`[server] secure-notes listening on http://127.0.0.1:${PORT}/mcp`);

function connectClient(name: string, token?: string): Promise<Client> {
  const client = new Client({ name, version: "1.0.0" });
  const headers: Record<string, string> = token ? { Authorization: `Bearer ${token}` } : {};
  const transport = new StreamableHTTPClientTransport(new URL(server.url), { requestInit: { headers } });
  return client.connect(transport).then(() => client);
}

// 1) Write-token client: notes:read + notes:write — everything is allowed.
const writeToken = signToken("writer", "notes:read notes:write");
const writeClient = await connectClient("write-client", writeToken);
const wTools = await writeClient.listTools();
console.log("[write-client] tools:", wTools.tools.map((t) => t.name).join(","));
const added = await writeClient.callTool({ name: "add_note", arguments: { text: "ဒုတိယ မှတ်စု — write scope ဖြင့် ရေးသည်။" } });
console.log("[write-client] add_note:", JSON.stringify(added.content));
await writeClient.close();

// 2) Read-token client: notes:read only — reading works, writing gets 403.
const readToken = signToken("reader", "notes:read");
const readClient = await connectClient("read-client", readToken);
const rTools = await readClient.listTools();
console.log("[read-client] tools:", rTools.tools.map((t) => t.name).join(","));
const listed = await readClient.callTool({ name: "list_notes", arguments: {} });
console.log("[read-client] list_notes:", JSON.stringify(listed.content));
try {
  await readClient.callTool({ name: "add_note", arguments: { text: "ခွင့်မပြုသော ကြိုးစားမှု" } });
  console.log("[read-client] add_note: unexpectedly allowed");
} catch (err) {
  console.log("[read-client] add_note rejected:", (err as Error).message);
}
await readClient.close();

// 3) No-token client: authentication fails before any MCP work — 401.
try {
  await connectClient("no-token-client");
  console.log("[no-token] unexpectedly connected");
} catch (err) {
  console.log("[no-token] connect rejected:", (err as Error).message);
}

// 4) Raw HTTP requests to show the exact status codes and bodies.
const accept = { "Content-Type": "application/json", Accept: "application/json, text/event-stream" };
const initBody = {
  jsonrpc: "2.0",
  id: 1,
  method: "initialize",
  params: { protocolVersion: "2025-06-18", capabilities: {}, clientInfo: { name: "raw", version: "1.0.0" } },
};
const r1 = await fetch(server.url, { method: "POST", headers: accept, body: JSON.stringify(initBody) });
console.log(`[raw] no token -> HTTP ${r1.status}`, await r1.text());
const r2 = await fetch(server.url, {
  method: "POST",
  headers: { ...accept, Authorization: `Bearer ${readToken}` },
  body: JSON.stringify({ jsonrpc: "2.0", id: 2, method: "tools/call", params: { name: "add_note", arguments: { text: "raw" } } }),
});
console.log(`[raw] read token + add_note -> HTTP ${r2.status}`, await r2.text());

await server.close();
console.log("AUTH-DEMO-OK");
