# Super class
class PersonData:
    
    def __init__(self, name, age, secret_note):
        # Public variable
        self.name = name
        
        # Protected variable (use with care)
        self._age = age
        
        # Private variable (hidden inside class)
        self.__secret_note = secret_note

    # Public method
    def show_public_info(self):
        print(f"My name is {self.name}.")

    # Protected method
    def _show_protected_info(self):
        print(f"My age is {self._age} (protected info).")

    # Private method
    def __show_private_info(self):
        print(f"My secret note is: {self.__secret_note}")

    # Public method to access private data safely
    def reveal_secret(self):
        print("Accessing private info safely...")
        self.__show_private_info()


# Subclass
class Student(PersonData):
    
    def __init__(self, name, age, secret_note):
        super().__init__(name, age, secret_note)

    def show_protected_details(self):
        print("Accessing protected info from subclass...")
        self._show_protected_info()


# Driver code
student = Student("Kiran", 20, "I love coding!")

# Access public method
student.show_public_info()

# Access protected method through subclass
student.show_protected_details()

# Access private data through public method
student.reveal_secret()

# Direct access (not recommended, but possible for protected)
print(f"Direct access to protected member: {student._age}")

# This will cause an error if uncommented (private variable)
# print(student.__secret_note)