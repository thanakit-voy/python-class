# Solution - Extra Exercise 09_01 - Combining Strings / Username Generator

first_name = "Alice"
last_name  = "Johnson"
base_url   = "https://social.app"
bio        = "Passionate about technology, coffee, and making the world a better place one line of code at a time."

# 1. Full name
full_name = first_name + " " + last_name
print("Full name :", full_name)

# 2. Username
username = first_name[:3].lower() + "_" + last_name.lower()
print("Username  :", username)

# 3. Handle
handle = "@" + username
print("Handle    :", handle)

# 4. Profile URL
profile_url = base_url + "/" + username
print("URL       :", profile_url)

# 5. Initials
initials = first_name[0] + "." + last_name[0] + "."
print("Initials  :", initials)

# 6. Bio preview (first 50 chars + "...")
bio_preview = bio[:50] + "..."
print("Bio preview:", bio_preview)

# 7. Divider
divider = "-" * 40
print(divider)

# --- Bonus ---
# 8. Reverse full name
print("Reversed  :", full_name[::-1])

# 9. Character count
print("Char count:", len(full_name))
