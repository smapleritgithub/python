# Design a Laptop class with attributes like brand, model, price.
# Add a method apply_discount() that reduces the price by 10%.

class Laptop:
    def __init__(self, brand, model, price):
        self.brand = brand
        self.model = model
        self.price = price
        
    def apply_discount(self):
        discount = self.price * 0.10
        final_price = self.price - discount

        print(f"Brand Name: {self.brand}")
        print(f"Model Name: {self.model}")
        print(f"Original Price: {self.price}")
        print(f"Discount (10%): {discount}")
        print(f"Total Price After Discount: {final_price}")
        

a = Laptop("Dell", "Dell34", 70000)
a.apply_discount()
