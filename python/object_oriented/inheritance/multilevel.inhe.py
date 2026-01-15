#Multilevel inheritance.
# A class inherits from a class,which inherits from another class

class Vehicle:
    def move(self):
        print("Moving.")
        
class Car(Vehicle):
    def drive(self):
        print("Driving.")
        
class EV(Car):
    def charge(self):
        print("Charging.")
        
    
a=EV()
a.move()
a.drive()
a.charge()