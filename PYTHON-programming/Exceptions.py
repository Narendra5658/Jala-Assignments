# -------- Example 1: Handling Index Errors -------- #

numbers = [1, 2, 3]

try:
    print(f" Second element is: {numbers[1]}")
    
    # This will cause an error (index out of range)
    print(f"Trying to access fourth element: {numbers[3]}")
    
except IndexError:
    print(" Oops! That index doesn't exist in the list.")


print("\n-----------------------------\n")


# -------- Example 2: Comparing Lists -------- #

list1 = [1, 2, 3]
list2 = [3, 2, 1]

try:
    if list1 == list2:
        print(" Both lists are equal.")
    else:
        print(" The lists are not equal.")

except Exception as e:
    print(f"Something went wrong: {e}")

else:
    print(" Comparison completed successfully!")


print("\n-----------------------------\n")


# -------- Example 3: Handling Division Error -------- #

try:
    print("Attempting to divide 5 by 0...")
    result = 5 / 0
    print(f"Result is: {result}")

except ZeroDivisionError:
    print(" You can't divide a number by zero!")

finally:
    print(" This block always runs, no matter what happens.")