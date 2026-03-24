# -------- 1. Print Your Name -------- #
print("Hi! My name is Kashish ")


# -------- 2. Comments Example -------- #

# This is a single-line comment

"""
This is a multi-line comment.
We can write multiple lines here
to explain our code clearly.
"""

print("This program demonstrates comments in Python.")


# -------- 3. Different Data Types -------- #
# Integer
num = -5
print(f"Value: {num}, Type: {type(num)}")
# Boolean
is_active = False
print(f"Value: {is_active}, Type: {type(is_active)}")

# Float
price = 5.0
print(f"Value: {price}, Type: {type(price)}")

# String (Python doesn’t have a separate 'char' type)
text = 'Hello'
print(f"Value: {text}, Type: {type(text)}")


# -------- 4. Global vs Local Variables -------- #

value = 5  # Global variable

def show_global():
    print(f"Inside show_global(): value = {value} (accessing global variable)")

def show_local():
    value = 2  # Local variable
    print(f"Inside show_local(): value = {value} (this is a local variable)")

def modify_global():
    global value
    value = 4  # Modifying global variable
    print(f"Inside modify_global(): value changed to {value}")


# Observing behavior step by step
print(f"\nBefore function calls, global value = {value}")

show_global()
print(f"After show_global(), global value = {value}")

show_local()
print(f"After show_local(), global value = {value} (unchanged)")

modify_global()
print(f"After modify_global(), global value = {value} (updated)")