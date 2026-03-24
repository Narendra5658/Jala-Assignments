# -------- Example 1: Simple Inheritance -------- #

class Person:
    def __init__(self):
        self.name = "Kashish"

    def show_name(self):
        print(f"Hi, my name is {self.name}.")


class Nickname(Person):
    def __init__(self):
        self.name = "KG"

    def show_nickname(self):
        print(f"My nickname is {self.name}.")


# Using the classes
person = Person()
person.show_name()

nick = Nickname()
nick.show_nickname()


# -------- Example 2: Access Modifiers (Public, Protected, Private) -------- #

class Student:
    def __init__(self, name, roll, branch):
        # Public variable
        self.name = name
        
        # Protected variable
        self._roll = roll
        
        # Private variable
        self.__branch = branch

    # Public method
    def display_name(self):
        print(f"Student Name: {self.name}")

    # Protected method
    def _display_roll(self):
        print(f"Roll Number: {self._roll}")

    # Private method
    def __display_branch(self):
        print(f"Branch: {self.__branch}")

    # Public method to safely access private data
    def show_branch(self):
        print("Accessing private data...")
        self.__display_branch()


class CollegeStudent(Student):
    def __init__(self, name, roll, branch):
        super().__init__(name, roll, branch)

    def show_roll(self):
        print("Accessing protected data from subclass...")
        self._display_roll()


# Using the classes
student = CollegeStudent("Kashish", 5, "CSE")

student.display_name()     # Public
student.show_roll()        # Protected via subclass
student.show_branch()      # Private via public method