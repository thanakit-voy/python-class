# Solution - Extra Exercise 15_02 - List / Top-5 Leaderboard

leaderboard = [
    ["Alice", 98500],
    ["Bob",   87300],
    ["Carol", 82100],
    ["Dave",  76400],
    ["Eve",   70200],
]


def print_board(board):
    for i, entry in enumerate(board, 1):
        print(f"  #{i}  {entry[0]:<12} {entry[1]:>7}")
    print()


def add_score(board, name, score):
    board.append([name, score])
    board.sort(key=lambda x: x[1], reverse=True)
    return board[:5]


# 1. Print current
print("=== Current Leaderboard ===")
print_board(leaderboard)

# 2. Add Zara 91000
leaderboard = add_score(leaderboard, "Zara", 91000)
print("=== After Zara (91000) ===")
print_board(leaderboard)

# 3. Add Tom 55000
leaderboard = add_score(leaderboard, "Tom", 55000)
print("=== After Tom (55000) ===")
print_board(leaderboard)

# 4. Add Mia 99100
leaderboard = add_score(leaderboard, "Mia", 99100)
print("=== After Mia (99100) ===")
print_board(leaderboard)

# 5. Top 3 names
print("Top 3 names:", [entry[0] for entry in leaderboard[:3]])

# 6. Minimum score to enter top 5
print("Min score to enter:", leaderboard[-1][1])

# 7. Average score
scores = [entry[1] for entry in leaderboard]
avg = sum(scores) / len(scores)
print(f"Average score: {avg:.1f}")
