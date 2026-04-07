# Solution - Exercise 08 - Math Operators

score1 = 78
score2 = 85
score3 = 90
score4 = 72
score5 = 88

# 1. Total score
total = score1 + score2 + score3 + score4 + score5
print("Total score:", total)

# 2. Average score
average = total / 5
print("Average score:", average)

# 3. Average rounded to 2 decimal places
average_rounded = round(average, 2)
print("Rounded average:", average_rounded)

# 4. Highest possible score (5 exams x 100)
max_possible = 5 * 100
print("Max possible score:", max_possible)

# 5. Points below maximum
deficit = max_possible - total
print("Points below max (deficit):", deficit)

# 6. Percentage of average out of 100
percentage = (average / 100) * 100
print("Percentage:", percentage, "%")

# 7. Full 10-point bands (floor division)
bands = int(average) // 10
print("Full 10-point bands:", bands)

# 8. Remainder when total is divided by 7
remainder = total % 7
print("Remainder (total % 7):", remainder)

# 9. Score after doubling every semester for 3 semesters
boosted_score = average_rounded * (2 ** 3)
print("Score after 3 semesters of doubling:", boosted_score)
