// Module 01 — Express demo server (port 3901) + in-process HTTP client
// Run: npx tsx src/demo.ts
// Server ကို script တစ်ခုတည်းတွင် start လုပ်ပြီး client run ပြီးလျှင် close လုပ်သည်။
import express from "express";
import { z } from "zod";

const PORT = 3901;

export function buildApp() {
  const app = express();
  app.use(express.json()); // request body ကို JSON အဖြစ် parse လုပ်သည်

  // GET /health — server အခြေအနေ စစ်ဆေးသည့် endpoint
  app.get("/health", (_req, res) => {
    res.json({ status: "ok", runtime: `node ${process.versions.node}` });
  });

  // POST /add — zod ဖြင့် input ကို validate လုပ်ပြီး ပေါင်းလဒ် ပြန်သည်
  const AddSchema = z.object({ a: z.number(), b: z.number() });
  app.post("/add", (req, res) => {
    const parsed = AddSchema.safeParse(req.body);
    if (!parsed.success) {
      res.status(400).json({ error: "a and b must be numbers" });
      return;
    }
    const { a, b } = parsed.data;
    res.json({ sum: a + b });
  });

  return app;
}

async function main() {
  const app = buildApp();
  const server = app.listen(PORT);
  await new Promise<void>((resolve) => server.once("listening", resolve));
  console.log(`SERVER: listening on http://127.0.0.1:${PORT}`);

  const base = `http://127.0.0.1:${PORT}`;

  // Client 1 — GET /health
  const health = await fetch(`${base}/health`);
  console.log("HEALTH:", health.status, JSON.stringify(await health.json()));

  // Client 2 — POST /add (မှန်ကန်သည့် input)
  const add = await fetch(`${base}/add`, {
    method: "POST",
    headers: { "content-type": "application/json" },
    body: JSON.stringify({ a: 3, b: 4 }),
  });
  console.log("ADD:", add.status, JSON.stringify(await add.json()));

  // Client 3 — POST /add (input မှားနေသဖြင့် 400 ပြန်ရမည်)
  const bad = await fetch(`${base}/add`, {
    method: "POST",
    headers: { "content-type": "application/json" },
    body: JSON.stringify({ a: "three", b: 4 }),
  });
  console.log("ADD-BAD:", bad.status, JSON.stringify(await bad.json()));

  // Server ကို ပိတ်သည် — process ကျန်မနေရ
  await new Promise<void>((resolve, reject) =>
    server.close((err) => (err ? reject(err) : resolve())),
  );
  console.log("SERVER: closed");
  console.log("EXPRESS-DEMO-OK");
}

await main();