# Solution - Extra Exercise 24_02 - Inheritance / Vehicle Fleet

class Vehicle:
    fuel_consumption_per_km = 0.08   # 8% fuel per 100 km (as fraction)

    def __init__(self, make, model, year):
        self.make       = make
        self.model      = model
        self.year       = year
        self.mileage_km = 0
        self.fuel_level = 1.0

    def drive(self, km):
        fuel_needed = km * self.fuel_consumption_per_km / 100
        if self.fuel_level - fuel_needed < 0:
            raise ValueError(
                f"Not enough fuel. Max range: {self.get_range_km():.1f} km")
        self.mileage_km += km
        self.fuel_level -= fuel_needed
        self.fuel_level  = round(self.fuel_level, 6)

    def refuel(self, amount):
        if amount <= 0:
            raise ValueError("Refuel amount must be greater than zero.")
        self.fuel_level = min(1.0, self.fuel_level + amount)

    def get_range_km(self):
        return self.fuel_level / (self.fuel_consumption_per_km / 100)

    def __str__(self):
        return (f"{self.year} {self.make} {self.model} | "
                f"{self.mileage_km} km | Fuel: {self.fuel_level:.0%}")


class Car(Vehicle):
    fuel_consumption_per_km = 0.07

    def __init__(self, make, model, year, num_doors=4, is_automatic=True):
        super().__init__(make, model, year)
        self.num_doors    = num_doors
        self.is_automatic = is_automatic

    def honk(self):
        return "Beep beep!"


class Truck(Vehicle):
    fuel_consumption_per_km = 0.15

    def __init__(self, make, model, year, payload_tons, num_axles):
        super().__init__(make, model, year)
        self.payload_tons  = payload_tons
        self.num_axles     = num_axles
        self.current_cargo = 0

    def load_cargo(self, tons):
        if self.current_cargo + tons > self.payload_tons:
            raise ValueError(f"Exceeds payload limit of {self.payload_tons} tons.")
        self.current_cargo += tons

    def unload_cargo(self):
        self.current_cargo = 0


class ElectricCar(Car):
    fuel_consumption_per_km = 0.05

    def __init__(self, make, model, year, num_doors=4):
        super().__init__(make, model, year, num_doors, True)

    def recharge(self, amount):
        self.refuel(amount)

    @property
    def battery_range_km(self):
        return self.fuel_level * 400

    def __str__(self):
        return f"⚡ Electric | {super().__str__()}"


# --- Tests ---
car = Car("Toyota", "Camry", 2022)
truck = Truck("Volvo", "FH16", 2021, payload_tons=20, num_axles=3)
ev  = ElectricCar("Tesla", "Model 3", 2023)

fleet = [car, truck, ev]

print("=== Initial State ===")
for v in fleet:
    print(v, f"| Range: {v.get_range_km():.0f} km")

print("\n=== Driving ===")
car.drive(100)
truck.drive(50)
ev.drive(200)
for v in fleet:
    print(v)

print("\n=== Refuel / Recharge ===")
car.refuel(0.3)
truck.refuel(0.5)
ev.recharge(0.6)
for v in fleet:
    print(v)

print("\n=== Truck Cargo ===")
truck.load_cargo(8)
print(f"Loaded: {truck.current_cargo}t / {truck.payload_tons}t")
truck.unload_cargo()
print(f"After unload: {truck.current_cargo}t")

print("\n=== Most Mileage ===")
most_miles = max(fleet, key=lambda v: v.mileage_km)
print(f"{most_miles.make} {most_miles.model}: {most_miles.mileage_km} km")

print("\n=== isinstance checks ===")
print("ev is Car:", isinstance(ev, Car))         # True
print("ev is Vehicle:", isinstance(ev, Vehicle)) # True
print("ev is Truck:", isinstance(ev, Truck))     # False
