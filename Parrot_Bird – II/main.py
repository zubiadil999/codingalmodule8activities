class Parrot:
    
    def __init__(self, name, age, color, favorite_food):
        self.name = name
        self.age = age
        self.color = color
        self.favorite_food = favorite_food

    def sing(self):
        print(f"{self.name} says: Squawk!")

    def fly(self, height):
        print(f"{self.name} is flying at {height} meters high!")

    def can_talk(self, phrase):
        print(f"{self.name} says: '{phrase}'")

    def display_details(self):
        print("\nParrot Details")
        print("Name:", self.name)
        print("Age:", self.age)
        print("Color:", self.color)
        print("Favorite Food:", self.favorite_food)


# Creating parrot objects
parrot1 = Parrot("Polly", 2, "Green", "Seeds")
parrot2 = Parrot("Kiwi", 1, "Yellow", "Fruits")

# Demonstrate actions
parrot1.display_details()
parrot1.sing()
parrot1.fly(10)
parrot1.can_talk("Hello!")

parrot2.display_details()
parrot2.sing()
parrot2.fly(15)
parrot2.can_talk("Good morning!")
