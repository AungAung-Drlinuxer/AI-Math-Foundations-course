// Connect to an already-running Bookfinder HTTP server (e.g. the Docker container).
// Usage: BOOKFINDER_URL=http://127.0.0.1:3908/mcp npx tsx src/container_client.ts
import { Client } from "@modelcontextprotocol/sdk/client/index.js";
import { StreamableHTTPClientTransport } from "@modelcontextprotocol/sdk/client/streamableHttp.js";
import { printTextContent } from "./util.js";

const url = process.env.BOOKFINDER_URL ?? "http://127.0.0.1:3908/mcp";
const client = new Client({ name: "bookfinder-container-client", version: "1.0.0" });
const transport = new StreamableHTTPClientTransport(new URL(url));
await client.connect(transport);
console.log("[container] connected to", url);
const tools = await client.listTools();
console.log("[container] TOOLS:", tools.tools.map((t) => t.name).join(","));
const res = await client.callTool({
  name: "search_books",
  arguments: { query: "the lord of the rings", limit: 2 },
});
printTextContent("[container] RESULT:", res);
await client.close();
console.log("[container] BOOKFINDER-CONTAINER-OK");
