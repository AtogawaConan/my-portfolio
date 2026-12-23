from pathlib import Path

css_path = Path("style.css")
css = css_path.read_text(encoding="utf-8") if css_path.exists() else ""

marker = "/* ===== OVERRIDE: STRICT FLAT CARDS & FULLER HERO ===== */"
if marker in css:
    css = css.split(marker)[0]

override = f"""{marker}
/* ホームの写真をさらに大きく・明るく写す */
.tg-hero {{
  position: relative !important;
  width: 100% !important;
  min-height: 78vh !important;
  height: clamp(680px, 96vh, 1120px) !important;
  margin-top: 20px !important;
  overflow: hidden !important;
  border-bottom: 1px solid var(--ink) !important;
  box-shadow: none !important;
  transform: none !important;
}}

.tg-hero img {{
  width: 100% !important;
  height: 100% !important;
  object-fit: cover !important;
  filter: brightness(0.92) contrast(1.03) !important;
  transform: none !important;
  transition: none !important;
}}

.tg-hero:hover img {{
  transform: none !important;
}}

.tg-hero::after {{
  background: linear-gradient(
    to top,
    rgba(20, 20, 20, 0.56) 0%,
    rgba(20, 20, 20, 0.14) 38%,
    rgba(20, 20, 20, 0) 70%
  ) !important;
}}

/* 触れても浮き彫り・影・移動・色変化を一切出さない完全フラット台帳 */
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
  display: flex !important;
  flex-direction: column !important;
  justify-content: space-between !important;
  gap: 18px !important;
  padding: 28px 26px !important;
  background: var(--paper) !important;
  background-image: none !important;
  border: none !important;
  border-right: 1px solid var(--hair) !important;
  border-bottom: 1px solid var(--hair) !important;
  border-radius: 0 !important;
  box-shadow: none !important;
  filter: none !important;
  transform: none !important;
  translate: none !important;
  transition: none !important;
}}

.tg-card::before,
.tg-card::after,
.tg-card--editorial::before,
.tg-card--editorial::after,
.tg-card--ledger::before,
.tg-card--ledger::after {{
  display: none !important;
  content: none !important;
}}

.tg-card:hover,
.tg-card:focus-visible,
.tg-card--editorial:hover,
.tg-card--editorial:focus-visible,
.tg-card--ledger:hover,
.tg-card--ledger:focus-visible,
.tgrv-card:hover {{
  background: var(--paper) !important;
  background-image: none !important;
  box-shadow: none !important;
  filter: none !important;
  transform: none !important;
  translate: none !important;
  padding-left: 26px !important;
}}

.tg-card:hover .tg-card-cta,
.tg-card--editorial:hover .tg-card-cta {{
  color: var(--accent-green) !important;
  border-bottom-color: var(--accent-green) !important;
}}

@media (max-width: 960px) {{
  .tg-hero {{
    min-height: 62vh !important;
    height: clamp(460px, 72vh, 720px) !important;
  }}
  .tg-cards,
  .tg-cards--ledger {{
    grid-template-columns: 1fr !important;
  }}
  .tg-card,
  .tg-card--editorial,
  .tg-card--ledger {{
    border-right: none !important;
  }}
}}
"""

css_path.write_text(css.rstrip() + "\n\n" + override.strip() + "\n", encoding="utf-8")
print("[OK] strict flat cards and taller/brighter hero applied")
