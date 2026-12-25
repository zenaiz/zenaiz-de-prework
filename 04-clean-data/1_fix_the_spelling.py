from pathlib import Path
import pandas as pd

folder = Path(__file__).parent / "supplied"
orders = pd.read_csv(folder / "monday_orders.csv")

print("Before:", orders["status"].nunique(), "spellings")
orders["status"] = orders["status"].str.strip().str.lower()
print("After:", orders["status"].nunique(), "spellings")
print(orders["status"].value_counts().to_string())
