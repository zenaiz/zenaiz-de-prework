[← Back to Topic 2](README.md)

# If you want to go further

This page is optional.

**Challenge.** Write a function that counts how many orders each status has. Count each order number once. Use `second_batch`.

<details><summary>Compare</summary>

```python
def by_status(orders):
    counts = {}
    seen = []
    for order in orders:
        if order["order_id"] in seen:
            continue
        seen.append(order["order_id"])
        name = order["status"]
        counts[name] = counts.get(name, 0) + 1
    return counts
```

The answer is 3 delivered and 1 cancelled. `counts.get(name, 0)` means “the count so far, or 0 if this is the first one”.

</details>

**Read more:** [Python tutorial, dictionaries](https://docs.python.org/3/tutorial/datastructures.html#dictionaries)
