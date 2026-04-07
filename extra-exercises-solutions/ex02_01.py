# Solution - Extra Exercise 02_01 - Variable Naming / Weather App

# --- Part A: Fixed variable names ---
temperature_celsius = 28.5       # was: t  (too short/unclear)
city_name           = "Bangkok"  # was: 1city  (starts with digit)
humidity_percent    = 73         # was: humidity%  (% is invalid)
is_raining          = False      # was: is-raining  (hyphen not allowed)
weather_description = "Partly Cloudy"  # was: class  (reserved keyword)

print(temperature_celsius)
print(city_name)
print(humidity_percent)
print(is_raining)
print(weather_description)

# --- Part B: Wind data variables ---
wind_speed_kmh  = 15.0
wind_direction  = "NE"
is_gusty        = False

print(wind_speed_kmh)
print(wind_direction)
print(is_gusty)
