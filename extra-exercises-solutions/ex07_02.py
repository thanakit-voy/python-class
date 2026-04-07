# Solution - Extra Exercise 07_02 - Type Conversion / Currency Formats

price_str      = "$29.99"
percentage_str = "8.5%"
big_number_str = "1,250,000"

# 1. Remove "$" prefix and convert to float
price = float(price_str[1:])
print(price)                  # 29.99

# 2. Remove "%" suffix, convert to float, divide by 100
rate = float(percentage_str[:-1]) / 100
print(rate)                   # 0.085

# 3. Remove commas, convert to int
big_number = int(big_number_str.replace(",", ""))
print(big_number)             # 1250000

# 4. Convert 255 to binary, octal, and hex
n = 255
print("Binary :", bin(n))     # 0b11111111
print("Octal  :", oct(n))     # 0o377
print("Hex    :", hex(n))     # 0xff

# 5. Convert binary string back to int
binary_str = "0b1010"
result = int(binary_str, 2)
print(result)                 # 10
