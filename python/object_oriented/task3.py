#Create a customer class and a bank account class.Each customer can have one 
#bank account.Implement methods to deposit and withdraw money.

class BankAccount:
    def __init__(self,name):
        self.amount=0
        self.name=name
        
    def deposit(self,depAmount):
        self.amount += depAmount
        
    def withdraw(self,withDraw):
        self.amount -= withDraw
    
    def display(self):
        print(f"Name:{self.name}.")
        print(f"Amount:{self.amount}.")
        
firstaccount=BankAccount("Ram")
firstaccount.deposit(90000)  
firstaccount.display()
print('')
firstaccount.withdraw(50000)  
firstaccount.display()