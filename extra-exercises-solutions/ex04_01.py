# Solution - Extra Exercise 04_01 - input() / Trivia Quiz

player_name = input("What is your name? ")
score = 0

print(f"\n=== Trivia Quiz ===")

answer1 = input("Q1: What is the capital of France? ")
if answer1.strip().lower() == "paris":
    print("Correct!")
    score += 1
else:
    print("Wrong! The answer is Paris.")

answer2 = input("Q2: How many sides does a hexagon have? ")
if answer2.strip() == "6":
    print("Correct!")
    score += 1
else:
    print("Wrong! The answer is 6.")

answer3 = input("Q3: What programming language is this? ")
if answer3.strip().lower() == "python":
    print("Correct!")
    score += 1
else:
    print("Wrong! The answer is Python.")

print(f"\n=== Results ===")
print(f"{player_name}, you scored {score} out of 3!")
