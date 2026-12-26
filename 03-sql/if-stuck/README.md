[← Back to Topic 3](../README.md)

> **Try the step yourself first.** Come here after 15 minutes.

# The SQL answers, explained

There is often more than one right way. Your answer may look different and still be correct.

## 2 SQL 1 Find

**Practice 1.** Show the `order_id`, `rider` and `minutes` of the 5 **fastest** real deliveries. Ignore the test orders, which cost ₹1.

<details><summary>See the answer</summary>

```sql
SELECT order_id, rider, minutes
FROM orders
WHERE amount > 1 AND minutes IS NOT NULL
ORDER BY minutes, order_id
LIMIT 5
```

| order_id | rider | minutes |
|---|---|---|
| M101492 |  | 5 |
| M101614 | Rahul | 5 |
| M101985 | Anil | 5 |
| M102024 | Divya | 5 |
| M102089 | Salma | 5 |

Many orders took 5 minutes, so your five may be different. `IS NOT NULL` leaves out cancelled orders, which have no minutes.

</details>

**Practice 2.** Find all orders above ₹2,800 that were paid by **Card** on or after 20 November. Sort by date.

<details><summary>See the answer</summary>

```sql
SELECT order_id, order_date, amount
FROM orders
WHERE payment = 'Card'
  AND amount > 2800
  AND order_date >= '2026-11-20'
ORDER BY order_date, order_id
```

| order_id | order_date | amount |
|---|---|---|
| M137417 | 2026-11-22 | 2900 |
| M137770 | 2026-11-23 | 2900 |
| M148651 | 2026-11-29 | 2810 |

Dates can be compared like numbers. A later date is “bigger”.

</details>

**Practice 3.** List the stores in the **North** zone from the `stores` table. Show the oldest first.

<details><summary>See the answer</summary>

```sql
SELECT store_name, opened_year
FROM stores
WHERE zone = 'North'
ORDER BY opened_year
```

| store_name | opened_year |
|---|---|
| Green Park | 2023 |
| River Side | 2024 |
| Airport Road | 2025 |

The same words work on every table. Only the names change.

</details>

**Practice 4.** Which **Plus** customers live in **Hill Top** and joined in the first week of January 2025?

<details><summary>See the answer</summary>

```sql
SELECT customer_name, joined_on
FROM customers
WHERE plan = 'Plus'
  AND area = 'Hill Top'
  AND joined_on BETWEEN '2025-01-01' AND '2025-01-07'
ORDER BY joined_on
```

| customer_name | joined_on |
|---|---|
| Deepak G | 2025-01-03 |

Three conditions, joined with `AND`.

</details>

**Step 2.** Now use her customer number to find all her orders. Sort them by date.

<details><summary>See the answer</summary>

```sql
SELECT order_id, order_date, order_time, category, amount, status
FROM orders
WHERE customer_id = 'C2048'
ORDER BY order_date
```

| order_id | order_date | order_time | category | amount | status |
|---|---|---|---|---|---|
| M108635 | 2026-11-05 | 6:22 pm | Dairy | 310 | delivered |
| M123389 | 2026-11-14 | 6:21 pm | Fruits | 455 | delivered |
| M136670 | 2026-11-22 | 6:21 pm | Vegetables | 180 | delivered |
| M150000 | 2026-11-30 | 7:40 am | Fruits | 240 | delivered |
| M150000 | 2026-11-30 | 7:40 am | Fruits | 240 | delivered |

The last two rows are the same order, **M150000**, on 30 November at 07:40. The app froze, she tapped Pay again, and one order was saved twice.

</details>

## 3 SQL 2 Count

**Practice 5.** What is the average order amount for each payment type? Round it to a whole number. Leave out the ₹1 orders.

<details><summary>See the answer</summary>

```sql
SELECT payment, ROUND(AVG(amount)) AS average
FROM orders
WHERE amount > 1
GROUP BY payment
ORDER BY average DESC
```

| payment | average |
|---|---|
| Card | 499 |
| Wallet | 499 |
| Cash | 498 |
| UPI | 496 |

The averages are almost the same. That is also a finding: how people pay does not change how much they spend.

</details>

**Practice 6.** Which 3 riders made the most deliveries in the month?

<details><summary>See the answer</summary>

```sql
SELECT rider, COUNT(*) AS deliveries
FROM orders
WHERE rider IS NOT NULL
GROUP BY rider
ORDER BY deliveries DESC
LIMIT 3
```

| rider | deliveries |
|---|---|
| Imran | 2449 |
| Joseph | 2415 |
| Leela | 2380 |

