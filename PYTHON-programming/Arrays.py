# -------- Array Utility Functions (Human-Friendly Version) -------- #

# 1. Sum of elements
def calculate_sum(numbers):
    total = sum(numbers)
    print(f"The total sum of the numbers is: {total}")
    return total


# 2. Average of elements
def calculate_average(numbers):
    avg = sum(numbers) / len(numbers)
    print(f"The average value is: {avg}")
    return avg


# 3. Find index of an element
def find_index(numbers, value):
    if value in numbers:
        print(f"The first occurrence of {value} is at index {numbers.index(value)}")
    else:
        print(f"{value} is not found in the list.")


# 4. Check if element exists
def check_element(numbers, value):
    if value in numbers:
        print(f"Yes! {value} exists in the list.")
    else:
        print(f"No, {value} is not in the list.")


# 5. Remove a specific element
def remove_element(numbers, value):
    if value in numbers:
        numbers.remove(value)
        print(f"After removing {value}: {numbers}")
    else:
        print(f"{value} not found, nothing removed.")
    return numbers


# 6. Copy array
def copy_array(numbers):
    copied = numbers.copy()
    print(f"Copied list: {copied}")
    return copied


# 7. Insert element at position
def insert_element(numbers, index, value):
    numbers.insert(index, value)
    print(f"After inserting {value} at index {index}: {numbers}")
    return numbers


# 8. Find min and max
def find_min_max(numbers):
    print(f"Minimum value: {min(numbers)}")
    print(f"Maximum value: {max(numbers)}")


# 9. Reverse array
def reverse_array(numbers):
    reversed_list = numbers[::-1]
    print(f"Reversed list: {reversed_list}")
    return reversed_list


# 10. Find duplicates
def find_duplicates(numbers):
    duplicates = set()
    for num in numbers:
        if numbers.count(num) > 1:
            duplicates.add(num)
    print(f"Duplicate values: {list(duplicates)}")


# 11. Find common elements
def find_common(arr1, arr2):
    common = list(set(arr1).intersection(arr2))
    print(f"Common elements: {common}")


# 12. Remove duplicates
def remove_duplicates(numbers):
    unique = list(set(numbers))
    print(f"List after removing duplicates: {unique}")
    return unique


# 13. Second largest number
def second_largest(numbers):
    unique_numbers = list(set(numbers))
    unique_numbers.sort()
    print(f"Second largest number: {unique_numbers[-2]}")


# 14. Count even and odd numbers
def count_even_odd(numbers):
    evens = sum(1 for n in numbers if n % 2 == 0)
    odds = sum(1 for n in numbers if n % 2 != 0)
    print(f"Even numbers: {evens}, Odd numbers: {odds}")


# 15. Difference between max and min
def difference_max_min(numbers):
    diff = max(numbers) - min(numbers)
    print(f"Difference between largest and smallest: {diff}")


# 16. Check for specific elements
def check_multiple_elements(numbers, val1, val2):
    if val1 in numbers and val2 in numbers:
        print(f"Both {val1} and {val2} exist in the list.")
    else:
        print(f"One or both elements are missing.")


# ---------------- Driver Code ---------------- #

nums = [10, 20, 30, 40]
calculate_sum(nums)

calculate_average([10, 21, 32, 43, 54])

find_index([1,3,5,3,1,2], 3)

check_element([4,5,45,40,50], 5)

remove_element([44,55,0,15,19,5,4], 0)

copy_array(['k','a','s','h','i'])

insert_element([101,303,404,505], 1, 202)

find_min_max([100,3,3000,20])

reverse_array([9,8,7,6,5])

find_duplicates([21,11,31,13,11])

find_common(['k','a','s','h','i'], ['s','h','g'])

remove_duplicates([11,22,33,11,44])

second_largest([101,404,202,909,606])

count_even_odd([1,2,3,4,5,6,7,8,9])

difference_max_min([10,6,11,13,14])

check_multiple_elements([1,12,19,23,33,54], 12, 23)