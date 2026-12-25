from pathlib import Path
import pandas as pd

folder = Path(__file__).parent / "supplied"
orders = pd.read_csv(folder / "monday_orders.csv")

is_repeat = orders["order_id"].duplicated()
print("Repeated rows:", is_repeat.sum())
print(orders[is_repeat][["order_id", "order_time", "amount"]].to_string())
