"""Check the four rules in 4_try_clean.py."""
from importlib import import_module
from pathlib import Path
import sys

import pandas as pd

try:
    clean = import_module("4_try_clean").clean
except Exception as error:
    sys.exit(f"Open 4_try_clean.py. Check the brackets and spaces.\n{type(error).__name__}: {error}")

monday = pd.read_csv(Path(__file__).parent / "supplied" / "monday_orders.csv")
other = pd.DataFrame({
    "order_id": ["M1", "M1", "TEST1", "M2", "M3"],
    "rider_id": [None, None, None, "D2", None],
    "status": [" Delivered", " Delivered", "delivered", "CANCELLED", "delivered "],
    "amount": [10, 10, 0, 20, 30],
})
before = monday.copy()
try:
    good, small = clean(monday), clean(other)
except Exception as error:
    sys.exit(f"Your clean function stopped. {type(error).__name__}: {error}")
if not isinstance(good, pd.DataFrame):
    sys.exit("End the function with return orders.")
ids = list(small["order_id"])
tests = [
    ("Spelling", set(good["status"]) == {"delivered", "cancelled"} and set(small["status"]) == {"delivered", "cancelled"},
     "Rule 1: put the tidy text back into orders[\"status\"]."),
    ("Repeats", good["order_id"].is_unique and ids.count("M1") == 1, "Rule 2: use drop_duplicates and keep the result: orders = ..."),
    ("Test orders", not good["order_id"].str.startswith("TEST").any() and "TEST1" not in ids, "Rule 3: keep the rows that are not tests: orders[~is_test]."),
    ("Riders", (good["rider_id"].isna().sum() == 0) and list(small["rider_id"])[-1] == "Not recorded", "Rule 4: use fillna(\"Not recorded\")."),
    ("Nothing else lost", len(good) == 56 and {"M1", "M2", "M3"} <= set(ids), "Keep cancelled orders. They are real orders."),
    ("Raw table unchanged", monday.equals(before), "Leave the first line, orders = orders.copy(), in place."),
]
passed = 0
for name, ok, tip in tests:
    print("PASS " if ok else "FIX  ", name, "" if ok else "- " + tip)
    passed += bool(ok)
print(f"{passed}/{len(tests)} checks passed")
if passed == len(tests):
    print("Monday's delivered orders:", (good["status"] == "delivered").sum())
sys.exit(0 if passed == len(tests) else 1)
