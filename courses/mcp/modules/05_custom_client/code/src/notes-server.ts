import { McpServer } from "@modelcontextprotocol/sdk/server/mcp.js";
import { StreamableHTTPServerTransport } from "@modelcontextprotocol/sdk/server/streamableHttp.js";
import express from "express";
import jwt from "jsonwebtoken";
import { z } from "zod";

// Course-local demo secret — production secrets come from the environment.
const SECRET = process.env.NOTES_SECRET ?? "course-demo-secret";

export interface Note {
  id: number;
  text: string;
}

export const notes: Note[] = [{ id: 1, text: "ပထမ မှတ်စု — authenticated client မှ ဖတ်မည်။" }];

export function signToken(sub: string, scope: string): string {
  return jwt.sign({ sub, scope }, SECRET, { expiresIn: "1h" });
}

const TOOL_SCOPES: Record<string, string> = { list_notes: "notes:read", add_note: "notes:write" };

// One McpServer instance per session.
function buildServer(): McpServer {
  const server = new McpServer({ name: "secure-notes", version: "1.0.0" });
  server.registerTool(
    "list_notes",
    { description: "List all notes (notes:read).", inputSchema: {} },
    async () => ({ content: [{ type: "text", text: JSON.stringify(notes) }] }),
  );
  server.registerTool(
    "add_note",
    { description: "Append a note (notes:write).", inputSchema: { text: z.string() } },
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
    { title: "All notes", description: "JSON array of notes", mimeType: "application/json" },
    async (uri) => ({ contents: [{ uri: uri.href, mimeType: "application/json", text: JSON.stringify(notes) }] }),
  );
  server.registerPrompt(
    "review_notes",
    { title: "Review notes", description: "Note-review prompt", argsSchema: { focus: z.string() } },
    ({ focus }) => ({
      messages: [{ role: "user", content: { type: "text", text: `Review these notes focusing on ${focus}: ${JSON.stringify(notes)}` } }],
    }),
  );
  return server;
}

export async function startNotesServer(port: number) {
  const app = express();
  app.use(express.json());
  const transports: Record<string, StreamableHTTPServerTransport> = {};

  app.use("/mcp", (req, res, next) => {
    const header = req.headers.authorization;
    if (!header?.startsWith("Bearer ")) {
      res.status(401).json({ error: "missing token" });
      return;
    }
    let payload: { sub?: string; scope?: string };
    try {
      payload = jwt.verify(header.slice(7), SECRET) as { sub?: string; scope?: string };
    } catch {
      res.status(401).json({ error: "invalid token" });
      return;
    }
    const granted = new Set((payload.scope ?? "").split(/\s+/).filter(Boolean));
    const body = req.body;
    let required: string | undefined;
    if (body?.method === "tools/call") required = TOOL_SCOPES[body.params?.name as string];
    else if (body?.method === "resources/read" || body?.method === "prompts/get") required = "notes:read";
    if (required && !granted.has(required)) {
      res.status(403).json({ error: "insufficient scope", required });
      return;
    }
    next();
  });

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
