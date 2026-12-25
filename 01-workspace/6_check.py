"""Check your laptop and your first change. It never asks for a password."""
from pathlib import Path
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[1]
fixes = 0


def test(name, ok, tip):
    global fixes
    print("PASS " if ok else "FIX  ", name, "" if ok else "- " + tip)
    fixes += not ok


test("Python " + sys.version.split()[0], sys.version_info[:2] in [(3, 12), (3, 13)],
     "Install Python 3.13. See 00-start-here.")
for package in ("pandas", "duckdb"):
    try:
        __import__(package)
        ok = True
    except ImportError:
        ok = False
    test(package, ok, "Run: python -m pip install -r tools/requirements.txt")
test("Project folder", (ROOT / "02-python").exists() and Path.cwd().resolve() == ROOT,
     "Open the folder where you can see 01-workspace, then open a new terminal.")
result = subprocess.run([sys.executable, str(ROOT / "01-workspace" / "4_try_order.py")], capture_output=True, text=True)
test("Kavya's order", result.stdout.strip() == "MangoLane | M101 | Delivered",
     "Save M101 and Delivered in 4_try_order.py. Check the capital letters.")
if fixes:
    sys.exit("Correct the first FIX line, save and run this again.")
print("Your laptop is ready. Now look for the same change on GitHub.")
