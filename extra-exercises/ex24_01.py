# Extra Exercise 24_01 - Inheritance
# Topic: Inheritance
# Scenario: Animal Kingdom
# ==========================
#
# Model a small set of animals using a base class and child classes.
#
# Task:
#   Step 1 — Base class: Animal
#     Attributes: name, species, age, weight_kg
#     Methods:
#       - __init__(name, species, age, weight_kg)
#       - breathe()       → returns "inhale... exhale..."
#       - eat(food)       → returns f"{name} eats {food}."
#       - describe()      → returns "Name: X | Species: Y | Age: Z | Weight: W kg"
#       - __str__()       → returns "Animal: {name} ({species})"
#
#   Step 2 — Dog(Animal)
#     Extra attribute: breed
#     Override:
#       - __str__() → "Dog: {name} ({breed})"
#     New methods:
#       - bark()          → returns "Woof! Woof!"
#       - fetch(item)     → returns f"{name} fetches the {item}!"
#       - is_puppy()      → returns True if age < 2
#
#   Step 3 — Cat(Animal)
#     Extra attribute: is_indoor
#     Override:
#       - __str__() → "Cat: {name} | Indoor: {is_indoor}"
#     New methods:
#       - meow()          → returns "Meow~"
#       - purr()          → returns "Purrrrr..."
#       - is_indoor_cat() → returns is_indoor
#
#   Step 4 — Bird(Animal)
#     Extra attribute: can_fly, wingspan_cm
#     Override:
#       - __str__() → "Bird: {name} | Can fly: {can_fly}"
#     New methods:
#       - sing()          → returns "Tweet tweet!"
#       - fly()           → returns "{name} soars through the sky!" or
#                           "{name} cannot fly." depending on can_fly
#
#   Step 5 — Test:
#     1. Create one Dog, one Cat, one Bird.
#     2. Call describe() and eat() on each (inherited from Animal).
#     3. Call breed-specific methods (bark, meow, sing).
#     4. Print each using print() (calls __str__).
#     5. Use isinstance() to show:
#          - dog is an Animal: True
#          - cat is a Dog: False
#     6. Put all three in a list and loop through, calling describe().
#
# Hint:
#   - super().__init__(...) calls the parent constructor.
#   - The list in Step 6 works because all share the Animal base class.
#   - isinstance(obj, Animal) is True for Dog, Cat, and Bird.

# Write your Animal, Dog, Cat, Bird classes here:


# Tests:
