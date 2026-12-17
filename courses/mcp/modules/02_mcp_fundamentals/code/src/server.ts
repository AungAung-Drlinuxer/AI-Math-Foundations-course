import { McpServer } from "@modelcontextprotocol/sdk/server/mcp.js";
import { StdioServerTransport } from "@modelcontextprotocol/sdk/server/stdio.js";
import { z } from "zod";

// STDIO server — stdout သည် protocol channel ဖြစ်သဖြင့် console.log မသုံးရ။
const server = new McpServer({ name: "fundamentals", version: "1.0.0" });

server.registerTool(
  "add_numbers",
  {
    title: "Add two numbers",
    description: "Return a + b.",
    inputSchema: { a: z.number(), b: z.number() },
  },
  async ({ a, b }) => ({ content: [{ type: "text", text: String(a + b) }] }),
);

server.registerResource(
  "greeting",
  "demo://greeting",
  { title: "Greeting", description: "A fixed greeting", mimeType: "text/plain" },
  async (uri) => ({
    contents: [{ uri: uri.href, mimeType: "text/plain", text: "hello from MCP" }],
  }),
);

server.registerPrompt(
  "summarize",
  { title: "Summarize", description: "Summarize text", argsSchema: { text: z.string() } },
  ({ text }) => ({
    messages: [{ role: "user", content: { type: "text", text: `Summarize: ${text}` } }],
  }),
);

await server.connect(new StdioServerTransport());
console.error("fundamentals server ready on stdio");
