from supplied.orders import first_batch


def count_delivered(orders):
    count = 0
    for order in orders:
        if order["status"] == "delivered":
            count = count + 1
    return count


print("Rows:", len(first_batch))
print("Delivered rows:", count_delivered(first_batch))
