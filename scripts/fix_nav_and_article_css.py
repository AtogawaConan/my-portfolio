from pathlib import Path
import re

def make_header(active: str, prefix: str = "") -> str:
    def a(href: str, label: str, key: str) -> str:
        cur = ' aria-current="page"' if active == key else ""
        return f'<a href="{prefix}{href}"{cur}>{label}</a>'
    art_cur = ' aria-current="page"' if active == "articles" else ""
    return f"""  <header class="tg-hd" id="top">
    <div class="tg-hd-inner">
      <a class="tg-logo" href="{prefix}index.html">AtogawaConan</a>
      <nav class="tg-nav" aria-label="メインナビゲーション">
        {a("index.html", "ホーム", "home")}
        {a("profile.html", "自己紹介", "profile")}
        <div class="tg-nav-item tg-has-mega">
          <a href="{prefix}articles/index.html"{art_cur}>記事 <span class="tg-pm" aria-hidden="true">+</span></a>
          <div class="tg-mega" role="menu" aria-label="記事カテゴリー">
            <a href="{prefix}articles/index.html">すべて見る</a>
            <a href="{prefix}articles/index.html?cat=math">数学</a>
            <a href="{prefix}articles/index.html?cat=programming">キョウプロ</a>
          </div>
        </div>
        {a("works.html", "作品", "works")}
      </nav>
    </div>
  </header>"""

pages = [
    ("index.html", "home", ""),
    ("profile.html", "profile", ""),
    ("works.html", "works", ""),
    ("articles/index.html", "articles", "../"),
]
for rel, key, prefix in pages:
    p = Path(rel)
    if p.exists():
        txt = p.read_text(encoding="utf-8")
        txt = re.sub(r"<header\b[^>]*>.*?</header>", make_header(key, prefix), txt, count=1, flags=re.S)
        p.write_text(txt, encoding="utf-8")

for p in Path("articles").rglob("*.html"):
    if p.name == "index.html":
        continue
    txt = p.read_text(encoding="utf-8")
    txt = re.sub(r"<header\b[^>]*>.*?</header>", make_header("articles", "../../"), txt, count=1, flags=re.S)
    # style.css の相対パスを確実に ../../style.css に揃える
    txt = re.sub(r'href="[^"]*style\.css"', 'href="../../style.css"', txt)
    p.write_text(txt, encoding="utf-8")

css_path = Path("style.css")
css = css_path.read_text(encoding="utf-8") if css_path.exists() else ""
marker = "/* ===== Compact JP Dropdown Under ARTICLES ===== */"
if marker in css:
    css = css.split(marker)[0]

patch = f"""{marker}
.tg-hd {{ position: sticky; top: 0; z-index: 80; background: #f7f5f0; border-bottom: 1px solid var(--hair); }}
.tg-hd-inner {{ max-width: 1360px; margin: 0 auto; padding: 0 36px; min-height: 74px; display: flex; align-items: center; justify-content: space-between; gap: 24px; }}
.tg-nav {{ display: flex; align-items: center; gap: 28px; margin-left: auto; margin-right: 4%; }}
.tg-nav > a, .tg-nav-item > a {{ display: inline-flex; align-items: center; gap: 4px; padding: 24px 2px; font-size: 13px; font-weight: 600; color: var(--ink); text-decoration: none; border-bottom: 2px solid transparent; }}
.tg-nav > a[aria-current="page"], .tg-nav-item > a[aria-current="page"] {{ color: var(--accent-green); border-bottom-color: var(--accent-green); }}

.tg-nav-item {{ position: relative; }}
.tg-mega {{
  position: fixed; /* 既存互換用をリセットして真下配置へ */
}}
.tg-nav-item .tg-mega {{
  position: absolute;
  left: 0;
  top: 100%;
  right: auto;
  min-width: 168px;
  padding: 8px 0;
  background: #fbfaf7;
  border: 1px solid var(--hair);
  box-shadow: none;
  transform: translateY(4px);
  opacity: 0;
  pointer-events: none;
  transition: opacity 0.16s ease, transform 0.16s ease;
  z-index: 90;
}}
.tg-nav-item:hover .tg-mega,
.tg-nav-item:focus-within .tg-mega {{
  opacity: 1;
  pointer-events: auto;
  transform: translateY(0);
}}
.tg-mega a {{
  display: block;
  padding: 8px 16px;
  font-size: 13px;
  color: var(--ink);
  text-decoration: none;
  white-space: nowrap;
}}
.tg-mega a:hover {{
  background: #f0ede5;
  color: var(--accent-green);
}}

/* 記事詳細の画像枠：画像がない/未配置のときは余白を潰して崩れを防ぐ */
.tgrv-article-media {{ margin: 0 0 28px; border: 1px solid var(--hair); background: var(--surface); }}
.tgrv-article-media img {{ width: 100%; max-height: 680px; object-fit: contain; display: block; }}
"""

css_path.write_text(css.rstrip() + "\n\n" + patch.strip() + "\n", encoding="utf-8")
print("[OK] fixed JP nav, dropdown position, and article CSS path")
