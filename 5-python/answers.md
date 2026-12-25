[← Back to Python for Data](README.md)

# Answers: Python for Data

Try each task for 10 minutes first. There is often more than one right way, so your answer may look different and still be correct.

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

## 7 Python 3 PySpark

Use `clean`. Keep only the rows for Monday that were delivered, then count them.

<details><summary>See the answer</summary>

```python
monday = clean.filter("order_date = '2026-11-30' AND status = 'delivered'")
answer = monday.count()
print("Delivered on Monday:", answer)
```

```text
Delivered on Monday: 1411
```

**1,411.** You can write the filter in one line, or use `.filter()` two times. Both are fine.

</details>

**Practice 6.** How many orders were delivered on Mango Friday, 27 November?

<details><summary>See the answer</summary>

```python
friday = clean.filter("order_date = '2026-11-27' AND status = 'delivered'")
print(friday.count())
```

```text
2733
```

The raw file has 2,962 rows for that day. The clean answer is lower.

</details>

**Practice 7.** Show the total sales of delivered orders for each day. Sort by date. Then make a **line chart** from the result.

<details><summary>See the answer</summary>

```python
daily = (
    clean
    .filter("status = 'delivered'")
    .groupBy("order_date")
    .agg(F.sum("amount").alias("sales"))
    .orderBy("order_date")
)
display(daily)
```

| order_date | sales |
|---|---|
| 2026-11-01 | 882370 |
| 2026-11-02 | 690610 |
| 2026-11-03 | 667645 |
| 2026-11-04 | 692440 |
| 2026-11-05 | 721880 |
| 2026-11-06 | 785280 |
| 2026-11-07 | 880810 |
| 2026-11-08 | 875595 |

*First 8 of 30 rows.*

You should see gentle waves, because weekends are busier, and one sharp peak on 27 November.

</details>

**Practice 8.** Join `clean` with the `stores` table and show the late percentage for each store, highest first. Does Airport Road still come first?

<details><summary>See the answer</summary>

```python
stores = spark.table("stores")

late = (
    clean
    .filter("status = 'delivered'")
    .join(stores, "store_id")
    .withColumn("late", F.when(F.col("minutes") > 15, 1).otherwise(0))
    .groupBy("store_name")
    .agg(F.round(100 * F.avg("late"), 1).alias("late_percent"))
    .orderBy("late_percent", ascending=False)
)
display(late)
```

| store_name | late_percent |
|---|---|
| Airport Road | 23.3 |
| Old Town | 5.4 |
| Garden Street | 5.2 |
| Green Park | 5.1 |
| River Side | 5 |
| College Road | 4.9 |
| Lake View | 4.9 |
| Tech Street | 4.9 |

*First 8 of 12 rows.*

This is the hardest one. `F.when(...).otherwise(...)` is the same idea as `CASE` in SQL. Airport Road is still first, so the finding was real.

</details>
