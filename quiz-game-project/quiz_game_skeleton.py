# =============================================================================
# PYTHON QUIZ GAME — SKELETON GUIDE
# =============================================================================
# PURPOSE  : A console-based quiz game that teaches:
#              - File I/O with JSON
#              - Loops and conditionals
#              - Lists and dictionaries
#              - Modular programming with functions
#
# HOW TO USE THIS FILE:
#   1. Read every comment carefully before writing any code.
#   2. Implement each function one at a time (replace every `pass`).
#   3. Test your implementation after completing each function.
#   4. ALL variable names, messages, and comments MUST be in English.
#   5. Do NOT change function names, parameters, or the constants below.
# =============================================================================

import json
import os
import random
from datetime import date

# ---------------------------------------------------------------------------
# CONSTANTS — Do not modify these values.
# ---------------------------------------------------------------------------
DATABASE_FILE      = "users.json"   # JSON file where all user accounts are stored
STARTING_HP        = 3              # HP every new player starts with
MAX_HP             = 5              # Maximum HP a player can reach
DAILY_REWARD       = 100            # Money given for first login each day
QUESTIONS_PER_QUIZ = 5              # Number of questions shown per quiz session

# ---------------------------------------------------------------------------
# ACHIEVEMENTS
# Key   = achievement name (used to track which ones are unlocked)
# Value = human-readable description shown to the player
# You will check whether to unlock each one inside check_achievements().
# ---------------------------------------------------------------------------
ACHIEVEMENTS = {
    "First Quiz":    "Complete your first quiz",
    "High Scorer":   "Reach a total score of 500 points",
    "Rich Player":   "Accumulate $1,000 or more",
    "Streak Master": "Answer 5 questions correctly in a row",
    "Survivor":      "Finish a quiz without losing any HP",
}

# ---------------------------------------------------------------------------
# SHOP ITEMS
# Key   = item name
# Value = dict with "price" (int) and "desc" (str)
# ---------------------------------------------------------------------------
SHOP_ITEMS = {
    "Extra Life":  {"price": 500, "desc": "Restore +1 HP (max 5 HP)"},
    "Score Boost": {"price": 800, "desc": "2x score for your next 5 questions"},
    "Hint":        {"price": 300, "desc": "Skip one question without penalty"},
}

