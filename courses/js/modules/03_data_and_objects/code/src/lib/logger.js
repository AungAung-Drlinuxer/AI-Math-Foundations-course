// Module 03 — ES module library: logger (default export)
export default class Logger {
  constructor(prefix) {
    this.prefix = prefix;
    this.lines = [];
  }
  log(message) {
    const line = `[${this.prefix}] ${message}`;
    this.lines.push(line);
    console.log(line);
    return line;
  }
}
