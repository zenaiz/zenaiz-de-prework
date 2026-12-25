-- Step 3. The same count, with the store's name instead of its ID.
SELECT s.store_name, COUNT(*) AS delivered
FROM orders AS o
JOIN stores AS s ON s.store_id = o.store_id
WHERE o.order_date = '2027-01-04'
  AND o.status = 'delivered'
GROUP BY s.store_name
ORDER BY delivered DESC;
