import math

# Base class
class Shape:
    
    def area(self):
        pass  # Generic method, will be overridden


# Subclass Rectangle
class Rectangle(Shape):
    
    def __init__(self, length, width):
        self.length = length
        self.width = width

    def area(self):
        return self.length * self.width


# Subclass Circle
class Circle(Shape):
    
    def __init__(self, radius):
        self.radius = radius

    def area(self):
        return math.pi * self.radius * self.radius


# ====== Demo ======
shapes = [
    Rectangle(5, 3),
    Circle(4)
]

for shape in shapes:
    print(f"Area of {type(shape).__name__}:", shape.area())
