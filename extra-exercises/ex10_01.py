# Extra Exercise 10_01 - f-strings
# Topic: f-strings
# Scenario: Bank Account Statement
# ===================================
#
# A banking app formats account statements for display.
#
# Task:
#   Use f-strings (no string concatenation with +) to print
#   a formatted statement that looks like this:
#
#   ╔══════════════════════════════════════╗
#   ║         ACCOUNT STATEMENT           ║
#   ╚══════════════════════════════════════╝
#   Account Holder : James Wilson
#   Account Number : ACC-000045821
#   Account Type   : Savings
#
#   Opening Balance :   $12,500.00
#   Total Deposits  :    $3,750.00
#   Total Withdrawals:    $1,200.50
#   Closing Balance :   $15,049.50
#
#   Interest Rate   :       2.50%
#   Interest Earned :      $376.24
#
# Formatting requirements (use f-string format specifiers):
#   - All dollar amounts: 2 decimal places, right-aligned in a 12-char field
#   - account_id: zero-padded to 9 digits  e.g. ACC-000045821
#   - interest_rate: shown as percentage with 2 decimal places  e.g. 2.50%
#   - Label column: left-aligned in a 18-character field using :<18
#
# Hint:
#   - f"{value:>12.2f}"  → right-aligned float in 12-char field
#   - f"{value:09d}"     → zero-padded integer
#   - f"{value:.2%}"     → percentage format
#   - f"{label:<18}"     → left-aligned in 18-char field

account_holder    = "James Wilson"
account_id        = 45821
account_type      = "Savings"
opening_balance   = 12500.00
total_deposits    = 3750.00
total_withdrawals = 1200.50
closing_balance   = opening_balance + total_deposits - total_withdrawals
interest_rate     = 0.025
interest_earned   = opening_balance * interest_rate

# Write your f-string print statements here:
