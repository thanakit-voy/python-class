# Solution - Extra Exercise 03_01 - print() / Restaurant Receipt

restaurant_name = "THE GOLDEN FORK RESTAURANT"
table_number    = 7
server_name     = "Jamie"

item1_name  = "Burger";      item1_qty = 2;  item1_price = 12.00
item2_name  = "Caesar Salad"; item2_qty = 1; item2_price = 12.50
item3_name  = "Iced Coffee";  item3_qty = 3; item3_price = 4.50

subtotal = item1_price * item1_qty + item2_price * item2_qty + item3_price * item3_qty
tax_rate = 0.07
tax      = subtotal * tax_rate
total    = subtotal + tax

print("=" * 44)
print(restaurant_name)
print("=" * 44)
print("Table     :", table_number)
print("Server    :", server_name)
print("-" * 44)
print(f"{item1_name} x{item1_qty:<20} ${item1_price * item1_qty:.2f}")
print(f"{item2_name} x{item2_qty:<20} ${item2_price * item2_qty:.2f}")
print(f"{item3_name} x{item3_qty:<20} ${item3_price * item3_qty:.2f}")
print("-" * 44)
print(f"{'Subtotal  :':<20}         ${subtotal:.2f}")
print(f"{'Tax (7%)  :':<20}          ${tax:.2f}")
print(f"{'Total     :':<20}         ${total:.2f}")
print("=" * 44)
print("Thank you for dining with us!")
print("=" * 44)
