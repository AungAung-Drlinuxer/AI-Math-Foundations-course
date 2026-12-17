// STDIO demo: spawn the stdio server as a child process, call the tool, close.
import { Client } from "@modelcontextprotocol/sdk/client/index.js";
import { StdioClientTransport } from "@modelcontextprotocol/sdk/client/stdio.js";
import { printTextContent } from "./util.js";

const client = new Client({ name: "bookfinder-stdio-client", version: "1.0.0" });
const transport = new StdioClientTransport({
  command: process.execPath,
  args: ["--import", "tsx", "src/stdio_server.ts"],
  cwd: import.meta.dirname + "/..",
});
await client.connect(transport);
const tools = await client.listTools();
console.log("[stdio] TOOLS:", tools.tools.map((t) => t.name).join(","));
const res = await client.callTool({
  name: "search_books",
  arguments: { query: "the lord of the rings", limit: 2 },
});
printTextContent("[stdio] RESULT:", res);
await client.close();
console.log("[stdio] BOOKFINDER-STDIO-OK");