# ---------------------------------------------------------------------------
# QUIZ QUESTIONS
# Each question dict has:
#   "question"     : str  — the question text
#   "choices"      : list — four labeled options ["A. ...", "B. ...", ...]
#   "answer"       : str  — correct letter ("A", "B", "C", or "D")
#   "money_reward" : int  — money earned for a correct answer
#   "score_reward" : int  — score points earned for a correct answer
# ---------------------------------------------------------------------------
QUESTIONS = {
    "Easy": [
        {
            "question": "What is the capital of France?",
            "choices": ["A. London", "B. Paris", "C. Berlin", "D. Rome"],
            "answer": "B", 
            "money_reward": 50,
            "score_reward": 1
        },
        {
            "question": "How many days are in a week?",
            "choices": ["A. 5", "B. 6", "C. 7", "D. 8"],
            "answer": "C",
            "money_reward": 50,
            "score_reward": 10
        },
        {
            "question": "What color do you get by mixing red and white?",
            "choices": ["A. Orange", "B. Purple", "C. Pink", "D. Brown"],
            "answer": "C",
            "money_reward": 50,
            "score_reward": 10
        },
        {
            "question": "Which animal is known as the King of the Jungle?",
            "choices": ["A. Tiger", "B. Elephant", "C. Bear", "D. Lion"],
            "answer": "D",
            "money_reward": 50,
            "score_reward": 10
        },
        {
            "question": "What is 9 x 9?",
            "choices": ["A. 72", "B. 81", "C. 90", "D. 99"],
            "answer": "B",
            "money_reward": 50,
            "score_reward": 10
        },
        {
            "question": "Which planet is closest to the Sun?",
            "choices": ["A. Venus", "B. Earth", "C. Mercury", "D. Mars"],
            "answer": "C",
            "money_reward": 50,
            "score_reward": 10
        },
        {
            "question": "How many sides does a triangle have?",
            "choices": ["A. 2", "B. 3", "C. 4", "D. 5"],
            "answer": "B",
            "money_reward": 50,
            "score_reward": 10
        },
    ],
    "Medium": [
        {
            "question": "What is the chemical symbol for Gold?",
            "choices": ["A. Go", "B. Gd", "C. Au", "D. Ag"],
            "answer": "C",
            "money_reward": 100,
            "score_reward": 25
        },
        {
            "question": "In which year did World War II end?",
            "choices": ["A. 1943", "B. 1944", "C. 1945", "D. 1946"],
            "answer": "C",
            "money_reward": 100,
            "score_reward": 25
        },
        {
            "question": "What is the square root of 144?",
            "choices": ["A. 10", "B. 11", "C. 12", "D. 14"],
            "answer": "C",
            "money_reward": 100,
            "score_reward": 25
        },
        {
            "question": "Who wrote 'Romeo and Juliet'?",
            "choices": ["A. Charles Dickens", "B. William Shakespeare",
                        "C. Mark Twain", "D. Jane Austen"],
            "answer": "B",
            "money_reward": 100,
            "score_reward": 25
        },
        {
            "question": "What is the largest ocean on Earth?",
            "choices": ["A. Atlantic", "B. Indian", "C. Arctic", "D. Pacific"],
            "answer": "D",
            "money_reward": 100,
            "score_reward": 25
        },
        {
            "question": "How many bones are in the adult human body?",
            "choices": ["A. 196", "B. 206", "C. 216", "D. 226"],
            "answer": "B",
            "money_reward": 100,
            "score_reward": 25
        },
        {
            "question": "Which programming language was created by Guido van Rossum?",
            "choices": ["A. Java", "B. C++", "C. Python", "D. Ruby"],
            "answer": "C",
            "money_reward": 100,
            "score_reward": 25
        },
    ],
    "Hard": [
        {
            "question": "What is the atomic number of Carbon?",
            "choices": ["A. 4", "B. 6", "C. 8", "D. 12"],
            "answer": "B",
            "money_reward": 200,
            "score_reward": 50
        },
        {
            "question": "Who developed the theory of general relativity?",
            "choices": ["A. Isaac Newton", "B. Niels Bohr",
                        "C. Albert Einstein", "D. Max Planck"],
            "answer": "C",
            "money_reward": 200,
            "score_reward": 50
        },
        {
            "question": "What is the value of Pi rounded to 5 decimal places?",
            "choices": ["A. 3.14159", "B. 3.14152", "C. 3.14169", "D. 3.14195"],
            "answer": "A",
            "money_reward": 200,
            "score_reward": 50
        },
        {
            "question": "In what year was the Python language first released?",
            "choices": ["A. 1989", "B. 1991", "C. 1994", "D. 1998"],
            "answer": "B",
            "money_reward": 200,
            "score_reward": 50
        },
        {
            "question": "What is the largest organ in the human body?",
            "choices": ["A. Liver", "B. Brain", "C. Skin", "D. Lungs"],
            "answer": "C",
            "money_reward": 200,
            "score_reward": 50
        },
        {
            "question": "What is the chemical formula for water?",
            "choices": ["A. HO", "B. H2O", "C. H2O2", "D. OH2"],
            "answer": "B",
            "money_reward": 200,
            "score_reward": 50
        },
        {
            "question": "How many bits are in one byte?",
            "choices": ["A. 4", "B. 6", "C. 8", "D. 16"],
            "answer": "C",
            "money_reward": 200,
            "score_reward": 50
        },
    ],
}


# =============================================================================
# SECTION 1 — DATABASE (File I/O with JSON)
# =============================================================================

