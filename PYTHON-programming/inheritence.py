# -------- Multi-Level Inheritance Example -------- #

# Base class
class Parent:
    def display(self):
        print(" Parent class: Display method is called.")

    def show(self):
        print(" Parent class: Show method.")


# Child class (inherits from Parent)
class Child(Parent):
    def print_message(self):
        print(" Child class: Print method is called.")

    # Overriding show() method
    def show(self):
        print(" Child class: Show method (overridden).")


# Grandchild class (inherits from Child)
class GrandChild(Child):
    
    # Overriding show() method again
    def show(self):
        print(" GrandChild class: Show method (overridden again).")


# -------- Driver Code -------- #

# Object of Parent
parent_obj = Parent()
parent_obj.display()
parent_obj.show()

print("\n-----------------------------\n")

# Object of Child
child_obj = Child()
child_obj.print_message()
child_obj.show()

print("\n-----------------------------\n")

# Object of GrandChild
grandchild_obj = GrandChild()
grandchild_obj.show()