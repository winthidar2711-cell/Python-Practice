#Method Overriding
class Parent:
    def show(self):
        print("Parent show method")

class Child(Parent):
    def display(self):
        print("Child show method")

    def show(self):
        super().show()           #>> Polymorphism
        print("Child show method")


#obj1 = Parent()
#obj1.show()
obj2 = Child()
obj2.show()

class Vehicle:
    def start(self):
        print("Vehicle start")

class Car(Vehicle):
    def start(self):
        super().start()      #>> Parent
        print("Car start")

c = Car()
c.start()


class BankAccount:
    def interest_rate(self):
        print("Bank account interest rate 7%")

class SavingAccount(BankAccount):
    def show(self):
#   def interest_rate(self):
        super().interest_rate()
        print("Saving account interest rate 8%")

acc1 = SavingAccount()
acc1.interest_rate()
#Python Practice