#!/usr/bin/env python3
"""Prüft interne Links/Bilder aller HTML-Seiten und die Sitemap.
Ein Link gilt als gültig, wenn die Datei existiert oder eine Weiterleitung in vercel.json passt
(Abgleich mit path-to-regexp wie bei Vercel). Exit-Code 1 bei toten Links.
Benötigt: npm i path-to-regexp@6 (Pfad über PTR_PATH, Standard ./node_modules/path-to-regexp)."""
import re, os, json, subprocess, sys, urllib.parse

PTR = os.environ.get("PTR_PATH", os.path.abspath("node_modules/path-to-regexp"))
v = json.load(open("vercel.json"))
srcs = [r["source"] for r in v.get("redirects", [])] + [r["source"] for r in v.get("rewrites", [])]
files = [f for f in subprocess.run(["git", "ls-files", "*.html"], capture_output=True, text=True).stdout.split()
         if not f.startswith(("_", "docs/", "templates/", "routing/alte_"))]
bad = {}

def pruefe(u, basis, herkunft):
    u = urllib.parse.unquote(u)
    if re.match(r"(https?:|mailto:|tel:|data:|javascript:|//|\{|\$\{|/_vercel/)", u) or not u.strip():
        return
    m = re.fullmatch(r"/api/([a-z]+)", u)          # Server-Funktionen (Downloads): Datei api/<name>.js muss existieren
    if m and os.path.isfile(f"api/{m[1]}.js"): return
    p = u.lstrip("/") if u.startswith("/") else os.path.normpath(os.path.join(basis, u))
    if any(os.path.isfile(c) for c in (p, p + "index.html", os.path.join(p, "index.html"), p + ".html")) or p in ("", "."):
        return
    bad.setdefault("/" + p.rstrip("/"), set()).add(herkunft)

for f in files:
    s = open(f, encoding="utf-8", errors="ignore").read()
    for u in re.findall(r'(?:href|src)="([^"#?]+)', s):
        pruefe(u, os.path.dirname(f), f)

if os.path.exists("sitemap.xml"):
    for u in re.findall(r"<loc>https?://[^/]+(/[^<]*)</loc>", open("sitemap.xml").read()):
        pruefe(u, "", "sitemap.xml")

js = ("const {pathToRegexp}=require(process.argv[2]);const s=JSON.parse(require('fs').readFileSync(0));"
      "const re=JSON.parse(process.argv[1]).map(x=>pathToRegexp(x));"
      "console.log(JSON.stringify(s.filter(u=>!re.some(r=>r.test(u)))))")
r = subprocess.run(["node", "-e", js, json.dumps(srcs), PTR], input=json.dumps(sorted(bad)), capture_output=True, text=True)
if r.returncode:
    print(r.stderr); sys.exit(2)
rest = json.loads(r.stdout)
for u in rest:
    print(f"TOT: {u}  <- {', '.join(sorted(bad[u])[:3])}")
print(f"{len(files)} Seiten geprüft, {len(rest)} tote Links")
sys.exit(1 if rest else 0)
