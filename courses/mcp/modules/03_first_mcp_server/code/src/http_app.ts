import { StreamableHTTPServerTransport } from "@modelcontextprotocol/sdk/server/streamableHttp.js";
import express, { type Express } from "express";
import { buildServer } from "./server.js";

// Express app factory — route logic ကို သီးခြားထုတ်ထားသဖြင့်
// standalone run (src/http.ts) နှင့် in-process demo (src/demo_http.ts) နှစ်မျိုးလုံး သုံးနိုင်သည်။
export function createCalculatorApp(): Express {
  const app = express();
  app.use(express.json()); // route မတိုင်မီ JSON body parse လုပ်ရမည်

  const transports: Record<string, StreamableHTTPServerTransport> = {};

  app.post("/mcp", async (req, res) => {
    const sessionId = req.headers["mcp-session-id"] as string | undefined;
    let transport: StreamableHTTPServerTransport;
    if (sessionId && transports[sessionId]) {
      transport = transports[sessionId];
    } else if (!sessionId && req.body?.method === "initialize") {
      // Session အသစ် — server instance အသစ် (instance တစ်ခုကို transport နှစ်ခုနှင့် မချိတ်ရ)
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
