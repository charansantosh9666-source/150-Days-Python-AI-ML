#Day-12 

#Modules and Packages

#Modules are created in math_use.py 

#using the modules 

import math_use as Use

def main():

    print(Use.addition(2,4))

    print(Use.subtration(50,30))

    print(Use.multiply(30,5))


if __name__=="__main__":

    main()


#Built-in modules
import math
import random
import datetime


def main():

    print(math.sqrt(25))

    print(random.randint(1,10))

    print(datetime.date.today())

if __name__=="__main__":
    main()

#importing every thing from the math_use.py

from math_use import *

print(addition(2,4))
print(subtration(50,20))
print(multiply(20,2))
print(div(4,2))

#importing datetime module for exsisting 

import datetime

time=datetime.datetime.now()

print(time)

#Write a calculator that safely handles invalid numbers and division by zero.

from math_use import Cadd,Cdiv,Cmod,Cmul,Csub
n=True
while n:
    print("========== Simple Calculator ============")
    print("1.Addition(+)")
    print("2.Subtraction(-)")
    print("3.Multipy(X)")
    print("4.Division(/)")
    print("5.Modules(%)")
    print("6.Exit")
    num=int(input("Enter any option from 1 to 6 : "))

    if num==1:
        try:
            a=int(input("Enter the 1st number : "))
            b=int(input("Enter the 2nd number : "))
            print(f"The sum of two number is {Cadd(a,b)}")
        except ValueError:
            print("Invalid number")

    elif num==2:
        try:
            a=int(input("Enter the 1st number : "))
            b=int(input("Enter the 2nd number : "))
            print(f"The Subtraction of two number is {Csub(a,b)}")
        except ValueError:
            print("Invalid number")

    elif num==3:
        try:
            a=int(input("Enter the 1st number : "))
            b=int(input("Enter the 2nd number : "))
            print(f"The multipy of two number is {Cmul(a,b)}")
        except ValueError:
            print("Invalid number")

    elif num==4:
        try:
            a=int(input("Enter the 1st number : "))
            b=int(input("Enter the 2st number : "))
            print(f"The division of two number is {Cdiv(a,b)}")
        except ValueError:
            print("Invalid number")
        except ZeroDivisionError:
            print("Zero Division Error")

    elif num==5:
        try:
            a=int(input("Enter the 1st number : "))
            b=int(input("Enter the 2st number : "))
            print(f"The Modulus of two number is {Cmod(a,b)}")
        except ValueError:
            print("Invalid number")

    elif num==6:
        n=False
        print("Thank you !")

    else:
        print("Invalid option!!")

