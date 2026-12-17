// Authenticated MCP server — Streamable HTTP + JWT Bearer auth။ Port 3907။
// Bookfinder ၏ in-memory fixture ပေါ်တွင် search_books / list_authors tool နှစ်ခု register လုပ်သည်။

import { McpServer } from "@modelcontextprotocol/sdk/server/mcp.js";
import { StreamableHTTPServerTransport } from "@modelcontextprotocol/sdk/server/streamableHttp.js";
import express, { type Express } from "express";
import { z } from "zod";
import jwt from "jsonwebtoken";

// Course-local demo secret — production တွင် env var မှ ယူရမည်။
export const DEMO_SECRET = process.env.MCP_DEMO_SECRET ?? "course-local-demo-secret";

interface Book {
  title: string;
  author: string;
  year: number;
}

const BOOKS: Book[] = [
  { title: "Dune", author: "Frank Herbert", year: 1965 },
  { title: "Dune Messiah", author: "Frank Herbert", year: 1969 },
  { title: "Neuromancer", author: "William Gibson", year: 1984 },
  { title: "Snow Crash", author: "Neal Stephenson", year: 1992 },
];

// Session တစ်ခုလျှင် server instance တစ်ခု — buildServer factory။
function buildServer(): McpServer {
  const server = new McpServer({ name: "bookfinder-mcp", version: "1.0.0" });

  server.registerTool(
    "search_books",
    {
      description: "Search the book catalog by a case-insensitive title substring.",
      inputSchema: { query: z.string().min(1) },
    },
    async ({ query }) => {
      const q = query.toLowerCase();
      const matches = BOOKS.filter((b) => b.title.toLowerCase().includes(q));
      return {
        content: [
          { type: "text", text: JSON.stringify({ count: matches.length, books: matches }) },
        ],
      };
    },
  );

  server.registerTool(
    "list_authors",
    {
      description: "List the distinct authors in the book catalog.",
      inputSchema: {},
    },
    async () => {
      const authors = [...new Set(BOOKS.map((b) => b.author))];
      return {
        content: [{ type: "text", text: JSON.stringify({ authors }) }],
      };
    },
  );

  return server;
}

export function buildApp(): Express {
  const app = express();
  app.use(express.json());
  const transports: Record<string, StreamableHTTPServerTransport> = {};

  app.post("/mcp", async (req, res) => {
    const auth = req.headers.authorization;
    if (!auth?.startsWith("Bearer ")) {
      res.status(401).json({ error: "missing token" });
      return;
    }
    try {
      jwt.verify(auth.slice(7), DEMO_SECRET);
    } catch {
      res.status(401).json({ error: "bad token" });
      return;
    }
    const sessionId = req.headers["mcp-session-id"] as string | undefined;
    let transport: StreamableHTTPServerTransport;
    if (sessionId && transports[sessionId]) {
      transport = transports[sessionId];
    } else if (!sessionId && req.body?.method === "initialize") {
      const server = buildServer();
      transport = new StreamableHTTPServerTransport({
        sessionIdGenerator: () => crypto.randomUUID(),
        onsessioninitialized: (sid) => {
          transports[sid] = transport;
        },
      });
      transport.onclose = () => {
        if (transport.sessionId) delete transports[transport.sessionId];
      };
      await server.connect(transport);
    } else {
      res.status(400).json({ error: "bad session" });
      return;
    }
    await transport.handleRequest(req, res, req.body);
  });

  app.get("/mcp", async (req, res) => {
    const sid = req.headers["mcp-session-id"] as string;
    const t = transports[sid];
    if (!t) {
      res.status(400).send("no session");
      return;
    }
    await t.handleRequest(req, res);
  });

  app.delete("/mcp", async (req, res) => {
    const sid = req.headers["mcp-session-id"] as string;
    const t = transports[sid];
    if (!t) {
      res.status(400).send("no session");
      return;
    }
    await t.handleRequest(req, res);
  });

  return app;
}
