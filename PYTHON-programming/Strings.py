# 1. Different ways of creating strings

print("--- String Creation ---")

s1 = 'Hello'
s2 = "Hello"
s3 = '''World'''
s4 = """Welcome to
the world of Python"""   # multi-line string

print(s1)
print(s2)
print(s3)
print(s4)
print()


# 2. Concatenation of strings

print("--- String Concatenation ---")

combined = s1 + " " + s3
print("Combined string:", combined)
print()


# 3. Length of string

print("--- String Length ---")

print("Length of combined string:", len(combined))
print()


# 4. Searching (index)

print("--- Searching in String ---")

text = "kashish"
print("Position of 'ish':", text.index("ish"))
print("Position of 'h':", text.index("h"))
print()


# 5. Matching using Regular Expression

print("--- Regular Expression Match ---")

import re

sentence = "Madara once said - Wake up to reality, nothing goes as planned"
pattern = "Madara"

result = re.match(pattern, sentence)
print("Match found:" if result else "No match")
print()


# 6. Comparing strings

print("--- String Comparison ---")

a = "Itachi uchiha"
b = "Madara uchiha"
c = "Itachi uchiha"

print("a == b :", a == b)
print("a == c :", a == c)
print("b == c :", b == c)
print("a != b :", a != b)
print()


# 7. startswith() and endswith()

print("--- Startswith & Endswith ---")

name = "Minato Namikaze"
print("Starts with 'Minato':", name.startswith("Minato"))
print("Ends with 'kaze':", name.endswith("kaze"))
print()


# 8. Trimming strings

print("--- Trimming ---")

text = "  Hello World  "
print("Before trim:", text)
print("After trim:", text.strip())
print()


# 9. Replacing characters

print("--- Replace ---")

text = "Hi World"
print(text.replace("Hi", "Hello"))
print()


# 10. Splitting strings

print("--- Split ---")

data = "hi-hello-bye"
print(data.split("-"))
print()


# 11. Convert integer to string

print("--- Type Conversion ---")

num = 10
num_str = str(num)

print("Converted value:", num_str)
print("Type:", type(num_str))
print()


# 12. Uppercase and Lowercase

print("--- Case Conversion ---")

text1 = "hello"
text2 = "WORLD"

print("Uppercase:", text1.upper())
print("Lowercase:", text2.lower())