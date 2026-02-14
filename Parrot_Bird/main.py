class Parrot:
    
    def __init__(self, name, age, color):
        self.name = name
        self.age = age
        self.color = color

    def sing(self):
        print(f"{self.name} says: Squawk!")

    def fly(self):
        print(f"{self.name} is flying in the sky!")

    def display_details(self):
        print("\nParrot Details")
        print("Name:", self.name)
        print("Age:", self.age)
        print("Color:", self.color)


# Creating parrot objects
parrot1 = Parrot("Polly", 2, "Green")
parrot2 = Parrot("Kiwi", 1, "Yellow")

# Demonstrate actions
parrot1.display_details()
parrot1.sing()
parrot1.fly()

parrot2.display_details()
parrot2.sing()
parrot2.fly()
