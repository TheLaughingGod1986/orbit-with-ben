// Delete watch copies from the R2 bucket for scripts/watch_retire.py --apply (J6794). Reads object keys from stdin, one per
// line; refuses any key not under watch/ (never social/ or anything else). Prints each deleted key on stdout. Never prints
// secrets. R2 keys from the environment or 07_Content-Ops/.env, as watch_upload.mjs.
import { readFileSync } from "node:fs";
import os from "node:os";
import path from "node:path";
import { fileURLToPath } from "node:url";
import { signedHeaders, r2Config } from "../05_Analytics/kanban/board_site/r2sign.js";

const ROOT = path.resolve(path.dirname(fileURLToPath(import.meta.url)), "..");
let fromFile = {};
for (const root of [ROOT, process.env.ORBIT_REPO, path.join(os.homedir(), "YouTube", "orbit-with-ben")].filter(Boolean)) {
  try {
    for (const line of readFileSync(path.join(root, "07_Content-Ops", ".env"), "utf8").split(/\r?\n/)) {
      const m = /^\s*(?:export\s+)?(R2_[A-Z_]+)\s*=\s*(.*?)\s*$/.exec(line);
      if (m) fromFile[m[1]] = m[2].replace(/^(['"])(.*)\1$/, "$2");
    }
    break;
  } catch { /* next */ }
}
const cfg = r2Config({ ...fromFile, ...process.env });
if (!cfg) { console.error("no R2 keys"); process.exit(2); }
export const allowed = key => /^watch\/[a-z0-9][a-z0-9_-]{0,63}\/[^/]+$/.test(key);
const keys = readFileSync(0, "utf8").split(/\r?\n/).filter(Boolean);
let bad = 0;
for (const key of keys) {
  if (!allowed(key)) { console.error(`refused (not a watch copy): ${key}`); bad++; continue; }
  const url = `https://${cfg.accountId}.r2.cloudflarestorage.com/${cfg.bucket}/${key.split("/").map(encodeURIComponent).join("/")}`;
  const res = await fetch(url, { method: "DELETE", headers: signedHeaders({ method: "DELETE", url, ...cfg }) });
  if (res.ok || res.status === 204) console.log(key); else { console.error(`delete ${res.status}: ${key}`); bad++; }
}
process.exit(bad ? 1 : 0);
