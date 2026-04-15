# =============================================================================
# PYTHON QUIZ GAME — COMPLETE SOLUTION
# =============================================================================
# Features:
#   - User Authentication  : Sign up, Sign in, Sign out
#   - JSON Database        : Persistent user data via File I/O
#   - Quiz Gameplay        : Multiple choice, Easy / Medium / Hard
#   - Life System (HP)     : Start with 3 HP; lose 1 per wrong answer
#   - Streak Bonus         : Bonus money for consecutive correct answers
#   - Shop System          : Buy Extra Life, Score Boost, or Hints
#   - Leaderboard          : Players ranked by score
#   - Achievements         : Unlockable badges based on milestones
#   - Daily Reward         : Bonus money for first login of each day
# =============================================================================

import json
import os
import random
from datetime import date

# ---------------------------------------------------------------------------
# CONSTANTS
# ---------------------------------------------------------------------------
DATABASE_FILE      = "users.json"
STARTING_HP        = 3
MAX_HP             = 5
DAILY_REWARD       = 100
QUESTIONS_PER_QUIZ = 5

ACHIEVEMENTS = {
    "First Quiz":    "Complete your first quiz",
    "High Scorer":   "Reach a total score of 500 points",
    "Rich Player":   "Accumulate $1,000 or more",
    "Streak Master": "Answer 5 questions correctly in a row",
    "Survivor":      "Finish a quiz without losing any HP",
}

SHOP_ITEMS = {
    "Extra Life":  {"price": 500, "desc": "Restore +1 HP (max 5 HP)"},
    "Score Boost": {"price": 800, "desc": "2x score for your next 5 questions"},
    "Hint":        {"price": 300, "desc": "Skip one question without penalty"},
}

QUESTIONS = {
    "Easy": [
        {"question": "What is the capital of France?",
         "choices": ["A. London", "B. Paris", "C. Berlin", "D. Rome"],
         "answer": "B", "money_reward": 50, "score_reward": 10},
        {"question": "How many days are in a week?",
         "choices": ["A. 5", "B. 6", "C. 7", "D. 8"],
         "answer": "C", "money_reward": 50, "score_reward": 10},
        {"question": "What color do you get by mixing red and white?",
         "choices": ["A. Orange", "B. Purple", "C. Pink", "D. Brown"],
         "answer": "C", "money_reward": 50, "score_reward": 10},
        {"question": "Which animal is known as the King of the Jungle?",
         "choices": ["A. Tiger", "B. Elephant", "C. Bear", "D. Lion"],
         "answer": "D", "money_reward": 50, "score_reward": 10},
        {"question": "What is 9 x 9?",
         "choices": ["A. 72", "B. 81", "C. 90", "D. 99"],
         "answer": "B", "money_reward": 50, "score_reward": 10},
        {"question": "Which planet is closest to the Sun?",
         "choices": ["A. Venus", "B. Earth", "C. Mercury", "D. Mars"],
         "answer": "C", "money_reward": 50, "score_reward": 10},
        {"question": "How many sides does a triangle have?",
         "choices": ["A. 2", "B. 3", "C. 4", "D. 5"],
         "answer": "B", "money_reward": 50, "score_reward": 10},
    ],
    "Medium": [
        {"question": "What is the chemical symbol for Gold?",
         "choices": ["A. Go", "B. Gd", "C. Au", "D. Ag"],
         "answer": "C", "money_reward": 100, "score_reward": 25},
        {"question": "In which year did World War II end?",
         "choices": ["A. 1943", "B. 1944", "C. 1945", "D. 1946"],
         "answer": "C", "money_reward": 100, "score_reward": 25},
        {"question": "What is the square root of 144?",
         "choices": ["A. 10", "B. 11", "C. 12", "D. 14"],
         "answer": "C", "money_reward": 100, "score_reward": 25},
        {"question": "Who wrote 'Romeo and Juliet'?",
         "choices": ["A. Charles Dickens", "B. William Shakespeare",
                     "C. Mark Twain", "D. Jane Austen"],
         "answer": "B", "money_reward": 100, "score_reward": 25},
        {"question": "What is the largest ocean on Earth?",
         "choices": ["A. Atlantic", "B. Indian", "C. Arctic", "D. Pacific"],
         "answer": "D", "money_reward": 100, "score_reward": 25},
        {"question": "How many bones are in the adult human body?",
         "choices": ["A. 196", "B. 206", "C. 216", "D. 226"],
         "answer": "B", "money_reward": 100, "score_reward": 25},
        {"question": "Which programming language was created by Guido van Rossum?",
         "choices": ["A. Java", "B. C++", "C. Python", "D. Ruby"],
         "answer": "C", "money_reward": 100, "score_reward": 25},
    ],
    "Hard": [
        {"question": "What is the atomic number of Carbon?",
         "choices": ["A. 4", "B. 6", "C. 8", "D. 12"],
         "answer": "B", "money_reward": 200, "score_reward": 50},
        {"question": "Who developed the theory of general relativity?",
         "choices": ["A. Isaac Newton", "B. Niels Bohr",
                     "C. Albert Einstein", "D. Max Planck"],
         "answer": "C", "money_reward": 200, "score_reward": 50},
        {"question": "What is the value of Pi rounded to 5 decimal places?",
         "choices": ["A. 3.14159", "B. 3.14152", "C. 3.14169", "D. 3.14195"],
         "answer": "A", "money_reward": 200, "score_reward": 50},
        {"question": "In what year was the Python language first released?",
         "choices": ["A. 1989", "B. 1991", "C. 1994", "D. 1998"],
         "answer": "B", "money_reward": 200, "score_reward": 50},
        {"question": "What is the largest organ in the human body?",
         "choices": ["A. Liver", "B. Brain", "C. Skin", "D. Lungs"],
         "answer": "C", "money_reward": 200, "score_reward": 50},
        {"question": "What is the chemical formula for water?",
         "choices": ["A. HO", "B. H2O", "C. H2O2", "D. OH2"],
         "answer": "B", "money_reward": 200, "score_reward": 50},
        {"question": "How many bits are in one byte?",
         "choices": ["A. 4", "B. 6", "C. 8", "D. 16"],
         "answer": "C", "money_reward": 200, "score_reward": 50},
    ],
}


