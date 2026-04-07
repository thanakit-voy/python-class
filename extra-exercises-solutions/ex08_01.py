# Solution - Extra Exercise 08_01 - Math Operators / Restaurant Bill

import math

burger_price = 12.50; burger_qty = 3
pasta_price  = 14.00; pasta_qty  = 2
drinks_price = 4.50;  drinks_qty = 5

tax_rate   = 0.07
tip_rate   = 0.15
num_people = 5

# 1. Subtotal
subtotal = burger_price * burger_qty + pasta_price * pasta_qty + drinks_price * drinks_qty

# 2. Tax
tax_amount = subtotal * tax_rate

# 3. Total before tip
total_before_tip = subtotal + tax_amount

# 4. Tip
tip_amount = total_before_tip * tip_rate

# 5. Grand total
grand_total = total_before_tip + tip_amount

# 6. Per-person split
per_person = round(grand_total / num_people, 2)

# 7. Rounded up per person
rounded_up = math.ceil(per_person)

# 8. Extra collected
extra = rounded_up * num_people - grand_total

# 9. Tip percentage of grand total
tip_percent = tip_amount / grand_total * 100

print("=" * 35)
print("       BILL SUMMARY")
print("=" * 35)
print(f"Subtotal         : ${subtotal:.2f}")
print(f"Tax (7%)         : ${tax_amount:.2f}")
print(f"Total before tip : ${total_before_tip:.2f}")
print(f"Tip (15%)        : ${tip_amount:.2f}")
print(f"Grand Total      : ${grand_total:.2f}")
print(f"Per person       : ${per_person:.2f}")
print(f"Rounded up each  : ${rounded_up:.2f}")
print(f"Extra collected  : ${extra:.2f}")
print(f"Tip % of total   : {tip_percent:.1f}%")
