[← Back to Topic 6](README.md)

# If you want to go further

**Practise.** Add a fifth check to the pipeline: no order may have an amount of zero or less. Does it pass?

**Challenge.** The gold table has one row for each day. Make a second gold table with one row for each store. Call it `gold_stores`.

<details><summary>Compare your answers</summary>

Add this line inside `checks`:

```python
    "Every amount is above zero": silver.filter("amount <= 0").count() == 0,
```

It says **PASS**. Now put this in a new cell at the end:

```python
gold_stores = (
    spark.table("silver_orders")
    .filter("status = 'delivered'")
    .join(spark.table("stores"), "store_id")
    .groupBy("store_name")
    .agg(F.count("*").alias("delivered"), F.sum("amount").alias("sales"))
)

gold_stores.write.mode("overwrite").saveAsTable("gold_stores")
display(spark.table("gold_stores").orderBy("delivered", ascending=False).limit(3))
```

| store_name | delivered | sales |
|---|---|---|
| Market Square | 7341 | 3619205 |
| Tech Street | 6285 | 3119820 |
| Lake View | 5806 | 2882090 |

These numbers are for November and 1 December together. Both gold tables start from the same clean Silver table, so they always agree.

</details>

## Good reading

- [Databricks: medallion architecture](https://docs.databricks.com/aws/en/lakehouse/medallion). Bronze, Silver and Gold, as companies use them.
