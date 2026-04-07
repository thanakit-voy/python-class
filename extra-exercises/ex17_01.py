# Extra Exercise 17_01 - Set
# Topic: Set
# Scenario: Social Network — Mutual Friends
# ==========================================
#
# A social network feature finds mutual friends, suggests new friends,
# and cleans up duplicate data.
#
# Task:
#   Part A — Friend lists:
#     1. Convert alice_friends and bob_friends to sets.
#     2. Find mutual friends (people both Alice and Bob follow).
#     3. Find Alice's friends who DON'T follow Bob.
#     4. Find all unique people in the combined network.
#     5. Print the count of mutual friends.
#
#   Part B — Friend suggestions:
#     6. "People you may know" for Alice:
#        Bob's friends who are NOT already Alice's friends and NOT Bob himself.
#     7. Same for Bob.
#
#   Part C — Duplicate follower cleanup:
#     8. follower_log has duplicate entries (network glitch).
#        Convert to a set to deduplicate.
#        Print how many duplicates were removed.
#
#   Part D — Set operations challenge:
#     9. Three users each have a set of favourite genres.
#        Find genres liked by ALL THREE users (triple intersection).
#        Hint: set_a & set_b & set_c

alice_friends = {"Bob", "Carol", "Dave", "Eve", "Frank", "Grace"}
bob_friends   = {"Alice", "Carol", "Eve", "Hannah", "Ivan", "Frank"}

follower_log  = ["u1", "u2", "u3", "u1", "u4", "u2", "u5", "u3", "u1", "u6"]

user1_genres = {"Pop", "Rock", "Jazz", "Classical"}
user2_genres = {"Rock", "Jazz", "Electronic", "Pop"}
user3_genres = {"Jazz", "Classical", "Rock", "Blues"}

# Write your solutions here:
