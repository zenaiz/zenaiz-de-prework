[← Back to Topic 4](../README.md)

> **Try the step yourself first.** Come here after 15 minutes.

# How the answer works

[Open the working copy](solution.py) or run `python 04-clean-data/if-stuck/solution.py` from the project folder.

```python
def clean(orders):
    orders = orders.copy()  # The raw table stays as it was
    orders["status"] = orders["status"].str.strip().str.lower()
    orders = orders.drop_duplicates(subset="order_id", keep="first")
    orders = orders[~orders["order_id"].str.startswith("TEST")].copy()
    orders["rider_id"] = orders["rider_id"].fillna("Not recorded")
    return orders
```

| After this rule | Rows | Why |
|---|---:|---|
| Start | 62 | Every row from the app |
| 1. Tidy the spelling | 62 | Changes text, removes nothing |
| 2. Keep each order once | 58 | Four repeats go, M101 is one of them |
| 3. Remove the tests | 56 | Two test rows go |
| 4. Fill the empty riders | 56 | Changes text, removes nothing |

Of the 56 clean orders, 8 were cancelled. **That leaves 48 delivered.** Cancelled orders stay in the table because they really happened.

**Going back:** copy one rule at a time into `4_try_clean.py`. Run the file after each one and watch the count.
