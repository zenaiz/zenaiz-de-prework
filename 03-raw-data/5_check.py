"""Check health_report in 4_try_health_report.py."""
from importlib import import_module
from pathlib import Path
import sys

import pandas as pd

try:
    health_report = import_module("4_try_health_report").health_report
except Exception as error:
    sys.exit(f"Open 4_try_health_report.py. Check the brackets and commas.\n{type(error).__name__}: {error}")

monday = pd.read_csv(Path(__file__).parent / "supplied" / "monday_orders.csv")
other = pd.DataFrame({
    "order_id": ["M1", "M1", "M1", "TEST9", "M2", "M3", "LATEST1"],
    "status": ["delivered", "delivered", "delivered", "delivered", " Cancelled", "CANCELLED ", "delivered"],
})
tips = {
    "rows": "Leave this line as it was: len(orders).",
    "repeats": 'Use orders["order_id"].duplicated().sum().',
    "tests": 'Use orders["order_id"].str.startswith("TEST").sum().',
    "cancelled": 'Compare the tidy status: (status == "cancelled").sum().',
}
cases = [("Monday", monday, {"rows": 62, "repeats": 4, "tests": 2, "cancelled": 8}),
         ("Another file", other, {"rows": 7, "repeats": 2, "tests": 1, "cancelled": 2})]
passed = total = 0
for title, orders, expected in cases:
    try:
        report = health_report(orders.copy())
    except Exception as error:
        sys.exit(f"FIX   {title} - {type(error).__name__}: {error}")
    for name, count in expected.items():
        total += 1
        good = report.get(name) == count
        print("PASS " if good else "FIX  ", title, name, "" if good else f"- expected {count}, got {report.get(name)}. {tips[name]}")
        passed += good
print(f"{passed}/{total} checks passed")
sys.exit(0 if passed == total else 1)
