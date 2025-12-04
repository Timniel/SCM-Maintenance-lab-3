# app.py (Updated with Corrective + Adaptive + Perfective + Preventive Maintenance)

from inventory import get_inventory  # Use the function interface
from utils.helpers import calculate_average_price


def calculate_total_value(inventory_list):
    """
    Calculates the total monetary value of all stock items.

    This is the core business logic: Value = SUM(quantity * price).

    Args:
        inventory_list (list): The list of inventory dictionaries.

    Returns:
        float: The calculated total stock value.
    """
    total = 0
    for item in inventory_list:
        total += item["quantity"] * item["price"]  # Corrected calculation
    return total


if __name__ == "__main__":
    # 1. Fetch the data via the defined interface
    inventory = get_inventory()

    # 2. Perform calculations
    total_stock_value = calculate_total_value(inventory)
    avg_price = calculate_average_price(inventory)

    # 3. Output results
    print("--- Inventory Summary Report ---")
    print(f"Total Unique Items: {len(inventory)}")
    print(f"Total Stock Value: ${total_stock_value:.2f}")
    print(f"Average Item Price: ${avg_price:.2f}")
    print("--------------------------------")