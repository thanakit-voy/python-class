# Solution - Extra Exercise 10_01 - f-strings / Bank Statement

account_holder    = "James Wilson"
account_id        = 45821
account_type      = "Savings"
opening_balance   = 12500.00
total_deposits    = 3750.00
total_withdrawals = 1200.50
closing_balance   = opening_balance + total_deposits - total_withdrawals
interest_rate     = 0.025
interest_earned   = opening_balance * interest_rate

w = 38   # separator width
print("+" + "=" * w + "+")
print(f"|{'ACCOUNT STATEMENT':^{w}}|")
print("+" + "=" * w + "+")
print(f"{'Account Holder':<18}: {account_holder}")
print(f"{'Account Number':<18}: ACC-{account_id:09d}")
print(f"{'Account Type':<18}: {account_type}")
print()
print(f"{'Opening Balance':<18}: ${opening_balance:>12,.2f}")
print(f"{'Total Deposits':<18}: ${total_deposits:>12,.2f}")
print(f"{'Total Withdrawals':<18}: ${total_withdrawals:>12,.2f}")
print(f"{'Closing Balance':<18}: ${closing_balance:>12,.2f}")
print()
print(f"{'Interest Rate':<18}: {interest_rate:>11.2%}")
print(f"{'Interest Earned':<18}: ${interest_earned:>12,.2f}")
