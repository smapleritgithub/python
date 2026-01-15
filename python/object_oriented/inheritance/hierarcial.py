#Hierarchical inheritance.
# Parent class
class Animal:
    def speak(self):
        print("Animal makes a sound")


# Child class 1
class Dog(Animal):
    def bark(self):
        print("Dog barks")


# Child class 2
class Cat(Animal):
    def meow(self):
        print("Cat meows")


# Objects
d = Dog()
c = Cat()

d.speak()   # inherited from Animal
d.bark()    # Dog's own method

c.speak()   # inherited from Animal
c.meow()    # Cat's own method
