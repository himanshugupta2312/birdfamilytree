// Local preview of both apps on one address, like the live setup:
//   /wrapped  -> ../BirdWrapped/site      /birdfamilytree/  -> the tree page
// usage: node preview.mjs [tree folder, default site] [port, default 5197]
import http from "node:http";
import fs from "node:fs";
import path from "node:path";
import { fileURLToPath } from "node:url";

const here = path.dirname(fileURLToPath(import.meta.url));
const wrapped = path.resolve(here, "..", "BirdWrapped", "site");
const tree = path.resolve(here, process.argv[2] || "site");
const port = +process.argv[3] || 5197;
const types = { ".html": "text/html; charset=utf-8", ".js": "text/javascript", ".css": "text/css", ".json": "application/json", ".png": "image/png", ".svg": "image/svg+xml", ".webp": "image/webp" };

const lookAlike = p => p !== "/wrapped" && (
  /^\/wrapped(?:%[0-9a-f]{2}|[^a-z0-9/%])*\/?$/i.test(p) || /^\/wrapped\/(?:%[0-9a-f]{2}|[^a-z0-9%])+$/i.test(p));

function send(res, root, rel) {
  const file = path.join(root, rel);
  if (!file.startsWith(root) || !fs.existsSync(file) || fs.statSync(file).isDirectory()) { res.writeHead(404); return res.end("not found"); }
  res.writeHead(200, { "content-type": types[path.extname(file)] || "application/octet-stream", "cache-control": "no-store" });
  fs.createReadStream(file).pipe(res);
}

http.createServer((req, res) => {
  const u = new URL(req.url, "http://x"), p = u.pathname;
  const go = to => { res.writeHead(302, { location: to + u.search }); res.end(); };
  if (p === "/") return go("/wrapped");
  if (p === "/birdfamilytree") return go("/birdfamilytree/");
  if (p.startsWith("/birdfamilytree/")) return send(res, tree, p === "/birdfamilytree/" ? "/index.html" : decodeURIComponent(p).slice(15));
  if (lookAlike(p)) return go("/wrapped");
  const rel = p === "/wrapped" ? "/index.html" : decodeURIComponent(p).replace(/^\/wrapped\//, "/");
  send(res, wrapped, rel === "/" ? "/index.html" : rel);
}).listen(port, "127.0.0.1", () => console.log(`Wrapped http://127.0.0.1:${port}/wrapped   Tree http://127.0.0.1:${port}/birdfamilytree/`));
