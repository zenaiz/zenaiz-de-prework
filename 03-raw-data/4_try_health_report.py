from pathlib import Path
import pandas as pd


def health_report(orders):
    status = orders["status"].str.strip().str.lower()
    return {
        "rows": len(orders),
        "repeats": 0,    # Your turn: rows whose order_id came before
        "tests": 0,      # Your turn: order_id starts with TEST
        "cancelled": 0,  # Your turn: use the tidy status above
    }


if __name__ == "__main__":
    folder = Path(__file__).parent / "supplied"
    orders = pd.read_csv(folder / "monday_orders.csv")
    for name, count in health_report(orders).items():
        print(name, "=", count)
