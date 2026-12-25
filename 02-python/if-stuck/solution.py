"""Working copy for Topic 2. Try your own loop first."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from supplied.orders import first_batch, second_batch


def total_sales(orders):
    total = 0
    seen = []
    for order in orders:
        if order["order_id"] in seen:
            continue
        seen.append(order["order_id"])
        if order["status"] == "delivered":
            total = total + order["amount"]
    return total


if __name__ == "__main__":
    print("First batch:", total_sales(first_batch))
    print("Second batch:", total_sales(second_batch))
