# =============================================================================
# PYTHON QUIZ GAME (MINI) — SKELETON GUIDE
# =============================================================================
# Features in this version:
#   - Sign Up / Sign In
#   - Save & Load user data with JSON
#   - Multiple-choice quiz (Easy / Medium / Hard)
#   - HP system: lose 1 HP per wrong answer, game over at 0
#   - Leaderboard ranked by score
#
# INSTRUCTIONS:
#   1. Read every comment before writing code.
#   2. Implement functions from top to bottom.
#   3. Replace every `pass` with real code.
# =============================================================================

import json
import os
import random

# ---------------------------------------------------------------------------
# CONSTANTS — Do not change.
# ---------------------------------------------------------------------------
DATABASE_FILE      = "users.json"
STARTING_HP        = 3
QUESTIONS_PER_QUIZ = 5

# ---------------------------------------------------------------------------
# QUIZ QUESTIONS
# Each question has: question text, 4 choices, correct answer letter,
# and how many points a correct answer is worth.
# ---------------------------------------------------------------------------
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
    """
    Load user data from the JSON file and return it as a dict.

    STEPS:
    1. Check if DATABASE_FILE exists with os.path.exists().
    2. If YES  → open it, use json.load() to read it, return the dict.
    3. If NO   → return an empty dict {}.

    Returns:
        dict: e.g. {"alice": {"password": "123", "score": 50, ...}}
    """
    pass


# =============================================================================
# FUNCTION 2 — save_data
# =============================================================================
def save_data(data):
    """
    Save the user database dict to the JSON file.

    STEPS:
    1. Open DATABASE_FILE in write mode ("w").
    2. Use json.dump(data, file, indent=4) to write it.

    Parameters:
        data (dict): The full user database to save.
    """
    pass


# =============================================================================
# FUNCTION 3 — sign_up
# =============================================================================
def sign_up(data):
    """
    Register a new player and add them to the database.

    STEPS:
    1. Ask for a username (input). If it already exists in data → print error,
       return (None, None).
    2. Ask for a password. If empty → print error, return (None, None).
    3. Create a new user dict:
         {
           "password": <entered password>,
           "score":    0,
           "hp":       STARTING_HP,
         }
    4. Add it to data[username].
    5. Call save_data(data).
    6. Print a success message.
    7. Return (data[username], username).

    Returns:
        tuple: (user_dict, username)  or  (None, None) on failure.
    """
    pass


# =============================================================================
# FUNCTION 4 — sign_in
# =============================================================================
def sign_in(data):
    """
    Log in an existing player.

    STEPS:
    1. Ask for a username. If not in data → print error, return (None, None).
    2. Ask for a password. If it doesn't match data[username]["password"]
       → print error, return (None, None).
    3. Print a welcome message.
    4. Return (data[username], username).

    Returns:
        tuple: (user_dict, username)  or  (None, None) on failure.
    """
    pass


# =============================================================================
# FUNCTION 5 — get_questions
# =============================================================================
def get_questions(difficulty):
    """
    Return a random list of QUESTIONS_PER_QUIZ questions.

    STEPS:
    1. Get the full list: QUESTIONS[difficulty]
    2. Use random.sample(pool, count) to pick randomly.
       Use min(QUESTIONS_PER_QUIZ, len(pool)) as count to avoid errors.
    3. Return the sampled list.

    Parameters:
        difficulty (str): "Easy", "Medium", or "Hard"

    Returns:
        list: A list of question dicts.
    """
    pass


# =============================================================================
# FUNCTION 6 — play_quiz
# =============================================================================
def play_quiz(user, data):
    """
    Run one full quiz session.

    STEPS:
    1. Ask the player to choose difficulty: [1] Easy  [2] Medium  [3] Hard.
       Return early if the choice is invalid.

    2. Call get_questions(difficulty) to get the questions.

    3. Set up session variables:
         session_hp    = user["hp"]
         session_score = 0

    4. Loop through each question:
         a. Print a separator and the current HP and score.
         b. Print the question number and text.
         c. Print all four choices.
         d. Ask for the player's answer (A/B/C/D).
            Keep asking while the input is not A, B, C, or D.

         e. If CORRECT:
              - Add question["points"] to session_score.
              - Print "Correct! +X pts"

         f. If WRONG:
              - Subtract 1 from session_hp.
              - Print "Wrong! The answer was X."
              - Print current HP.
              - If session_hp reaches 0: print "Game Over!" and break.

    5. After the loop:
         user["score"] += session_score
         user["hp"]     = max(session_hp, 0)

    6. Print a results summary (score earned, total score, HP left).
    7. Call save_data(data).

    Parameters:
        user (dict): Current player dict (modified in place).
        data (dict): Full database (passed to save_data).
    """
    pass


# =============================================================================
# FUNCTION 7 — display_leaderboard
# =============================================================================
def display_leaderboard(data):
    """
    Print all players ranked by score from highest to lowest.

    STEPS:
    1. If data is empty → print "No players yet." and return.
    2. Sort usernames by score (descending):
         sorted(data.keys(), key=lambda u: data[u]["score"], reverse=True)
    3. Print a header row: Rank, Username, Score.
    4. Loop with enumerate() to print each player's rank, name, and score.

    Parameters:
        data (dict): The full user database.
    """
    pass


# =============================================================================
# FUNCTION 8 — main
# =============================================================================
def main():
    """
    Entry point. Show the main menu in a loop until the player quits.

    STEPS:
    1. Call load_data() and store it in `data`.
    2. Loop forever (while True):
         Print a menu:
           [1] Sign In
           [2] Sign Up
           [3] Leaderboard
           [4] Quit
         Read the player's choice.

    3. Choice "1" → call sign_in(data).
         If a user is returned, show the in-game menu (while True loop):
           [1] Play Quiz  → call play_quiz(user, data)
           [2] Leaderboard → call display_leaderboard(data)
           [3] Sign Out  → break

    4. Choice "2" → call sign_up(data).
         Same in-game menu as above if successful.

    5. Choice "3" → call display_leaderboard(data).
    6. Choice "4" → print "Goodbye!" and break.
    """
    pass


# ---------------------------------------------------------------------------
if __name__ == "__main__":
    main()
