from pathlib import Path
import pandas as pd


def clean(orders):
    orders = orders.copy()  # The raw table stays as it was

    # Your turn. Write one rule under each line.
    # Rule 1: tidy the spelling of status

    # Rule 2: keep each order_id once

    # Rule 3: remove the test orders

    # Rule 4: fill an empty rider_id with "Not recorded"

    return orders


if __name__ == "__main__":
    folder = Path(__file__).parent / "supplied"
    raw = pd.read_csv(folder / "monday_orders.csv")
    good = clean(raw)
    print("Raw rows:", len(raw))
    print("Clean orders:", len(good))
    print("Delivered:", (good["status"] == "delivered").sum())
