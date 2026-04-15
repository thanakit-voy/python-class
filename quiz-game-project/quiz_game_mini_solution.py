# =============================================================================
# PYTHON QUIZ GAME (MINI) — COMPLETE SOLUTION
# =============================================================================

import json
import os
import random

DATABASE_FILE      = "users.json"
STARTING_HP        = 3
QUESTIONS_PER_QUIZ = 5

QUESTIONS = {
    "Easy": [
        {"question": "What is the capital of France?",
         "choices": ["A. London", "B. Paris", "C. Berlin", "D. Rome"],
         "answer": "B", "points": 10},
        {"question": "How many days are in a week?",
         "choices": ["A. 5", "B. 6", "C. 7", "D. 8"],
         "answer": "C", "points": 10},
        {"question": "Which animal is the King of the Jungle?",
         "choices": ["A. Tiger", "B. Elephant", "C. Bear", "D. Lion"],
         "answer": "D", "points": 10},
        {"question": "What is 9 x 9?",
         "choices": ["A. 72", "B. 81", "C. 90", "D. 99"],
         "answer": "B", "points": 10},
        {"question": "Which planet is closest to the Sun?",
         "choices": ["A. Venus", "B. Earth", "C. Mercury", "D. Mars"],
         "answer": "C", "points": 10},
        {"question": "How many sides does a triangle have?",
         "choices": ["A. 2", "B. 3", "C. 4", "D. 5"],
         "answer": "B", "points": 10},
    ],
    "Medium": [
        {"question": "What is the chemical symbol for Gold?",
         "choices": ["A. Go", "B. Gd", "C. Au", "D. Ag"],
         "answer": "C", "points": 25},
        {"question": "In which year did World War II end?",
         "choices": ["A. 1943", "B. 1944", "C. 1945", "D. 1946"],
         "answer": "C", "points": 25},
        {"question": "What is the square root of 144?",
         "choices": ["A. 10", "B. 11", "C. 12", "D. 14"],
         "answer": "C", "points": 25},
        {"question": "Who wrote 'Romeo and Juliet'?",
         "choices": ["A. Charles Dickens", "B. William Shakespeare",
                     "C. Mark Twain",     "D. Jane Austen"],
         "answer": "B", "points": 25},
        {"question": "What is the largest ocean on Earth?",
         "choices": ["A. Atlantic", "B. Indian", "C. Arctic", "D. Pacific"],
         "answer": "D", "points": 25},
        {"question": "Which language was created by Guido van Rossum?",
         "choices": ["A. Java", "B. C++", "C. Python", "D. Ruby"],
         "answer": "C", "points": 25},
    ],
    "Hard": [
        {"question": "What is the atomic number of Carbon?",
         "choices": ["A. 4", "B. 6", "C. 8", "D. 12"],
         "answer": "B", "points": 50},
        {"question": "Who developed the theory of general relativity?",
         "choices": ["A. Isaac Newton", "B. Niels Bohr",
                     "C. Albert Einstein", "D. Max Planck"],
         "answer": "C", "points": 50},
        {"question": "What is Pi rounded to 5 decimal places?",
         "choices": ["A. 3.14159", "B. 3.14152", "C. 3.14169", "D. 3.14195"],
         "answer": "A", "points": 50},
        {"question": "In what year was Python first released?",
         "choices": ["A. 1989", "B. 1991", "C. 1994", "D. 1998"],
         "answer": "B", "points": 50},
        {"question": "What is the largest organ in the human body?",
         "choices": ["A. Liver", "B. Brain", "C. Skin", "D. Lungs"],
         "answer": "C", "points": 50},
        {"question": "How many bits are in one byte?",
         "choices": ["A. 4", "B. 6", "C. 8", "D. 16"],
         "answer": "C", "points": 50},
    ],
}


# =============================================================================
# FUNCTION 1 — load_data
# =============================================================================
def load_data():
    """Load user data from the JSON file. Returns {} if file not found."""
    if os.path.exists(DATABASE_FILE):
        with open(DATABASE_FILE, "r") as file:
            return json.load(file)
    return {}


# =============================================================================
# FUNCTION 2 — save_data
# =============================================================================
def save_data(data):
    """Write the user database dict to the JSON file."""
    with open(DATABASE_FILE, "w") as file:
        json.dump(data, file, indent=4)


# =============================================================================
# FUNCTION 3 — sign_up
# =============================================================================
def sign_up(data):
    """Register a new player. Returns (user_dict, username) or (None, None)."""
    print("\n--- Sign Up ---")
    username = input("Enter a username: ").strip()

    if not username:
        print("Username cannot be empty.")
        return None, None

    if username in data:
        print(f"The username '{username}' is already taken.")
        return None, None

    password = input("Enter a password: ").strip()
    if not password:
        print("Password cannot be empty.")
        return None, None

    # Create the new user record
    data[username] = {
        "password": password,
        "score":    0,
        "hp":       STARTING_HP,
    }

    save_data(data)
    print(f"Account created! Welcome, {username}!")
    return data[username], username


