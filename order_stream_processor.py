import random

def stream_generator():
    """
    A generator function that yields data for streaming.
    """
    counter = 0
    max_orders = 100
    while True:
        order={
                "order_id": str(random.randint(100000, 999999)),
                "customer_id": random.randint(1, 1000),
                "product_id": random.randint(1, 100),
                "quantity": random.randint(0, 10),
                "price": random.uniform(-20.0, 100.0)
        }
        counter += 1
        yield order
        if counter > max_orders:
                break
all_orders = (order for order in stream_generator() if order["price"] > 0 and order["quantity"] > 0)
all_IDS = set()
no_duplicates = []
def process_orders():
    """
    Function to process orders, remove duplicates, and calculate total.
    """
    for order in all_orders:
        if order["order_id"] in all_IDS:
                print(f"duplicate order found: {order['order_id']}")
                continue

        all_IDS.add(order["order_id"])
        order["total"] = order["quantity"] * order["price"]
        no_duplicates.append(order)

def show_orders():
    """
    Function to display all unique orders.
    """
    for order in no_duplicates:
        print(order)
if __name__ == "__main__":
    process_orders()
    show_orders()