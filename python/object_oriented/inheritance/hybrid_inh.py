# Hybrid inheritance is a combination of two or more types of inheritance
# (usually multiple + hierarchical inheritance).

# Base class
class Person:
    def show_person(self):
        print("I am a person")


# Derived class 1 (Hierarchical)
class Student(Person):
    def show_student(self):
        print("I am a student")


# Derived class 2 (Hierarchical)
class Employee(Person):
    def show_employee(self):
        print("I am an employee")


# Derived class 3 (Multiple inheritance)
class WorkingStudent(Student, Employee):
    def show_working_student(self):
        print("I am a working student")


# Object
w = WorkingStudent()

w.show_person()          # from Person
w.show_student()         # from Student
w.show_employee()        # from Employee
w.show_working_student() # own method
