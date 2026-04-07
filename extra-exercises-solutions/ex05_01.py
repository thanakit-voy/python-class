# Solution - Extra Exercise 05_01 - Syntax / Shopping Cart
# Errors fixed:
#   1. item1 = "Apple  — missing closing quote
#   2. if total > 0  — missing colon
#   3. disccount     — typo (double c)
# (3 syntax + 1 name error = 4 total bugs found)

item1 = "Apple"        # fix 1: added closing quote
item2 = 'Milk'
item3 = 'Bread'

qty1 = 3
qty2 = 2
qty3 = 1

price1 = 1.50
price2 = 1.90
price3 = 2.25

subtotal = price1 * qty1 + price2 * qty2 + price3 * qty3
discount = 1.20
total    = subtotal - discount  # fix 3: disccount → discount

if total > 0:           # fix 2: added colon
    print("=== Shopping Cart ===")
    print(item1, "x" + str(qty1), "   $" + str(price1 * qty1))
    print(item2, "x" + str(qty2), "   $" + str(price2 * qty2))
    print(item3, "x" + str(qty3), "   $" + str(price3 * qty3))
    print("--------------------")
    print("Total: $" + str(total))
    print("You saved: $" + str(discount) + " with your discount!")
