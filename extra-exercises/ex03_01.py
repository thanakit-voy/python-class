# Extra Exercise 03_01 - print()
# Topic: print()
# Scenario: Restaurant Receipt Printer
# =======================================
#
# A restaurant's POS system needs to print a formatted receipt to the terminal.
#
# Task:
#   Using ONLY the variables provided below, print a receipt
#   that matches this exact format:
#
#   ============================================
#   THE GOLDEN FORK RESTAURANT
#   ============================================
#   Table     : 7
#   Server    : Jamie
#   --------------------------------------------
#   Burger x2            $24.00
#   Caesar Salad x1      $12.50
#   Iced Coffee x3       $13.50
#   --------------------------------------------
#   Subtotal  :          $50.00
#   Tax (7%)  :           $3.50
#   Total     :          $53.50
#   ============================================
#   Thank you for dining with us!
#   ============================================
#
# Rules:
#   - Do NOT hardcode the calculated numbers — use the variables.
#   - The right column is right-aligned (use sep="" and manual spacing, or \t).
#
# Hint:
#   - print(value, end="") lets you print without a newline.
#   - print("text", variable) separates them with a space by default.
#   - To right-align with print(), you can pad manually or use f-strings (preview!).

restaurant_name = "THE GOLDEN FORK RESTAURANT"
table_number    = 7
server_name     = "Jamie"

item1_name  = "Burger"
item1_qty   = 2
item1_price = 12.00

item2_name  = "Caesar Salad"
item2_qty   = 1
item2_price = 12.50

item3_name  = "Iced Coffee"
item3_qty   = 3
item3_price = 4.50

subtotal    = item1_price * item1_qty + item2_price * item2_qty + item3_price * item3_qty
tax_rate    = 0.07
tax         = subtotal * tax_rate
total       = subtotal + tax

# Write your print() statements below:
