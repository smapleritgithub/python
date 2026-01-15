# Setter → sets or updates a private variable

# Getter → retrieves (gets) the private variable

# Used to achieve encapsulation


class Student:
    def __init__(self):
        self.__marks = 0   # private variable

    # Setter method
    def set_marks(self, marks):
        if marks >= 0:
            self.__marks = marks
        else:
            print("Invalid marks")

    # Getter method
    def get_marks(self):
        return self.__marks


# Object
s = Student()

s.set_marks(85)
print("Marks:", s.get_marks())
