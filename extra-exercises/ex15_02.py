# Extra Exercise 15_02 - List
# Topic: List
# Scenario: Top 5 Score Leaderboard
# ====================================
#
# A mobile game keeps a leaderboard of the top 5 scores.
# The leaderboard must always stay sorted (highest first) and max 5 entries.
#
# Task:
#   Start with the leaderboard below.
#
#   1.  Print the current leaderboard with rank numbers:
#       #1  Alice     98500
#       #2  Bob       87300
#       ...
#
#   2.  A new score comes in: ("Zara", 91000).
#       Add it, re-sort (highest first), keep only top 5.
#       Print the updated leaderboard.
#
#   3.  Another score: ("Tom", 55000).
#       Same process. Does it make the top 5?
#
#   4.  Another score: ("Mia", 99100).
#       Same process. Who gets pushed off?
#
#   5.  Print only the names of the top 3 players.
#
#   6.  What is the minimum score needed to enter the top 5?
#       (Hint: it's the score of the player currently in last place.)
#
#   7.  Calculate the average score of the top 5.
#
# Hint:
#   - leaderboard is a list of [name, score] pairs (list of lists).
#   - To sort by score: leaderboard.sort(key=lambda x: x[1], reverse=True)
#     (You don't need to understand lambda yet — just use it as a tool.)
#   - leaderboard = leaderboard[:5] keeps only the first 5 items.
#   - To get just scores: [entry[1] for entry in leaderboard]  (list comprehension preview)

leaderboard = [
    ["Alice",   98500],
    ["Bob",     87300],
    ["Carol",   82100],
    ["Dave",    76400],
    ["Eve",     70200],
]

# Write your solutions here:
