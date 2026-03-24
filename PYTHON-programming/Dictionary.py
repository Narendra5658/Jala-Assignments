# -------- Working with Dictionaries (Human-Friendly Version) -------- #

# 1. Creating a dictionary
students = {
    1: "Kashish",
    2: "Kritika",
    3: "Aastha",
    4: "Vaishali",
    5: "Muskan"
}

print("Initial student list:")
print(students)


# 2. Adding a new student
students[6] = "Nitya"
print("\n Added a new student (ID 6):")
print(students)


# 3. Updating an existing student name
students[3] = "Navdisha"
print("\n Updated student with ID 3:")
print(students)


# 4. Accessing a specific value
print(f"\n Student with ID 1 is: {students[1]}")


# 5. Deleting a student
del students[6]
print("\n Removed student with ID 6:")
print(students)


# 6. Creating a nested dictionary (student details)
student_details = {
    1: "Kashish",
    2: "Kritika",
    3: {
        "Age": 18,
        "Branch": "CSE",
        "Year": "Third Year"
    }
}

print("\n Nested dictionary with detailed info:")
print(student_details)


# 7. Accessing nested data
print(f"\n Accessing student with ID 2: {student_details[2]}")
print(f" Accessing detailed info of student ID 3: {student_details[3]}")