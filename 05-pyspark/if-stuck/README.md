[← Back to Topic 5](../README.md)

> **Try the step yourself first.** Come here after 15 minutes.

# The PySpark answers, explained

There is often more than one right way. Your answer may look different and still be correct.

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
