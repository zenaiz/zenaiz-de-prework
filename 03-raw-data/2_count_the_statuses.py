from pathlib import Path
import pandas as pd

folder = Path(__file__).parent / "supplied"
orders = pd.read_csv(folder / "monday_orders.csv")

print("As the app saved them:")
print(orders["status"].value_counts().to_string())

status = orders["status"].str.strip().str.lower()
print()
print("After tidying the spelling:")
print(status.value_counts().to_string())
