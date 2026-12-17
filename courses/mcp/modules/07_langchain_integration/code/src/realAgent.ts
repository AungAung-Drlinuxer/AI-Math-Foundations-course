// Real model pattern — ChatOpenAI ဖြင့် တကယ့် LLM agent တည်ဆောက်ပုံ။
// ဤဖိုင်ကို run ရန် OPENAI_API_KEY env var လိုသည်။ Course demo တွင် run မလုပ်ပါ —
// key မရှိသဖြင့် main.ts ၏ FakeToolCallingModel ကိုသာ အသုံးပြုသည်။
//
// Run နည်း (key ရှိမှ) —
//   export OPENAI_API_KEY="sk-..."   # မိမိ key ကို env var ဖြင့်သာ ထည့်ပါ
//   npx tsx src/realAgent.ts

import jwt from "jsonwebtoken";
import { MultiServerMCPClient } from "langchain-mcp-adapters";
import { createAgent, HumanMessage } from "langchain";
import { ChatOpenAI } from "@langchain/openai";
import { buildApp, DEMO_SECRET } from "./server.js";

if (!process.env.OPENAI_API_KEY) {
  console.error("OPENAI_API_KEY env var is required for realAgent.ts");
  process.exit(1);
}

const app = buildApp();
const httpServer = app.listen(3907);
await new Promise<void>((resolve) => httpServer.once("listening", resolve));

const token = jwt.sign({ sub: "real-agent", scope: "read" }, DEMO_SECRET, {
  expiresIn: "1h",
});
const client = new MultiServerMCPClient({
  mcpServers: {
    bookfinder: {
      url: "http://127.0.0.1:3907/mcp",
      headers: { Authorization: `Bearer ${token}` },
    },
  },
});
const tools = await client.getTools();

// FakeToolCallingModel နေရာတွင် ChatOpenAI ကို ထည့်လိုက်ရုံဖြင့် real agent ဖြစ်လာသည်။
const model = new ChatOpenAI({ model: "gpt-4o-mini", temperature: 0 });
const agent = createAgent({ model, tools });
const result = await agent.invoke({
  messages: [new HumanMessage("Which books by Frank Herbert are in the catalog?")],
});
for (const m of result.messages) {
  console.log(m.getType(), JSON.stringify(m.content).slice(0, 200));
}

await client.close();
await new Promise<void>((resolve, reject) =>
  httpServer.close((err) => (err ? reject(err) : resolve())),
);
