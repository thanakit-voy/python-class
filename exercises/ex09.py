# Exercise 09 - Combining Strings
# =================================
# Topic: Combining Strings (Concatenation)
#
# The school system needs to generate student email addresses, display names,
# and messages by combining different pieces of text.
#
# Task:
#   Using the variables below and string concatenation (+), complete the following:
#
#   1. Full name: combine first_name and last_name with a space in between.
#   2. School email: combine first_name + "." + last_name + "@school.edu"
#      (all lowercase — use the .lower() string method)
#   3. Student ID string: combine the prefix "STU-" with str(student_id)
#   4. Welcome message: "Welcome, " + full_name + "! Your ID is " + student_id_str + "."
#   5. Repeated separator: create a line of 30 "=" characters using * operator.
#
#   Print all five results.
#
# Bonus:
#   6. Reverse the full name string using slicing [::-1]
#   7. Print the full name in ALL CAPS using a string method.
#
# Hint:
#   - You can only concatenate strings with strings. Use str() to convert numbers.
#   - String methods like .lower(), .upper() do not change the original variable.
#   - "abc" * 3 produces "abcabcabc".

first_name = "Emma"
last_name = "Taylor"
student_id = 10055

# Write your solutions here:

