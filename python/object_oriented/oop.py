# OOP(Object Oriented programming) is a style of writing code where we model real-world things
# as objects with data and behaviour.


#Think of your mobile phone.
#it has data:brand,price,model,storage
#it has behaviour :call,click photo,browse internet.
#In oop,we represent this phone as an object and we write code to describe it.



#Why we uses oop???

#Organize code in a cleaner,real_world way.
#Makes code reusable and easier to manage.
#Helps build large,scalable software.

#Key concepts in python oop.
#1.class-blueprint or design.

class MobilePhone:
    def __init__(self,brand,price):
        self.brand=brand
        self.price=price
        
#Function vs method.
# Function::Standalone block of code.
# Method:Function inside a class,works with object data.

# def greet():
#     print("Hello")
    
# class Sample:
#     def greet(self):
#         print("Hi from class.")


#Example::

# class Calc:
#     def add_data(self,num1,num2):
#         return num1+num2
    
#     def sub_data(self,num1,num2):
#         return num1-num2

# a= Calc()
# print(a.add_data(45,56))
# print(a.sub_data(70,60)) 

# class MobilePhone:
    
#     mobileCount = 0   # class variable
    
#     def __init__(self, phoneName, phonePrice):
#         self.phoneName = phoneName    # instance variable
#         self.phonePrice = phonePrice  # instance variable
#         MobilePhone.mobileCount += 1  # increment class variable
        
#     def show_details(self):
#         print(f"Brand Name: {self.phoneName}  Price: {self.phonePrice}")
    

# a = MobilePhone("Samsung", 30000)
# b = MobilePhone("Oppo", 50000)

# a.show_details()
# b.show_details()

# print("Total_count:", MobilePhone.mobileCount)







