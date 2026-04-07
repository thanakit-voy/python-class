# Extra Exercise 09_01 - Combining Strings
# Topic: Combining Strings (Concatenation)
# Scenario: Username & Handle Generator
# ==========================================
#
# A new social platform auto-generates usernames from user data.
#
# Task:
#   Using only string concatenation (+), slicing, and string methods,
#   generate the following from the variables provided:
#
#   1. Full name: first + last with a space.
#
#   2. Username: first 3 letters of first_name + "_" + last_name (all lowercase)
#      e.g. "ali_johnson"
#      Hint: use slicing first_name[:3] to get the first 3 characters.
#
#   3. Display handle: "@" + username (from step 2)
#
#   4. Profile URL: base_url + "/" + username (from step 2)
#      e.g. "https://social.app/ali_johnson"
#
#   5. Initials: first letter of first_name + "." + first letter of last_name + "."
#      e.g. "A.J."
#      Hint: use first_name[0] to get the first character.
#
#   6. Bio preview: first 50 characters of bio + "..."
#      Hint: use slicing bio[:50]
#
#   7. Repeated divider: "-" * 40
#
# Bonus:
#   8. Reverse the full name.
#   9. Count how many characters are in the full name (including the space).

first_name = "Alice"
last_name  = "Johnson"
base_url   = "https://social.app"
bio        = "Passionate about technology, coffee, and making the world a better place one line of code at a time."

# Write your solutions here:
