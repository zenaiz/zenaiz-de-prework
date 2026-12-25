from pathlib import Path
import pandas as pd

folder = Path(__file__).parent / "supplied"
orders = pd.read_csv(folder / "monday_orders.csv")

print("Before:", len(orders), "rows")
orders = orders.drop_duplicates(subset="order_id", keep="first")
print("After:", len(orders), "rows")
