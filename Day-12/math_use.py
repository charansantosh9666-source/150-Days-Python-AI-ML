#Creating a module

#addition function

def addition(a,b):
    c=a+b
    return c

#subtration function

def subtration(a,b):
    c=a-b
    return c

#multiply function

def multiply(a,b):
    c=a*b
    return c

#divistion funstion

def div(a,b):
    if b!=0:
        return a/b
    else :
        return -1 


#Calculator functions with safely handles 

def Cadd(a,b):
    return a+b

def Csub(a,b):
    return a-b

def Cmul(a,b):
    return a*b

def Cdiv(a,b):
    return a/b

def Cmod(a,b):
    return a%b


