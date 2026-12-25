"""Supplied. Turn the pipeline's files into one dashboard page."""
from base64 import b64encode
from pathlib import Path
import json

import pandas as pd

HERE = Path(__file__).parent


def build_page(output):
    raw = pd.concat([pd.read_csv(file) for file in sorted((output / "bronze").glob("orders_*.csv"))])
    raw["day"] = raw["order_time"].str[:10]
    delivered_row = raw["status"].str.strip().str.lower() == "delivered"
    aside = pd.read_csv(output / "silver" / "set_aside.csv")
    aside["day"] = aside["order_time"].str[:10]
    gold = pd.read_csv(output / "gold" / "daily_store.csv")
    has_late = "late_orders" in gold
    days = []
    for day, rows in raw.groupby("day"):
        mine = gold[gold["order_date"] == day]
        days.append({
            "day": day,
            "name": pd.Timestamp(day).strftime("%A"),
            "app": len(rows),
            "stores": int(rows["order_id"].nunique()),
            "riders": int(delivered_row[raw["day"] == day].sum()),
            "tests": int((aside["day"] == day).sum()),
            "delivered": int(mine["delivered_orders"].sum()),
            "sales": int(mine["sales"].sum()),
            "late": int(mine["late_orders"].sum()) if has_late else None,
            "split": [{"name": row["store_name"], "count": int(row["delivered_orders"])}
                      for _, row in mine.sort_values("delivered_orders", ascending=False).iterrows()],
        })
    logo = "data:image/webp;base64," + b64encode((HERE / "zenaiz.webp").read_bytes()).decode()
    template = (HERE / "dashboard.html").read_text(encoding="utf-8")
    return template.replace("__DATA__", json.dumps(days)).replace("__LOGO__", logo)
