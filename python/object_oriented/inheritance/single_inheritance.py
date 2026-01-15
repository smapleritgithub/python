#Single inheritance.

# one child class inherits from one parent class.

#example.

class ElectronicDevice:
    def power_on(self):
        print("Power is on.")
        
        
class Laptop(ElectronicDevice):
    def code(self):
        print("Coding in Laptop.")
        
a=Laptop()
a.power_on()
a.code()