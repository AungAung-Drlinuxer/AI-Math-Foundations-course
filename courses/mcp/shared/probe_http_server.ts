import { McpServer } from "@modelcontextprotocol/sdk/server/mcp.js";
import { StreamableHTTPServerTransport } from "@modelcontextprotocol/sdk/server/streamableHttp.js";
import express from "express";
import { z } from "zod";
import jwt from "jsonwebtoken";

const SECRET = "probe-secret";

function buildServer(): McpServer {
  const server = new McpServer({ name: "http-probe", version: "1.0.0" });
  server.registerTool(
    "echo",
    { description: "Echo text back.", inputSchema: { text: z.string() } },
    async ({ text }) => ({ content: [{ type: "text", text: `echo: ${text}` }] }),
  );
  return server;
}

const app = express();
app.use(express.json());
const transports: Record<string, StreamableHTTPServerTransport> = {};

app.post("/mcp", async (req, res) => {
  const auth = req.headers.authorization;
  if (!auth?.startsWith("Bearer ")) { res.status(401).json({ error: "missing token" }); return; }
  try { jwt.verify(auth.slice(7), SECRET); } catch { res.status(401).json({ error: "bad token" }); return; }
  const sessionId = req.headers["mcp-session-id"] as string | undefined;
  let transport: StreamableHTTPServerTransport;
  if (sessionId && transports[sessionId]) {
    transport = transports[sessionId];
  } else if (!sessionId && req.body?.method === "initialize") {
    // One server instance per session — a Protocol cannot connect twice.
    const server = buildServer();
    transport = new StreamableHTTPServerTransport({
      sessionIdGenerator: () => crypto.randomUUID(),
      onsessioninitialized: (sid) => { transports[sid] = transport; },
    });
    transport.onclose = () => { if (transport.sessionId) delete transports[transport.sessionId]; };
    await server.connect(transport);
  } else {
    res.status(400).json({ error: "bad session" }); return;
  }
  await transport.handleRequest(req, res, req.body);
});

app.get("/mcp", async (req, res) => {
  const sid = req.headers["mcp-session-id"] as string;
  const t = transports[sid];
  if (!t) { res.status(400).send("no session"); return; }
  await t.handleRequest(req, res);
});

app.delete("/mcp", async (req, res) => {
  const sid = req.headers["mcp-session-id"] as string;
  const t = transports[sid];
  if (!t) { res.status(400).send("no session"); return; }
  await t.handleRequest(req, res);
});

app.listen(3999, () => console.error("http-probe on :3999"));