# =============================================================================
# SECTION 1 — DATABASE (File I/O with JSON)
# =============================================================================

def load_data():
    """Load all user records from the JSON file. Returns {} if not found."""
    if os.path.exists(DATABASE_FILE):
        with open(DATABASE_FILE, "r") as file:
            return json.load(file)
    return {}


def save_data(data):
    """Write the full user database to the JSON file."""
    with open(DATABASE_FILE, "w") as file:
        json.dump(data, file, indent=4)


# =============================================================================
# SECTION 2 — USER AUTHENTICATION
# =============================================================================

def sign_up(data):
    """
    Register a new user. Returns (user_dict, username) or (None, None).
    """
    print("\n--- Sign Up ---")
    username = input("Enter a username: ").strip()

    if not username:
        print("Username cannot be empty.")
        return None, None

    if username in data:
        print(f"The username '{username}' is already taken. Please choose another.")
        return None, None

    password = input("Enter a password: ").strip()
    if not password:
        print("Password cannot be empty.")
        return None, None

    # Build the new user record with default values
    data[username] = {
        "password":          password,
        "score":             0,
        "money":             0,
        "hp":                STARTING_HP,
        "max_streak":        0,
        "quizzes_completed": 0,
        "achievements":      [],   # list of unlocked achievement names
        "inventory":         {},   # {"item_name": count}
        "last_login":        "",   # will be set on first login
    }

    save_data(data)
    print(f"\nAccount created! Welcome to the Quiz Game, {username}!")
    return data[username], username


def sign_in(data):
    """
    Authenticate an existing user. Returns (user_dict, username) or (None, None).
    """
    print("\n--- Sign In ---")
    username = input("Enter your username: ").strip()

    if username not in data:
        print("Username not found.")
        return None, None

    password = input("Enter your password: ").strip()

    if data[username]["password"] != password:
        print("Incorrect password.")
        return None, None

    user = data[username]

    # Give a daily bonus if this is the first login of the day
    claim_daily_reward(user)
    save_data(data)

    print(f"\nWelcome back, {username}!")
    return user, username


# =============================================================================
# SECTION 3 — DAILY REWARD
# =============================================================================

