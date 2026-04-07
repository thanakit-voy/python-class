# Extra Exercise 18_01 - Dictionary
# Topic: Dictionary
# Scenario: Contact Book / Phone Directory
# ==========================================
#
# Build a contact book that stores and retrieves information.
#
# Task:
#   Part A — Basic dictionary operations:
#     1. Create a `contacts` dictionary. Each key is a name, and each value
#        is another dictionary with: "phone", "email", "city".
#        Add at least 4 contacts.
#
#     2. Print the phone number for "Alice".
#     3. Use .get() to look up "Zara" (who doesn't exist) — print a default message.
#     4. Add a new contact: "Frank", +1-555-9876, frank@mail.com, Miami.
#     5. Update Alice's city to "Singapore".
#     6. Delete the contact "Bob" and print the deleted data.
#     7. Print all contact names (keys).
#     8. Print each contact as: "Alice — +66-89-123 — Bangkok"
#
#   Part B — Search & filter:
#     9. Find all contacts who live in "Bangkok".
#        Print their names.
#        Hint: loop with .items() and check value["city"] == "Bangkok"
#
#     10. Count how many contacts are in each city.
#         Result should be a dict like: {"Bangkok": 2, "Tokyo": 1, ...}
#         Hint: create an empty dict, then use += 1 for each city found.
#
#   Part C — Sorting:
#     11. Print contacts sorted alphabetically by name.
#         Hint: for name in sorted(contacts):
#
# Hint:
#   - contacts["Alice"]["phone"] accesses nested dict values.
#   - .get("key", "default") is safe for missing keys.
#   - .pop("key") removes and returns the item.

contacts = {
    "Alice": {"phone": "+66-89-123-4567", "email": "alice@mail.com", "city": "Bangkok"},
    "Bob":   {"phone": "+81-90-234-5678", "email": "bob@mail.com",   "city": "Tokyo"},
    "Carol": {"phone": "+66-81-345-6789", "email": "carol@mail.com", "city": "Bangkok"},
    "Dave":  {"phone": "+44-77-456-7890", "email": "dave@mail.com",  "city": "London"},
}

# Write your solutions here:
