# Extra Exercise 04_01 - input()
# Topic: input()
# Scenario: Personal Trivia Quiz
# ================================
#
# Build a 3-question trivia quiz that:
#   1. Asks the player for their name
#   2. Asks each question and waits for the answer
#   3. Tells the player if each answer is correct
#   4. Shows their final score at the end
#
# The Questions:
#   Q1: "What is the capital of France? "         → correct answer: "Paris"
#   Q2: "How many sides does a hexagon have? "    → correct answer: "6"
#   Q3: "What programming language is this? "     → correct answer: "Python"
#
# Expected output (example):
#   What is your name? Alex
#
#   === Trivia Quiz ===
#   Q1: What is the capital of France? Paris
#   Correct!
#   Q2: How many sides does a hexagon have? 5
#   Wrong! The answer is 6.
#   Q3: What programming language is this? Python
#   Correct!
#
#   === Results ===
#   Alex, you scored 2 out of 3!
#
# Hint:
#   - Use input() for each question and store the answer in a variable.
#   - Compare the user's answer to the correct answer using == .
#   - Use if/else to print "Correct!" or "Wrong!".
#   - Keep a score counter variable and add 1 for each correct answer.
