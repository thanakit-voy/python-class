# Solution - Extra Exercise 09_02 - Combining Strings / Mad Libs

# --- Part A: Collect words ---
person    = input("Enter a person's name: ")
animal    = input("Enter an animal (plural): ")
verb      = input("Enter a verb (action word): ")
adjective = input("Enter an adjective: ")
place     = input("Enter a place: ")
number    = input("Enter a number: ")

# --- Part B: Build and print the story ---
story = ("Yesterday, " + person + " went to " + place +
         " and discovered " + number + " " + adjective + "\n" +
         animal + ". They were so surprised that they " + verb +
         " all the way home!\n" +
         person + " told everyone about the " + animal +
         ", but nobody believed them.")

print()
print(story)

# --- Part C: Stats ---
print()
print("Total characters :", len(story))
print("ALL CAPS version :")
print(story.upper())
print("Name appears     :", story.count(person), "time(s)")
