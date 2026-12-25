"""Check late_orders in 3_gold.py. Your saved files do not change."""
from importlib import import_module
from pathlib import Path
import sys

import pandas as pd

RAW = Path(__file__).parent / "supplied" / "raw"
try:
    build_gold = import_module("3_gold").build_gold
    build_silver = import_module("2_silver").build_silver
except Exception as error:
    sys.exit(f"Open 3_gold.py. Check the brackets and commas.\n{type(error).__name__}: {error}")

stores = pd.read_csv(RAW / "stores.csv")
raw = pd.concat([pd.read_csv(file) for file in sorted(RAW.glob("orders_*.csv"))], ignore_index=True)
orders, _ = build_silver(raw)
small = pd.DataFrame({
    "order_id": ["M1", "M2", "M3", "M4"], "order_date": ["2027-02-01"] * 4, "store_id": ["S1"] * 4,
    "status": ["delivered", "delivered", "delivered", "cancelled"], "minutes": [15, 16, 40, 60], "amount": [10, 20, 30, 40],
})
try:
    week, tiny = build_gold(orders, stores), build_gold(small, stores)
except Exception as error:
    sys.exit(f"build_gold stopped. {type(error).__name__}: {error}")
if "late_orders" not in week:
    sys.exit("FIX   late_orders is missing. Complete TRY 1 and TRY 2 in 3_gold.py, then save.")
monday = week[week["order_date"] == "2027-01-04"]
tests = [
    ("One row for each day and store", len(week) == 21, "Keep the groupby line as it was."),
    ("Monday still has 48 delivered orders", monday["delivered_orders"].sum() == 48, "Do not remove the late orders. Only count them."),
    ("Monday has 9 late orders", monday["late_orders"].sum() == 9, "Late means minutes > 15. Use the sum of the late column."),
    ("The week has 74 late orders", week["late_orders"].sum() == 74, "Count late orders for every day."),
    ("Exactly 15 minutes is on time", int(tiny["late_orders"].iloc[0]) == 2, "Use > 15, not >= 15."),
    ("Sales did not change", week["sales"].sum() == 271105, "Keep the sales line as it was."),
]
passed = 0
for name, ok, tip in tests:
    print("PASS " if ok else "FIX  ", name, "" if ok else "- " + tip)
    passed += bool(ok)
print(f"{passed}/{len(tests)} checks passed")
sys.exit(0 if passed == len(tests) else 1)
