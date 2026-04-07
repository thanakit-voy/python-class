# Solution - Extra Exercise 21_01 - Function / Unit Converter Library

def celsius_to_fahrenheit(c):
    return round(c * 9 / 5 + 32, 2)

def fahrenheit_to_celsius(f):
    return round((f - 32) * 5 / 9, 2)

def celsius_to_kelvin(c):
    return round(c + 273.15, 2)

def km_to_miles(km):
    return round(km * 0.621371, 5)

def kg_to_lbs(kg):
    return round(kg * 2.20462, 4)

def convert(value, from_unit, to_unit):
    key = (from_unit, to_unit)
    if key == ("C", "F"):    return celsius_to_fahrenheit(value)
    elif key == ("F", "C"):  return fahrenheit_to_celsius(value)
    elif key == ("C", "K"):  return celsius_to_kelvin(value)
    elif key == ("km", "miles"): return km_to_miles(value)
    elif key == ("kg", "lbs"):   return kg_to_lbs(value)
    else:
        print(f"Warning: unsupported conversion '{from_unit}' → '{to_unit}'")
        return None

def format_conversion(value, from_unit, to_unit):
    result = convert(value, from_unit, to_unit)
    if result is None:
        return "Unsupported conversion."
    return f"{value} {from_unit} = {result:.2f} {to_unit}"

# --- Tests ---
print(celsius_to_fahrenheit(100))     # 212.0
print(fahrenheit_to_celsius(212))     # 100.0
print(celsius_to_kelvin(0))           # 273.15
print(km_to_miles(10))               # 6.21371
print(kg_to_lbs(70))                 # 154.3234
print()
print(convert(0, "C", "F"))          # 32.0
print(convert(100, "km", "miles"))   # 62.1371
print(convert(5, "km", "kg"))        # None + warning
print()
print(format_conversion(100, "C", "F"))     # 100 C = 212.00 F
print(format_conversion(10, "km", "miles")) # 10 km = 6.21 miles
print(format_conversion(5, "km", "kg"))     # Unsupported conversion.
