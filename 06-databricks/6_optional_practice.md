[← Back to Topic 6](README.md)

# If you want to go further

This page is optional.

**Challenge.** In your notebook, find the total sales of the 48 trusted orders. Add a new cell at the end.

<details><summary>Compare</summary>

```python
trusted.agg(F.sum("amount").alias("sales")).show()
```

The answer is 35565, the same as Monday’s sales in Topic 5. When two tools agree, you can trust the result more.

</details>

**Read more:** [PySpark DataFrame quickstart](https://spark.apache.org/docs/latest/api/python/getting_started/quickstart_df.html)
