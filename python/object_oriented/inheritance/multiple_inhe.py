#Multiple inheritance.

#One child class inherits from more than one parent class.

class Camera:
    def take_Photo(self):
        print("Taking Photo")
        
class Phone:
    def make_call(self):
        print("Making calls.")
        
class smartPhone(Camera,Phone):     #This  smartPhone inherit the properties of Camera and Phone.
    pass

a=smartPhone()
a.take_Photo()
a.make_call()