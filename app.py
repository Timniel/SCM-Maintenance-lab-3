# app.py (Updated for Corrective Maintenance)
from inventory import INVENTORY

def calculate_total_value(inventory_list):
    """
    Calculates the total monetary value of all stock items.
    The value is calculated as (quantity * price) for each item.
    """
    total = 0
    for item in inventory_list:
        # 🐛 FIX: Correctly calculate the value (quantity * price)
        total += item["quantity"] * item["price"] 
    return total

if __name__ == "__main__":
    total_stock_value = calculate_total_value(INVENTORY)
    print(f"Total Stock Value: {total_stock_value}") # Output will be updated later
