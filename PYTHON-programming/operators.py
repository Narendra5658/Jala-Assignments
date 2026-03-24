# 1. Function for arithmetic operations (+, -, *, /)

def arithmetic_operations(num1, num2):
    print("\n--- Arithmetic Operations ---")
    
    addition = num1 + num2
    subtraction = num1 - num2
    multiplication = num1 * num2
    
    if num2 != 0:
        division = num1 / num2
    else:
        division = "Not possible (division by zero)"
    
    print(f"Addition of {num1} and {num2} = {addition}")
    print(f"Subtraction of {num1} and {num2} = {subtraction}")
    print(f"Multiplication of {num1} and {num2} = {multiplication}")
    print(f"Division of {num1} and {num2} = {division}")


# Taking input from user
n1 = float(input("Enter first number: "))
n2 = float(input("Enter second number: "))

arithmetic_operations(n1, n2)


# 2. Increment and Decrement example

print("\n--- Increment and Decrement ---")

a = 0
a += 1   # increment
print("After increment, value of a =", a)

print("\nIncremented loop:")
for i in range(5):
    print(i, end=" ")

print("\n\nDecremented loop:")
for i in range(4, -1, -1):
    print(i, end=" ")
print()


# 3. Check whether two numbers are equal

print("\n--- Equality Check ---")

num1 = input("Enter first number: ")
num2 = input("Enter second number: ")

if num1 == num2:
    print("Both numbers are equal")
else:
    print("Both numbers are not equal")


# 4. Relational operators demonstration

print("\n--- Relational Operators ---")

a = 4
b = 5

print("a < b :", a < b)
print("a <= b:", a <= b)
print("a > b :", a > b)
print("a >= b:", a >= b)
print("a == b:", a == b)
print("a != b:", a != b)


# 5. Find smaller and larger number

print("\n--- Larger and Smaller Number ---")

x = float(input("Enter first number: "))
y = float(input("Enter second number: "))

# Larger number
if x > y:
    print(x, "is the larger number")
else:
    print(y, "is the larger number")

# Smaller number
if x < y:
    print(x, "is the smaller number")
else:
    print(y, "is the smaller number")