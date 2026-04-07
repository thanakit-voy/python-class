# Extra Exercise 24_02 - Inheritance
# Topic: Inheritance
# Scenario: Vehicle Fleet
# =========================
#
# A vehicle rental company manages different types of vehicles.
# Model them using inheritance.
#
# Task:
#   Step 1 — Base class: Vehicle
#     Attributes: make, model, year, mileage_km, fuel_level (0.0–1.0)
#     Methods:
#       - __init__(make, model, year)
#           mileage_km = 0, fuel_level = 1.0
#       - drive(km)
#           Add km to mileage. Reduce fuel_level by km × fuel_consumption_per_km.
#           Raise ValueError if fuel_level would drop below 0.
#           (Use fuel_consumption_per_km = 0.08 as default — 8% per 100km)
#       - refuel(amount)
#           Add amount to fuel_level (max 1.0).
#           Raise ValueError if amount <= 0.
#       - get_range_km()
#           Return how many km remain on current fuel.
#           = (fuel_level / fuel_consumption_per_km)
#       - __str__()
#           "{year} {make} {model} | {mileage_km} km | Fuel: {fuel_%:.0%}"
#
#   Step 2 — Car(Vehicle)
#     Extra: num_doors, is_automatic
#     Override: fuel_consumption_per_km = 0.07
#     New: honk() → "Beep beep!"
#
#   Step 3 — Truck(Vehicle)
#     Extra: payload_tons, num_axles
#     Override: fuel_consumption_per_km = 0.15  (trucks use more fuel)
#     New:
#       - load_cargo(tons)  → adds tons to cargo if <= payload_tons
#       - unload_cargo()    → resets cargo to 0
#     Attribute: current_cargo = 0
#
#   Step 4 — ElectricCar(Car)
#     Override: fuel_consumption_per_km = 0.05
#     Override: refuel → renamed to recharge (same logic)
#     New: battery_range_km property = fuel_level × 400
#     Override __str__: add "⚡ Electric" label
#
#   Step 5 — Test:
#     1. Create a Car, a Truck, and an ElectricCar.
#     2. Drive each for different distances.
#     3. Check remaining range before and after driving.
#     4. Refuel/recharge each.
#     5. Load and unload cargo on the truck.
#     6. Create a fleet list with all vehicles.
#        Loop through and print __str__ for each.
#     7. Find the vehicle with the most mileage.
#     8. Show isinstance results for the ElectricCar:
#        isinstance(ev, Car) → True
#        isinstance(ev, Vehicle) → True
#        isinstance(ev, Truck) → False
#
# Hint:
#   - super().__init__(make, model, year) initialises base attributes.
#   - Override fuel_consumption_per_km by setting it in the child __init__
#     BEFORE calling super(), or as a class-level attribute.
#   - ElectricCar inherits from Car which inherits from Vehicle
#     — this is multi-level inheritance.

# Write your Vehicle, Car, Truck, ElectricCar classes here:


# Tests:
