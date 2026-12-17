import { createCalculatorApp } from "./http_app.js";

// Standalone HTTP entry point — MCP Inspector (သို့) remote client ချိတ်ရန်။
// Port 3903 သည် ဤ course ၏ module 03 အတွက် သတ်မှတ်ထားသော port ဖြစ်သည်။
const app = createCalculatorApp();
app.listen(3903, () => console.error("calculator http server on http://127.0.0.1:3903/mcp"));
