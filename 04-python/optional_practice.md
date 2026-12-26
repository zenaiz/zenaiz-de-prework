[← Back to Topic 4](README.md)

# If you want to go further

**Practise.** MangoLane changes the rule: an order is late after 12 minutes, not 15. Change `delivery_label` in notebook 6 so that the limit is a second input. What do you get for 14 minutes with each limit?

**Challenge.** Write a function that adds up the amounts of the real, delivered orders in `orders_8`. Use your three rules.

<details><summary>Compare your answers</summary>

```python
def delivery_label(minutes, limit=15):
    if minutes <= limit:
        return "On time"
    return "Late"

print(delivery_label(14))
print(delivery_label(14, 12))
```

```text
On time
Late
```

```python
def real_sales(orders):
    seen = []
    total = 0
    for order in orders:
        order_id = order["order_id"]
        if order_id in seen or order_id.startswith("TEST"):
            continue
        seen.append(order_id)
        if order["status"].lower() == "delivered":
            total = total + order["amount"]
    return total

print("Real sales:", real_sales(orders_8))
```

```text
Real sales: 2560
```

In Practice 4 the total was 3131. The rules took away ₹571 that MangoLane never earned.

</details>

## Good reading

- [Python: defining functions](https://docs.python.org/3/tutorial/controlflow.html#defining-functions). Follow a value into a function and back out.
- [Python: dictionaries](https://docs.python.org/3/tutorial/datastructures.html#dictionaries). Compare them with one order.
