[← Back to Topic 7](README.md)

# If you want to go further

**Practise.** Tell your report to a friend in 30 seconds, without opening the laptop. Did they remember the number?

**Challenge.** Nila asks: “Do **Plus** members order more often than **Basic** customers?” Write one query on `silver_orders` that gives her one clear answer.

<details><summary>Compare your answers</summary>

```sql
SELECT c.plan,
       COUNT(*) AS delivered,
       COUNT(DISTINCT o.customer_id) AS customers,
       ROUND(COUNT(*) / COUNT(DISTINCT o.customer_id), 1) AS orders_each
FROM silver_orders AS o
JOIN customers AS c ON o.customer_id = c.customer_id
WHERE o.status = 'delivered'
  AND o.order_date <= '2026-11-30'
GROUP BY c.plan
ORDER BY orders_each DESC
```

| plan | delivered | customers | orders_each |
|---|---|---|---|
| Plus | 19705 | 1838 | 10.7 |
| Basic | 27760 | 6095 | 4.6 |

Divide by the number of customers. A larger group always has more orders, so the count alone is not a fair answer.

</details>

## Good reading

- [Databricks: visualization types](https://docs.databricks.com/aws/en/visualizations/visualization-types). Find the best chart for one comparison.
