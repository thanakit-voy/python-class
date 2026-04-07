# Solution - Extra Exercise 18_01 - Dictionary / Contact Book

contacts = {
    "Alice": {"phone": "+66-89-123-4567", "email": "alice@mail.com", "city": "Bangkok"},
    "Bob":   {"phone": "+81-90-234-5678", "email": "bob@mail.com",   "city": "Tokyo"},
    "Carol": {"phone": "+66-81-345-6789", "email": "carol@mail.com", "city": "Bangkok"},
    "Dave":  {"phone": "+44-77-456-7890", "email": "dave@mail.com",  "city": "London"},
}

# 2. Alice's phone
print("Alice's phone:", contacts["Alice"]["phone"])

# 3. Safe lookup for missing contact
result = contacts.get("Zara", None)
if result is None:
    print("Contact 'Zara' not found.")

# 4. Add Frank
contacts["Frank"] = {"phone": "+1-555-9876", "email": "frank@mail.com", "city": "Miami"}

# 5. Update Alice's city
contacts["Alice"]["city"] = "Singapore"

# 6. Delete Bob
deleted = contacts.pop("Bob")
print("Deleted:", deleted)

# 7. All names
print("Contact names:", list(contacts.keys()))

# 8. Print each contact
print()
for name, info in contacts.items():
    print(f"{name} — {info['phone']} — {info['city']}")

# --- Part B ---
# 9. Contacts in Bangkok
print("\nContacts in Bangkok:")
for name, info in contacts.items():
    if info["city"] == "Bangkok":
        print(" ", name)

# 10. Count per city
city_count = {}
for info in contacts.values():
    city = info["city"]
    city_count[city] = city_count.get(city, 0) + 1
print("\nContacts per city:", city_count)

# --- Part C ---
# 11. Sorted alphabetically
print("\nAlphabetical order:")
for name in sorted(contacts):
    print(f"  {name}: {contacts[name]['phone']}")
