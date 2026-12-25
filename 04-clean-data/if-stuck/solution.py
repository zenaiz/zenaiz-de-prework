"""Working copy for Topic 4. Try your own rules first."""
from pathlib import Path
import pandas as pd


def clean(orders):
    orders = orders.copy()  # The raw table stays as it was
    orders["status"] = orders["status"].str.strip().str.lower()
    orders = orders.drop_duplicates(subset="order_id", keep="first")
    orders = orders[~orders["order_id"].str.startswith("TEST")].copy()
    orders["rider_id"] = orders["rider_id"].fillna("Not recorded")
    return orders


if __name__ == "__main__":
    here = Path(__file__).parent
    if here.name == "if-stuck":
        here = here.parent
    folder = here / "supplied"
    raw = pd.read_csv(folder / "monday_orders.csv")
    good = clean(raw)
    print("Raw rows:", len(raw))
    print("Clean orders:", len(good))
    print("Delivered:", (good["status"] == "delivered").sum())
