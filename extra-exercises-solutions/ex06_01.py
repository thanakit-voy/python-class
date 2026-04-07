# Solution - Extra Exercise 06_01 - Data Types / Social Media Profile

username        = "techgirl42"    # str  — usernames are text labels
display_name    = "Alice Chen"    # str  — names are text
age             = 24              # int  — age is a whole number
follower_count  = 15320           # int  — counts are whole numbers
average_rating  = 4.7             # float — ratings have decimals
is_verified     = True            # bool — yes/no flag
bio             = "Passionate developer who loves open source and coffee."  # str
post_count      = 245             # int  — counts are whole numbers
account_balance = 0.00            # float — money has decimals
is_private      = False           # bool — yes/no flag

# --- Part B: Print with type ---
print(f"username:       {username} | type: {type(username)}")
print(f"display_name:   {display_name} | type: {type(display_name)}")
print(f"age:            {age} | type: {type(age)}")
print(f"follower_count: {follower_count} | type: {type(follower_count)}")
print(f"average_rating: {average_rating} | type: {type(average_rating)}")
print(f"is_verified:    {is_verified} | type: {type(is_verified)}")
print(f"post_count:     {post_count} | type: {type(post_count)}")
print(f"account_balance:{account_balance} | type: {type(account_balance)}")
print(f"is_private:     {is_private} | type: {type(is_private)}")

# --- Part C: Surprising type results ---
print()
print(type(True + 1))      # <class 'int'>  — bool is a subclass of int; True == 1
print(type(10 / 2))        # <class 'float'> — / always returns float even if result is whole
print(type(10 // 2))       # <class 'int'>  — // floor division returns int
print(type("5" + "3"))     # <class 'str'>  — string + string = concatenation "53"
print(type(5 == 5))        # <class 'bool'> — comparison returns a boolean
