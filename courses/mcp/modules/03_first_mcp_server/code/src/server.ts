import { McpServer } from "@modelcontextprotocol/sdk/server/mcp.js";
import { z } from "zod";

// Session တစ်ခုလျှင် McpServer instance တစ်ခု — factory pattern။
// HTTP transport တွင် session အသစ်တိုင်း buildServer() ကို ခေါ်ရမည်။

export type HistoryEntry = {
  id: number;
  op: "add" | "subtract" | "multiply" | "divide";
  a: number;
  b: number;
  result: number;
};

const history: HistoryEntry[] = [];
let nextId = 1;

function record(op: HistoryEntry["op"], a: number, b: number, result: number): HistoryEntry {
  const entry: HistoryEntry = { id: nextId++, op, a, b, result };
  history.push(entry);
  return entry;
}

export function getHistory(): HistoryEntry[] {
  return history;
}

export function buildServer(): McpServer {
  const server = new McpServer({ name: "calculator", version: "1.0.0" });

  server.registerTool(
    "add",
    {
      title: "Add",
      description: "Return a + b.",
      inputSchema: { a: z.number(), b: z.number() },
    },
    async ({ a, b }) => {
      const result = a + b;
      record("add", a, b, result);
      return { content: [{ type: "text", text: String(result) }] };
    },
  );

  server.registerTool(
    "subtract",
    {
      title: "Subtract",
      description: "Return a - b.",
      inputSchema: { a: z.number(), b: z.number() },
    },
    async ({ a, b }) => {
      const result = a - b;
      record("subtract", a, b, result);
      return { content: [{ type: "text", text: String(result) }] };
    },
  );

  server.registerTool(
    "multiply",
    {
      title: "Multiply",
      description: "Return a * b.",
      inputSchema: { a: z.number(), b: z.number() },
    },
    async ({ a, b }) => {
      const result = a * b;
      record("multiply", a, b, result);
      return { content: [{ type: "text", text: String(result) }] };
    },
  );

  server.registerTool(
    "divide",
    {
      title: "Divide",
      description: "Return a / b. Returns an error when b is zero.",
      inputSchema: { a: z.number(), b: z.number() },
    },
    async ({ a, b }) => {
      if (b === 0) {
        return {
          content: [{ type: "text", text: "Division by zero is not allowed." }],
          isError: true,
        };
      }
      const result = a / b;
      record("divide", a, b, result);
      return { content: [{ type: "text", text: String(result) }] };
    },
  );

  server.registerResource(
    "history",
    "calc://history",
    {
      title: "Calculation history",
      description: "JSON list of calculations performed in this process.",
      mimeType: "application/json",
    },
    async (uri) => ({
      contents: [
        { uri: uri.href, mimeType: "application/json", text: JSON.stringify(history) },
      ],
    }),
  );

  server.registerPrompt(
    "calc_prompt",
    {
      title: "Calculator prompt",
      description: "Ask the model to compute an arithmetic expression step by step.",
      argsSchema: { expression: z.string() },
    },
    ({ expression }) => ({
      messages: [
        {
          role: "user",
          content: {
            type: "text",
            text: `Compute the expression ${expression} step by step using the calculator tools, then state the final result.`,
          },
        },
      ],
    }),
  );

  return server;
}
