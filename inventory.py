# inventory.py (Updated for Preventive Maintenance)

# A list of dictionaries representing the inventory items.
# Each item has: item_name (str), quantity (int), and price (float).
INVENTORY_DATA = [ # Renamed to DATA for clarity
    {"item_name": "Laptop", "quantity": 10, "price": 1200.50},
    {"item_name": "Monitor", "quantity": 25, "price": 350.00},
    {"item_name": "Keyboard", "quantity": 50, "price": 75.99},
    {"item_name": "Mouse", "quantity": 100, "price": 25.00},
    {"item_name": "Webcam", "quantity": 15, "price": 50.00},
]

def get_inventory():
    """Returns the master list of inventory data."""
    return INVENTORY_DATA
