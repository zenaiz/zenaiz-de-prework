"""Gold: one small table that answers the manager's questions."""
from pathlib import Path
import pandas as pd

OUTPUT = Path(__file__).parent / "output"


def build_gold(orders, stores):
    delivered = orders[orders["status"] == "delivered"].copy()
    # TRY 1: Add a column called late. It is True when minutes is more than 15.

    gold = delivered.groupby(["order_date", "store_id"], as_index=False).agg(
        delivered_orders=("order_id", "count"),
        sales=("amount", "sum"),
        # TRY 2: Add late_orders here. Use the sum of the late column.
    )
    return gold.merge(stores, on="store_id", how="left")


if __name__ == "__main__":
    file = OUTPUT / "silver" / "orders.csv"
    if not file.exists():
        raise SystemExit("Run 2_silver.py first.")
    stores = pd.read_csv(OUTPUT / "bronze" / "stores.csv")
    gold = build_gold(pd.read_csv(file), stores)

    folder = OUTPUT / "gold"
    folder.mkdir(parents=True, exist_ok=True)
    gold.to_csv(folder / "daily_store.csv", index=False)
    print("Gold rows:", len(gold))
    monday = gold[gold["order_date"] == "2027-01-04"]
    print("Monday's delivered orders:", monday["delivered_orders"].sum())
