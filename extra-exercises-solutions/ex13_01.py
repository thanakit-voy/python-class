# Solution - Extra Exercise 13_01 - Augmented Assignment / Shopping Cart

cart_total     = 0.0
item_count     = 0
loyalty_points = 200

# 1. Add jacket $29.99
cart_total += 29.99;  item_count += 1
print(f"After jacket    : ${cart_total:.2f}  |  Items: {item_count}")

# 2. Add book $15.50
cart_total += 15.50;  item_count += 1
print(f"After book      : ${cart_total:.2f}  |  Items: {item_count}")

# 3. Add mug × 3 @ $8.75
cart_total += 8.75 * 3;  item_count += 3
print(f"After mugs ×3   : ${cart_total:.2f}  |  Items: {item_count}")

# 4. Remove book
cart_total -= 15.50;  item_count -= 1
print(f"Remove book     : ${cart_total:.2f}  |  Items: {item_count}")

# 5. 10% discount
cart_total *= 0.90
print(f"After 10% disc  : ${cart_total:.2f}  |  Items: {item_count}")

# 6. $5 coupon
cart_total -= 5
print(f"After $5 coupon : ${cart_total:.2f}  |  Items: {item_count}")

# 7. 7% tax
cart_total *= 1.07
print(f"After 7% tax    : ${cart_total:.2f}  |  Items: {item_count}")

# 8. Earn loyalty points (1 per dollar)
loyalty_points += int(cart_total)
print(f"Loyalty points  : {loyalty_points}")

# 9. Redeem 50 loyalty points @ $0.50 each
cart_total     -= 50 * 0.50
loyalty_points -= 50
print(f"After redeem    : ${cart_total:.2f}  |  Items: {item_count}")
print(f"Final loyalty   : {loyalty_points} points")