def claim_daily_reward(user):
    """
    Credit DAILY_REWARD money if the player hasn't logged in today yet.
    Updates user["last_login"] to prevent claiming multiple times per day.
    """
    today = str(date.today())   # e.g. "2024-11-15"

    if user["last_login"] != today:
        user["money"]      += DAILY_REWARD
        user["last_login"]  = today
        print(f"Daily reward claimed! You received ${DAILY_REWARD}. "
              f"(Balance: ${user['money']})")


# =============================================================================
# SECTION 4 — ACHIEVEMENTS
# =============================================================================

def check_achievements(user, survived_quiz=False):
    """
    Evaluate every achievement condition and unlock newly earned ones.
    Prints a banner for each achievement unlocked this call.
    """
    # Map each achievement name to whether its condition is currently met
    conditions = {
        "First Quiz":    user["quizzes_completed"] >= 1,
        "High Scorer":   user["score"] >= 500,
        "Rich Player":   user["money"] >= 1000,
        "Streak Master": user["max_streak"] >= 5,
        "Survivor":      survived_quiz,
    }

    for name, condition_met in conditions.items():
        if condition_met and name not in user["achievements"]:
            user["achievements"].append(name)
            print(f"\n{'*' * 45}")
            print(f"  ACHIEVEMENT UNLOCKED: {name}")
            print(f"  {ACHIEVEMENTS[name]}")
            print(f"{'*' * 45}")


# =============================================================================
# SECTION 5 — GAMEPLAY
# =============================================================================

def get_questions(difficulty):
    """
    Return a random sample of QUESTIONS_PER_QUIZ questions for `difficulty`.
    Uses min() so we never request more questions than exist.
    """
    pool  = QUESTIONS[difficulty]
    count = min(QUESTIONS_PER_QUIZ, len(pool))
    return random.sample(pool, count)


def display_question(question_data, question_num, hp, score, streak, boost_remaining):
    """
    Print the status bar and question, then return the player's raw input.
    Returns the answer string in uppercase (e.g. "B" or "HINT").
    """
    print("\n" + "=" * 55)

    # Build the status bar — use filled/empty hearts for HP
    hp_display = ("♥" * hp) + ("♡" * (MAX_HP - hp))
    status = f"HP: {hp_display}  |  Score: {score}  |  Streak: {streak}"
    if boost_remaining > 0:
        status += f"  |  2x Boost: {boost_remaining} left"
    print(status)

    print("=" * 55)
    print(f"Question {question_num}: {question_data['question']}")
    print()

    for choice in question_data["choices"]:
        print(f"   {choice}")

    print()
    answer = input("Your answer (A/B/C/D) or type HINT to skip: ").strip().upper()
    return answer


