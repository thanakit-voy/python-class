# Extra Exercise 05_01 - Syntax
# Topic: Syntax
# Scenario: Shopping Cart — Fix the Bugs
# ========================================
#
# This shopping cart program has 6 syntax errors.
# Fix them all so it runs and prints the correct output.
#
# Expected output:
#   === Shopping Cart ===
#   Apple x3     $4.50
#   Milk  x2     $3.80
#   Bread x1     $2.25
#   --------------------
#   Total: $10.55
#   You saved: $1.20 with your discount!
#
# Hint:
#   - Run the code, read the error message, fix one error at a time.
#   - Errors can be: missing colon, wrong quotes, misspelled keyword,
#     wrong indentation, missing parenthesis, or typo in variable name.

item1 = "Apple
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
total = subtotal - disccount

if total > 0
    print("=== Shopping Cart ===")
    print(item1, "x" + str(qty1), "   $" + str(price1 * qty1))
    print(item2, "x" + str(qty2), "   $" + str(price2 * qty2))
    print(item3, "x" + str(qty3), "   $" + str(price3 * qty3))
    print("--------------------")
    print("Total: $" + str(total))
    print("You saved: $" + str(discount) + " with your discount!")
