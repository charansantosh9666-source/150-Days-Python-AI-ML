#Day-11

#1.Abstract Method

from abc import ABC,abstractmethod

class Animal(ABC):
    @abstractmethod
    def sound(self):
        pass

    def normal(self):
        print("Abstact")

class Dog(Animal):
    def sound(self):
        print("Woof")


class Cat(Animal):
    def sound(self):
        print("Meow")

def main():
    dog=Dog()
    cat=Cat()

    dog.sound()
    cat.sound()

if __name__=="__main__":
    main()

try:
    animal=Animal()

except TypeError:
    print("The Abstract class can not access")

#2.Multiple Abstract Methods

from abc import ABC , abstractmethod

class Payment(ABC):

    @abstractmethod
    def pay(self, amount):
        pass

    def refund(self,amount):
        pass

class CreditCardPayment(Payment):
    
    def pay(self,amount):
        print(f"Paid {amount} using Credit Card Payment")

    def refund(self, amount):
        print(f"Refunded {amount}")


def main():
    payment=CreditCardPayment()
    
    payment.pay(500)
    payment.refund(100)
    
if __name__=="__main__":
    main()

#Abstraction and Polymorphism Together

from abc import ABC, abstractmethod

class Animal(ABC):
    @abstractmethod
    def sound(self):
        pass

class Dog(Animal):
    def sound(self):
        print("Woof")

class Cat(Animal):
    def sound(self):
        print("Meow")

def main():
    animal = [Dog(),Cat()]

    for animal in animal:
        animal.sound()

if __name__=="__main__":
    main()

#Real-World Examples

#Payment System
#UPI, credit card, and cash can implement pay() differently while the application uses the common payment interface.
from abc import ABC , abstractmethod

class Payment(ABC):
    @abstractmethod
    def pay (self, amount):
        pass

class UPI (Payment):
    def pay(self,amount):
        print(f"The {amount} pay using UPI")

class CreditCard(Payment):
    def pay(self,amount):
        print(f"The {amount} pay using Credit Card")

class Cash(Payment):
    def pay(self,amount):
        print(f"The {amount} pay using Cash")

def main():
    upi=UPI()
    credit=CreditCardPayment()
    cash=Cash()

    upi.pay(50)
    credit.pay(100)
    cash.pay(150)


if __name__=="__main__":
    main()

# Shape: Create an abstract class Shape with area(). Create Circle and Rectangle that implement area().

from abc import ABC,abstractmethod

class Shape(ABC):
    @abstractmethod
    def area(self):
        pass

class Circle(Shape):
    def __init__(self,radius):
        self.r=radius
        
    def area(self):
        return 3.14 * self.r**2

class Rectangle(Shape):
    def __init__(self,length,breath):
        self.l=length
        self.b=breath

    def area(self):
        return self.l * self.b

def main():
    circle=Circle(3)
    rect=Rectangle(3,5)

    print(circle.area())
    print(rect.area())
        
if __name__=="__main__":
    main()
#Basic try / except

try:
    age=int(input("Enter your age : "))
    print(age)

except ValueError:
    print("Please enter a valid integer .")


#else and finally

try:
    a=int(input("A: "))
    b=int(input("B: "))
    result=a/b

except ValueError:
    print("Enter number only")
except ZeroDivisionError:
    print("Cannot divide by zero")
else:
    print("Result: ",result)
finally:
    print("Finished")

#Multiple exception Handling 

try:
    num = int(input("Enter a number: "))
    result = 10 / num

except ValueError:
    print("Invalid number.")

except ZeroDivisionError:
    print("Cannot divide by zero.")

else:
    print("Result:", result)

finally:
    print("Program finished.")