def play_quiz(user, data):
    """
    Run one full quiz session: difficulty selection → questions → results.
    Updates user score, money, HP, streak, and inventory in place.
    """
    print("\n--- Play Quiz ---")
    print("Choose a difficulty:")
    print("  [1] Easy    — $50 / 10 pts per question")
    print("  [2] Medium  — $100 / 25 pts per question")
    print("  [3] Hard    — $200 / 50 pts per question")

    difficulty_map = {"1": "Easy", "2": "Medium", "3": "Hard"}
    choice = input("Enter choice (1/2/3): ").strip()

    if choice not in difficulty_map:
        print("Invalid choice. Returning to menu.")
        return

    difficulty = difficulty_map[choice]
    questions  = get_questions(difficulty)

    # --- Session state variables ---
    session_hp    = user["hp"]
    session_score = 0
    session_money = 0
    streak        = 0
    survived      = True   # True until the player loses at least 1 HP

    # Activate items from the player's inventory
    boosts_owned    = user["inventory"].get("Score Boost", 0)
    boost_remaining = boosts_owned * 5          # 1 boost → 5 questions at 2×
    hints_remaining = user["inventory"].get("Hint", 0)
    hints_used      = 0

    # Notify the player about active items
    if boost_remaining > 0:
        print(f"\nScore Boost active! 2x score for {boost_remaining} questions.")
    if hints_remaining > 0:
        print(f"You have {hints_remaining} hint(s). Type HINT to skip a question.")

    print(f"\nStarting {difficulty} quiz! ({len(questions)} questions)")
    input("Press Enter to begin...")

    # --- Main question loop ---
    for i, question in enumerate(questions, 1):
        answer = display_question(
            question, i, session_hp, session_score, streak, boost_remaining
        )

        # Handle hint request
        if answer == "HINT":
            if hints_remaining > 0:
                hints_remaining -= 1
                hints_used      += 1
                print(f"Question skipped! Hints remaining: {hints_remaining}")
                continue   # skip to the next question
            else:
                print("No hints remaining! Please answer the question.")
                answer = input("Your answer (A/B/C/D): ").strip().upper()

        # Validate input — keep asking until we get A, B, C, or D
        while answer not in ("A", "B", "C", "D"):
            print("Invalid input. Please enter A, B, C, or D.")
            answer = input("Your answer: ").strip().upper()

        # --- Evaluate the answer ---
        if answer == question["answer"]:
            # --- CORRECT ---
            streak += 1
            if streak > user["max_streak"]:
                user["max_streak"] = streak   # track all-time best streak

            money_earned = question["money_reward"]
            score_earned = question["score_reward"]

            # Apply 2× score boost if active
            if boost_remaining > 0:
                score_earned    *= 2
                boost_remaining -= 1

            # Streak bonus money
            if streak == 3:
                money_earned += 30
                print("STREAK BONUS x3! +$30")
            elif streak == 5:
                money_earned += 75
                print("STREAK BONUS x5! +$75")
            elif streak == 10:
                money_earned += 200
                print("STREAK BONUS x10! +$200")

            session_score += score_earned
            session_money += money_earned
            print(f"Correct! +{score_earned} pts  +${money_earned}")

        else:
            # --- WRONG ---
            streak      = 0
            session_hp -= 1
            survived    = False
            print(f"Wrong! The correct answer was {question['answer']}.")
            print(f"HP remaining: {max(session_hp, 0)}/{MAX_HP}")

            if session_hp <= 0:
                print("\nGame Over! You ran out of HP!")
                break

    # --- Update persistent user data ---
    user["score"]             += session_score
    user["money"]             += session_money
    user["hp"]                 = max(session_hp, 0)
    user["quizzes_completed"] += 1

    # Remove consumed inventory items
    if boosts_owned > 0:
        del user["inventory"]["Score Boost"]

    if hints_used > 0:
        user["inventory"]["Hint"] = user["inventory"].get("Hint", 0) - hints_used
        if user["inventory"]["Hint"] <= 0:
            del user["inventory"]["Hint"]

    # --- Print results summary ---
    print("\n" + "=" * 55)
    print("QUIZ COMPLETE!")
    print(f"Score earned   : +{session_score} pts  (Total: {user['score']})")
    print(f"Money earned   : +${session_money}  (Total: ${user['money']})")
    print(f"HP remaining   : {user['hp']}/{MAX_HP}")
    print("=" * 55)

    # Check and unlock any newly earned achievements
    check_achievements(user, survived_quiz=survived)
    save_data(data)


# =============================================================================
# SECTION 6 — SHOP
# =============================================================================

def display_shop(user, data):
    """
    Interactive shop loop. Players buy items until they choose to exit.
    Changes are saved to the JSON file after each successful purchase.
    """
    item_names = list(SHOP_ITEMS.keys())   # ordered list for numbered menu

    while True:
        print("\n--- Shop ---")
        print(f"Your balance: ${user['money']}")
        print()

        for i, name in enumerate(item_names, 1):
            item  = SHOP_ITEMS[name]
            owned = user["inventory"].get(name, 0)
            # Extra Life doesn't go into inventory; it raises HP directly
            if name == "Extra Life":
                owned_label = f"HP: {user['hp']}/{MAX_HP}"
            else:
                owned_label = f"Owned: {owned}"
            print(f"  [{i}] {name:<12} ${item['price']:<6} {item['desc']}  ({owned_label})")

        print("  [0] Exit Shop")
        print()
        choice = input("Choose an item to buy: ").strip()

        if choice == "0":
            print("Exiting shop.")
            break

        if not (choice.isdigit() and 1 <= int(choice) <= len(item_names)):
            print("Invalid choice. Enter a number from the list.")
            continue

        item_name = item_names[int(choice) - 1]
        item      = SHOP_ITEMS[item_name]

        # Special rule: Extra Life is capped at MAX_HP
        if item_name == "Extra Life" and user["hp"] >= MAX_HP:
            print(f"Your HP is already at maximum ({MAX_HP})!")
            continue

        if user["money"] < item["price"]:
            print(f"Not enough money! You need ${item['price']} but have ${user['money']}.")
            continue

        # Deduct price and apply effect
        user["money"] -= item["price"]

        if item_name == "Extra Life":
            user["hp"] = min(user["hp"] + 1, MAX_HP)
            print(f"Purchased Extra Life! HP is now {user['hp']}/{MAX_HP}.")
        else:
            # Increment the count in inventory (default 0 if not present)
            user["inventory"][item_name] = user["inventory"].get(item_name, 0) + 1
            print(f"Purchased {item_name}! "
                  f"(Owned: {user['inventory'][item_name]})")

        # Check if "Rich Player" achievement was just earned
        check_achievements(user)
        save_data(data)


