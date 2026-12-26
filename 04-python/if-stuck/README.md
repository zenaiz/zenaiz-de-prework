[← Back to Topic 4](../README.md)

> **Try the step yourself first.** Come here after 15 minutes.

# The Python answers, explained

There is often more than one right way. Your answer may look different and still be correct.

## 5 Python 1 Basics

**Practice 1.** MangoLane gives 1 point for every ₹10 spent. An order costs 780. Make a variable called `points` and print the sentence `You earned 78 points`.

<details><summary>See the answer</summary>

```python
amount = 780
points = amount // 10
print(f"You earned {points} points")
```

```text
You earned 78 points
```

`//` divides and drops the part after the point. With `/` you would get 78.0.

</details>

**Practice 2.** Here are the delivery times of six orders. Print the average, with one number after the point.

<details><summary>See the answer</summary>

```python
times = [12, 9, 21, 14, 8, 17]
average = sum(times) / len(times)
print(round(average, 1))
```

```text
13.5
```

The total divided by how many there are. `round(..., 1)` keeps one number after the point.

</details>

**Practice 3. The delivery fee.** Plus customers pay 0. Everyone else pays 25, but orders of 500 or more are free. Print the fee for this customer. Then change the values and test all the cases.

<details><summary>See the answer</summary>

```python
plan = "Basic"
amount = 340

if plan == "Plus":
    fee = 0
elif amount >= 500:
    fee = 0
else:
    fee = 25

print("Delivery fee:", fee)
```

```text
Delivery fee: 25
```

Test three cases: Plus with 340, Basic with 340 and Basic with 500. You should get 0, 25 and 0. Good engineers always test the edges, such as exactly 500.

</details>

## 6 Python 2 Loops

**Practice 4.** Add up the amounts of all eight orders with a loop. (You’ll get the wrong total for sales, because the data is dirty. That’s fine for now.)

<details><summary>See the answer</summary>

```python
total = 0
for order in orders_8:
    total = total + order["amount"]
print("Total:", total)
```

```text
Total: 3131
```

3,131 is too high. Kavya is counted twice, and a cancelled order and a test order are included.

</details>

**Practice 5.** Write a function `is_test(order_id)` that returns `True` when the order number starts with TEST. Try it with both orders.

<details><summary>See the answer</summary>

```python
def is_test(order_id):
    return order_id.startswith("TEST")

print(is_test("TEST0256"))
print(is_test("M150000"))
```

```text
True
False
```

`startswith` already gives `True` or `False`, so you can return it directly.

</details>

Complete the function.

<details><summary>See the answer</summary>

```python
def count_real_deliveries(orders):
    seen = []
    count = 0
    for order in orders:
        order_id = order["order_id"]
        if order_id in seen:
            continue
        seen.append(order_id)
        if order_id.startswith("TEST"):
            continue
        if order["status"].lower() == "delivered":
            count = count + 1
    return count

print("Real deliveries:", count_real_deliveries(orders_8))
```

```text
Real deliveries: 5
```

`continue` means *skip the rest and go to the next order*. If you got 6, check for repeats. If you got 4, check the spelling rule.

</details>
