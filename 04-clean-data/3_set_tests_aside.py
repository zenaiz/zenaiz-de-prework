from pathlib import Path
import pandas as pd

folder = Path(__file__).parent / "supplied"
orders = pd.read_csv(folder / "monday_orders.csv")

is_test = orders["order_id"].str.startswith("TEST")
set_aside = orders[is_test]
orders = orders[~is_test]

print("Set aside:", len(set_aside))
print(set_aside[["order_id", "amount"]].to_string())
print("Kept:", len(orders))
