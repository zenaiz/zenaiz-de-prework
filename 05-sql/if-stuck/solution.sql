-- Working copy for Topic 5. Try your own queries first.

-- Question 1
-- How many orders were delivered on Monday, 2027-01-04?
SELECT COUNT(*) FROM orders WHERE order_date = '2027-01-04' AND status = 'delivered';

-- Question 2
-- Which of Monday's delivered orders were late? Late means more than 15 minutes.
-- Return only order_id, sorted by order_id.
SELECT order_id FROM orders
WHERE order_date = '2027-01-04' AND status = 'delivered' AND minutes > 15
ORDER BY order_id;

-- Question 3
-- How many orders did each store deliver in the whole week?
-- Return store_name and the count, highest count first.
SELECT s.store_name, COUNT(*) AS delivered
FROM orders AS o
JOIN stores AS s ON s.store_id = o.store_id
WHERE o.status = 'delivered'
GROUP BY s.store_name
ORDER BY delivered DESC;

-- Question 4
-- What were the total sales for each day? Count delivered orders only.
-- Return order_date and the total, earliest day first.
SELECT order_date, SUM(amount) AS sales
FROM orders
WHERE status = 'delivered'
GROUP BY order_date
ORDER BY order_date;
