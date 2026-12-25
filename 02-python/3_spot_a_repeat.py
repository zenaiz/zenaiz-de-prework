from supplied.orders import first_batch

seen = []
for order in first_batch:
    order_id = order["order_id"]
    if order_id in seen:
        print(order_id, "repeat, skip it")
    else:
        print(order_id, "new")
        seen.append(order_id)

print("Different orders:", len(seen))
