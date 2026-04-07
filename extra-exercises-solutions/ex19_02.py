# Solution - Extra Exercise 19_02 - for Loop / Sales Report

weekly_sales = {
    "Monday": 1200, "Tuesday": 1850, "Wednesday": 1730,
    "Thursday": 2100, "Friday": 2650, "Saturday": 3100, "Sunday": 980,
}
daily_target = 1800

products = [
    {"name": "Widget A",  "price": 25.00, "cost": 15.00},
    {"name": "Gadget Pro", "price": 89.99, "cost": 42.00},
    {"name": "SuperTool",  "price": 45.00, "cost": 30.00},
    {"name": "MiniKit",    "price": 12.00, "cost": 4.50},
    {"name": "PowerPack",  "price": 199.99,"cost": 120.00},
]

# --- Part A ---
total_revenue = 0
best_day  = ("", 0)
worst_day = ("", float("inf"))
above_target = 0

print("=== Weekly Sales ===")
for day, amount in weekly_sales.items():
    total_revenue += amount
    if amount > best_day[1]:
        best_day = (day, amount)
    if amount < worst_day[1]:
        worst_day = (day, amount)
    if amount >= daily_target:
        above_target += 1
    bar = "█" * (amount // 100)
    print(f"  {day:<10} | {bar:<35} ${amount}")

avg_daily = total_revenue / len(weekly_sales)
print(f"\nTotal revenue   : ${total_revenue}")
print(f"Best day        : {best_day[0]} (${best_day[1]})")
print(f"Worst day       : {worst_day[0]} (${worst_day[1]})")
print(f"Average daily   : ${avg_daily:.2f}")
print(f"Days >= target  : {above_target}")

# --- Part B ---
print("\n=== Product Analysis ===")
best_margin_product = None
above_35_count = 0

for p in products:
    margin = (p["price"] - p["cost"]) / p["price"] * 100
    print(f"  {p['name']:<12}: ${p['price']:.2f} | Margin: {margin:.1f}%")
    if best_margin_product is None or margin > (best_margin_product[1]):
        best_margin_product = (p["name"], margin)
    if margin > 35:
        above_35_count += 1

print(f"Best margin    : {best_margin_product[0]} ({best_margin_product[1]:.1f}%)")
print(f"Products > 35% : {above_35_count}")

# --- Part C ---
print("\n=== Cumulative Sales ===")
running_total = 0
for day, amount in weekly_sales.items():
    running_total += amount
    print(f"  {day:<10}: running total = ${running_total}")
