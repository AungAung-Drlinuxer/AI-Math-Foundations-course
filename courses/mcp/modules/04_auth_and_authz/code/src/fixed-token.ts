import jwt from "jsonwebtoken";
import { SECRET } from "./auth.js";

// Deterministic token for the offline Python lab: fixed iat/exp and the
// course-local demo secret, so lab.py can verify it byte-for-byte.
const token = jwt.sign(
  { sub: "lab-user", scope: "notes:read notes:write", iat: 1765900800, exp: 1765904400 },
  SECRET,
);
console.log(token);
