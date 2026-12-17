import { McpServer } from "@modelcontextprotocol/sdk/server/mcp.js";
import { StdioServerTransport } from "@modelcontextprotocol/sdk/server/stdio.js";
import { z } from "zod";

// Calculator-style server used by the custom STDIO client. stdout is the
// protocol channel — logs must go to stderr (console.error), never console.log.
const server = new McpServer({ name: "calc-stdio", version: "1.0.0" });

server.registerTool(
  "add_numbers",
  { title: "Add two numbers", description: "Return a + b.", inputSchema: { a: z.number(), b: z.number() } },
  async ({ a, b }) => ({ content: [{ type: "text", text: String(a + b) }] }),
);

server.registerTool(
  "divide",
  { title: "Divide", description: "Return a / b. Division by zero returns isError.", inputSchema: { a: z.number(), b: z.number() } },
  async ({ a, b }) => {
    if (b === 0) {
      return { isError: true, content: [{ type: "text", text: "division by zero" }] };
    }
    return { content: [{ type: "text", text: String(a / b) }] };
  },
);

server.registerResource(
  "help",
  "calc://help",
  { title: "Calculator help", description: "Usage text", mimeType: "text/plain" },
  async (uri) => ({
    contents: [{ uri: uri.href, mimeType: "text/plain", text: "tools: add_numbers(a,b), divide(a,b)" }],
  }),
);

server.registerPrompt(
  "explain_result",
  { title: "Explain result", description: "Ask the model to explain a calculation", argsSchema: { expression: z.string() } },
  ({ expression }) => ({
    messages: [{ role: "user", content: { type: "text", text: `Explain the calculation ${expression} step by step.` } }],
  }),
);

await server.connect(new StdioServerTransport());
console.error("calc-stdio server ready on stdio");
