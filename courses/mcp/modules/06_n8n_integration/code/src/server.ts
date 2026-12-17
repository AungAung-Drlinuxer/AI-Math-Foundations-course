// Webhook stand-in + MCP bridge — Express app တစ်ခုတည်းတွင် port 3906 ပေါ်၌ တင်သည်။
// /webhook/* route များသည် n8n workflow ၏ local stand-in ဖြစ်သည်။
// /mcp route သည် Streamable HTTP MCP server ဖြစ်ပြီး tool များက webhook များကို fetch ဖြင့် ခေါ်သည်။

import { McpServer } from "@modelcontextprotocol/sdk/server/mcp.js";
import { StreamableHTTPServerTransport } from "@modelcontextprotocol/sdk/server/streamableHttp.js";
import express, { type Express } from "express";
import { z } from "zod";
import { createDataTable, validateBookPayload, type DataTable } from "./dataTable.js";

const WEBHOOK_BASE = "http://127.0.0.1:3906";

// Session တစ်ခုလျှင် server instance တစ်ခု — buildServer factory။
function buildServer(): McpServer {
  const server = new McpServer({ name: "n8n-books-bridge", version: "1.0.0" });

  server.registerTool(
    "insert_book",
    {
      description:
        "Insert a book row via the n8n books-insert workflow (POST /webhook/books-insert).",
      inputSchema: {
        title: z.string().min(1),
        author: z.string().min(1),
        year: z.number().int().min(1).max(2100),
      },
    },
    async ({ title, author, year }) => {
      const res = await fetch(`${WEBHOOK_BASE}/webhook/books-insert`, {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ title, author, year }),
      });
      const data = await res.json();
      return {
        content: [{ type: "text", text: JSON.stringify(data) }],
        isError: !res.ok,
      };
    },
  );

  server.registerTool(
    "retrieve_books",
    {
      description:
        "Retrieve book rows via the n8n books-retrieve workflow (GET /webhook/books-retrieve). Optional author filter.",
      inputSchema: { author: z.string().optional() },
    },
    async ({ author }) => {
      const url = new URL(`${WEBHOOK_BASE}/webhook/books-retrieve`);
      if (author !== undefined) url.searchParams.set("author", author);
      const res = await fetch(url);
      const data = await res.json();
      return {
        content: [{ type: "text", text: JSON.stringify(data) }],
        isError: !res.ok,
      };
    },
  );

  return server;
}

export function buildApp(table: DataTable): Express {
  const app = express();
  app.use(express.json());

  // n8n "books-insert" workflow stand-in — Webhook (POST) → Validate → Data Table insert။
  app.post("/webhook/books-insert", (req, res) => {
    const check = validateBookPayload(req.body);
    if (!check.ok) {
      res.status(400).json({ ok: false, error: check.error });
      return;
    }
    const row = table.insert(check.value);
    res.status(201).json({ ok: true, row });
  });

  // n8n "books-retrieve" workflow stand-in — Webhook (GET) → Data Table get rows။
  app.get("/webhook/books-retrieve", (req, res) => {
    const author =
      typeof req.query.author === "string" ? req.query.author : undefined;
    const rows = table.list(author);
    res.json({ ok: true, count: rows.length, rows });
  });

  const transports: Record<string, StreamableHTTPServerTransport> = {};

  app.post("/mcp", async (req, res) => {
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

export { createDataTable };
