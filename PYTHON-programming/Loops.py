# 1. Print “Bright IT Career” ten times using for loop
print("1. Printing 'Bright IT Career' 10 times:")
text = "Bright IT Career"
for i in range(10):
    print(text)
print()


# 2. Print numbers from 1 to 20 using while loop
print("2. Numbers from 1 to 20:")
i = 1
while i <= 20:
    print(i, end=" ")
    i += 1
print("\n")


# 3. Equal and Not Equal operators
print("3. Equal and Not Equal operators:")
a = 5
b = 10
print("a == b :", a == b)   # Equal operator
print("a != b :", a != b)   # Not Equal operator
print()


# 4. Print odd and even numbers
print("4. Odd and Even numbers:")
numbers = [1,2,3,4,5,6,7,8,9,10]

print("Even Numbers:", end=" ")
for num in numbers:
    if num % 2 == 0:
        print(num, end=" ")

print("\nOdd Numbers:", end=" ")
for num in numbers:
    if num % 2 != 0:
        print(num, end=" ")
print("\n")


# 5. Find largest among three numbers
print("5. Largest among three numbers:")
x, y, z = 40, 50, 90

if x >= y and x >= z:
    largest = x
elif y >= x and y >= z:
    largest = y
else:
    largest = z

print("Largest number is:", largest)
print()


# 6. Even numbers between 10 and 20 using while loop
print("6. Even numbers between 10 and 20:")
num = 10
while num <= 20:
    if num % 2 == 0:
        print(num, end=" ")
    num += 1
print("\n")


# 7. Print 1 to 10 using do-while (simulated)
print("7. Print 1 to 10 (do-while style):")
num = 1
while True:
    print(num, end=" ")
    num += 1
    if num > 10:
        break
print("\n")


# 8. Armstrong number check
print("8. Armstrong number check:")
num = int(input("Enter a number: "))
temp = num
total = 0

while temp > 0:
    digit = temp % 10
    total += digit ** 3
    temp //= 10

if num == total:
    print(num, "is an Armstrong number")
else:
    print(num, "is not an Armstrong number")
print()


# 9. Prime number check
print("9. Prime number check:")
num = int(input("Enter a number: "))

if num > 1:
    for i in range(2, num):
        if num % i == 0:
            print(num, "is not a prime number")
            break
    else:
        print(num, "is a prime number")
else:
    print(num, "is not a prime number")
print()


# 10. Palindrome check
print("10. Palindrome check:")
num = int(input("Enter a number: "))
temp = num
reverse = 0

while num > 0:
    digit = num % 10
    reverse = reverse * 10 + digit
    num //= 10

if temp == reverse:
    print("The number is a palindrome")
else:
    print("The number is not a palindrome")
print()


# 11. Even or Odd check
print("11. Even or Odd check:")
num = int(input("Enter a number: "))

if num % 2 == 0:
    print(num, "is Even")
else:
    print(num, "is Odd")