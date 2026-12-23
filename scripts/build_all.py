from __future__ import annotations
import html
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
POSTS_DIR = ROOT / "posts"
WORKS_DIR = ROOT / "works"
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

def inline_format(text: str) -> str:
    esc = html.escape(text)
    esc = re.sub(r"\*\*([^*]+)\*\*", r"<strong>\1</strong>", esc)
    esc = re.sub(r"`([^`]+)`", r"<code>\1</code>", esc)
    return esc

def md_to_html(md: str) -> str:
    lines = md.splitlines()
    out: list[str] = []
    in_ul = False
    para: list[str] = []

    def flush_para() -> None:
        if para:
            out.append(f"<p>{inline_format(' '.join(para))}</p>")
            para.clear()

    def close_ul() -> None:
        nonlocal in_ul
        if in_ul:
            out.append("</ul>")
            in_ul = False

    for line in lines:
        s = line.strip()
        if not s:
            flush_para(); close_ul(); continue
        if s.startswith("### "):
            flush_para(); close_ul()
            out.append(f"<h3>{inline_format(s[4:])}</h3>")
        elif s.startswith("## "):
            flush_para(); close_ul()
            out.append(f"<h2>{inline_format(s[3:])}</h2>")
        elif s.startswith("- "):
            flush_para()
            if not in_ul:
                out.append("<ul>"); in_ul = True
            out.append(f"<li>{inline_format(s[2:])}</li>")
        else:
            close_ul()
            para.append(s)

    flush_para(); close_ul()
    return "\n".join(out)

def render_detail_page(title: str, badge: str, date: str, crumb_mid: str, body_html: str, image: str = "", ext_url: str = "") -> str:
    img_block = ""
    if image:
        img_block = f'<figure class="tgrv-article-media"><img src="{html.escape(image)}" alt="{html.escape(title)}"></figure>'
    ext_block = ""
    if ext_url:
        ext_block = f'<p class="tg-ext-link"><a href="{html.escape(ext_url)}" target="_blank" rel="noopener noreferrer">GitHub リポジトリを開く →</a></p>'
    return f"""<!DOCTYPE html>
<html lang="ja">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width,initial-scale=1.0">
  <meta name="theme-color" content="#f4f2ed">
  <title>{html.escape(title)} | AtogawaConan</title>
  <link rel="stylesheet" href="../../style.css">
</head>
<body>
  <header class="tg-hd" id="top">
    <div class="tg-hd-inner">
      <a class="tg-logo" href="../../index.html">AtogawaConan</a>
      <nav class="tg-nav" aria-label="メインナビゲーション">
        <a href="../../index.html">ホーム</a>
        <a href="../../profile.html">自己紹介</a>
        <div class="tg-nav-item tg-has-mega">
          <a href="../index.html">記事 <span class="tg-pm" aria-hidden="true">+</span></a>
          <div class="tg-mega" role="menu" aria-label="記事カテゴリー">
            <a href="../index.html">すべて見る</a>
            <a href="../index.html?cat=math">数学</a>
            <a href="../index.html?cat=programming">キョウプロ</a>
          </div>
        </div>
        <a href="../../works.html">作品</a>
      </nav>
    </div>
  </header>
  <main class="tg-wrap">
    <p class="tgrv-crumb"><a href="../../index.html">ホーム</a> / {html.escape(crumb_mid)} / {html.escape(badge)}</p>
    <article class="tgrv-article">
      <div class="tgrv-article-meta"><span class="tg-chip">{html.escape(badge)}</span><time>{html.escape(date)}</time></div>
      <h1>{html.escape(title)}</h1>
      {ext_block}
      {img_block}
      <div class="tgrv-prose">{body_html}</div>
    </article>
  </main>
  <footer class="tg-ft">
    <a class="tg-logo" href="../../index.html">AtogawaConan</a>
    <small>&copy; AtogawaConan</small>
  </footer>
</body>
</html>
"""

def build_posts() -> None:
    records = []
    for md_path in sorted(POSTS_DIR.glob("*.md"), reverse=True):
        meta, body_md = parse_frontmatter(md_path.read_text(encoding="utf-8"))
        slug = re.sub(r"^\d{4}-\d{2}-\d{2}-", "", md_path.stem)
        cat = meta.get("category", "other")
        if cat not in CATEGORY_LABELS:
            cat = "other"
        title = meta.get("title", slug)
        date = meta.get("date", md_path.stem[:10])
        desc = meta.get("description", "")
        image = meta.get("image", "")
        filename = f"{slug}.html"
        out_dir = ARTICLES_DIR / cat
        out_dir.mkdir(parents=True, exist_ok=True)
        page = render_detail_page(
            title=title,
            badge=CATEGORY_LABELS[cat],
            date=date,
            crumb_mid="記事",
            body_html=md_to_html(body_md),
            image=image,
        )
        (out_dir / filename).write_text(page, encoding="utf-8")
        records.append({
            "id": slug,
            "category": cat,
            "title": title,
            "description": desc,
            "date": date,
            "file": filename,
            "status": "published",
        })
    records.sort(key=lambda r: r["date"], reverse=True)
    (ARTICLES_DIR / "articles.json").write_text(json.dumps(records, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"[OK] built {len(records)} post(s)")

def build_works() -> None:
    out_dir = ARTICLES_DIR / "works"
    out_dir.mkdir(parents=True, exist_ok=True)
    records = []
    for md_path in sorted(WORKS_DIR.glob("*.md"), reverse=True):
        meta, body_md = parse_frontmatter(md_path.read_text(encoding="utf-8"))
        slug = re.sub(r"^\d{4}-\d{2}-\d{2}-", "", md_path.stem)
        title = meta.get("title", slug)
        date = meta.get("date", md_path.stem[:10])
        badge = meta.get("category", "作品")
        desc = meta.get("description", "")
        url = meta.get("url", "")
        image = meta.get("image", "")
        filename = f"{slug}.html"
        page = render_detail_page(
            title=title,
            badge=badge,
            date=date,
            crumb_mid="作品",
            body_html=md_to_html(body_md),
            image=image,
            ext_url=url,
        )
        (out_dir / filename).write_text(page, encoding="utf-8")
        records.append({
            "id": slug,
            "category": badge,
            "title": title,
            "description": desc,
            "date": date,
            "file": f"articles/works/{filename}",
            "url": url,
        })
    records.sort(key=lambda r: r["date"], reverse=True)
    (WORKS_DIR / "works.json").write_text(json.dumps(records, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"[OK] built {len(records)} work(s)")

if __name__ == "__main__":
    build_posts()
    build_works()
