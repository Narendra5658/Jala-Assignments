# -------- File Handling Made Simple -------- #

# 1. Reading a text file
print(" Reading content from 'HW.txt'...")

try:
    with open("HW.txt", "r") as file1:
        data = file1.read()
        print("Here’s what the file says:")
        print(data)
except FileNotFoundError:
    print("File 'HW.txt' not found. Please check the file name.")


print("\n-----------------------------\n")


# 2. Writing into a file
print(" Writing 'Python' into 'Blank.txt'...")

with open("Blank.txt", "w") as file2:
    file2.write("Python")

print("Successfully written to the file!")


print("\n-----------------------------\n")


# 3. Reading first few characters from a file
print(" Reading first 11 characters from 'HW.txt'...")

try:
    with open("HW.txt", "r+") as file3:
        content = file3.read(11)
        print(f"First 11 characters: {content}")
except FileNotFoundError:
    print(" File 'HW.txt' not found.")