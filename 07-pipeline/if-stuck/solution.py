"""Working copy for Topic 7. Try your own change first. Compare it with 3_gold.py."""
from pathlib import Path
import pandas as pd

HERE = Path(__file__).parent
if HERE.name == "if-stuck":
    HERE = HERE.parent
OUTPUT = HERE / "output"


def build_gold(orders, stores):
    delivered = orders[orders["status"] == "delivered"].copy()
    delivered["late"] = delivered["minutes"] > 15

    gold = delivered.groupby(["order_date", "store_id"], as_index=False).agg(
        delivered_orders=("order_id", "count"),
        sales=("amount", "sum"),
        late_orders=("late", "sum"),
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
