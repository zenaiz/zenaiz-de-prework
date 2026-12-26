[← Back to Topic 2](README.md)

# If you want to go further

**Practise.** At the end of the tour notebook, add a **Code** cell. Count the rows for each type of payment. Then draw a bar chart.

**Challenge.** Which area has the most customers? Use the `customers` table.

<details><summary>Compare your answers</summary>

```sql
SELECT payment, COUNT(*) AS orders
FROM orders
GROUP BY payment
ORDER BY orders DESC
```

| payment | orders |
|---|---|
| UPI | 32030 |
| Card | 9024 |
| Cash | 7094 |
| Wallet | 3054 |

```sql
SELECT area, COUNT(*) AS customers
FROM customers
GROUP BY area
ORDER BY customers DESC
LIMIT 3
```

| area | customers |
|---|---|
| Market Square | 1197 |
| Tech Street | 1046 |
| Lake View | 959 |

Begin each cell with `%sql`. Only the table and the column changed.

</details>

## Good reading

- [Databricks: notebooks](https://docs.databricks.com/aws/en/notebooks/). Look at how cells and languages work.
- [Databricks: visualizations](https://docs.databricks.com/aws/en/visualizations/). See the other chart types.
