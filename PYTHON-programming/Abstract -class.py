from abc import ABC, abstractmethod

# Base class
class Polygon(ABC):
    
    @abstractmethod
    def describe_sides(self):
        pass


# Subclasses
class Triangle(Polygon):
    def describe_sides(self):
        print("Hi! I'm a Triangle, and I have 3 sides.")


class Quadrilateral(Polygon):
    def describe_sides(self):
        print("Hello! I'm a Quadrilateral, and I have 4 sides.")


class Pentagon(Polygon):
    def describe_sides(self):
        print("Hey there! I'm a Pentagon, and I have 5 sides.")


class Hexagon(Polygon):
    def describe_sides(self):
        print("Greetings! I'm a Hexagon, and I have 6 sides.")


# Driver code
# Creating objects and calling their methods

shapes = [
    Triangle(),
    Quadrilateral(),
    Pentagon(),
    Hexagon()
]

for shape in shapes:
    shape.describe_sides()