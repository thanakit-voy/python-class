# Solution - Extra Exercise 23_02 - Class / Product Inventory

class Product:
    def __init__(self, product_id, name, price, cost, stock, category):
        self.product_id = product_id
        self.name       = name
        self.price      = price
        self.cost       = cost
        self.stock      = stock
        self.category   = category

    def restock(self, quantity):
        if quantity <= 0:
            raise ValueError("Restock quantity must be greater than zero.")
        self.stock += quantity

    def sell(self, quantity):
        if quantity <= 0:
            raise ValueError("Sell quantity must be greater than zero.")
        if quantity > self.stock:
            raise ValueError(f"Out of stock. Only {self.stock} left.")
        self.stock -= quantity

    def get_profit_margin(self):
        return round((self.price - self.cost) / self.price * 100, 1)

    def get_revenue(self, quantity):
        return round(self.price * quantity, 2)

    def is_low_stock(self, threshold=10):
        return self.stock <= threshold

    def apply_discount(self, percent):
        if percent <= 0 or percent >= 100:
            raise ValueError("Discount percent must be between 0 and 100 (exclusive).")
        self.price = round(self.price * (1 - percent / 100), 2)

    def __str__(self):
        return (f"PRD-{self.product_id:05d} | {self.name:<12} | "
                f"${self.price:.2f} | Stock: {self.stock} | "
                f"Margin: {self.get_profit_margin()}%")


# --- Tests ---
p1 = Product(1, "Widget A",   25.00, 15.00, 50,  "Tools")
p2 = Product(2, "Gadget Pro", 89.99, 42.00, 200, "Electronics")
p3 = Product(3, "MiniKit",    12.00, 4.50,  8,   "Accessories")

p1.sell(5)
p2.sell(30)
p3.restock(20)
p1.apply_discount(10)

for p in [p1, p2, p3]:
    print(p)

print()
best = max([p1, p2, p3], key=lambda p: p.get_profit_margin())
print("Highest margin:", best.name, f"({best.get_profit_margin()}%)")

low_stock = [p for p in [p1, p2, p3] if p.is_low_stock()]
print("Low stock products:", [p.name for p in low_stock])

# ValueError tests
print()
try:
    p1.sell(9999)
except ValueError as e:
    print("Error:", e)

try:
    p1.apply_discount(150)
except ValueError as e:
    print("Error:", e)
