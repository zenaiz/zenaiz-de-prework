"""Working copy for Topic 3. Try your own report first."""
from pathlib import Path
import pandas as pd


def health_report(orders):
    status = orders["status"].str.strip().str.lower()
    return {
        "rows": len(orders),
        "repeats": int(orders["order_id"].duplicated().sum()),
        "tests": int(orders["order_id"].str.startswith("TEST").sum()),
        "cancelled": int((status == "cancelled").sum()),
    }


if __name__ == "__main__":
    here = Path(__file__).parent
    if here.name == "if-stuck":
        here = here.parent
    folder = here / "supplied"
    orders = pd.read_csv(folder / "monday_orders.csv")
    for name, count in health_report(orders).items():
        print(name, "=", count)
