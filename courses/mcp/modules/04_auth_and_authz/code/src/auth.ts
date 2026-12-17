import type { Request, Response, NextFunction } from "express";
import jwt from "jsonwebtoken";

// Course-local demo secret only. In production the secret comes from the
// environment and is never committed to source control.
export const SECRET = process.env.NOTES_SECRET ?? "course-demo-secret";

export interface TokenPayload {
  sub: string;
  scope: string;
  iat?: number;
  exp?: number;
}

export function signToken(sub: string, scope: string): string {
  return jwt.sign({ sub, scope }, SECRET, { expiresIn: "1h" });
}

export function verifyToken(token: string): TokenPayload {
  return jwt.verify(token, SECRET) as TokenPayload;
}

// Authentication: who is calling? Missing or invalid token -> HTTP 401.
export function authMiddleware(req: Request, res: Response, next: NextFunction): void {
  const header = req.headers.authorization;
  if (!header?.startsWith("Bearer ")) {
    res.status(401).json({ error: "missing token" });
    return;
  }
  let payload: TokenPayload;
  try {
    payload = verifyToken(header.slice(7));
  } catch {
    res.status(401).json({ error: "invalid token" });
    return;
  }
  res.locals.payload = payload;
  next();
}

// Authorization: what is the caller allowed to do? Valid token but missing
// scope -> HTTP 403. The required scope is derived from the JSON-RPC method.
const TOOL_SCOPES: Record<string, string> = {
  list_notes: "notes:read",
  add_note: "notes:write",
};

export function scopeMiddleware(req: Request, res: Response, next: NextFunction): void {
  const payload = res.locals.payload as TokenPayload;
  const granted = new Set((payload.scope ?? "").split(/\s+/).filter(Boolean));
  const body = req.body;
  let required: string | undefined;
  if (body?.method === "tools/call") {
    required = TOOL_SCOPES[body.params?.name as string];
  } else if (body?.method === "resources/read" || body?.method === "prompts/get") {
    required = "notes:read";
  }
  if (required && !granted.has(required)) {
    res.status(403).json({ error: "insufficient scope", required });
    return;
  }
  next();
}
