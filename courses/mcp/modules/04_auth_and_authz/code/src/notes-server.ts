import { McpServer } from "@modelcontextprotocol/sdk/server/mcp.js";
import { StreamableHTTPServerTransport } from "@modelcontextprotocol/sdk/server/streamableHttp.js";
import express from "express";
import { z } from "zod";
import { authMiddleware, scopeMiddleware } from "./auth.js";

export interface Note {
  id: number;
  text: string;
}

// In-memory store shared by all sessions of this demo process.
export const notes: Note[] = [{ id: 1, text: "ပထမ မှတ်စု — MCP server ကို JWT ဖြင့် ကာကွယ်ထားသည်။" }];

// One McpServer instance per session — a Protocol cannot connect twice.
export function buildServer(): McpServer {
  const server = new McpServer({ name: "secure-notes", version: "1.0.0" });

  server.registerTool(
    "list_notes",
    { description: "List all notes. Requires scope notes:read.", inputSchema: {} },
    async () => ({ content: [{ type: "text", text: JSON.stringify(notes) }] }),
  );

  server.registerTool(
    "add_note",
    { description: "Append a new note. Requires scope notes:write.", inputSchema: { text: z.string() } },
    async ({ text }) => {
      if (text.trim().length === 0) {
        return { isError: true, content: [{ type: "text", text: "note text must not be empty" }] };
      }
      const note: Note = { id: notes.length + 1, text };
      notes.push(note);
      return { content: [{ type: "text", text: JSON.stringify(note) }] };
    },
  );

  server.registerResource(
    "notes-list",
    "notes://list",
    { title: "All notes", description: "JSON array of all notes", mimeType: "application/json" },
    async (uri) => ({ contents: [{ uri: uri.href, mimeType: "application/json", text: JSON.stringify(notes) }] }),
  );

  server.registerPrompt(
    "review_notes",
    { title: "Review notes", description: "Build a note-review prompt", argsSchema: { focus: z.string() } },
    ({ focus }) => ({
      messages: [
        { role: "user", content: { type: "text", text: `Review these notes with focus on ${focus}: ${JSON.stringify(notes)}` } },
      ],
    }),
  );

  return server;
}

export function createNotesApp() {
  const app = express();
  app.use(express.json());
  // Authentication first (401), then authorization (403), then MCP handling.
  app.use("/mcp", authMiddleware, scopeMiddleware);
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

export async function startNotesServer(port: number) {
  const app = createNotesApp();
  const httpServer = app.listen(port);
  await new Promise<void>((resolve) => httpServer.once("listening", resolve));
  return {
    url: `http://127.0.0.1:${port}/mcp`,
    close: async () => {
      httpServer.closeAllConnections();
      await new Promise<void>((resolve) => httpServer.close(() => resolve()));
    },
  };
}
