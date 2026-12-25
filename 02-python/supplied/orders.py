# Each dictionary is one row from the app. A row can be repeated.
kavya = {"order_id": "M101", "status": "delivered", "amount": 240}
rohan = {"order_id": "M102", "status": "delivered", "amount": 1000}
noor = {"order_id": "M105", "status": "cancelled", "amount": 460}
dev = {"order_id": "M106", "status": "delivered", "amount": 865}

# Kavya's order was saved twice.
first_batch = [kavya, kavya, noor]
second_batch = [kavya, rohan, kavya, noor, dev]
