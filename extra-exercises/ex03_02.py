# Extra Exercise 03_02 - print()
# Topic: print()
# Scenario: Weekly Habit Tracker
# ================================
#
# A habit tracker app prints a weekly summary to the console.
#
# Task:
#   Using the variables below, print the weekly summary in this format:
#
#   ╔══════════════════════════════╗
#   ║   WEEKLY HABIT TRACKER       ║
#   ╚══════════════════════════════╝
#   Week     : 15  |  User: Alex
#
#   Habit          Done?    Days
#   ─────────────────────────────
#   Exercise       ✓        5 / 7
#   Reading        ✓        7 / 7
#   Meditation     ✗        2 / 7
#   Water (2L)     ✓        6 / 7
#   ─────────────────────────────
#   Completion: 5 out of 7 days
#
# Note: If you cannot type ╔ ║ ╚ characters, replace them with + and |.
#       Focus on getting the spacing and layout right.
#
# Hint:
#   - Use print() with multiple arguments and sep="" to control spacing.
#   - The "Done?" column uses a symbol: ✓ if days >= 5, ✗ otherwise.
#     For now, just hardcode the symbol — you'll learn conditions soon.
#   - "\n" inside a string prints a blank line.

week_number      = 15
user_name        = "Alex"

habit1_name      = "Exercise"
habit1_days      = 5
habit1_goal      = 7

habit2_name      = "Reading"
habit2_days      = 7
habit2_goal      = 7

habit3_name      = "Meditation"
habit3_days      = 2
habit3_goal      = 7

habit4_name      = "Water (2L)"
habit4_days      = 6
habit4_goal      = 7

total_days_completed = 5   # days where ALL habits were done

# Write your print() statements below:
