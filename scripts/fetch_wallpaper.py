from __future__ import annotations
from datetime import datetime
from pathlib import Path
import urllib.request

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "assets" / "daily-wallpaper.jpg"
FALLBACK = ROOT / "city.jpg"

# PCのロック画面/壁紙風の風景候補（Unsplash Source/検索ページ経由ではなく、ビルド時に取得して失敗時フォールバック）
CANDIDATES = [
    "https://images.unsplash.com/photo-1506744038136-46273834b3fb?auto=format&fit=crop&w=1920&q=85",
    "https://images.unsplash.com/photo-1464822759023-fed622ff2c3b?auto=format&fit=crop&w=1920&q=85",
    "https://images.unsplash.com/photo-1501785888041-af3ef285b470?auto=format&fit=crop&w=1920&q=85",
    "https://images.unsplash.com/photo-1518837695005-2083093ee35b?auto=format&fit=crop&w=1920&q=85",
    "https://images.unsplash.com/photo-1470770841072-f978cf4d019e?auto=format&fit=crop&w=1920&q=85",
    "https://images.unsplash.com/photo-1441974231531-c6227db76b6e?auto=format&fit=crop&w=1920&q=85",
    "https://images.unsplash.com/photo-1507525428034-b723cf961d3e?auto=format&fit=crop&w=1920&q=85",
]

def main() -> None:
    OUT.parent.mkdir(parents=True, exist_ok=True)
    seed = int(datetime.now().strftime("%Y%m%d"))
    ordered = CANDIDATES[seed % len(CANDIDATES):] + CANDIDATES[:seed % len(CANDIDATES)]
    for url in ordered:
        try:
            req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
            with urllib.request.urlopen(req, timeout=15) as resp:
                data = resp.read()
                if len(data) > 20000:
                    OUT.write_bytes(data)
                    print(f"[OK] fetched wallpaper from {url}")
                    return
        except Exception as e:
            print(f"[WARN] skip {url}: {e}")
    if FALLBACK.exists():
        OUT.write_bytes(FALLBACK.read_bytes())
        print("[OK] used city.jpg fallback")

if __name__ == "__main__":
    main()
