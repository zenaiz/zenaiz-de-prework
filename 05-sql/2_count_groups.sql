-- Step 2. Count Monday's delivered orders for each store.
SELECT store_id, COUNT(*) AS delivered
FROM orders
WHERE order_date = '2027-01-04'
  AND status = 'delivered'
GROUP BY store_id
ORDER BY delivered DESC;
