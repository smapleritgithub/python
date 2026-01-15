#Encapsulation.
#Encapsulation is an OOP concept where data (variables) and methods that operate on the data are wrapped inside a single class, and direct access to data is restricted.
#Binding of data and methods into one unit(class).
#Hide internals object details using access modifiers.

#Access Modifiers.
#public:name
#protected:_name
#private:__name


class BankAccount:
    def __init__(self, account_holder, balance):
        self.account_holder = account_holder   # public
        self.__balance = balance               # private

    # Setter method
    def deposit(self, amount):
        if amount > 0:
            self.__balance += amount

    # Setter method
    def withdraw(self, amount):
        if amount > 0 and amount <= self.__balance:
            self.__balance -= amount

    # Getter method
    def get_balance(self):
        return self.__balance


# Object
a = BankAccount("Bishal", 5000)

a.deposit(2000)
a.withdraw(1000)

print("Final Balance:", a.get_balance())
