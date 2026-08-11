orders = {
    "ORD-001": {
        "customer": "Anisha",
        "amount": 2500,
        "status": "Completed"
    },
    "ORD-002": {
        "customer": "Ravi",
        "amount": 1800,
        "status": "Pending"
    },
    "ORD-003": {
        "customer": "Maya",
        "amount": 3200,
        "status": "Completed"
    }
}

# Print every order ID and customer
for order_id, order_info in orders.items():
    print(f"Order ID: {order_id}, Customer: {order_info['customer']}")
    
    
# Print only completed orders
print("Completed Orders:")
for order_id, order_info in orders.items():
    if order_info["status"] == "Completed":
        print(f"Order ID: {order_id}, Customer: {order_info['customer']}, Amount: {order_info['amount']}, Status: {order_info['status']}")
        

# Calculate the total amount of completed orders
total_completed_amount = 0
for order_info in orders.values():
    if order_info["status"] == "Completed":
        total_completed_amount += order_info["amount"]
print(f"Total amount of completed orders: {total_completed_amount}")


# Count pending orders
pending_orders_count = 0
for order_info in orders.values():
    if order_info["status"] == "Pending":
        pending_orders_count += 1
print(f"Number of pending orders: {pending_orders_count}")


# Add a new order to the dictionary
orders["ORD-004"] = {
    "customer": "Deepak",
    "amount": 2100,
    "status": "Pending"
}

print("Updated Orders Dictionary:")
for order_id, order_info in orders.items():
    print(f"Order ID: {order_id}, Customer: {order_info['customer']}, Amount: {order_info['amount']}, Status: {order_info['status']}")
