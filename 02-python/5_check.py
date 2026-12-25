"""Check total_sales in 4_try_sales.py. It also tries orders you have not seen."""
from copy import deepcopy
from importlib import import_module
import sys

from supplied.orders import first_batch, second_batch

try:
    total_sales = import_module("4_try_sales").total_sales
except Exception as error:
    sys.exit(f"Open 4_try_sales.py. Check the colons and spaces.\n{type(error).__name__}: {error}")


def row(number, status, amount):
    return {"order_id": number, "status": status, "amount": amount}


cases = [
    ("Kavya's order, saved twice", first_batch, 240, "Add M101 once. Skip a number you have already seen."),
    ("The second batch", second_batch, 2105, "Skip the repeat and the cancelled order."),
    ("No orders", [], 0, "Start at zero. An empty list has no sales."),
    ("Only cancelled", [row("M201", "cancelled", 300)], 0, "A cancelled order earns nothing."),
    ("Same amount, different orders", [row("M301", "delivered", 100), row("M302", "delivered", 100)], 200,
     "Compare order numbers, not amounts."),
    ("Three copies", [row("M401", "delivered", 50)] * 3 + [row("M402", "delivered", 70)], 120,
     "Remember every number you have seen, not just the last one."),
]
passed = 0
for name, orders, expected, tip in cases:
    try:
        answer = total_sales(deepcopy(orders))
    except Exception as error:
        sys.exit(f"FIX   {name} - {type(error).__name__}: {error}")
    if answer is None:
        sys.exit("Your function did not give back a value. End it with return total.")
    good = answer == expected
    print("PASS " if good else "FIX  ", name, "" if good else f"- expected {expected}, got {answer}. {tip}")
    passed += good
print(f"{passed}/{len(cases)} checks passed")
sys.exit(0 if passed == len(cases) else 1)
