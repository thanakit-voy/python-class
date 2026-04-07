# Extra Exercise 23_02 - Class
# Topic: Class
# Scenario: Product Inventory Item
# ===================================
#
# An e-commerce warehouse tracks products as objects.
#
# Task:
#   Create a class Product with:
#
#   Attributes (set in __init__):
#     - product_id   (str, auto-formatted as "PRD-XXXXX")
#     - name         (str)
#     - price        (float)
#     - cost         (float)
#     - stock        (int)
#     - category     (str)
#
#   Methods:
#     - restock(quantity)
#         Add quantity to stock.
#         Raise ValueError if quantity <= 0.
#
#     - sell(quantity)
#         Subtract quantity from stock.
#         Raise ValueError if quantity <= 0.
#         Raise ValueError if quantity > stock ("Out of stock").
#
#     - get_profit_margin()
#         Return (price - cost) / price × 100, rounded to 1 decimal.
#
#     - get_revenue(quantity)
#         Return price × quantity (how much revenue if we sell `quantity` units).
#
#     - is_low_stock(threshold=10)
#         Return True if stock <= threshold.
#
#     - apply_discount(percent)
#         Reduce price by percent%.
#         e.g. apply_discount(20) on a $100 item → price becomes $80.
#         Raise ValueError if percent <= 0 or percent >= 100.
#
#     - __str__()
#         Return: "PRD-00001 | Widget A | $25.00 | Stock: 50 | Margin: 40.0%"
#
#   Test:
#     1. Create 3 products with different categories.
#     2. Sell some stock from each.
#     3. Restock one product.
#     4. Apply a discount to one product.
#     5. Find which product has the highest profit margin.
#     6. Find which product is low on stock.
#     7. Test all ValueError cases.
#
# Hint:
#   - f"{product_id:05d}" zero-pads to 5 digits if product_id is an int.
#   - To find the highest margin, you can use max() with a list of products
#     and key=lambda p: p.get_profit_margin()  (preview of lambdas!)

# Write your Product class here:


# Tests:
