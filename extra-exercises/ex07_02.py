# Extra Exercise 07_02 - Data Type Conversion
# Topic: Data Type Conversion
# Scenario: Currency & Number Format Converter
# =============================================
#
# A finance app receives user inputs in various formats and must
# clean and convert them before processing.
#
# Task:
#   1. price_str has a "$" prefix. Remove it and convert to float.
#      Print: 29.99
#      Hint: use string slicing price_str[1:] to remove the first character.
#
#   2. percentage_str has a "%" suffix. Remove it and convert to float,
#      then divide by 100 to get a decimal.
#      Print: 0.085   (from "8.5%")
#      Hint: use string slicing [:-1] to remove the last character.
#
#   3. big_number_str uses commas as thousands separators: "1,250,000"
#      Remove the commas and convert to int.
#      Print: 1250000
#      Hint: use .replace(",", "") to remove all commas.
#
#   4. Convert the int 255 to binary string, octal string, and hex string.
#      Print:
#        Binary : 0b11111111
#        Octal  : 0o377
#        Hex    : 0xff
#      Hint: bin(), oct(), hex() are built-in functions.
#
#   5. Convert the binary string "0b1010" back to an integer.
#      Hint: int("0b1010", 2) — the second argument is the base.
#
# Hint:
#   - Strings have many useful methods: .replace(), .strip(), slicing.
#   - float("29.99") works but float("$29.99") will crash — remove the $ first.

price_str      = "$29.99"
percentage_str = "8.5%"
big_number_str = "1,250,000"

# Write your solutions here:
