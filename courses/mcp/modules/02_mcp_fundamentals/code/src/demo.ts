import { Client } from "@modelcontextprotocol/sdk/client/index.js";
import { StdioClientTransport } from "@modelcontextprotocol/sdk/client/stdio.js";

// SDK client — server ကို child process အဖြစ် spawn ပြီး lifecycle တစ်ခုလုံးကို
// ဤ script တစ်ခုတည်းက စီမံသည်။ connect → discover → call → close။
const client = new Client({ name: "fundamentals-client", version: "1.0.0" });
const transport = new StdioClientTransport({
  command: process.execPath,
  args: ["--import", "tsx", "src/server.ts"],
  cwd: import.meta.dirname + "/..",
});

await client.connect(transport);
console.log("SERVER:", JSON.stringify(client.getServerVersion()));
console.log("CAPABILITIES:", JSON.stringify(client.getServerCapabilities()));

const tools = await client.listTools();
console.log("TOOLS:", tools.tools.map((t) => t.name).join(","));

const res = await client.callTool({ name: "add_numbers", arguments: { a: 3, b: 4 } });
console.log("CALL:", JSON.stringify(res.content));

const resources = await client.listResources();
console.log("RESOURCES:", resources.resources.map((r) => r.uri).join(","));
const read = await client.readResource({ uri: "demo://greeting" });
console.log("READ:", JSON.stringify(read.contents));

const prompts = await client.listPrompts();
console.log("PROMPTS:", prompts.prompts.map((p) => p.name).join(","));
const got = await client.getPrompt({ name: "summarize", arguments: { text: "MCP" } });
console.log("PROMPT MSG:", JSON.stringify(got.messages));

await client.close();
console.log("DEMO-OK");
