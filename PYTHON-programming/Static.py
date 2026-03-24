# Define a class with a static (class) variable

class Python:
    # static variable (shared by all objects)
    static_variable = 9


# Access static variable using class name
print("Access using class:", Python.static_variable)


# Modify static variable using class
Python.static_variable = 12
print("After modifying using class:", Python.static_variable)


# Create an object (instance)
obj = Python()

# Access static variable using object
print("Access using object:", obj.static_variable)


# Modify static variable using object (creates instance variable)
obj.static_variable = 15
print("After modifying using object:", obj.static_variable)


# Check class variable again
print("Class variable after object change:", Python.static_variable)