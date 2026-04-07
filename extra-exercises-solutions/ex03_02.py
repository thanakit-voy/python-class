# Solution - Extra Exercise 03_02 - print() / Habit Tracker

week_number = 15;  user_name = "Alex"
habit1_name = "Exercise";   habit1_days = 5; habit1_goal = 7
habit2_name = "Reading";    habit2_days = 7; habit2_goal = 7
habit3_name = "Meditation"; habit3_days = 2; habit3_goal = 7
habit4_name = "Water (2L)"; habit4_days = 6; habit4_goal = 7
total_days_completed = 5

done1 = "✓" if habit1_days >= 5 else "✗"
done2 = "✓" if habit2_days >= 5 else "✗"
done3 = "✓" if habit3_days >= 5 else "✗"
done4 = "✓" if habit4_days >= 5 else "✗"

print("+" + "=" * 30 + "+")
print("|   WEEKLY HABIT TRACKER       |")
print("+" + "=" * 30 + "+")
print(f"Week     : {week_number}  |  User: {user_name}")
print()
print(f"{'Habit':<15} {'Done?':<9} Days")
print("-" * 31)
print(f"{habit1_name:<15} {done1:<9} {habit1_days} / {habit1_goal}")
print(f"{habit2_name:<15} {done2:<9} {habit2_days} / {habit2_goal}")
print(f"{habit3_name:<15} {done3:<9} {habit3_days} / {habit3_goal}")
print(f"{habit4_name:<15} {done4:<9} {habit4_days} / {habit4_goal}")
print("-" * 31)
print(f"Completion: {total_days_completed} out of 7 days")