# =============================================================================
# SECTION 7 — LEADERBOARD
# =============================================================================

def display_leaderboard(data):
    """
    Print all players sorted by score (descending).
    """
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

    # Print a formatted table
    header = f"{'Rank':<6} {'Username':<15} {'Score':<10} {'Money':<10} {'Achievements'}"
    print(header)
    print("-" * len(header))

    for rank, username in enumerate(sorted_players, 1):
        u = data[username]
        print(
            f"{rank:<6} {username:<15} {u['score']:<10} "
            f"${u['money']:<9} {len(u['achievements'])}/{len(ACHIEVEMENTS)}"
        )


# =============================================================================
# SECTION 8 — PROFILE & MENUS
# =============================================================================

def show_profile(user, username):
    """
    Display the player's full stats, achievements, and inventory.
    """
    print("\n--- My Profile ---")
    print(f"Username         : {username}")
    print(f"Score            : {user['score']}")
    print(f"Money            : ${user['money']}")
    print(f"HP               : {user['hp']}/{MAX_HP}")
    print(f"Max Streak       : {user['max_streak']}")
    print(f"Quizzes Completed: {user['quizzes_completed']}")

    # Achievements section
    unlocked_count = len(user["achievements"])
    print(f"\nAchievements ({unlocked_count}/{len(ACHIEVEMENTS)}):")
    if user["achievements"]:
        for name in user["achievements"]:
            print(f"  [x] {name}: {ACHIEVEMENTS[name]}")
    else:
        print("  No achievements yet. Keep playing!")

    # Inventory section
    print("\nInventory:")
    if user["inventory"]:
        for item_name, count in user["inventory"].items():
            print(f"  {item_name}: {count}")
    else:
        print("  Empty — visit the Shop to buy items.")


def game_menu(user, data, username):
    """
    Logged-in player menu. Loops until the player signs out.
    """
    while True:
        print(f"\n--- Main Menu  [Player: {username}  Score: {user['score']}  "
              f"$: {user['money']}  HP: {user['hp']}/{MAX_HP}] ---")
        print("  [1] Play Quiz")
        print("  [2] Shop")
        print("  [3] Leaderboard")
        print("  [4] My Profile")
        print("  [5] Sign Out")

        choice = input("Enter choice: ").strip()

        if choice == "1":
            play_quiz(user, data)
        elif choice == "2":
            display_shop(user, data)
        elif choice == "3":
            display_leaderboard(data)
        elif choice == "4":
            show_profile(user, username)
        elif choice == "5":
            print(f"\nGoodbye, {username}! See you next time.")
            break
        else:
            print("Invalid choice. Please try again.")


def main():
    """
    Program entry point — pre-login menu loop.
    """
    print("=" * 55)
    print("        Welcome to the Python Quiz Game!")
    print("=" * 55)

    data = load_data()   # load all user accounts from disk

    while True:
        print("\n--- Welcome ---")
        print("  [1] Sign In")
        print("  [2] Sign Up")
        print("  [3] Leaderboard")
        print("  [4] Quit")

        choice = input("Enter choice: ").strip()

        if choice == "1":
            user, username = sign_in(data)
            if user:
                game_menu(user, data, username)

        elif choice == "2":
            user, username = sign_up(data)
            if user:
                game_menu(user, data, username)

        elif choice == "3":
            display_leaderboard(data)

        elif choice == "4":
            print("\nThanks for playing! Goodbye!")
            break

        else:
            print("Invalid choice. Please try again.")


# ---------------------------------------------------------------------------
# Run the program when this file is executed directly.
# ---------------------------------------------------------------------------
if __name__ == "__main__":
    main()
