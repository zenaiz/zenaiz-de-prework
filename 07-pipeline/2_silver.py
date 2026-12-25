"""Silver: apply the four rules from Topic 4 to the whole week."""
from pathlib import Path
import pandas as pd

OUTPUT = Path(__file__).parent / "output"


def build_silver(raw):
    orders = raw.copy()
    orders["status"] = orders["status"].str.strip().str.lower()
    orders = orders.drop_duplicates(subset="order_id", keep="first")
    is_test = orders["order_id"].str.startswith("TEST")
    set_aside = orders[is_test]
    orders = orders[~is_test].copy()
    orders["rider_id"] = orders["rider_id"].fillna("Not recorded")
    orders["order_date"] = orders["order_time"].str[:10]
    return orders, set_aside


if __name__ == "__main__":
    files = sorted((OUTPUT / "bronze").glob("orders_*.csv"))
    if not files:
        raise SystemExit("Run 1_bronze.py first.")
    raw = pd.concat([pd.read_csv(file) for file in files], ignore_index=True)
    orders, set_aside = build_silver(raw)

    silver = OUTPUT / "silver"
    silver.mkdir(parents=True, exist_ok=True)
    orders.to_csv(silver / "orders.csv", index=False)
    set_aside.to_csv(silver / "set_aside.csv", index=False)
    print("Raw rows:", len(raw))
    print("Repeats removed:", len(raw) - len(orders) - len(set_aside))
    print("Tests set aside:", len(set_aside))
    print("Clean orders:", len(orders))
