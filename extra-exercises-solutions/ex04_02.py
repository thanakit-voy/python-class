# Solution - Extra Exercise 04_02 - input() / Unit Converter

# --- Part A: Distance ---
km_input = float(input("Enter distance in kilometres: "))

miles_per_km  = 0.621371
meters_per_km = 1000
feet_per_km   = 3280.84

print("\n--- Distance Conversion ---")
print(f"{km_input} km = {round(km_input * miles_per_km, 3)} miles")
print(f"{km_input} km = {km_input * meters_per_km} meters")
print(f"{km_input} km = {round(km_input * feet_per_km, 1)} feet")

# --- Part B: Temperature ---
celsius = float(input("\nEnter temperature in Celsius: "))

fahrenheit = celsius * 9 / 5 + 32
kelvin     = celsius + 273.15

print("\n--- Temperature Conversion ---")
print(f"{celsius} °C = {round(fahrenheit, 2)} °F")
print(f"{celsius} °C = {round(kelvin, 2)} K")
