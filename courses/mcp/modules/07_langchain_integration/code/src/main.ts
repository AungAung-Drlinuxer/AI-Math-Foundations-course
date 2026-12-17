// Demo တစ်ခုတည်း — authenticated MCP server ကို port 3907 ပေါ်တွင် in-process start လုပ်ပြီး
// langchain-mcp-adapters ဖြင့် tool discover → invoke → FakeToolCallingModel agent run → close။
// API key မလိုပါ — FakeToolCallingModel သည် scripted tool call များကိုသာ ပြန်ထုတ်သည်။

import jwt from "jsonwebtoken";
import { MultiServerMCPClient } from "langchain-mcp-adapters";
import { createAgent, FakeToolCallingModel, HumanMessage } from "langchain";
import { buildApp, DEMO_SECRET } from "./server.js";

const app = buildApp();
const httpServer = app.listen(3907);
await new Promise<void>((resolve) => httpServer.once("listening", resolve));
console.log("authenticated MCP server on :3907");

// Course-local demo token — scope "read" ပါသည်။ Production တွင် secret ကို env var မှ ယူရမည်။
const token = jwt.sign({ sub: "langchain-demo", scope: "read" }, DEMO_SECRET, {
  expiresIn: "1h",
});

const client = new MultiServerMCPClient({
  mcpServers: {
    bookfinder: {
      url: "http://127.0.0.1:3907/mcp",
      headers: { Authorization: `Bearer ${token}` },
    },
  },
});

// Tool discovery — MCP inputSchema သည် JSON Schema အဖြစ် LangChain tool.schema ထဲ ရောက်သည်။
const tools = await client.getTools();
console.log("DISCOVERED TOOLS:", tools.map((t) => t.name).join(","));
for (const t of tools) {
  console.log(`SCHEMA ${t.name}:`, JSON.stringify(t.schema));
}

// Direct invoke — agent မပါဘဲ tool ကို တိုက်ရိုက်ခေါ်ခြင်း။
const search = tools.find((t) => t.name === "search_books");
if (!search) throw new Error("search_books tool not found");
const direct = await search.invoke({ query: "dune" });
console.log("DIRECT INVOKE:", JSON.stringify(direct));

// Agent — FakeToolCallingModel ဖြင့် tool-calling loop ကို key မလိုဘဲ run သည်။
// Turn 1: search_books call; turn 2: tool call မပါ -> final answer။
const model = new FakeToolCallingModel({
  toolCalls: [
    [
      {
        name: "search_books",
        args: { query: "dune" },
        id: "call_1",
        type: "tool_call",
      },
    ],
    [],
  ],
});
const agent = createAgent({ model, tools });
const result = await agent.invoke({
  messages: [new HumanMessage("Find books whose title contains dune")],
});
console.log("AGENT MESSAGE SEQUENCE:");
for (const m of result.messages) {
  console.log(`  ${m.getType()}:`, JSON.stringify(m.content).slice(0, 160));
}

await client.close();
await new Promise<void>((resolve, reject) =>
  httpServer.close((err) => (err ? reject(err) : resolve())),
);
console.log("LANGCHAIN-AGENT-DEMO-OK");
