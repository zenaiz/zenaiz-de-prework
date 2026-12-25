[← Back to Topic 2](../README.md)

> **Try the step yourself first.** Come here after 15 minutes.

# How the answer works

[Open the working copy](solution.py) or run `python 02-python/if-stuck/solution.py` from the project folder.

```python
def total_sales(orders):
    total = 0
    seen = []
    for order in orders:
        if order["order_id"] in seen:
            continue
        seen.append(order["order_id"])
        if order["status"] == "delivered":
            total = total + order["amount"]
    return total
```

| Second batch | What happens | Total |
|---|---|---:|
| M101 | New and delivered, add ₹240 | 240 |
| M102 | New and delivered, add ₹1000 | 1240 |
| M101 | Seen before, skip it | 1240 |
| M105 | New, but cancelled | 1240 |
| M106 | New and delivered, add ₹865 | 2105 |

`total` and `seen` start fresh each time the function runs, so the first batch cannot change the second.

**Going back:** copy only the function into `4_try_sales.py`. Then explain to yourself what would happen if `return` were inside the loop.
