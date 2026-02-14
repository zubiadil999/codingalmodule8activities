# Base class
class Animal:
    
    def __init__(self, name, species, age):
        self.name = name
        self.species = species
        self.age = age

    def make_sound(self):
        print(f"{self.name} makes a sound!")

    def display_details(self):
        print(f"\nAnimal Details:")
        print("Name:", self.name)
        print("Species:", self.species)
        print("Age:", self.age)


# Subclass Dog
class Dog(Animal):
    
    def __init__(self, name, species, age, breed):
        super().__init__(name, species, age)
        self.breed = breed

    def make_sound(self):
        print(f"{self.name} says: Woof Woof!")

    def display_details(self):
        super().display_details()
        print("Breed:", self.breed)


# Subclass Cat
class Cat(Animal):
    
    def __init__(self, name, species, age, color):
        super().__init__(name, species, age)
        self.color = color

    def make_sound(self):
        print(f"{self.name} says: Meow Meow!")

    def display_details(self):
        super().display_details()
        print("Color:", self.color)


# ====== Demo ======
dog1 = Dog("Buddy", "Dog", 3, "Labrador")
cat1 = Cat("Kitty", "Cat", 2, "White")

# Demonstrate actions
dog1.display_details()
dog1.make_sound()

cat1.display_details()
cat1.make_sound()