Riders at busy stores have more deliveries. A big number does not always mean a better rider.

</details>

**Practice 7.** At which hours were there more than 5,000 orders?

<details><summary>See the answer</summary>

```sql
SELECT order_hour, COUNT(*) AS orders
FROM orders
GROUP BY order_hour
HAVING COUNT(*) > 5000
ORDER BY order_hour
```

| order_hour | orders |
|---|---|
| 19 | 6125 |
| 20 | 6112 |

Use `HAVING`, because you are filtering the count, not the rows.

</details>

**Practice 8.** Which order numbers appear more than once on 30 November? Show the first 5.

<details><summary>See the answer</summary>

```sql
SELECT order_id, COUNT(*) AS times
FROM orders
WHERE order_date = '2026-11-30'
GROUP BY order_id
HAVING COUNT(*) > 1
ORDER BY order_id
LIMIT 5
```

| order_id | times |
|---|---|
| M149965 | 2 |
| M149981 | 2 |
| M149993 | 2 |
| M150000 | 2 |
| M150033 | 2 |

**This is how data engineers find duplicates.** Kavya is on the list. Remove `LIMIT` and you’ll see 29 orders.

</details>

**The stores team** said 1,500. They knew that some orders were saved twice. Write their query.

<details><summary>See the answer</summary>

```sql
SELECT COUNT(DISTINCT order_id) AS stores_team
FROM orders
WHERE order_date = '2026-11-30'
```

| stores_team |
|---|
| 1500 |

They counted each order number once. That removed 29 repeats. But they kept cancelled and test orders.

</details>

Write the riders team’s query. Count every row that was delivered, in any spelling.

<details><summary>See the answer</summary>

```sql
SELECT COUNT(*) AS riders_team
FROM orders
WHERE order_date = '2026-11-30'
  AND LOWER(status) = 'delivered'
```

| riders_team |
|---|
| 1450 |

They removed cancelled orders. But they counted repeats and test orders.

</details>

## 4 SQL 3 Join

**Practice 9.** *“Which day were we slowest? Show me the 3 worst days, with the average minutes.”*

<details><summary>See the answer</summary>

```sql
SELECT order_date, ROUND(AVG(minutes), 1) AS average_minutes
FROM orders
GROUP BY order_date
ORDER BY average_minutes DESC
LIMIT 3
```

| order_date | average_minutes |
|---|---|
| 2026-11-12 | 17.6 |
| 2026-11-27 | 12.8 |
| 2026-11-05 | 11.2 |

**12 November.** It rained heavily all day. The table never says “rain”, but you can see it.

</details>

**Practice 10.** *“What did people buy on Mango Friday, 27 November?”* Show the number of orders for each category.

<details><summary>See the answer</summary>

```sql
SELECT category, COUNT(*) AS orders
FROM orders
WHERE order_date = '2026-11-27'
GROUP BY category
ORDER BY orders DESC
```

| category | orders |
|---|---|
| Fruits | 1333 |
| Vegetables | 449 |
| Dairy | 435 |
| Snacks | 321 |
| Drinks | 264 |
| Household | 160 |

Fruits are far ahead. On a normal day, vegetables win.

</details>

**Practice 11.** *“What are our top 3 stores for sales in the evening, from 6 pm onwards?”* Use `order_hour >= 18`, and show the store names.

<details><summary>See the answer</summary>

```sql
SELECT s.store_name, SUM(o.amount) AS sales
FROM orders AS o
JOIN stores AS s ON o.store_id = s.store_id
WHERE o.order_hour >= 18
GROUP BY s.store_name
ORDER BY sales DESC
LIMIT 3
```

| store_name | sales |
|---|---|
| Market Square | 1804165 |
| Tech Street | 1470390 |
| Lake View | 1414540 |

`WHERE` comes after the `JOIN` and before the `GROUP BY`.

</details>

**Practice 12.** *“Who are our 5 best customers this month? I want to thank them.”* Show the name, area and total amount.

<details><summary>See the answer</summary>

```sql
SELECT c.customer_name, c.area, SUM(o.amount) AS total
FROM orders AS o
JOIN customers AS c ON o.customer_id = c.customer_id
GROUP BY o.customer_id, c.customer_name, c.area
ORDER BY total DESC
LIMIT 5
```

| customer_name | area | total |
|---|---|---|
| Suresh M | Garden Street | 14865 |
| Pranav L | Tech Street | 13165 |
| Sneha D | Old Town | 12790 |
| Pooja D | Station Road | 12545 |
| Pooja D | Garden Street | 12430 |

Group by `customer_id` too. Two customers can have the same name, and you don’t want to add them together.

</details>
