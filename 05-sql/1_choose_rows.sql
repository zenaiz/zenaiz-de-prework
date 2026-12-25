-- Step 1. Show the five largest delivered orders on Monday.
SELECT order_id, store_id, amount
FROM orders
WHERE order_date = '2027-01-04'
  AND status = 'delivered'
ORDER BY amount DESC, order_id
LIMIT 5;
