import express from "express";
import { pathToFileURL } from "node:url";
import { StreamableHTTPServerTransport } from "@modelcontextprotocol/sdk/server/streamableHttp.js";
import { buildServer } from "./server.js";

// Streamable HTTP host for the Bookfinder MCP server.
// Demo port is 3908. In production this sits behind an HTTPS endpoint.
export function createHttpApp() {
  const app = express();
  app.use(express.json()); // must be registered before routes
  const transports: Record<string, StreamableHTTPServerTransport> = {};

  app.post("/mcp", async (req, res) => {
    const sessionId = req.headers["mcp-session-id"] as string | undefined;
    let transport: StreamableHTTPServerTransport;
    if (sessionId && transports[sessionId]) {
      transport = transports[sessionId];
    } else if (!sessionId && req.body?.method === "initialize") {
      // One server instance per session — never reuse across transports.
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

  return { app, transports };
}

const isMain = process.argv[1] && import.meta.url === pathToFileURL(process.argv[1]).href;
if (isMain) {
  const port = Number(process.env.PORT ?? 3908);
  const { app } = createHttpApp();
  app.listen(port, () => console.error(`bookfinder http on :${port}`));
}
