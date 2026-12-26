[← Back to Topic 3](README.md)

# If you want to go further

**Practise.** Which 3 stores cancelled the most orders in the month? Count each order number once, and show the store names.

**Challenge.** On rainy 12 November, how much slower was each store than on its other days? Show the 3 stores with the biggest difference. Use `CASE` inside `AVG`.

<details><summary>Compare your answers</summary>

```sql
SELECT s.store_name, COUNT(DISTINCT o.order_id) AS cancelled
FROM orders AS o
JOIN stores AS s ON o.store_id = s.store_id
WHERE LOWER(o.status) = 'cancelled'
GROUP BY s.store_name
ORDER BY cancelled DESC
LIMIT 3
```

| store_name | cancelled |
|---|---|
| Market Square | 369 |
| Tech Street | 332 |
| Lake View | 309 |

```sql
SELECT s.store_name,
       ROUND(AVG(CASE WHEN o.order_date = '2026-11-12' THEN o.minutes END)
           - AVG(CASE WHEN o.order_date <> '2026-11-12' THEN o.minutes END), 1) AS slower_by
FROM orders AS o
JOIN stores AS s ON o.store_id = s.store_id
WHERE o.amount > 1
GROUP BY s.store_name
ORDER BY slower_by DESC
LIMIT 3
```

| store_name | slower_by |
|---|---|
| Old Town | 6.9 |
| Hill Top | 6.6 |
| Tech Street | 6.5 |

`CASE` with no `ELSE` gives an empty value, and `AVG` skips empty values. So each average sees only its own days.

</details>

## Good reading

- [PostgreSQL: aggregate functions](https://www.postgresql.org/docs/16/tutorial-agg.html). Another database, but the same `COUNT`, `GROUP BY` and `HAVING`.
- [Databricks: SELECT](https://docs.databricks.com/aws/en/sql/language-manual/sql-ref-syntax-qry-select). Find the five questions from this topic in one page.
