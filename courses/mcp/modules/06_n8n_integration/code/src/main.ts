// Demo တစ်ခုတည်း — webhook stand-in + MCP server ကို in-process start လုပ်ပြီး
// MCP client ဖြင့် insert/retrieve runကာ ပြန်ပိတ်သည်။ Port 3906 သာ သုံးသည်။

import { Client } from "@modelcontextprotocol/sdk/client/index.js";
import { StreamableHTTPClientTransport } from "@modelcontextprotocol/sdk/client/streamableHttp.js";
import { buildApp, createDataTable } from "./server.js";
import { workflows, workflowToTool } from "./mapping.js";

const table = createDataTable();
const app = buildApp(table);
const httpServer = app.listen(3906);
await new Promise<void>((resolve) => httpServer.once("listening", resolve));
console.log("webhook stand-in + MCP bridge on :3906");

console.log("WORKFLOW-TO-TOOL MAPPING:");
for (const wf of workflows) {
  const t = workflowToTool(wf);
  console.log(`  ${wf.name} -> ${t.name} (${t.description})`);
}

const client = new Client({ name: "n8n-demo-client", version: "1.0.0" });
const transport = new StreamableHTTPClientTransport(
  new URL("http://127.0.0.1:3906/mcp"),
);
await client.connect(transport);

const tools = await client.listTools();
console.log("MCP TOOLS:", tools.tools.map((t) => t.name).join(","));

const ins1 = await client.callTool({
  name: "insert_book",
  arguments: { title: "Dune", author: "Frank Herbert", year: 1965 },
});
console.log("INSERT 1:", JSON.stringify(ins1.content));

const ins2 = await client.callTool({
  name: "insert_book",
  arguments: { title: "Neuromancer", author: "William Gibson", year: 1984 },
});
console.log("INSERT 2:", JSON.stringify(ins2.content));

const bad = await client.callTool({
  name: "insert_book",
  arguments: { title: "Broken Row", author: "Nobody", year: -5 },
});
console.log("INSERT BAD isError:", bad.isError, JSON.stringify(bad.content));

const all = await client.callTool({ name: "retrieve_books", arguments: {} });
console.log("RETRIEVE ALL:", JSON.stringify(all.content));

const filtered = await client.callTool({
  name: "retrieve_books",
  arguments: { author: "Frank Herbert" },
});
console.log("RETRIEVE FILTERED:", JSON.stringify(filtered.content));

// Webhook ကို တိုက်ရိုက်ခေါ်၍ payload validation ကို MCP layer မှ သီးခြား စစ်သည်။
const rawBad = await fetch("http://127.0.0.1:3906/webhook/books-insert", {
  method: "POST",
  headers: { "Content-Type": "application/json" },
  body: JSON.stringify({ title: "Broken Row", author: "Nobody", year: -5 }),
});
console.log("WEBHOOK BAD status:", rawBad.status, JSON.stringify(await rawBad.json()));

await client.close();
await new Promise<void>((resolve, reject) =>
  httpServer.close((err) => (err ? reject(err) : resolve())),
);
console.log("N8N-MCP-DEMO-OK");
