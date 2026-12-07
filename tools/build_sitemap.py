"""Rebuild sitemap.xml from the pages in the repository (7 Dec 2026).

A page is listed when it is a top-level .html file that search engines are
allowed to index: no `noindex` robots tag, and its canonical address (if any)
is itself. lastmod is the date of the last commit that touched the file, or
today for a file with uncommitted changes. Run after pages change, before
committing.
"""
import datetime, glob, os, re, subprocess

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(ROOT)
SITE = "https://eequalsicsquared.com/"
SKIP = {"404.html", "googleffcd006f464d7481.html", "cookie-consent-banner.html", "member-bio-template.html"}
TODAY = datetime.date.today().isoformat()

dirty = set(subprocess.run(["git", "status", "--porcelain"], capture_output=True, text=True).stdout.split())


def lastmod(path):
    if path in dirty:
        return TODAY
    out = subprocess.run(["git", "log", "-1", "--format=%cs", "--", path], capture_output=True, text=True).stdout.strip()
    return out or TODAY


entries = []
for path in sorted(glob.glob("*.html")):
    if path in SKIP:
        continue
    text = open(path, encoding="utf-8", errors="replace").read()
    head = text[: text.lower().find("</head>")] if "</head>" in text.lower() else text
    if re.search(r'<meta[^>]+name=["\']robots["\'][^>]+noindex', head, re.I):
        continue
    m = re.search(r'<link[^>]+rel=["\']canonical["\'][^>]+href=["\']([^"\']+)', head, re.I)
    if m and m.group(1).rstrip("/") not in (SITE + path, SITE.rstrip("/") if path == "index.html" else None):
        continue
    loc = SITE if path == "index.html" else SITE + path
    entries.append((loc, lastmod(path)))

lines = ['<?xml version="1.0" encoding="UTF-8"?>', '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
lines += [f"  <url><loc>{loc}</loc><lastmod>{mod}</lastmod></url>" for loc, mod in entries]
lines.append("</urlset>")
open("sitemap.xml", "w", encoding="utf-8").write("\n".join(lines) + "\n")
print(len(entries), "pages written to sitemap.xml")
