# Solution - Extra Exercise 24_01 - Inheritance / Animal Kingdom

class Animal:
    def __init__(self, name, species, age, weight_kg):
        self.name       = name
        self.species    = species
        self.age        = age
        self.weight_kg  = weight_kg

    def breathe(self):
        return "inhale... exhale..."

    def eat(self, food):
        return f"{self.name} eats {food}."

    def describe(self):
        return (f"Name: {self.name} | Species: {self.species} "
                f"| Age: {self.age} | Weight: {self.weight_kg} kg")

    def __str__(self):
        return f"Animal: {self.name} ({self.species})"


class Dog(Animal):
    def __init__(self, name, age, weight_kg, breed):
        super().__init__(name, "Canis lupus familiaris", age, weight_kg)
        self.breed = breed

    def bark(self):
        return "Woof! Woof!"

    def fetch(self, item):
        return f"{self.name} fetches the {item}!"

    def is_puppy(self):
        return self.age < 2

    def __str__(self):
        return f"Dog: {self.name} ({self.breed})"


class Cat(Animal):
    def __init__(self, name, age, weight_kg, is_indoor):
        super().__init__(name, "Felis catus", age, weight_kg)
        self.is_indoor = is_indoor

    def meow(self):
        return "Meow~"

    def purr(self):
        return "Purrrrr..."

    def is_indoor_cat(self):
        return self.is_indoor

    def __str__(self):
        return f"Cat: {self.name} | Indoor: {self.is_indoor}"


class Bird(Animal):
    def __init__(self, name, species, age, weight_kg, can_fly, wingspan_cm):
        super().__init__(name, species, age, weight_kg)
        self.can_fly     = can_fly
        self.wingspan_cm = wingspan_cm

    def sing(self):
        return "Tweet tweet!"

    def fly(self):
        if self.can_fly:
            return f"{self.name} soars through the sky!"
        return f"{self.name} cannot fly."

    def __str__(self):
        return f"Bird: {self.name} | Can fly: {self.can_fly}"


# --- Tests ---
dog  = Dog("Buddy",   3, 18.5, "Golden Retriever")
cat  = Cat("Whiskers",5, 4.2,  True)
bird = Bird("Tweety", "Serinus canaria", 2, 0.02, True, 22)

print("=== Descriptions ===")
for animal in [dog, cat, bird]:
    print(animal.describe())
    print(animal.eat("dinner"))

print("\n=== Unique methods ===")
print(dog.bark())
print(dog.fetch("ball"))
print(f"Is puppy: {dog.is_puppy()}")
print(cat.meow())
print(cat.purr())
print(bird.sing())
print(bird.fly())

print("\n=== __str__ ===")
for animal in [dog, cat, bird]:
    print(animal)

print("\n=== isinstance checks ===")
print("dog is Animal:", isinstance(dog, Animal))   # True
print("cat is Dog:",    isinstance(cat, Dog))       # False
print("bird is Animal:",isinstance(bird, Animal))   # True

print("\n=== Loop over all ===")
for a in [dog, cat, bird]:
    print(a.describe())
