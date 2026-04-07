# Solution - Extra Exercise 11_01 - Comparison Operators / Online Store

product_a_price = 45.99; product_a_rating = 4.2; product_a_stock = 150
product_a_brand = "SoundMax"; product_a_id = "PRD-1001"; product_a_name = "Wireless Headphones"

product_b_price = 62.50; product_b_rating = 4.7; product_b_stock = 83
product_b_brand = "SoundMax"; product_b_id = "PRD-1002"; product_b_name = "Bluetooth Speaker"

# 1. Is A cheaper than B?
print("A cheaper than B:", product_a_price < product_b_price)          # True

# 2. Is B's rating higher than A's?
print("B rating > A rating:", product_b_rating > product_a_rating)     # True

# 3. Same brand?
print("Same brand:", product_a_brand == product_b_brand)               # True

# 4. A has more stock than B?
print("A more stock than B:", product_a_stock > product_b_stock)       # True

# 5. A's price <= $50?
print("A price <= $50:", product_a_price <= 50)                        # True

# 6. B's rating >= 4.5?
print("B rating >= 4.5:", product_b_rating >= 4.5)                     # True

# 7. A's name alphabetically before B's?
print("A name before B:", product_a_name < product_b_name)             # False (W > B)

# 8. IDs are different?
print("IDs different:", product_a_id != product_b_id)                  # True

# 9. Better value score?
value_a = product_a_rating / product_a_price * 100
value_b = product_b_rating / product_b_price * 100
print(f"A value score: {value_a:.4f} | B value score: {value_b:.4f}")
print("A has better value:", value_a > value_b)                        # True

# 10. Which has more stock?
print(product_a_name if product_a_stock > product_b_stock else product_b_name,
      "has more stock.")
