// In-process demo: start HTTP server on :3908 -> connect MCP client -> call tool -> close.
import type { Server } from "node:http";
import { Client } from "@modelcontextprotocol/sdk/client/index.js";
import { StreamableHTTPClientTransport } from "@modelcontextprotocol/sdk/client/streamableHttp.js";
import { createHttpApp } from "./http_server.js";
import { printTextContent } from "./util.js";

const PORT = 3908;
const { app } = createHttpApp();
const httpServer: Server = await new Promise((resolve) => {
  const s = app.listen(PORT, () => resolve(s));
});
console.log(`[demo] bookfinder HTTP listening on 127.0.0.1:${PORT}`);

const client = new Client({ name: "bookfinder-demo-client", version: "1.0.0" });
const transport = new StreamableHTTPClientTransport(new URL(`http://127.0.0.1:${PORT}/mcp`));
await client.connect(transport);
console.log("[demo] connected, session:", transport.sessionId);

const tools = await client.listTools();
console.log("[demo] TOOLS:", tools.tools.map((t) => t.name).join(","));

const res = await client.callTool({
  name: "search_books",
  arguments: { query: "the lord of the rings", limit: 3 },
});
printTextContent("[demo] RESULT:", res);

const res2 = await client.callTool({
  name: "search_books",
  arguments: { query: "harry potter", limit: 2 },
});
printTextContent("[demo] RESULT 2:", res2);

await client.close();
await new Promise<void>((resolve) => httpServer.close(() => resolve()));
console.log("[demo] BOOKFINDER-DEMO-OK");
