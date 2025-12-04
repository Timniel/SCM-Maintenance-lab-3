# utils/helpers.py

def highest_stock_item(inventory_list):
    """Finds the item with the highest stock quantity."""
    if not inventory_list:
        return None

    # Placeholder logic
    highest = inventory_list[0]
    for item in inventory_list:
        if item["quantity"] > highest["quantity"]:
            highest = item

    return highest

def lowest_stock_item(inventory_list):
    """Finds the item with the lowest stock quantity."""
    if not inventory_list:
        return None

    # Placeholder logic
    lowest = inventory_list[0]
    for item in inventory_list:
        if item["quantity"] < lowest["quantity"]:
            lowest = item

    return lowest