def load_data():
    """
    Load and return all user data from the JSON database file.

    STEPS TO IMPLEMENT:
    1. Use os.path.exists(DATABASE_FILE) to check if the file exists.
    2. If it EXISTS:
         a. Open the file in read mode ("r").
         b. Parse the contents with json.load() → this returns a Python dict.
         c. Return that dict.
    3. If it does NOT exist yet, return an empty dict: {}
       (The file will be created the first time save_data() is called.)

    Returns:
        dict: All user records, e.g. {"alice": {...}, "bob": {...}}
              Returns {} if no database file exists yet.

    Concepts used: File I/O, json.load(), os.path.exists()
    """
    pass


def save_data(data):
    """
    Save all user data to the JSON database file.

    STEPS TO IMPLEMENT:
    1. Open DATABASE_FILE in write mode ("w").
       (This creates the file if it doesn't exist, or overwrites it.)
    2. Use json.dump(data, file_object, indent=4) to write the dict.
       The indent=4 argument makes the file human-readable.

    Parameters:
        data (dict): The complete user database to write to disk.

    Concepts used: File I/O, json.dump()
    """
    pass


# =============================================================================
# SECTION 2 — USER AUTHENTICATION
# =============================================================================

def sign_up(data):
    """
    Register a new user account and add it to the database.

    STEPS TO IMPLEMENT:
    1. Ask for a username with input(). Strip whitespace.
    2. If the username already exists in data → print an error, return (None, None).
    3. If the username is empty → print an error, return (None, None).
    4. Ask for a password with input(). Strip whitespace.
    5. If the password is empty → print an error, return (None, None).
    6. Create the new user dict with these exact keys:
         "password"          : the entered password string
         "score"             : 0
         "money"             : 0
         "hp"                : STARTING_HP
         "max_streak"        : 0
         "quizzes_completed" : 0
         "achievements"      : []   ← empty list (no achievements yet)
         "inventory"         : {}   ← empty dict (no items yet)
         "last_login"        : ""   ← empty string (never logged in)
    7. Store it in data[username].
    8. Call save_data(data) to persist immediately.
    9. Print a success message, then return (data[username], username).

    Parameters:
        data (dict): The full user database (modified in place).

    Returns:
        tuple: (user_dict, username) on success, or (None, None) on failure.

    Concepts used: dict operations, input validation, save_data()
    """
    pass


def sign_in(data):
    """
    Authenticate an existing user with username and password.

    STEPS TO IMPLEMENT:
    1. Ask for a username with input(). Strip whitespace.
    2. Check if username is in data.
       - If NOT found → print "Username not found." and return (None, None).
    3. Ask for a password with input().
    4. Compare the entered password with data[username]["password"].
       - If they don't match → print "Incorrect password." and return (None, None).
    5. Store data[username] in a variable called `user`.
    6. Call claim_daily_reward(user) to give a bonus if it's a new day.
    7. Call save_data(data) to persist the updated login date / money.
    8. Print a welcome-back message.
    9. Return (user, username).

    Parameters:
        data (dict): The full user database.

    Returns:
        tuple: (user_dict, username) on success, or (None, None) on failure.

    Concepts used: dict lookup, string comparison, calling other functions
    """
    pass


# =============================================================================
# SECTION 3 — DAILY REWARD
# =============================================================================

def claim_daily_reward(user):
    """
    Give the player a money bonus if this is their first login today.

    STEPS TO IMPLEMENT:
    1. Get today's date as a string: today = str(date.today())
       Example result: "2024-11-15"
    2. Compare today with user["last_login"].
    3. If they are DIFFERENT (player hasn't logged in today yet):
         a. Add DAILY_REWARD to user["money"].
         b. Set user["last_login"] = today.
         c. Print a message: "Daily reward claimed! You received $100."
    4. If they are the SAME, do nothing (already claimed today).

    Parameters:
        user (dict): The current player's data dict (modified in place).

    Concepts used: datetime.date, string comparison, modifying a dict value
    """
    pass


