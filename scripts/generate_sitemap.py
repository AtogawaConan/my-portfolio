from pathlib import Path
from datetime import date

base = "https://atogawaconan.github.io/my-portfolio"
root = Path(".")
today = date.today().isoformat()

html_files = sorted(
    p for p in root.rglob("*.html")
    if ".git" not in p.parts
)

urls = []
for p in html_files:
    rel = p.as_posix()
    if rel == "index.html":
        loc = f"{base}/"
        priority = "1.0"
    elif rel.endswith("/index.html"):
        loc = f"{base}/{rel[:-10]}"
        priority = "0.8"
    else:
        loc = f"{base}/{rel}"
        priority = "0.7"
    urls.append((loc, priority))

lines = [
    '<?xml version="1.0" encoding="UTF-8"?>',
    '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">',
]
for loc, priority in urls:
    lines.extend([
        "  <url>",
        f"    <loc>{loc}</loc>",
        f"    <lastmod>{today}</lastmod>",
        f"    <priority>{priority}</priority>",
        "  </url>",
    ])
lines.append("</urlset>")

Path("sitemap.xml").write_text("\n".join(lines) + "\n", encoding="utf-8")
print(f"[OK] sitemap.xml generated ({len(urls)} URLs)")
