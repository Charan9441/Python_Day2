
# Basic calculator.py 

import re


def add(x, y):
    z = x + y
    return z 
def sub(x, y):
    z = x - y
    return z 
def multi(x, y):
    z = x * y
    return z 
def divide(x, y):
    try:
        z = x / y
        return z
    except ZeroDivisionError:
        print("Division by zero.")
        return None

x = int(input("Enter a number:"))
y = int(input("Enter a number:"))


print(add(x,y))
print(sub(x,y))
print(multi(x,y))
print(divide(x,y)) 

 