# =============================================================================
# SECTION 4 — ACHIEVEMENTS
# =============================================================================

def check_achievements(user, survived_quiz=False):
    """
    Check all achievement conditions and unlock any that are newly earned.

    ACHIEVEMENT CONDITIONS TO CHECK:
      "First Quiz"    → user["quizzes_completed"] >= 1
      "High Scorer"   → user["score"] >= 500
      "Rich Player"   → user["money"] >= 1000
      "Streak Master" → user["max_streak"] >= 5
      "Survivor"      → the parameter survived_quiz is True

    STEPS TO IMPLEMENT:
    1. Build a dict mapping each achievement name to its True/False condition.
       Example:
         conditions = {
             "First Quiz": user["quizzes_completed"] >= 1,
             ...
         }
    2. Loop over each name in ACHIEVEMENTS (use a for loop).
    3. For each name, check TWO things:
         a. Is conditions[name] True?  (condition is met)
         b. Is name NOT already in user["achievements"]?  (not yet earned)
    4. If BOTH are True, the achievement is newly unlocked:
         a. Append name to user["achievements"].
         b. Print a congratulations banner showing the name and description.

    Parameters:
        user          (dict): The current player's data dict (modified in place).
        survived_quiz (bool): Pass True if the player just finished a quiz
                              without losing any HP. Default is False.

    Concepts used: dict, list, boolean logic, for loop, list.append()
    """
    pass


# =============================================================================
# SECTION 5 — GAMEPLAY
# =============================================================================

def get_questions(difficulty):
    """
    Return a randomly selected list of questions for the given difficulty.

    STEPS TO IMPLEMENT:
    1. Access the list of all questions: QUESTIONS[difficulty]
    2. Use random.sample(pool, count) to pick QUESTIONS_PER_QUIZ unique
       questions at random. Use min() so you never ask for more than available.
       Example: count = min(QUESTIONS_PER_QUIZ, len(pool))
    3. Return the sampled list.

    Parameters:
        difficulty (str): "Easy", "Medium", or "Hard".

    Returns:
        list: A randomly chosen list of question dicts.

    Concepts used: dict lookup, random.sample(), min()
    """
    pass


def display_question(question_data, question_num, hp, score, streak, boost_remaining):
    """
    Print the game status bar and the current question, then get player input.

    WHAT TO PRINT (in this order):
      1. A separator line: "=" * 55
      2. Status bar showing HP, Score, Streak (and boost info if boost_remaining > 0)
      3. Another separator line
      4. "Question X: <question text>"
      5. A blank line, then each choice on its own line (indented)
      6. A blank line, then an input prompt

    INPUT PROMPT:
      Ask: "Your answer (A/B/C/D) or type HINT to skip: "
      Convert the result to uppercase and strip whitespace before returning.

    HP DISPLAY TIP:
      You can show filled hearts as "HP: " + "♥" * hp  (or just show the number).

    Parameters:
        question_data   (dict): The question dict from QUESTIONS.
        question_num    (int) : 1-based question number (1, 2, 3, ...).
        hp              (int) : Player's current HP this session.
        score           (int) : Player's accumulated score this session.
        streak          (int) : Current consecutive correct answers.
        boost_remaining (int) : Questions remaining under the 2x boost.

    Returns:
        str: The player's answer, uppercase and stripped. E.g. "B" or "HINT".

    Concepts used: string formatting, for loop, input()
    """
    pass


