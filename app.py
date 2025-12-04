    # app.py (Updated with Corrective + Adaptive + Perfective Maintenance)

    from inventory import INVENTORY
    from utils.helpers import calculate_average_price


    def calculate_total_value(inventory_list):
        """
        Calculates the total monetary value of all stock items.
        The value is calculated as (quantity * price) for each item.
        """
        total = 0
        for item in inventory_list:
            total += item["quantity"] * item["price"]  # Corrected calculation
        return total


    if __name__ == "__main__":
        total_stock_value = calculate_total_value(INVENTORY)
        avg_price = calculate_average_price(INVENTORY)

        # 💅 IMPROVEMENT: Format output to two decimal places (currency style)
        print(f"Total Stock Value: ${total_stock_value:.2f}")
        print(f"Average Item Price: ${avg_price:.2f}")