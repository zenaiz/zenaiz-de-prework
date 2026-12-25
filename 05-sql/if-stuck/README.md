[← Back to Topic 5](../README.md)

> **Try the step yourself first.** Come here after 15 minutes.

# How the answer works

[Open the working copy](solution.sql) or run `python tools/run_sql.py 05-sql/if-stuck/solution.sql` from the project folder.

### Question 1

```sql
SELECT COUNT(*) FROM orders WHERE order_date = '2027-01-04' AND status = 'delivered';
```

`COUNT(*)` counts the rows that pass both conditions. It is 48, the same as your Python answer.

### Question 2

```sql
SELECT order_id FROM orders
WHERE order_date = '2027-01-04' AND status = 'delivered' AND minutes > 15
ORDER BY order_id;
```

One more condition gives nine orders: M114, M118, M121, M137, M142, M144, M149, M152 and M154.

### Question 3

```sql
SELECT s.store_name, COUNT(*) AS delivered
FROM orders AS o
JOIN stores AS s ON s.store_id = o.store_id
WHERE o.status = 'delivered'
GROUP BY s.store_name
ORDER BY delivered DESC;
```

There is no date condition, so this counts the whole week: Lake View 149, Station Road 118 and Garden Street 96.

### Question 4

```sql
SELECT order_date, SUM(amount) AS sales
FROM orders
WHERE status = 'delivered'
GROUP BY order_date
ORDER BY order_date;
```

`SUM(amount)` adds the money in each day’s group. The first day is ₹35,565.

**Going back:** copy one query at a time into `4_try_questions.sql`, under its own question. Keep the lines that start with `-- Question`.