def play_quiz(user, data):
    """
    Run a complete quiz session from difficulty selection to results.

    HIGH-LEVEL FLOW — implement each step below:

    STEP 1 — CHOOSE DIFFICULTY:
      Print options [1] Easy / [2] Medium / [3] Hard.
      Map the choice to the difficulty string.
      Return early with an error if the input is invalid.

    STEP 2 — LOAD QUESTIONS:
      Call get_questions(difficulty) to get a list of questions.

    STEP 3 — INITIALIZE SESSION VARIABLES:
      session_hp      = user["hp"]                        (current HP)
      session_score   = 0                                  (score earned this quiz)
      session_money   = 0                                  (money earned this quiz)
      streak          = 0                                  (consecutive correct answers)
      survived        = True                               (no HP lost yet?)
      boosts_owned    = user["inventory"].get("Score Boost", 0)
      boost_remaining = boosts_owned * 5                   (each boost = 5 questions at 2x)
      hints_remaining = user["inventory"].get("Hint", 0)
      hints_used      = 0

    STEP 4 — QUIZ LOOP (for each question):
      a. Call display_question(...) to show the question and get the answer.
      b. HINT HANDLING:
           - If answer == "HINT" and hints_remaining > 0:
               decrement hints_remaining, increment hints_used, print skip message,
               then `continue` to the next question.
           - If answer == "HINT" but hints_remaining == 0:
               print "No hints remaining!", then re-prompt for A/B/C/D.
      c. INPUT VALIDATION:
           - While the answer is not in ("A", "B", "C", "D"), keep asking again.
      d. CORRECT ANSWER (answer == question["answer"]):
           - Increment streak.
           - Update user["max_streak"] if streak is now higher.
           - Set money_earned = question["money_reward"].
           - Set score_earned = question["score_reward"].
           - If boost_remaining > 0: multiply score_earned by 2, decrement boost_remaining.
           - STREAK BONUSES (add to money_earned):
               streak == 3  → bonus $30
               streak == 5  → bonus $75
               streak == 10 → bonus $200
           - Add to session_score and session_money.
           - Print a "Correct!" message with earned points and money.
      e. WRONG ANSWER:
           - Reset streak to 0.
           - Decrement session_hp by 1.
           - Set survived = False.
           - Print "Wrong!" and show the correct answer.
           - Print current HP.
           - If session_hp <= 0: print "Game Over!" and break out of the loop.

    STEP 5 — UPDATE USER DATA AFTER THE LOOP:
      user["score"]             += session_score
      user["money"]             += session_money
      user["hp"]                 = max(session_hp, 0)   (never go below 0)
      user["quizzes_completed"] += 1
      Remove used inventory items:
        - If boosts_owned > 0: delete user["inventory"]["Score Boost"]
        - If hints_used > 0: subtract from user["inventory"]["Hint"],
          delete the key if it reaches 0.

    STEP 6 — SHOW RESULTS:
      Print a summary: score earned, money earned, total score, total money, HP.

    STEP 7 — WRAP UP:
      Call check_achievements(user, survived).
      Call save_data(data).

    Parameters:
        user (dict): The current player's data dict (modified in place).
        data (dict): The full user database (passed to save_data).

    Concepts used: for loop, conditionals, dict mutation, calling other functions
    """
    pass


# =============================================================================
# SECTION 6 — SHOP
# =============================================================================

def display_shop(user, data):
    """
    Show the shop menu in a loop and handle item purchases.

    STEPS TO IMPLEMENT:
    1. Enter a while True loop (keep looping until the player exits).
    2. Print the shop header showing user["money"] (the player's balance).
    3. Print each item in SHOP_ITEMS with a number, name, price, description,
       and how many the player currently owns (from user["inventory"]).
    4. Print "[0] Exit Shop" as the last option.
    5. Read the player's choice with input().
    6. If choice == "0": break out of the loop.
    7. If choice is a valid item number (1 to len(SHOP_ITEMS)):
         a. Look up the item name using a list of SHOP_ITEMS keys.
         b. SPECIAL RULE — "Extra Life":
              If user["hp"] >= MAX_HP: print error and continue.
         c. Check if user["money"] >= item["price"].
              If not enough money: print error and continue.
         d. Deduct the price: user["money"] -= item["price"]
         e. Apply the item effect:
              "Extra Life"  → user["hp"] = min(user["hp"] + 1, MAX_HP)
              "Score Boost" → user["inventory"]["Score Boost"] += 1 (or set to 1 if absent)
              "Hint"        → user["inventory"]["Hint"] += 1 (or set to 1 if absent)
            Tip: use user["inventory"].get(item_name, 0) + 1
         f. Print a purchase confirmation.
         g. Call save_data(data) to persist the change.
    8. If choice is anything else: print "Invalid choice."

    Parameters:
        user (dict): The current player's data dict (modified in place).
        data (dict): The full user database (passed to save_data).

    Concepts used: while loop, dict.get(), list indexing, conditionals
    """
    pass


