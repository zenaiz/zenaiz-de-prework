from pathlib import Path
import pandas as pd

folder = Path(__file__).parent / "supplied"
orders = pd.read_csv(folder / "monday_orders.csv")

print("Rows and columns:", orders.shape)
print(orders.head(4).to_string())
