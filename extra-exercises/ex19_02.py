# Extra Exercise 19_02 - for Loop
# Topic: for Loop
# Scenario: Data Analysis — Sales Report
# =========================================
#
# A retail company processes its weekly sales data using loops.
#
# Task:
#   Part A — Process the sales data:
#     1. Calculate total revenue for the week.
#     2. Find the highest and lowest sales day (print day name + amount).
#     3. Calculate the average daily sales.
#     4. Count how many days exceeded the daily target.
#     5. Print a bar chart in the console:
#          Monday    | ████████████ $1200
#          Tuesday   | ██████████████████ $1850
#          ...
#        Each █ represents $100. Use "█" * (amount // 100).
#
#   Part B — Product analysis:
#     6. Loop through products and print each with its profit margin:
#        Profit margin = (price - cost) / price * 100
#        Format: "Widget A: $15.00 | Margin: 40.0%"
#     7. Find the product with the highest margin.
#     8. Count how many products have a margin above 35%.
#
#   Part C — Running totals:
#     9. Loop through weekly_sales and build a list of cumulative totals.
#        e.g. [1200, 3050, 4780, ...]
#        Print each day with its running total.
#
# Hint:
#   - Use enumerate() to get both index and value: for i, val in enumerate(list)
#   - "█" * 5 prints "█████"
#   - amount // 100 gives the number of full hundreds.

weekly_sales = {
    "Monday":    1200,
    "Tuesday":   1850,
    "Wednesday": 1730,
    "Thursday":  2100,
    "Friday":    2650,
    "Saturday":  3100,
    "Sunday":    980,
}

daily_target = 1800

products = [
    {"name": "Widget A",   "price": 25.00, "cost": 15.00},
    {"name": "Gadget Pro",  "price": 89.99, "cost": 42.00},
    {"name": "SuperTool",   "price": 45.00, "cost": 30.00},
    {"name": "MiniKit",     "price": 12.00, "cost": 4.50},
    {"name": "PowerPack",   "price": 199.99,"cost": 120.00},
]

# Write your solutions here:
