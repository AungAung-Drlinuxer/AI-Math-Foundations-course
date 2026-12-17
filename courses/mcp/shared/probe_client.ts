import { Client } from "@modelcontextprotocol/sdk/client/index.js";
import { StdioClientTransport } from "@modelcontextprotocol/sdk/client/stdio.js";

const client = new Client({ name: "probe-client", version: "1.0.0" });
const transport = new StdioClientTransport({
  command: process.execPath,
  args: ["--import", "tsx", "probe_server.ts"],
  cwd: import.meta.dirname,
});
await client.connect(transport);

const tools = await client.listTools();
console.log("TOOLS:", tools.tools.map((t) => t.name).join(","));
const res = await client.callTool({ name: "add_numbers", arguments: { a: 3, b: 4 } });
console.log("CALL:", JSON.stringify(res.content));
const resources = await client.listResources();
console.log("RESOURCES:", resources.resources.map((r) => r.uri).join(","));
const read = await client.readResource({ uri: "probe://greeting" });
console.log("READ:", JSON.stringify(read.contents));
const prompts = await client.listPrompts();
console.log("PROMPTS:", prompts.prompts.map((p) => p.name).join(","));
const got = await client.getPrompt({ name: "summarize", arguments: { text: "MCP" } });
console.log("PROMPT MSG:", JSON.stringify(got.messages));
await client.close();
console.log("PROBE-OK");