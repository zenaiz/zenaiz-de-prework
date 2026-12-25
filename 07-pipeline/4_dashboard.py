"""Open MangoLane's morning dashboard in your browser. It reads the files your pipeline made."""
from pathlib import Path
import sys
import webbrowser

from supplied.page import build_page

OUTPUT = Path(__file__).parent / "output"

if __name__ == "__main__":
    if not (OUTPUT / "gold" / "daily_store.csv").exists():
        raise SystemExit("Run 3_gold.py first.")
    page = OUTPUT / "dashboard.html"
    page.write_text(build_page(OUTPUT), encoding="utf-8")
    print("Dashboard ready:", page)
    if "--quiet" not in sys.argv:
        webbrowser.open(page.resolve().as_uri())
