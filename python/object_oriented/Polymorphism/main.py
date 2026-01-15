#The same function name behaves differently for different classes.
#Means "many forms"

#method overidding(Runtime Polymorphism):

class Animal:
    def sound(self):
        print("Makes sound.")
        
class Dog(Animal):
    def sound(self):
        print("Bark.")
        
a=Animal()
b=Dog()
a.sound()
b.sound()