# =============================================================================
# FUNCTION 4 — sign_in
# =============================================================================
def sign_in(data):
    """Log in an existing player. Returns (user_dict, username) or (None, None)."""
    print("\n--- Sign In ---")
    username = input("Enter your username: ").strip()

    if username not in data:
        print("Username not found.")
        return None, None

    password = input("Enter your password: ").strip()

    if data[username]["password"] != password:
        print("Incorrect password.")
        return None, None

    print(f"Welcome back, {username}!")
    return data[username], username


# =============================================================================
# FUNCTION 5 — get_questions
# =============================================================================
def get_questions(difficulty):
    """Return a random list of QUESTIONS_PER_QUIZ questions for the given difficulty."""
    pool  = QUESTIONS[difficulty]
    count = min(QUESTIONS_PER_QUIZ, len(pool))
    return random.sample(pool, count)


# =============================================================================
# FUNCTION 6 — play_quiz
# =============================================================================
def play_quiz(user, data):
    """Run one full quiz session."""
    print("\n--- Play Quiz ---")
    print("Choose a difficulty:")
    print("  [1] Easy    (10 pts per question)")
    print("  [2] Medium  (25 pts per question)")
    print("  [3] Hard    (50 pts per question)")

    difficulty_map = {"1": "Easy", "2": "Medium", "3": "Hard"}
    choice = input("Enter choice (1/2/3): ").strip()

    if choice not in difficulty_map:
        print("Invalid choice. Returning to menu.")
        return

    difficulty    = difficulty_map[choice]
    questions     = get_questions(difficulty)
    session_hp    = user["hp"]
    session_score = 0

    print(f"\nStarting {difficulty} quiz! ({len(questions)} questions)")
    input("Press Enter to begin...")

    for i, question in enumerate(questions, 1):
        # --- Display status and question ---
        print("\n" + "=" * 45)
        print(f"HP: {'♥' * session_hp}{'♡' * (STARTING_HP - session_hp)}  |  Score: {session_score}")
        print("=" * 45)
        print(f"Question {i}: {question['question']}")
        print()
        for choice_text in question["choices"]:
            print(f"   {choice_text}")
        print()

        # --- Get a valid answer ---
        answer = input("Your answer (A/B/C/D): ").strip().upper()
        while answer not in ("A", "B", "C", "D"):
            print("Please enter A, B, C, or D.")
            answer = input("Your answer: ").strip().upper()

        # --- Check the answer ---
        if answer == question["answer"]:
            session_score += question["points"]
            print(f"Correct! +{question['points']} pts")
        else:
            session_hp -= 1
            print(f"Wrong! The correct answer was {question['answer']}.")
            print(f"HP remaining: {max(session_hp, 0)}/{STARTING_HP}")

            if session_hp <= 0:
                print("\nGame Over! You ran out of HP!")
                break

    # --- Update the user record ---
    user["score"] += session_score
    user["hp"]     = max(session_hp, 0)

    # --- Show results ---
    print("\n" + "=" * 45)
    print("QUIZ COMPLETE!")
    print(f"Score earned : +{session_score} pts  (Total: {user['score']})")
    print(f"HP remaining : {user['hp']}/{STARTING_HP}")
    print("=" * 45)

    save_data(data)


# =============================================================================
# FUNCTION 7 — display_leaderboard
# =============================================================================
def display_leaderboard(data):
    """Print all players ranked by score (highest first)."""
    print("\n--- Leaderboard ---")

    if not data:
        print("No players yet.")
        return

    # Sort usernames by score, highest first
    sorted_players = sorted(
        data.keys(),
        key=lambda username: data[username]["score"],
        reverse=True
    )

    print(f"{'Rank':<6} {'Username':<15} {'Score'}")
    print("-" * 30)
    for rank, username in enumerate(sorted_players, 1):
        print(f"{rank:<6} {username:<15} {data[username]['score']}")


# =============================================================================
# FUNCTION 8 — main
# =============================================================================
def main():
    """Entry point — pre-login menu."""
    print("=" * 45)
    print("     Welcome to the Python Quiz Game!")
    print("=" * 45)

    data = load_data()

    while True:
        print("\n--- Welcome ---")
        print("  [1] Sign In")
        print("  [2] Sign Up")
        print("  [3] Leaderboard")
        print("  [4] Quit")

        choice = input("Enter choice: ").strip()

        if choice in ("1", "2"):
            # Sign in or sign up
            if choice == "1":
                user, username = sign_in(data)
            else:
                user, username = sign_up(data)

            # Show in-game menu if login/registration succeeded
            if user:
                while True:
                    print(f"\n--- Menu  [{username}  Score: {user['score']}  HP: {user['hp']}] ---")
                    print("  [1] Play Quiz")
                    print("  [2] Leaderboard")
                    print("  [3] Sign Out")

                    game_choice = input("Enter choice: ").strip()

                    if game_choice == "1":
                        play_quiz(user, data)
                    elif game_choice == "2":
                        display_leaderboard(data)
                    elif game_choice == "3":
                        print(f"Goodbye, {username}!")
                        break
                    else:
                        print("Invalid choice. Please try again.")

        elif choice == "3":
            display_leaderboard(data)

        elif choice == "4":
            print("Thanks for playing! Goodbye!")
            break

        else:
            print("Invalid choice. Please try again.")


# ---------------------------------------------------------------------------
if __name__ == "__main__":
    main()
