[← Back to Topic 5](README.md)

# If you want to go further

**Practise.** Use `clean`. How many orders were delivered in each zone in the month? Join the `stores` table and show the biggest first.

**Challenge.** On which 3 days did customers cancel the most, as a percentage of all orders?

<details><summary>Compare your answers</summary>

```python
stores = spark.table("stores")

by_zone = (
    clean
    .filter("status = 'delivered'")
    .join(stores, "store_id")
    .groupBy("zone")
    .count()
    .orderBy("count", ascending=False)
)
display(by_zone)
```

| zone | count |
|---|---|
| Central | 13835 |
| South | 9022 |
| North | 8534 |
| West | 8048 |
| East | 8026 |

```python
cancelled = (
    clean
    .withColumn("cancelled", F.when(F.col("status") == "cancelled", 1).otherwise(0))
    .groupBy("order_date")
    .agg(F.round(100 * F.avg("cancelled"), 1).alias("cancelled_percent"))
    .orderBy(F.col("cancelled_percent").desc(), "order_date")
    .limit(3)
)
display(cancelled)
```

| order_date | cancelled_percent |
|---|---|
| 2026-11-14 | 5.6 |
| 2026-11-09 | 5.5 |
| 2026-11-10 | 5.5 |

The average of ones and zeros is a share. You used the same idea for late orders.

</details>

## Good reading

- [Spark: DataFrame quick start](https://spark.apache.org/docs/latest/api/python/getting_started/quickstart_df.html). Find `filter` and `groupBy`.
- [Databricks: PySpark basics](https://docs.databricks.com/aws/en/pyspark/basics). Compare its cleaning steps with your three rules.
