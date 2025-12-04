# utils/helpers.py

def highest_stock_item(inventory_list):
    """Finds the item with the highest stock quantity."""
    if not inventory_list:
        return None

    highest = inventory_list[0]
    for item in inventory_list:
        if item["quantity"] > highest["quantity"]:
            highest = item

    return highest


def lowest_stock_item(inventory_list):
    """Finds the item with the lowest stock quantity."""
    if not inventory_list:
        return None

    lowest = inventory_list[0]
    for item in inventory_list:
        if item["quantity"] < lowest["quantity"]:
            lowest = item

    return lowest


# ✨ NEW FEATURE: Calculate the average price of all item types
def calculate_average_price(inventory_list):
    """Calculates the arithmetic average price of all unique inventory items."""
    if not inventory_list:
        return 0.0

    total_price = sum(item["price"] for item in inventory_list)
    return total_price / len(inventory_list)