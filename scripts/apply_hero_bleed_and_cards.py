from pathlib import Path

# 1. style.css の末尾を「目次貫通FV → スクロールで目次分離」「静かなエディトリアルカード」に統一
css_path = Path("style.css")
css = css_path.read_text(encoding="utf-8") if css_path.exists() else ""

marker = "/* ===== BLEED HERO & CLEAN EDITORIAL CARDS ===== */"
if marker in css:
    css = css.split(marker)[0]

patch = f"""{marker}
:root {{
  --paper: #f4f2ed;
  --ink: #181817;
  --muted: #67645d;
  --hair: #d8d4ca;
  --accent-green: #1f4d3b;
}}

/* ホームの初期表示：ヘッダーを透過させ、写真を画面最上部〜目次の裏まで全面表示 */
body.is-home .tg-hd {{
  position: fixed;
  top: 0;
  left: 0;
  right: 0;
  z-index: 90;
  background: linear-gradient(to bottom, rgba(20, 20, 20, 0.42), rgba(20, 20, 20, 0));
  border-bottom: 1px solid transparent;
  transition: background-color 0.22s ease, border-color 0.22s ease;
}}

body.is-home .tg-hd .tg-logo,
body.is-home .tg-hd .tg-nav > a,
body.is-home .tg-hd .tg-nav-item > a {{
  color: #ffffff;
}}

body.is-home .tg-hd .tg-nav > a[aria-current="page"],
body.is-home .tg-hd .tg-nav-item > a[aria-current="page"] {{
  color: #d8ece3;
  border-bottom-color: #d8ece3;
}}

/* スクロールしたら目次を紙色の帯にして、写真と完全に分離（埋もれない） */
body.is-home.is-scrolled .tg-hd {{
  background: rgba(247, 245, 240, 0.97);
  border-bottom-color: var(--hair);
  backdrop-filter: blur(8px);
}}

body.is-home.is-scrolled .tg-hd .tg-logo,
body.is-home.is-scrolled .tg-hd .tg-nav > a,
body.is-home.is-scrolled .tg-hd .tg-nav-item > a {{
  color: var(--ink);
}}

body.is-home.is-scrolled .tg-hd .tg-nav > a[aria-current="page"],
body.is-home.is-scrolled .tg-hd .tg-nav-item > a[aria-current="page"] {{
  color: var(--accent-green);
  border-bottom-color: var(--accent-green);
}}

/* 横幅は常に画面いっぱい（コンテナの左右パディングを突き抜ける） */
body.is-home .tg-wrap {{
  max-width: none;
  padding: 0 0 120px;
}}

body.is-home .tg-hero {{
  position: relative;
  width: 100vw;
  max-width: 100%;
  margin-top: 0 !important;
  height: 100svh;
  min-height: 680px;
  max-height: 1080px;
  overflow: hidden;
  border-bottom: 1px solid var(--ink) !important;
}}

body.is-home .tg-hero img {{
  width: 100%;
  height: 100%;
  object-fit: cover;
  display: block;
  filter: brightness(0.88) contrast(1.03) !important;
  transform: none !important;
}}

body.is-home .tg-sec {{
  max-width: 1360px;
  margin: 0 auto;
  padding: 88px 36px 0;
}}

/* カード：浮き彫りゼロ・紙面同化・番号＆左アクセントのエディトリアル帯 */
.tg-cards,
.tg-cards--ledger {{
  display: grid !important;
  grid-template-columns: repeat(3, minmax(0, 1fr)) !important;
  gap: 0 !important;
  background: var(--paper) !important;
  border-top: 1px solid var(--ink) !important;
  border-bottom: 1px solid var(--ink) !important;
  border-left: none !important;
  box-shadow: none !important;
}}

.tg-card,
.tg-card--editorial,
.tg-card--ledger,
.tgrv-card {{
  position: relative !important;
  display: grid !important;
  grid-template-rows: auto 1fr auto !important;
  gap: 18px !important;
  padding: 30px 28px 28px 32px !important;
  background: var(--paper) !important;
  background-image: none !important;
  border: none !important;
  border-right: 1px solid var(--hair) !important;
  border-bottom: 1px solid var(--hair) !important;
  border-radius: 0 !important;
  box-shadow: none !important;
  transform: none !important;
  translate: none !important;
  transition: background-color 0.16s ease !important;
  color: var(--ink) !important;
  text-decoration: none !important;
}}

.tg-card::before,
.tg-card--editorial::before,
.tg-card--ledger::before {{
  content: "" !important;
  position: absolute !important;
  left: 0 !important;
  top: 28px !important;
  bottom: 28px !important;
  width: 2px !important;
  background: var(--hair) !important;
  transition: background-color 0.16s ease !important;
}}

.tg-card:hover,
.tg-card--editorial:hover,
.tg-card--ledger:hover {{
  background: #ece8de !important;
  box-shadow: none !important;
  transform: none !important;
}}

.tg-card:hover::before,
.tg-card--editorial:hover::before,
.tg-card--ledger:hover::before {{
  background: var(--accent-green) !important;
}}

.tg-card-top {{
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 12px;
  font-size: 11px;
  letter-spacing: 0.14em;
  color: var(--muted);
}}

.tg-card-body {{
  display: grid;
  align-content: start;
  gap: 10px;
}}

.tg-card h2,
.tg-card h3,
.tg-card--editorial h3 {{
  margin: 0;
  font-family: "Yu Mincho", Georgia, serif;
  font-size: 20px;
  line-height: 1.55;
  font-weight: 500;
  color: var(--ink);
}}

.tg-card p,
.tg-card--editorial p {{
  margin: 0;
  font-size: 13.5px;
  line-height: 1.8;
  color: var(--muted);
}}

.tg-card-cta {{
  justify-self: start;
  font-size: 11px;
  font-weight: 700;
  letter-spacing: 0.16em;
  color: var(--ink);
  border-bottom: 1px solid var(--ink);
  padding-bottom: 2px;
}}

.tg-card:hover .tg-card-cta,
.tg-card--editorial:hover .tg-card-cta {{
  color: var(--accent-green);
  border-bottom-color: var(--accent-green);
}}

@media (max-width: 960px) {{
  body.is-home .tg-sec {{
    padding: 64px 20px 0;
  }}
  .tg-cards,
  .tg-cards--ledger {{
    grid-template-columns: 1fr !important;
  }}
  .tg-card,
  .tg-card--editorial,
  .tg-card--ledger {{
    border-right: none !important;
    padding: 24px 20px 24px 26px !important;
  }}
}}
"""

css_path.write_text(css.rstrip() + "\n\n" + patch.strip() + "\n", encoding="utf-8")

# 2. index.html に is-home クラスとスクロール分離スクリプトを付与
idx_path = Path("index.html")
if idx_path.exists():
    html_txt = idx_path.read_text(encoding="utf-8")
    if "<body>" in html_txt:
        html_txt = html_txt.replace("<body>", '<body class="is-home">', 1)
    scroll_js = """
  <script>
    (function () {
      const syncHeader = () => {
        document.body.classList.toggle("is-scrolled", window.scrollY > 48);
      };
      window.addEventListener("scroll", syncHeader, { passive: true });
      syncHeader();
    })();
  </script>
</body>"""
    if "syncHeader" not in html_txt:
        html_txt = html_txt.replace("</body>", scroll_js, 1)
    idx_path.write_text(html_txt, encoding="utf-8")

print("[OK] bleed hero + scroll header separation + editorial cards applied")