# =============================================================================
# SECTION 7 — LEADERBOARD
# =============================================================================

def display_leaderboard(data):
    """
    Display all players ranked by total score, highest first.

    STEPS TO IMPLEMENT:
    1. If data is empty, print "No players yet." and return.
    2. Sort all usernames by their score in descending order.
       Hint: sorted(data.keys(), key=lambda u: data[u]["score"], reverse=True)
    3. Print a formatted header row: Rank, Username, Score, Money, Achievements.
    4. Loop over the sorted list. For each username, print:
         - Rank (starting at 1)
         - Username
         - data[username]["score"]
         - data[username]["money"]
         - len(data[username]["achievements"])

    Parameters:
        data (dict): The full user database.

    Concepts used: sorted(), lambda, f-strings, for loop with enumerate()
    """
    pass


# =============================================================================
# SECTION 8 — PROFILE & MENUS
# =============================================================================

def show_profile(user, username):
    """
    Display the logged-in player's full profile and stats.

    WHAT TO DISPLAY:
      - Username
      - Score, Money, HP (e.g. "3/5"), Max Streak, Quizzes Completed
      - Achievements section: list each unlocked achievement with its description,
        or print "No achievements yet." if the list is empty.
      - Inventory section: list each item and its count,
        or print "Empty" if the inventory dict is empty.

    Parameters:
        user     (dict): The current player's data dict.
        username (str) : The player's username string.

    Concepts used: f-strings, for loop, dict.items(), list iteration
    """
    pass


def game_menu(user, data, username):
    """
    The main menu shown to a logged-in player. Loop until sign-out.

    MENU OPTIONS:
      [1] Play Quiz   → call play_quiz(user, data)
      [2] Shop        → call display_shop(user, data)
      [3] Leaderboard → call display_leaderboard(data)
      [4] My Profile  → call show_profile(user, username)
      [5] Sign Out    → print goodbye, then break

    STEPS TO IMPLEMENT:
    1. Enter a while True loop.
    2. Print the menu (show the username so the player knows who is logged in).
    3. Read the player's choice with input().
    4. Use if/elif/else to call the correct function.
    5. For choice "5": print a goodbye message and break.
    6. For any invalid input: print "Invalid choice. Please try again."

    Parameters:
        user     (dict): The current player's data dict.
        data     (dict): The full user database.
        username (str) : The logged-in player's username.

    Concepts used: while loop, if/elif/else, calling other functions
    """
    pass


def main():
    """
    Entry point of the program — the first function that runs.

    STEPS TO IMPLEMENT:
    1. Print a welcome banner.
    2. Call load_data() and store the result in a variable called `data`.
    3. Enter a while True loop showing the main (pre-login) menu:
         [1] Sign In
         [2] Sign Up
         [3] Leaderboard
         [4] Quit
    4. Read the player's choice.
    5. Choice "1": call sign_in(data).
         If a user is returned (not None), call game_menu().
    6. Choice "2": call sign_up(data).
         If a user is returned (not None), call game_menu().
    7. Choice "3": call display_leaderboard(data).
    8. Choice "4": print "Goodbye!" and break.
    9. Anything else: print "Invalid choice. Please try again."

    Concepts used: while loop, if/elif/else, calling other functions, load_data()
    """
    pass


# ---------------------------------------------------------------------------
# Program entry point — Python runs main() when this file is executed directly.
# ---------------------------------------------------------------------------
if __name__ == "__main__":
    main()

