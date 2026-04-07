# Solution - Extra Exercise 19_01 - for Loop / FizzBuzz & Patterns

# --- Part A: FizzBuzz ---
print("=== FizzBuzz (1-50) ===")
for n in range(1, 51):
    if n % 15 == 0:
        print("FizzBuzz", end="  ")
    elif n % 3 == 0:
        print("Fizz", end="  ")
    elif n % 5 == 0:
        print("Buzz", end="  ")
    else:
        print(n, end="  ")
print()

# --- Part B: Multiplication table ---
print("\n=== Multiplication Table (1-5) ===")
for i in range(1, 6):
    for j in range(1, 11):
        print(f"{i} x {j} = {i*j:<4}", end="  ")
    print()

# --- Part C: Number pyramid ---
print("\n=== Number Pyramid (n=5) ===")
n = 5
for i in range(1, n + 1):
    print("* " * i)

# --- Part D: Sum of squares ---
total = 0
for i in range(1, 21):
    total += i ** 2
print(f"\nSum of squares 1²+2²+...+20² = {total}")   # 2870
