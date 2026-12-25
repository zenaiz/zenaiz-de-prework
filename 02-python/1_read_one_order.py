order = {
    "order_id": "M101",
    "status": "delivered",
    "amount": 240
}

print(order["order_id"], "costs", order["amount"])
if order["status"] == "delivered":
    print("Count this order")
else:
    print("Skip this order")
