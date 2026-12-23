from __future__ import annotations
import html
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
POSTS_DIR = ROOT / "posts"
ARTICLES_DIR = ROOT / "articles"

CATEGORY_LABELS = {
    "programming": "キョウプロ",
    "math": "数学",
    "other": "その他",
}

def parse_frontmatter(raw: str) -> tuple[dict[str, str], str]:
    m = re.match(r"^---\s*\n(.*?)\n---\s*\n(.*)$", raw, re.S)
    if not m:
        return {}, raw
    meta: dict[str, str] = {}
    for line in m.group(1).splitlines():
        if ":" in line:
            k, v = line.split(":", 1)
            meta[k.strip()] = v.strip().strip('"').strip("'")
    return meta, m.group(2)

def md_to_html(md: str) -> str:
    lines = md.splitlines()
    out: list[str] = []
    in_ul = False
    para: list[str] = []

    def flush_para() -> None:
        if para:
            text = html.escape(" ".join(para))
            text = re.sub(r"`([^`]+)`", r"<code>\1</code>", text)
            out.append(f"<p>{text}</p>")
            para.clear()

    def close_ul() -> None:
        nonlocal in_ul
        if in_ul:
            out.append("</ul>")
            in_ul = False

    for line in lines:
        s = line.strip()
        if not s:
            flush_para()
            close_ul()
            continue
        if s.startswith("### "):
            flush_para(); close_ul()
            out.append(f"<h3>{html.escape(s[4:])}</h3>")
        elif s.startswith("## "):
            flush_para(); close_ul()
            out.append(f"<h2>{html.escape(s[3:])}</h2>")
        elif s.startswith("- "):
            flush_para()
            if not in_ul:
                out.append("<ul>")
                in_ul = True
            out.append(f"<li>{html.escape(s[2:])}</li>")
        else:
            close_ul()
            para.append(s)

    flush_para()
    close_ul()
    return "\n".join(out)

def main() -> None:
    POSTS_DIR.mkdir(exist_ok=True)
    records = []

    for md_path in sorted(POSTS_DIR.glob("*.md"), reverse=True):
        meta, body_md = parse_frontmatter(md_path.read_text(encoding="utf-8"))
        slug = re.sub(r"^\d{4}-\d{2}-\d{2}-", "", md_path.stem)
        category = meta.get("category", "other")
        if category not in CATEGORY_LABELS:
            category = "other"
        title = meta.get("title", slug).replace("覚醒魔王", "覚醒し")
        date = meta.get("date", md_path.stem[:10])
        desc = meta.get("description", "").replace("覚醒魔王", "覚醒し")
        image = meta.get("image", "")
        filename = f"{slug}.html"

        cat_dir = ARTICLES_DIR / category
        cat_dir.mkdir(parents=True, exist_ok=True)

        body_html = md_to_html(body_md).replace("覚醒魔王", "覚醒し")
        hero_fig = ""
        if image:
            hero_fig = (
                f'<figure class="tgrv-article-media">'
                f'<img src="{html.escape(image)}" alt="{html.escape(title)}">'
                f'</figure>'
            )

        article_html = (
            '<!DOCTYPE html><html lang="ja"><head><meta charset="UTF-8">'
            '<meta name="viewport" content="width=device-width,initial-scale=1.0">'
            '<meta name="theme-color" content="#f4f3ef">'
            f'<title>{html.escape(title)} | AtogawaConan</title>'
            '<link rel="stylesheet" href="../../style.css"></head><body>'
            '<header class="tgrv-hd"><a class="tgrv-logo" href="../../index.html">AtogawaConan</a>'
            '<nav class="tgrv-nav" aria-label="メインナビゲーション">'
            '<a href="../../index.html">ホーム</a><a href="../../profile.html">自己紹介</a>'
            '<div class="tgrv-nav-articles"><a href="../index.html" aria-current="page">記事</a>'
            '<div class="tgrv-subnav"><a href="../index.html?cat=math">数学</a>'
            '<a href="../index.html?cat=programming">キョウプロ</a></div></div>'
            '<a href="../../works.html">作品</a></nav></header>'
            '<main class="tgrv-container">'
            f'<p class="tgrv-crumb"><a href="../../index.html">HOME</a> / <a href="../index.html">ARTICLES</a> / {html.escape(CATEGORY_LABELS[category])}</p>'
            '<article class="tgrv-article">'
            f'<div class="tgrv-article-meta"><span>{html.escape(CATEGORY_LABELS[category])}</span><time>{html.escape(date)}</time></div>'
            f'<h1>{html.escape(title)}</h1>{hero_fig}<div class="tgrv-prose">{body_html}</div>'
            '</article></main>'
            '<footer class="tgrv-ft"><a class="tgrv-logo" href="../../index.html">AtogawaConan</a><small>&copy; AtogawaConan</small></footer>'
            '</body></html>\n'
        )
        (cat_dir / filename).write_text(article_html, encoding="utf-8")
        records.append({
            "id": slug,
            "category": category,
            "title": title,
            "description": desc,
            "date": date,
            "file": filename,
            "status": "published",
        })

    records.sort(key=lambda r: r["date"], reverse=True)
    (ARTICLES_DIR / "articles.json").write_text(
        json.dumps(records, ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8",
    )
    print(f"[OK] Built {len(records)} article(s) from posts/")

if __name__ == "__main__":
    main()
