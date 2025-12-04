# app.py
from inventory import INVENTORY

# Initial attempt to calculate total value
def calculate_total_value(inventory_list):
    total = 0
    for item in inventory_list:
        # Initial logic might have a bug or be incomplete
        total += item["price"] 
    return total

if __name__ == "__main__":
    total_stock_value = calculate_total_value(INVENTORY)
    print(f"Total Stock Value: {total_stock_value}")
