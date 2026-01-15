#Informal polymorphism.

class test:
    def display(self):
        print("Test Display.")
        
class image:
    def display(self):
        print("Image display.")
        
def render(obj):   #making the render function.
    obj.display()
    
render(test())     #calling the render function
render(image())