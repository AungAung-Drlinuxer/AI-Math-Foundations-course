import { McpServer } from "@modelcontextprotocol/sdk/server/mcp.js";
import { StdioServerTransport } from "@modelcontextprotocol/sdk/server/stdio.js";
import { z } from "zod";

const server = new McpServer({ name: "probe", version: "1.0.0" });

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
  "probe://greeting",
  { title: "Greeting", description: "A fixed greeting", mimeType: "text/plain" },
  async (uri) => ({ contents: [{ uri: uri.href, mimeType: "text/plain", text: "hello" }] }),
);

server.registerPrompt(
  "summarize",
  { title: "Summarize", description: "Summarize text", argsSchema: { text: z.string() } },
  ({ text }) => ({ messages: [{ role: "user", content: { type: "text", text: `Summarize: ${text}` } }] }),
);

await server.connect(new StdioServerTransport());
console.error("probe server ready on stdio");