# Solution - Extra Exercise 12_01 - if/elif/else / Cinema Pricing

customer_age   = 35
day            = "Wednesday"
hour           = 14
has_membership = True

# --- Part A: Age-based price ---
if customer_age < 5:
    base_price = 0.00
    category   = "Free (Under 5)"
elif customer_age <= 12:
    base_price = 6.00
    category   = "Child"
elif customer_age <= 17:
    base_price = 9.50
    category   = "Teen"
elif customer_age <= 64:
    base_price = 14.00
    category   = "Adult"
else:
    base_price = 8.00
    category   = "Senior"

# --- Part B: Weekday matinee discount ---
is_weekday = day not in ("Saturday", "Sunday")
discount_amount = 0.00
discount_label  = "None"

if is_weekday and hour < 17:
    discount_amount = round(base_price * 0.20, 2)
    discount_label  = "weekday matinee"

price_after_discount = base_price - discount_amount

# --- Part C: Membership extra discount ---
membership_saving = 0.00
if has_membership and price_after_discount > 10:
    membership_saving = 2.00

final_price = price_after_discount - membership_saving

# --- Part D: Print ticket summary ---
print(f"{'Category':<10}: {category}")
print(f"{'Base price':<10}: ${base_price:.2f}")
print(f"{'Discount':<10}: ${discount_amount:.2f} ({discount_label})")
print(f"{'Membership':<10}: -${membership_saving:.2f}")
print(f"{'Final':<10}: ${final_price:.2f}")
