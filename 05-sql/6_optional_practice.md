[← Back to Topic 5](README.md)

# If you want to go further

This page is optional.

**Challenge.** Which rider had the most late orders in the week? Use the `riders` table.

<details><summary>Compare</summary>

```sql
SELECT r.rider_name, COUNT(*) AS late
FROM orders AS o
JOIN riders AS r ON r.rider_id = o.rider_id
WHERE o.status = 'delivered' AND o.minutes > 15
GROUP BY r.rider_name
ORDER BY late DESC;
```

Mary has the most, with 16. **Be careful with this answer.** Mary may have had more orders or longer routes. A number tells you what happened, not why.

One more thing: these counts add up to 73, but the week has 74 late orders. One late order has no rider recorded, so `JOIN` leaves it out.

</details>

**Read more:** [SQL introduction, on the DuckDB site](https://duckdb.org/docs/stable/sql/introduction)
