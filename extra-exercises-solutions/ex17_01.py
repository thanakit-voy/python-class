# Solution - Extra Exercise 17_01 - Set / Social Network

alice_friends = {"Bob", "Carol", "Dave", "Eve", "Frank", "Grace"}
bob_friends   = {"Alice", "Carol", "Eve", "Hannah", "Ivan", "Frank"}
follower_log  = ["u1","u2","u3","u1","u4","u2","u5","u3","u1","u6"]
user1_genres  = {"Pop", "Rock", "Jazz", "Classical"}
user2_genres  = {"Rock", "Jazz", "Electronic", "Pop"}
user3_genres  = {"Jazz", "Classical", "Rock", "Blues"}

# --- Part A ---
alice_set = set(alice_friends)
bob_set   = set(bob_friends)

# 2. Mutual friends
mutual = alice_set & bob_set
print("Mutual friends:", mutual)

# 3. Alice's friends who don't follow Bob
alice_only = alice_set - bob_set
print("Alice only:", alice_only)

# 4. All unique people
everyone = alice_set | bob_set
print("All unique people:", everyone)

# 5. Count mutual
print("Number of mutual friends:", len(mutual))

# --- Part B ---
# 6. Suggestions for Alice: Bob's friends, not Alice's, not Bob himself
suggestions_alice = bob_set - alice_set - {"Bob"}
print("\nFriend suggestions for Alice:", suggestions_alice)

# 7. Suggestions for Bob
suggestions_bob = alice_set - bob_set - {"Alice"}
print("Friend suggestions for Bob:", suggestions_bob)

# --- Part C ---
unique_followers  = set(follower_log)
duplicates_removed = len(follower_log) - len(unique_followers)
print(f"\nUnique followers: {len(unique_followers)}")
print(f"Duplicates removed: {duplicates_removed}")

# --- Part D ---
common_genres = user1_genres & user2_genres & user3_genres
print("\nGenres liked by all three:", common_genres)
