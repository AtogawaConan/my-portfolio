from pathlib import Path

def build_header(active: str, prefix: str = "") -> str:
    def item(href: str, label: str, key: str) -> str:
        cur = ' aria-current="page"' if active == key else ""
        return f'<a href="{prefix}{href}"{cur}>{label}</a>'
    art_cur = ' aria-current="page"' if active == "articles" else ""
    return (
        '<header class="tgrv-hd">'
        f'<a class="tgrv-logo" href="{prefix}index.html">AtogawaConan</a>'
        '<nav class="tgrv-nav" aria-label="メインナビゲーション">'
        f'{item("index.html", "ホーム", "home")}'
        f'{item("profile.html", "自己紹介", "profile")}'
        '<div class="tgrv-nav-articles">'
        f'<a href="{prefix}articles/index.html"{art_cur}>記事</a>'
        '<div class="tgrv-subnav" aria-label="記事カテゴリー">'
        f'<a href="{prefix}articles/index.html?cat=math">数学</a>'
        f'<a href="{prefix}articles/index.html?cat=programming">キョウプロ</a>'
        '</div></div>'
        f'{item("works.html", "作品", "works")}'
        '</nav></header>'
    )

targets = [
    ("index.html", "home", ""),
    ("profile.html", "profile", ""),
    ("works.html", "works", ""),
    ("articles/index.html", "articles", "../"),
]

import re
for file_path, active, prefix in targets:
    p = Path(file_path)
    if not p.exists():
        continue
    html_text = p.read_text(encoding="utf-8")
    new_hd = build_header(active, prefix)
    if re.search(r"<header\b[^>]*>.*?</header>", html_text, flags=re.S):
        html_text = re.sub(r"<header\b[^>]*>.*?</header>", new_hd, html_text, count=1, flags=re.S)
        p.write_text(html_text, encoding="utf-8")
        print(f"[OK] patched header: {file_path}")

# サブメニューが消えないように hover + focus-within + 隙間埋めを強化
css_path = Path("style.css")
css = css_path.read_text(encoding="utf-8")
extra_css = """
/* 目次維持パッチ */
.tgrv-nav-articles { position: relative; padding-bottom: 6px; margin-bottom: -6px; }
.tgrv-subnav {
  position: absolute;
  left: 50%;
  top: 100%;
  transform: translate(-50%, 4px);
  z-index: 80;
}
.tgrv-nav-articles:hover .tgrv-subnav,
.tgrv-nav-articles:focus-within .tgrv-subnav {
  opacity: 1;
  pointer-events: auto;
  transform: translate(-50%, 0);
}
"""
if "/* 目次維持パッチ */" not in css:
    css_path.write_text(css.rstrip() + "\n" + extra_css.strip() + "\n", encoding="utf-8")
    print("[OK] patched style.css")
