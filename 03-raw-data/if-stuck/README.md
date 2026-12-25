[← Back to Topic 3](../README.md)

> **Try the step yourself first.** Come here after 15 minutes.

# How the answer works

[Open the working copy](solution.py) or run `python 03-raw-data/if-stuck/solution.py` from the project folder.

```python
def health_report(orders):
    status = orders["status"].str.strip().str.lower()
    return {
        "rows": len(orders),
        "repeats": int(orders["order_id"].duplicated().sum()),
        "tests": int(orders["order_id"].str.startswith("TEST").sum()),
        "cancelled": int((status == "cancelled").sum()),
    }
```

Each line asks every row a yes or no question, then counts the yes answers. Python counts True as 1 and False as 0, so `sum()` gives the count. `int(...)` turns the result into a plain whole number.

**The report changes nothing.** `status` is a separate copy of the column. The file and the table stay as they were.

**Going back:** type the three lines into `4_try_health_report.py` yourself, then run the check.
